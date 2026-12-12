"""Request-local reuse of pure reads over a caller-owned immutable input view.

The backend may opt in for reads or disjoint validations on its isolated
invocation copy. CLI and shared-tree writers stay uncached. No files are
created and the read results expire before every mutation.
"""
from contextlib import contextmanager
from contextvars import ContextVar
from copy import deepcopy
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class _ReadView:
    root: Path
    values: dict = field(default_factory=dict)
    computing: set = field(default_factory=set)
    active: bool = True


_CURRENT = ContextVar('research_request_read_view', default=None)


@contextmanager
def read_view(root):
    target=Path(root).resolve()
    prior=_CURRENT.get()
    if prior is not None and prior.active and prior.root==target:
        yield
        return
    view=_ReadView(target)
    token=_CURRENT.set(view)
    try:
        yield
    finally:
        view.active=False
        view.values.clear()
        view.computing.clear()
        _CURRENT.reset(token)


def reuse_read(root, key, inputs, compute):
    view=_CURRENT.get()
    if view is None or not view.active or view.root!=Path(root).resolve() or key in view.computing:
        return compute()
    saved=view.values.get(key)
    if saved is not None and saved[0]==inputs:
        return deepcopy(saved[1])
    view.computing.add(key)
    try:
        result=compute()
        view.values[key]=(deepcopy(inputs),deepcopy(result))
        return result
    finally:
        view.computing.discard(key)


_SOURCE = ContextVar('research_immutable_source_view', default=None)


def _copy_source(value):
    # The loaders return accepted JSON records, not arbitrary Python objects.
    if isinstance(value, dict):
        return {key: _copy_source(child) for key, child in value.items()}
    if isinstance(value, list):
        return [_copy_source(child) for child in value]
    return value


@contextmanager
def immutable_source_view(root, *, fresh=False):
    """Raw records only, across bootstrap on a host-owned immutable read input.

    Adapter installation changes operational interpretation. This separate
    scope never caches that interpretation, authorization, or a current owner.
    A native writer using isolated phases must start each one with fresh inputs.
    """
    target = Path(root).resolve()
    prior = _SOURCE.get()
    if not fresh and prior is not None and prior.active and prior.root == target:
        yield
        return
    view = _ReadView(target)
    token = _SOURCE.set(view)
    try:
        yield
    finally:
        view.active = False
        view.values.clear()
        _SOURCE.reset(token)


def source_rows(root, key, compute):
    view = _SOURCE.get()
    if view is None or not view.active or view.root != Path(root).resolve():
        return compute()
    identity = ('rows', key)
    if identity not in view.values:
        view.values[identity] = compute()
    return _copy_source(view.values[identity])


def source_object(path, compute):
    view = _SOURCE.get()
    if view is None or not view.active:
        return compute()
    try:
        relative = Path(path).relative_to(view.root)
    except ValueError:
        return compute()
    if '..' in relative.parts:
        return compute()
    identity = ('object', relative.as_posix())
    if identity not in view.values:
        view.values[identity] = compute()
    return _copy_source(view.values[identity])


# An invocation is a private, synchronous native child. The opt-in stores
# only the permitted root. No reader result lives for the whole transaction.
_DRIVER_PLAN = ContextVar("research_isolated_driver_plan", default=None)


def _live(var):
    value = var.get()
    return value is not None and value.active


def _require_fresh_phase():
    if _live(_CURRENT) or _live(_SOURCE):
        raise RuntimeError("isolated driver validation cannot inherit a read view")


@contextmanager
def isolated_driver_plan(root):
    """Permit disjoint read phases on one host-owned invocation copy.

    A writer must never inherit a surrounding read view: a later authority
    check could otherwise see a pre-write Result or review. The flag also
    expires in a copy of this context even if the transaction raises.
    """
    _require_fresh_phase()
    if _live(_DRIVER_PLAN):
        raise RuntimeError("nested isolated driver plan")
    scope = _ReadView(Path(root).resolve())
    token = _DRIVER_PLAN.set(scope)
    try:
        yield
    finally:
        scope.active = False
        _DRIVER_PLAN.reset(token)


@contextmanager
def driver_validation_phase(root, *, review_history=False):
    """Fresh reads for one pure validation. Inactive for ordinary writers."""
    if not _live(_DRIVER_PLAN):
        yield
        return
    if _DRIVER_PLAN.get().root != Path(root).resolve():
        raise RuntimeError("isolated driver phase root changed")
    _require_fresh_phase()
    with immutable_source_view(root), read_view(root):
        if review_history:
            # The native child is single threaded. Dispatch restores the
            # operational readers and checks the authority inputs on exit.
            # Only the final read-only history reduction uses this snapshot.
            from tools import research_dispatch
            with research_dispatch._dispatch_result_read_snapshot(root):
                yield
        else:
            yield
