"""Recompute the exact two-sided bounds and all ten angular certificates."""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Assertions required")


def dual(name, want):
    coeff = Counter()
    seen = set()
    mass = 0
    for line in (HERE / name).read_text().splitlines():
        a, b, c, d, weight = map(int, line.split())
        assert weight and (a, b, c, d) not in seen
        seen.add((a, b, c, d))
        mass += abs(weight)
        k = a - 2*b - c + 2*d
        for x, y, sign in ((a+k, b+k, 1), (c-k, d-k, 1), (a, b, -1), (c, d, -1)):
            coeff[abs(x), y] += sign * weight
    assert max(abs(t) for p in seen for t in p) <= 128
    z = coeff.pop((8, -4))
    axis = 0
    residual = {}
    for (x, y), w in coeff.items():
        if not y:
            axis += w * (2 if x else -2)
        elif (x, y) not in {(2, 1), (1, -1)} and w:
            assert w > 0
            residual[x, y] = w
    assert (len(seen), mass, axis, z, len(residual)) == want
    return dict(rows=len(seen), mass=mass, axis=axis, target=z,
                positive=len(residual), bound=str(F(2*mass-axis, z)))


def samples(x):
    v = sorted(x)
    yield v[0]-1
    for i, a in enumerate(v):
        yield a
        if i+1 < len(v):
            yield (a + v[i+1])/2
    yield v[-1]+1


def angular(entry):
    cuts = list(map(F, entry['cuts']))
    tables = {int(k): q for k, q in entry['tables'].items()}
    assert cuts == sorted(set(cuts)) and cuts[0] == 0 and 1 in cuts and 2 in cuts

    def cell(x, y):
        if y == 0:
            return int(x != 0)
        slope = abs(F(x, y))
        j = bisect_left(cuts, slope)
        return 2 + (y < 0)*2*len(cuts) + 2*j - (j == len(cuts) or cuts[j] != slope)

    for n, q in tables.items():
        assert len(q) == 2 + 4*len(cuts)
        assert q[:2] == [0, 2*n]
        assert q[cell(2, 1)] == q[cell(-1, -1)] == n
        assert all(type(t) is int and n <= t <= 2*n for t in q[2:])

    def index(r, t):
        return cell(2*r-t, r-t)

    keys = {F(1)} | {(2-c)/(1-c) for s in cuts for c in (s, -s) if c != 1}
    ratios = {u/v for u in keys for v in keys if v}
    assert {0, 1} <= ratios
    hist = {n: Counter() for n in tables}
    count = 0
    for lam in samples(ratios):
        if lam == 1:
            continue
        for sign in (-1, 1):
            r = lam.denominator * sign
            s = lam.numerator * sign
            ev = {w*v for w in (r, s) for v in keys}
            j = [(index(s, t), index(r, t)) for t in samples(ev)]
            count += len(j)
            for n, q in tables.items():
                diff = [q[i]-q[k] for i, k in j]
                hist[n][max(diff)-min(diff)] += 1
    for n, h in hist.items():
        assert max(h) == n+1 and sum(h.values()) == 4*len(ratios)
    return dict(events=len(keys), ratios=len(ratios), columns=count, hist=hist)


def main():
    cert = dict(lower=dual('lower.txt', (132, 947, 1896, -67, 32)),
                upper=dual('upper.txt', (71, 266, 528, 10, 19)))
    sets = [angular(t) for t in json.loads((HERE / 'tables.json').read_text())]
    assert sorted(k for v in sets for k in v['hist']) == list(range(1, 11))
    print(json.dumps(dict(dual=cert, angular=sets), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
