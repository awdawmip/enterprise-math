"""Binary-cycle budget certificate. Positive CWM costs, exact DIV knots.

See projection.md and algorithm.md for the typed selector and its scope.
The inputs are external joint tables. There is no native evolution here.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from functools import cmp_to_key
from hashlib import sha256
from heapq import merge
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[3] / "src"
REV = "87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa"
KERNELS = {
    "brc_weighted.py": "4f3e356227a1c964d33a3ddae94922463ba28097a43b8d1b8f6cd9ca5615fc9f",
    "exact_arithmetic.py": "f4f8feead82dc53a35e5fec495b31e46e64820f7b115c9efd6034063e68f8ad6",
}
for filename, digest in KERNELS.items():
    if sha256((SRC / "enterprise_math" / filename).read_bytes()).hexdigest() != digest:
        raise RuntimeError(f"kernel changed: {filename}")
sys.path.insert(0, str(SRC))

from enterprise_math.brc_weighted import (  # noqa: E402
    CWM_ZERO as EMPTY,
    CWMState,
    cwm_edge,
    cwm_from_positive_weights,
    cwm_propagate,
    cwm_recoalesce as union,
)
from enterprise_math.exact_arithmetic import (  # noqa: E402
    DivisionExpr as Knot,
    compare_divisions as cmp,
    division as div,
)

for filename in KERNELS:
    module = sys.modules["enterprise_math." + Path(filename).stem]
    if Path(module.__file__).resolve() != SRC / "enterprise_math" / filename:
        raise RuntimeError("unexpected kernel import")

if not __debug__:
    raise RuntimeError("run with assertions enabled")

ZERO = div(0, 1)
BY_VALUE = cmp_to_key(cmp)
ATOMS = tuple(product(range(2), repeat=2))
LABELS = (-1, 0, 1)  # -1 encodes *
SHIFT = 2
COPIES = tuple(cwm_from_positive_weights([1] * k) for k in range(5))


def branch(weight: int) -> CWMState:
    assert type(weight) is int and weight >= 0
    return cwm_edge(weight) if weight else EMPTY


def copies(weight: int, number: int) -> CWMState:
    assert 0 <= number < len(COPIES)
    return cwm_propagate(branch(weight), COPIES[number])


def family(states) -> CWMState:
    out = EMPTY
    for state in states:
        out = union(out, state)
    return out


def mass(state: CWMState) -> int:
    assert state.total.denominator == 1
    return state.total.numerator


@dataclass(frozen=True)
class Spec:
    D: int
    P: tuple[tuple[int, int, int, int], ...]
    start: tuple[int, ...]
    speed: tuple[int, ...]
    delta: tuple[int, int] = (0, 0)

    def __post_init__(self):
        assert type(self.D) is int and self.D > 0
        assert all(type(v) is tuple for v in (self.P, self.start, self.speed, self.delta))
        assert len(self.P) == len(self.start) == len(self.speed) >= 3
        assert len(self.delta) == 2 and self.delta[0] <= self.D
        for row in self.P:
            assert type(row) is tuple and len(row) == 4
            assert mass(family(branch(x) for x in row)) == self.D
        for x in self.start + self.speed + self.delta:
            branch(x)

    @property
    def n(self):
        return len(self.P)

    def stop(self):
        if self.delta[1]:
            return div(self.D - self.delta[0], self.delta[1])
        return max((div(max(0, self.D - a), b)
                    for a, b in zip(self.start, self.speed) if b),
                   key=BY_VALUE, default=ZERO)

    def target(self, t):
        return mass(union(cwm_propagate(branch(self.n), copies(self.D, SHIFT)),
                          copies(self.D, t)))


@dataclass(frozen=True)
class Line:
    base: CWMState
    rate: CWMState
    trace: tuple | None = None

    def value(self, x: Knot):
        return union(cwm_propagate(self.base, branch(x.denominator)),
                     cwm_propagate(self.rate, branch(x.numerator)))

    def score(self, x: Knot):
        return mass(self.value(x))

    def key(self):
        return -mass(self.rate), mass(self.base)


def join(a: Line, b: Line) -> Line:
    trace = (a.trace, b.trace) if a.trace is not None else None
    return Line(union(a.base, b.base), union(a.rate, b.rate), trace)


def flatten(trace):
    stack = [trace]
    while stack:
        node = stack.pop()
        if len(node) == 2:
            stack.extend(reversed(node))
        else:
            yield node


def local_lines(spec, i, t, trace=False, full=False):
    """(left label, right label, XOR) -> ordered leaf candidates.

    The optional unreduced (4) adds 2*delta per edge to both sides.
    """
    matrix = {}
    for left, right, s in product(LABELS, LABELS, range(t + 1)):
        scores = tuple(t * ((a ^ b) != s) + (a == left) - (b == right)
                       for a, b in ATOMS)
        high, low = max(scores), min(scores)
        if full:
            levels = sorted(set(scores))
        elif not t and -1 not in (left, right):
            levels = [-1, 0]
        else:
            levels = [low]
        choices = []
        for z in levels:
            k = high - z
            d = 2 * int(full) - z + t * (i == 0)
            assert 0 <= d <= 4
            source = family(copies(w, SHIFT + max(v, z))
                            for w, v in zip(spec.P[i], scores))
            base = family((source, copies(spec.start[i], k), copies(spec.delta[0], d)))
            rate = union(copies(spec.speed[i], k), copies(spec.delta[1], d))
            label = (i, t, left, right, s, z, k) if trace else None
            choices.append(Line(base, rate, label))
        matrix[left, right, s] = choices
    return matrix


def pairs(left, right):
    out = {}
    for (u, v, p), a in left.items():
        for (w, z, q), b in right.items():
            if v == w:
                out.setdefault((u, z, p ^ q), []).append((a, b))
    return out


def terminal(matrix, t):
    return [matrix[u, u, t] for u in LABELS]


def scalar(matrices, t, x):
    """Min mass at x. Select largest rate among tied minima."""
    def best(lines):
        return min(lines, key=lambda line: (line.score(x), -mass(line.rate)))

    current = None
    for block in matrices:
        nxt = {key: best(row) for key, row in block.items()}
        if current is None:
            current = nxt
        else:
            current = {key: best(join(a, b) for a, b in choices)
                       for key, choices in pairs(current, nxt).items()}
    return best(terminal(current, t))


def decide(spec, t, x, trace=False, full=False):
    stream = (local_lines(spec, i, t, trace, full) for i in range(spec.n))
    line = scalar(stream, t, x)
    target = cwm_propagate(branch(spec.target(t)), branch(x.denominator))
    if full:
        pad = Line(copies(spec.delta[0], 2), copies(spec.delta[1], 2))
        target = union(target, cwm_propagate(branch(spec.n), pad.value(x)))
    return line, mass(target)


@dataclass(frozen=True)
class Piece:
    at: Knot
    line: Line


def hull(lists, lo, hi):
    """Merge lines in descending slope order and keep the lower envelope."""
    pieces = []
    for line in merge(*lists, key=Line.key):
        while pieces:
            last = pieces[-1]
            old = last.line
            if mass(old.rate) == mass(line.rate):
                assert mass(old.base) <= mass(line.base)
                break
            if line.score(last.at) <= old.score(last.at):
                pieces.pop()
                continue
            if line.score(hi) >= old.score(hi):
                break
            start = div(mass(line.base) - mass(old.base),
                        mass(old.rate) - mass(line.rate))
            assert cmp(last.at, start) < 0 and cmp(start, hi) < 0
            pieces.append(Piece(start, line))
            break
        else:
            pieces.append(Piece(lo, line))
    assert pieces
    return pieces


def plus(a, b):
    """Sum two envelopes. Only simultaneously active lines are needed."""
    i, j = 0, 0
    yield join(a[i].line, b[j].line)
    while i + 1 < len(a) or j + 1 < len(b):
        if i + 1 == len(a):
            j += 1
        elif j + 1 == len(b):
            i += 1
        else:
            order = cmp(a[i + 1].at, b[j + 1].at)
            i += order <= 0
            j += order >= 0
        yield join(a[i].line, b[j].line)


def clip(row, lo, hi):
    out = []
    for piece in row:
        if cmp(piece.at, lo) <= 0:
            out = [Piece(lo, piece.line)]
        elif cmp(piece.at, hi) < 0:
            out.append(piece)
    assert out
    return out


def select(knots, k):
    """Linear comparison selection, counting repeats."""
    if len(knots) <= 25:
        return sorted(knots, key=BY_VALUE)[k]
    groups = (knots[i:i+5] for i in range(0, len(knots), 5))
    mids = [sorted(g, key=BY_VALUE)[len(g) // 2] for g in groups]
    pivot = select(mids, len(mids) // 2)
    less = [x for x in knots if cmp(x, pivot) < 0]
    if k < len(less):
        return select(less, k)
    more = [x for x in knots if cmp(x, pivot) > 0]
    if k >= len(knots) - len(more):
        return select(more, k - len(knots) + len(more))
    return pivot


def threshold(spec: Spec):
    """Smallest feasible lambda, or None if the schedules saturate first."""
    stats = dict(rounds=0, pivots=[])
    lo, hi = ZERO, spec.stop()

    def feasible(x):
        for t in (0, 1):
            line, rhs = decide(spec, t, x)
            if line.score(x) < rhs:
                return False
        return True

    if feasible(lo):
        return lo, stats
    if not feasible(hi):
        return None, stats
    blocks = {}
    for t in (0, 1):
        blocks[t] = [{key: hull([sorted(lines, key=Line.key)], lo, hi)
                      for key, lines in local_lines(spec, i, t).items()}
                     for i in range(spec.n)]

    while len(blocks[0]) > 1:
        stats["rounds"] += 1
        for t in (0, 1):
            old = blocks[t]
            new = []
            for i in range(0, len(old) - 1, 2):
                reduced = {key: hull([plus(a, b) for a, b in candidates], lo, hi)
                           for key, candidates in pairs(old[i], old[i+1]).items()}
                new.append(reduced)
            if len(old) % 2:
                new.append(old[-1])
            blocks[t] = new

        while True:
            rows = [row for mode in blocks.values() for block in mode for row in block.values()]
            knots = [p.at for row in rows for p in row[1:]]
            if len(knots) <= len(rows):
                break
            pivot = select(knots, len(knots) // 2)
            assert cmp(lo, pivot) < 0 and cmp(pivot, hi) < 0
            ok = True
            for t in (0, 1):
                stream = ({key: [p.line for p in row] for key, row in block.items()}
                          for block in blocks[t])
                line = scalar(stream, t, pivot)
                if line.score(pivot) < mass(cwm_propagate(branch(spec.target(t)),
                                                         branch(pivot.denominator))):
                    ok = False
                    break
            if ok:
                hi = pivot
            else:
                lo = pivot
            stats["pivots"].append([len(rows), len(knots), pivot.numerator,
                                    pivot.denominator, ok])
            for row in rows:
                row[:] = clip(row, lo, hi)

    answer = lo
    for t in (0, 1):
        for row in terminal(blocks[t][0], t):
            for piece in row:
                needed = spec.target(t) - mass(piece.line.base)
                if needed > 0:
                    x = div(needed, mass(piece.line.rate))
                    if cmp(x, answer) > 0:
                        answer = x
    assert cmp(lo, answer) < 0 and cmp(answer, hi) <= 0
    assert feasible(answer)
    return answer, stats
