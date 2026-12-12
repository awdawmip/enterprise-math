"""Finite checks for coefficient caps, Pell budgets and affine intervals."""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, isqrt
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
spec = spec_from_file_location("turns", ROOT / "winding/frontier.py")
old = module_from_spec(spec)
spec.loader.exec_module(old)
UNIT = old.Q


def constants():
    lower = lambda x, y: Q(old.logbounds(x, y)[0], UNIT)
    upper = lambda x, y: Q(old.logbounds(x, y)[1], UNIT)
    assert lower(5, 1) > 1 and upper(5, 2) < 1
    assert 1/lower(2, 1) + 1/lower(7, 1) < 2
    assert 1414**2 < 2*1000**2 < 1415**2
    assert 2*Q(1415, 1000)/lower(2414, 1000)**2 < Q(366, 100)
    assert 2*Q(29, 21)/lower(7, 3)**2 < 4
    assert 41*lower(5, 1) > Q(12, 5)*upper(41, 1)*upper(205, 1)
    assert lower(50, 7) < 2
    return "strict"


def line_witnesses():
    # Positive coefficients after adjusting the orientation of the target.
    out = []
    for M in range(1, 21):
        for w in range(-5, 6):
            d = abs(8*w+1)
            if d == M:
                out.append([M, w, "Pell"])
                continue
            if d >= 2*M-1:
                continue
            b = 2048
            # x=d eta-(M-1)(h eta+s), y=M(h eta+s)-d eta.
            # Find a common open octant cell using integer bisection.
            for h in [0, 1]:
                floors = (d-(M-1)*h-1, d-M*h)
                ok = lambda a: (old.floor_label(b, a, M-1) >= floors[0] and
                                old.floor_label(b, a, M) >= floors[1])
                lo, hi = -1, b//2
                while hi-lo > 1:
                    mid = (lo+hi)//2
                    if ok(2*mid+1):
                        hi = mid
                    else:
                        lo = mid
                if hi == b//2:
                    continue
                a = 2*hi+1
                if (old.floor_label(b, a, M-1),old.floor_label(b,a,M)) != floors:
                    continue
                lo_atom = old.atom(b, a, M-1, floors[0]+1)
                hi_atom = old.atom(b, a, M, floors[1])
                assert lo_atom[2] == -1 and hi_atom[2] == 1
                assert lo_atom[:2] != hi_atom[:2]
                assert M*(floors[0]+1) - (M-1)*floors[1] == d
                z, t = 1, 0
                for amount,(r,s,_) in [(M,lo_atom), (M-1,hi_atom)]:
                    for _ in range(amount):
                        z, t = z*r-t*s, z*s+t*r
                assert (t == z > 0 if w >= 0 else -t == z > 0)
                out.append([M, w, h, a])
                break
            else:
                raise AssertionError((M,w))
    return dict(max_M=20, cases=len(out), first=out[:8],
                digest=sha256(json.dumps(out).encode()).hexdigest())


def primitive(b, a):
    d = gcd(b, a)
    return b//d, a//d


@lru_cache(maxsize=2048)
def price(pair):
    x, y = pair
    l, h = old.price(*x)
    r, u = old.price(*y)
    return l+r, h+u


def budgets(pair):
    x,y = sorted([pair[0][0], pair[1][0]])
    return y, x.bit_length()+y.bit_length(), x*y


def envelopes(bound=256):
    # For each exact pair replay its own two tight budgets.  Treat integer
    # length and product of denominators separately.
    pell, corr = [], []
    b, a = 2, 1
    while b <= bound:
        c = b+a, b-a
        p = b, a
        d = b*b+2*b*a-a*a
        assert abs(b*b-2*b*a-a*a) == 1
        if c[0] <= bound:
            pell.append((p,c))
        if d <= bound:
            # Larger base angle first, smaller angle last.
            u,v = sorted((p,c), key=lambda r: Q(r[1],r[0]), reverse=True)
            if u[0] < v[0]:
                corr.append((u,(d,1)))
            corr.append((v,(d,1)))
        b, a = 2*b+a,b
    for seq in [pell,corr]:
        for x,y in zip(seq,seq[1:]):
            assert price(x)[0] > price(y)[1]
    assert price(corr[0])[1] < 2*UNIT
    tested = [0,0]
    for b in range(2, bound+1):
        for a in range(1, b):
            if gcd(a,b) != 1:
                continue
            p = (b,a)
            c = primitive(b+a,b-a)
            r = primitive(b*b+2*b*a-a*a, abs(b*b-2*b*a-a*a))
            for j, pair in enumerate([(p,c),(p,r)]):
                h, length, prod = budgets(pair)
                if h > bound or (j == 0 and p > c):
                    continue
                assert p != pair[1]
                tested[j] += 1
                l,_ = price(pair)
                for axis in (1,2):
                    feasible = [x for x in (pell if j == 0 else corr)
                                if budgets(x)[0] <= h and
                                budgets(x)[axis] <= (length if axis==1 else prod)]
                    winner = feasible[-1]
                    if set(winner) != set(pair):
                        assert price(winner)[1] < l
    return dict(H=bound, complements=tested[0], corrections=tested[1],
                pell=pell, correction=corr)


