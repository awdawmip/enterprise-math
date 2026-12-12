"""Direct checks of the low-coordinate geometry and stock for R4."""
from collections import Counter
from hashlib import sha256
from itertools import product
from math import gcd, lcm
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("run without -O")
old = Path(__file__).resolve().parent.parent/"riesel"/"verify.py"
if sha256(old.read_bytes()).hexdigest() != "ec668b30ca0028bf58f14bf3c8ed7e2f598fb920094f37ceb5b723e32ece50ec":
    raise ValueError("different fixed geometry")
R = runpy.run_path(str(old))
G, A = R["geometry"]()
B = R["B"]
FIXED = [(2,1),(6,0),(9,4),(9,1),(36,34),(72,52),(54,34)]
D = [y for y in range(7560) if y%105 in G and all(y%m!=r for m,r in FIXED)]
assert len(D) == 26 and 6064 in D


def hit(y,ct):
    return y%ct[0] == ct[1]


def lows():
    primes = [3,5,7]
    cells = {tuple(x%p for p in primes) for x in G}
    gaps = {}
    for a in cells:
        gaps[a] = [p-sum(a[:i]+(c,)+a[i+1:] in cells for c in range(p))
                   for i,p in enumerate(primes)]
    sparse = set(product([1],[4],[0,1,2]))
    assert max(map(sum,gaps.values())) == 7
    assert {x for x in cells if sum(gaps[x]) == 7} == sparse
    assert set(product([0,1],[0,1,4],[0,1,2])) <= cells
    fiber_max = []
    for i in range(3):
        gains = []
        for x in cells:
            if i and x[0] != 1:
                continue
            fiber = [y for y in cells if x[:i]+x[i+1:]==y[:i]+y[i+1:]]
            for mask in range(1,1<<len(fiber)):
                private = [y for j,y in enumerate(fiber) if mask>>j & 1]
                gains.append(min(sum(gaps[y])-gaps[y][i] for y in private)
                             -len(fiber)+len(private))
        fiber_max.append(max(gains))
    assert fiber_max == [5,3,3]
    signature = Counter()
    for y in D:
        loss = sum(gaps[tuple(y%p for p in primes)])
        w = (y-16)//18
        assert 16+18*w == y and w%35 in B and w%4==0 and w%3!=1
        expect = 7 if w%5 == 1 else (6 if w%7 in (1,2) else 5)
        assert loss == expect
        signature[loss] += 1
    assert signature == {5:12, 6:8, 7:6}
    return dict(base=sorted(G),holes=D,types=sorted(signature.items()),fiber_max=fiber_max,
                deficits=sorted([*a,*v] for a,v in gaps.items()))


def stock():
    # Pair (order of 2, coprime block, step in u, period in the new variable).
    raw = [(63,92737,18,7),(63,649657,18,7),(126,0,18,7),(252,0,18,7),
           (80,0,18,20),(240,0,18,20)]
    for d,values in [(11,[23,89]),(22,[683]),(33,[599479]),(44,[397,2113]),
                     (66,[67,20857]),(132,[4327489,312709])]:
        raw.extend((d,q,6,11) for q in values)
    raw += [(55,881,6,55),(55,3191,6,55),(462,0,6,77),(924,0,6,77),
            (88,353,6,22),(176,229153,6,44)]
    blocks = []
    for d,q,s,f in raw:
        car = R["carrier"](d)
        q = q or car
        assert q>1 and car%q==0 and gcd(q,R["S4"])==1
        assert all(gcd(q,y)==1 for y in blocks)
        blocks.append(q)
        assert d//gcd(d,2*s)==f
    fixed_orders = [next(n for n in range(1,421) if pow(2,n,q)==1)
                    for q in list(R["FROZEN"])+[3]]
    assert max(fixed_orders) == 420
    assert not any(R["carrier"](d)>1 for d in (3,5,6,7,10,14))
    return dict(blocks=len(blocks),fixed_max=max(fixed_orders))


def solve_mod(a,m,b,n):
    return a + m*((b-a)*pow(m,-1,n)%n)


def tail(y,skip=0):
    # Return actual u-period/phase from the specified order and w-phase.
    w = (y-16)//18
    row, col = w%7, w%5
    rows = {0,1,2,3,5} if col!=1 else {0,3,5}
    cols = {0,1,3} if row in (0,3,5) else {0,3}
    if skip == 5:
        rows = {0,1,2,3,5}
        cols = set()
    if skip == 7:
        rows = set()
        cols = {0,1,3}
    out = list(FIXED[:6])
    for r,d in zip(sorted(rows-{row}),[63,63,126,252]):
        h = d//gcd(d,2)
        out.append((h,(16+18*r)%h))
    for c,d in zip(sorted(cols-{col}),[80,240]):
        h = d//2
        r = solve_mod(0,4,c,5)
        out.append((h,(16+18*r)%h))
    return out


def mod11(Q):
    v0 = (6064-4)//6
    phases = [(d,r) for d,r in zip([11,11,22,33,44,44,66,66,132,132],
                                    sorted(set(range(11))-{v0%11}))]
    for k,orders,digits in ((5,[55,55],[0,3]),(7,[462,924],[3,5])):
        phases += [(d,solve_mod(v0%11,11,(2+3*c)%k,k)) for d,c in zip(orders,digits)]
    if Q == 9240:
        out = list(FIXED[:2])
        phases += [(88,v0+11),(176,v0+22)]
    else:
        out = list(FIXED[:(5 if Q == 13860 else 4)])
    for d,v in phases:
        h = d//gcd(d,2)
        out.append((h,(4+6*v)%h))
    return out


def pin(Q, y, out, size):
    assert len(out) == size and not any(hit(y,ct) for ct in out)
    M = lcm(Q,105,*(m for m,_ in out))
    assert all((v-y)%Q==0 or any(hit(v,ct) for ct in out)
               for v in range(M) if v%105 in G)
    return [Q,y,size,M]


def tables():
    checks = []
    for y in D:
        w = (y-16)//18
        bound = 10 if w%5==1 else (11 if w%7 in (1,2) else 12)
        checks.append(pin(2520,y,tail(y),bound))
    for Q,p,size in ((504,5,10),(360,7,8)):
        checks.append(pin(Q,6064,tail(6064,p),size))
    for Q,size in ((6930,18),(13860,19),(9240,18)):
        checks.append(pin(Q,6064,mod11(Q),size))
    divs = []
    for Q in (2520,504,360,6930,13860,9240):
        for p in (2,3,5,7):
            if Q%p:
                continue
            k = p
            while Q%k==0:
                k *= p
            valid = [l for l in range(1,Q+1) if Q%l==0 and l%p!=0 and 2*k*l>420]
            assert len(valid)>=p
            divs.append([Q,p,k,len(valid)])
    assert sum(2520%l==0 for l in range(20,2521)) == 34
    return dict(pins=checks,available=divs)
