"""Exact checks of local pass masses, the reference domination, and the finite ledger."""

import csv
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path


def local(prime, j):
    m = prime**(2*j)
    squares = {t*t % m for t in range(m)}
    # Group by v and count u by residue modulo prime instead of enumerating m² cells.
    by_class = Counter(d % prime for d in squares)
    passed = sum(len(squares)-by_class[(v*v) % prime] for v in range(m))
    result = F(passed,m*(m-m//prime))
    beta = F(prime,2*(prime+1))
    limit = F(prime**2-prime-1,2*prime*(prime+1))
    assert result == limit+(1-beta)/m
    return result


def reference(m):
    units = [a for a in range(m) if gcd(a,m)==1]
    roots = Counter(z*z % m for z in range(m))
    middle = pow(2,-1,m)
    near = Counter((a*b % m,(a+b)*middle % m) for a in units for b in units)
    passing = 0
    for u in units:
        for v in range(m):
            cell = roots[(v*v-u)%m]
            assert near[u,v] == cell
            if cell:
                assert m*cell > len(units)
                passing += 1
    return F(passing,m*len(units))


def main():
    for j in range(1,5):
        for prime in (3,5):
            local(prime,j)
    assert reference(225) == local(3,1)*local(5,1) == F(17,180)
    for m in (3,5,9,15,25,45):
        reference(m)
    assert F(5,24)*F(19,60) == F(19,288)
    assert F(19,288)/2 == F(19,576)
    assert F(1,6)*F(1,5) == F(1,30)
    assert F(1,3)+F(1,20) == F(23,60)
    assert F(1,2)-F(23,60) == F(7,60)
    rows = list(csv.DictReader(Path(__file__).with_name('calibration.csv').open()))
    assert [int(r['k']) for r in rows] == list(range(9,21))
    for r in rows:
        assert int(r['calibration_M'])==225 and int(r['formal_M'])==1
        assert 2**int(r['k']) < 225**20
        assert F(r['gap']) == F(r['far_only_gap'])+F(r['shared_gap']) == F(r['B'])-F(r['O'])
        assert F(r['shared_gap'])==0
        assert (F(r['gap'])==0) == (int(r['k'])>=18)
    assert F(rows[8]['gap']) == F(326,1229573)
    print('Local square densities, reference grids, exponent margins and 12 natural calibration rows agree.')


if __name__ == '__main__':
    main()
