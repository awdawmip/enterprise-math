"""Replay exact positive weighted BRC observations using the bound sibling checker."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Run without -O.")

source = Path(__file__).resolve().parent.parent/"rf_scale"/"verify.py"
digest = sha256(source.read_bytes()).hexdigest()
assert digest == "b6a998929e0c90726eb4f8da1d7f333852466a632e88456f16ced1bc4b94b2a7"
spec = spec_from_file_location("r50_rf_scale_verify", source)
rf = module_from_spec(spec)
spec.loader.exec_module(rf)


def key(u, lam):
    if u == u[2:]+u[:2]:
        return "periodic", (u[0]+u[1])/2
    U = rf.means(u, 2)
    if all(2*lam*x == 1 for x in U):
        return "merge", tuple(x*x-u[1]*u[1] for x in u[1::2])
    return "unique", u


def census(n, denominator, lam, T):
    alphabet = [Q(i, denominator) for i in range(denominator+1)]
    traces = [set() for _ in range(T+1)]
    exact = {}
    sizes = Counter()
    for u in product(alphabet, repeat=n):
        label = key(u, lam)
        rows = rf.path(u, T, lam)
        obs = tuple(rf.means(w, 2) for w in rows)
        for t in range(T+1):
            traces[t].add(obs[:t+1])
        if label in exact:
            prior, after_one = exact[label]
            assert obs == prior
            if label[0] == "merge":
                assert rows[1] == after_one
        else:
            exact[label] = obs, rows[1]
        sizes[label] += 1
    count = len(exact)
    assert all(len(z) <= count for z in traces)
    return dict(cells=n, grid=denominator, step=lam, states=sum(sizes.values()),
                classes=count, observed=[len(z) for z in traces],
                residual_at_T=count-len(traces[-1]),
                nonperiodic_merged=sum(v-1 for k, v in sizes.items() if k[0] == "merge"))


def examples():
    u = tuple(Q(x, 8) for x in (4, 4, 3, 5))
    v = tuple(Q(x, 8) for x in (8, 0, 5, 3))
    assert u != v and key(u, Q(1)) == key(v, Q(1)) and key(u, Q(1))[0] == "merge"
    A, B = (rf.path(w, 3, Q(1)) for w in (u, v))
    assert A[1:] == B[1:]
    assert len(set(rf.means(A[1], 2))) > 1
    C, D = (rf.trace(w, 2, 2, Q(1, 2)) for w in (u, v))
    assert C[:2] == D[:2] and C[2] != D[2]
    return dict(initial=[u, v], same_after_one=A[1], noncritical=[C, D])


def main():
    grids = [(4, 8), (8, 2)]
    reports = [census(n, d, lam, 4) for n, d in grids for lam in (Q(1, 2), Q(2, 3), Q(1))]
    print(json.dumps(dict(sibling_sha256=digest, kernel_sha256=rf.DIGEST, reports=reports,
                          examples=examples(), work=rf.work), default=str, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
