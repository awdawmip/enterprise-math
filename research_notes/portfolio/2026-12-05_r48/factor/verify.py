"""Check diagonal trace fibres and the rank-distance certificate with integer arithmetic."""

from fractions import Fraction
from itertools import combinations
from math import gcd


def rotate_to_origin(mask, offset, m):
    return (mask >> offset) | ((mask % (1 << offset)) << (m-offset))


def baseline_masks(m):
    qr = {x*x % m for x in range(m)}
    return {u: sum(1 << t for t in range(m) if (t*t-u) % m in qr)
            for u in range(m) if gcd(u,m)==1}


def check_diagonal_fibres(m):
    masks = baseline_masks(m)
    diagonal = {rotate_to_origin(masks[v*v % m],v,m): v for v in masks}
    assert len(diagonal) == len(masks)
    hits = 0
    for u, word in masks.items():
        for v in range(m):
            found = diagonal.get(rotate_to_origin(word,v,m))
            if found is not None:
                assert found == v and u == v*v % m
                hits += 1
    assert hits == len(masks)
    return hits


def check_local_decoder(prime, e):
    m = prime**(2*e)
    base = m//prime
    for u, mask in baseline_masks(m).items():
        singletons = []
        for t in range(base):
            positions = [x for x in range(t,m,base) if mask & (1 << x)]
            if len(positions) not in (0,prime):
                assert len(positions)==1
                singletons.extend(positions)
        roots = [x for x in range(m) if x*x % m == u]
        assert sorted(singletons)==roots
        if not roots:
            continue
        for v in range(m):
            pos, neg = [(x-v) % m for x in roots]
            inv_two = pow(2,-1,m)
            assert -(pos+neg)*inv_two % m == v
            assert ((pos-neg)*inv_two)**2 % m == u


def rank_bound(points, h, r, d):
    count = len(points)
    width = points[-1]-points[0]
    numerator = (count-r)*h-r*width
    return max(0,-((-numerator)//(h-d)))


def check_rank():
    cases = 0
    for points in combinations(range(13),6):
        for h in range(1,11):
            lower = 0
            for r in range(1,len(points)):
                gaps = [b-a for a,b in zip(points,points[r:])]
                d = min(min(gaps),h-1)
                bound = rank_bound(points,h,r,d)
                assert bound <= sum(g<h for g in gaps)
                lower += bound
            assert lower <= sum(b-a<h for a,b in combinations(points,2))
            cases += 1
    return cases


def main():
    assert 2**156 < 225**20 <= 2**157 < 225**40 <= 2**320 < 225**60
    assert check_diagonal_fibres(225)==120
    for e in (1,2):
        for prime in (3,5):
            check_local_decoder(prime,e)
        counts = [check_diagonal_fibres(prime**(2*e)) for prime in (3,5)]
        assert counts[0]*counts[1] == (120 if e==1 else 27000)
    assert 256*10**6*120**2 == 3686400000000
    assert 786432*10**6*225*120**2 == 2548039680000000000
    assert 225**400 <= 2**3200 < 225**420
    phi_root = 8*15**19
    margin = Fraction(1,679477248000000)-Fraction(2720000,phi_root)
    assert margin == Fraction(27733151208247,19042491875328000000000000000)
    assert margin > Fraction(1,10**15)
    assert Fraction(8,1)/Fraction(19,40) < 17
    assert Fraction(15,8)*(Fraction(1,2)+Fraction(9,40)/6) == Fraction(129,128)
    print('Formal M=225: all 27000 global cells and 120 singleton diagonal traces agree.')
    print('Formal M=50625: CRT checks all 27000 diagonal traces through complete local tables.')
    print(f'Formal k=3200: non-diagonal passing cluster margin >= {margin}.')
    print(f'Rank-distance certificates agree on {check_rank()} finite set/window cases.')


if __name__ == '__main__':
    main()
