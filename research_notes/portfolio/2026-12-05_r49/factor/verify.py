"""Recompute mixed trace rows on the formal moduli and the finite sliding inequality."""

from collections import Counter
from fractions import Fraction
from math import gcd, isqrt


def units(m):
    return [u for u in range(m) if gcd(u,m)==1]


def square_units(prime):
    return {i*i % prime for i in range(1,prime)}



def global_masks(m):
    qr = {x*x % m for x in range(m)}
    base = {u: sum(1 << t for t in range(m) if (t*t-u) % m in qr) for u in units(m)}
    for u,word in base.items():
        for v in range(m):
            yield u,v,(word>>v) | ((word % (1<<v)) << (m-v))


def row_check(e,sharp,other):
    m = other*sharp**(2*e)
    residue_units = units(m)
    inv2 = pow(2,-1,m)
    squares_sharp, squares_other = square_units(sharp), square_units(other)
    def matches(u):
        return u % sharp in squares_sharp and u % other not in squares_other
    paired = Counter()
    for a in residue_units:
        row = [(a*b % m,(a+b)*inv2 % m) for b in residue_units if matches(a*b)]
        assert len(set(row)) == len(row) == len(residue_units)//4
        paired.update(row)
    assert min(paired.values())>=4

    if e==1:
        signatures = {}
        for u,v,word in global_masks(225):
            if not matches(u):
                continue
            cell = (u % m,v % m)
            assert signatures.setdefault(cell,word)==word
        assert len(set(signatures.values())) == len(signatures)
        assert paired.keys() == {cell for cell,word in signatures.items() if word & 1}
    print(f'M={225**e}, effective m={m}, partners per anchor={len(residue_units)//4}, mixed passing traces={len(paired)}')


def primes_to(n):
    flags = bytearray([1])*(n+1)
    flags[:2] = bytes(2)
    for p in range(2,isqrt(n)+1):
        if flags[p]:
            flags[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(2,n+1) if flags[p]]


def prefix(items,limit):
    result = [0]*(limit+1)
    for item in items:
        result[item] = 1
    for i in range(1,len(result)):
        result[i] += result[i-1]
    return result


def check_sliding():
    limit = 1450
    ps = primes_to(limit)
    all_counts = prefix(ps,limit)
    checked = 0
    for m in (15,45,75):
        residue_units = units(m)
        phi = len(residue_units)
        for a in residue_units:
            anchor = [p for p in ps if 800<=p<=1100 and p%m==a]
            anchors = prefix(anchor,limit)
            for b in residue_units:
                color = prefix([p for p in ps if p%m==b],limit)
                for H,h in ((31,7),(43,9)):
                    Ua = max(anchors[y]-anchors[y-h] for y in range(h,limit+1))
                    Ub = max(color[y]-color[y-h] for y in range(700,1300))
                    U = max(all_counts[y]-all_counts[y-h] for y in range(700,1300))
                    def signed(y):
                        return phi*(color[y]-color[y-H])-(all_counts[y]-all_counts[y-H])
                    for offset in (0,H):
                        ends = [p+offset for p in anchor]
                        Y = sorted({y+t for y in ends for t in range(h)})
                        lhs = h*abs(sum(signed(y) for y in ends))
                        rhs = Ua*sum(abs(signed(y)) for y in Y)+2*h*len(anchor)*(phi*Ub+U)
                        assert lhs <= rhs
                        checked += 1
    print(f'Integer smoothing bound: both anchor directions in {checked} cases.')


def residue_example(m):
    inv2 = pow(2,-1,m)
    pairs = [(a,(15-a)%m) for a in units(m) if a*((15-a)%m)%m == 14%m]
    groups = sorted({tuple(sorted(z)) for z in pairs})
    assert len(pairs)==4 and len({a for pair in groups for a in pair}) == 4
    print(f'm={m}, named cell={(14,15*inv2 % m)}, unordered realizations={groups}')


if __name__ == '__main__':
    assert 225**20<=2**157<225**40<=2**320<225**60
    for e in (1,2):
        for sharp,other in ((3,5),(5,3)):
            row_check(e,sharp,other)
        residue_example(3*5**(2*e))
    assert 2*Fraction(15,8) == Fraction(15,4)
    check_sliding()
