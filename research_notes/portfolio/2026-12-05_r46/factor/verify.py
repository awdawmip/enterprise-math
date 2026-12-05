"""Verify the exact R46 constants, all-k threshold certificates and local root counts."""

from collections import Counter
from fractions import Fraction as F


def threshold():
    k = 157
    assert 2**156 < 225**20 <= 2**157 < 225**40
    # L >= (2/3)k; log(25600) < 15 log 2, hence log(Y/Q) >= .85 L.
    assert 25600 < 2**15
    assert F(15,k) < F(1,10)
    assert F(1,k) < F(1,100)  # short window: log(2)/L
    # Verify the exponential inequality in the proof at its first k and
    # compare successive factors. The polynomial ratio decreases with k.
    rhs = 2**54 * k*k*(k+2)
    assert 2**(4*k) > rhs**5
    growth = F((k+1)**2*(k+3), k*k*(k+2))
    assert growth**5 < 2**4
    assert 2*512**2*12288*10**6 < 2**54
    assert F(15,32)-F(100,512) > F(1,4)
    # Near bins: for y=sqrt(X)>=1000, the bin-count bound is
    # (y²/200+1)/(.99y)+1 <= y/100; use the worst y in divided form.
    assert 2**k > 1000**2
    y = 1000
    assert (F(1,200)+F(1,y*y))/F(99,100)+F(1,y) <= F(1,100)
    # H >= 2J follows from sqrt(X) >= 20k >= 20L.
    assert 2**k >= (20*k)**2 and F(k+1,k)**2 < 2
    assert F(1,1000) - F(3,5440) >= F(1,3000)
    assert F(5440,500*128) >= F(1,12)
    assert 2**k * (F(1,8)*F(100,123)-F(1,32)) >= 12800**2


def constants():
    assert F(4,85)*F(100,44) < F(1,8)
    assert (F(1,2*3**9)+F(1,4*5**6))/8 < F(1,160000)
    assert F(1,40000)-2*F(1,160000) == F(1,80000)
    assert 64*192*4*16 == 786432
    cf = F(8, 15*20000*786432*10**6)
    roots = 4*3**9*5**6
    lower = min(F(1,64),8*cf/roots)/80000
    rejected = F(1,864*786432*10**6)
    assert lower == F(1,362797056000000000000000000000)
    assert rejected == F(1,679477248000000)
    assert lower > F(1,10**30) and rejected > F(1,10**15)
    print(f'formal k >= 157: {lower} <= O_k <= 1 - {rejected}')


def root_formula(prime, half_exponent, residue):
    if residue == 0:
        return prime**half_exponent
    valuation = 0
    while residue % prime == 0:
        residue //= prime
        valuation += 1
    if valuation % 2 or pow(residue, (prime-1)//2, prime) != 1:
        return 0
    return 2 * prime**(valuation//2)


def roots_by_lifts(prime, half_exponent, residue):
    roots = [0]
    modulus = 1
    for _ in range(2*half_exponent):
        next_modulus = modulus * prime
        roots = [r for old in roots for r in range(old, next_modulus, modulus)
                 if (r*r-residue) % next_modulus == 0]
        modulus = next_modulus
    return len(roots)


def local_roots():
    tested = 0
    for prime, cutoff in ((3,10), (5,7)):
        for e in range(1,5):
            modulus = prime**(2*e)
            counts = Counter(x*x % modulus for x in range(modulus))
            assert all(counts[r] == root_formula(prime,e,r) for r in range(modulus))
            assert max(counts.values()) == prime**e
            tested += modulus
        # Lift explicitly at the transition e=J. Include the zero fibre
        # and the largest valuation permitted for a retained witness pair.
        for residue in (0, 1, prime, prime**(2*cutoff-2), 2*prime**(2*cutoff-2)):
            assert roots_by_lifts(prime,cutoff,residue) == root_formula(prime,cutoff,residue)
    print(f'local roots: all {tested} small right sides and 10 transition cases agree')


if __name__ == '__main__':
    threshold()
    constants()
    local_roots()