def oscillations():
    # For t=u+v*a an affine expression is stored as (u,v).
    # Sorting uses a rational midpoint, then all comparisons are verified
    # at both rational endpoints controlling a.
    def scale(t, k):
        return t[0]*k, t[1]*k

    def add(t, u):
        return t[0]+u[0], t[1]+u[1]

    def at(t, a):
        return t[0]+t[1]*a

    low, high = Q(127,100), Q(128,100)
    sample = (low+high)/2
    points = [(0,0),(-Q(1,2),Q(1,2)),(1,-Q(1,2)),(0,Q(1,2)),
              (2,-1),(Q(3,2),-Q(1,2)),(1,0)]
    intervals = []
    mass = (0,0)
    cells = []
    for p,q in zip(points, points[1:]):
        for a in [low,high]:
            assert at(p,a) < at(q,a)
        mid = scale(add(p,q), Q(1,2))
        floors = []
        for s, t in [(1,1),(2,1),(2,-1)]:
            val = at(mid,sample)*s + sample*t
            f = val//1
            for a in [low,high]:
                assert f <= at(p,a)*s+a*t < at(q,a)*s+a*t <= f+1
            floors.append(f)
        g = floors[0] + floors[1] - floors[2]
        cells.append((floors[2], g))
        mass = add(mass, scale(add(q,scale(p,-1)),g))
        for j in range(g):
            start = (1+floors[2]+j,Q(3,2))
            intervals.append((add(start,scale(q,-3)),add(start,scale(p,-3))))
    assert mass == (0,3)
    intervals.sort(key=lambda item: at(item[0],sample))
    l,r = intervals[0]
    for lo, hi in intervals[1:]:
        new = max((r,hi), key=lambda t: at(t,sample))
        for a in (low,high):
            assert at(l,a) <= at(lo,a) <= at(r,a)
            assert at(new,a) == max(at(r,a),at(hi,a))
        r = new
    assert l == (-2,Q(3,2)) and r == (Q(1,2),3)

    # Exact integer floors for consecutive powers of lambda=1+sqrt(2).
    x, y = 1,0
    logs = [0]
    for j in range(1, 1030):
        x, y = x+2*y, x+y
        f = (x+isqrt(2*y*y)).bit_length()-1
        if j==100:
            assert f == 127
        logs.append(f)
    mismatches = []
    p, q, prev = 2,1,1
    for n in range(1,513):
        D = p*p+2*p*q-q*q
        assert D > 5*prev
        B = p.bit_length()+D.bit_length()
        I, J = (logs[2*n+2]-3)//2, logs[2*n+1]-1
        if B != I+J+2:
            mismatches.append(n)
        # Verify the affine identity B-3h/2 at all regular steps.
        if B == I+J+2:
            r = J-2*I-2
            assert (B + Q(3,2), -Q(3,2)*(2*n+1)) == (
                1+r+3*(I+Q(3,2)), Q(3,2)-3*(n+1))
        p,q,prev = 2*p+q,p,D
    return dict(intervals=len(intervals), floors_and_lengths=cells,
                integer_thresholds=512, close_to_jump=mismatches,
                left="3a/2-2", right="3a+1/2")


def main():
    assert __debug__
    anchors = ["winding/frontier.py","winding_asymptotic/records.md"]
    result = dict(sha256={s:sha256((ROOT/s).read_bytes()).hexdigest()
                          for s in anchors},
                  estimates=constants(), families=line_witnesses(),
                  envelopes=envelopes(), phases=oscillations())
    print(json.dumps(result,sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
