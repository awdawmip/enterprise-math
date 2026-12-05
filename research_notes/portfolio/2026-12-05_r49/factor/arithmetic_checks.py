"""Exact finite checks for the mass-gap inequality in rate.md (Python 3)."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def total_variation(left, right):
    return sum(abs(a-b) for a, b in zip(left, right))/2


def check_modulus(m):
    units = [a for a in range(m) if gcd(a, m) == 1]
    phi, half = len(units), pow(2, -1, m)
    fine = list(product(units, range(m)))
    roots = Counter(((a*b) % m, (a+b)*half % m) for a,b in product(units, repeat=2))
    squares = {a*a % m for a in range(m)}
    bits = [int((v*v-u) % m in squares) for u,v in fine]
    q0 = [F(roots[key], phi**2) for key in fine]
    q1 = [F(1, m*phi)]*len(fine)
    assert sum(q0) == sum(q1) == 1
    assert all((x >= F(m, phi)*y if bit else x == 0) for x,y,bit in zip(q0,q1,bits))
    # Keep the near sample on origin-pass cells; concentrate far mass in turn on each
    # such cell. Artificial distributions test the deterministic implication alone.
    for i in range(len(fine)):
        if not bits[i]:
            continue
        near = [v/2 for v in q0]
        near[next(j for j in range(len(fine)) if bits[j] and j != i)] += F(1,2)
        far = [v/2 for v in q1]
        far[i] += F(1,2)
        exc = [j for j in range(len(fine)) if bits[j] and far[j] > near[j]]
        budget = total_variation(near,q0) + total_variation(far,q1)
        assert (F(m,phi)-1) * sum(q1[j] for j in exc) <= budget
        gap = sum(far[j] for j in range(len(fine)) if bits[j]) - sum(map(min,near,far))
        assert gap == sum(far[j]-near[j] for j in exc) <= budget
    return len(fine), sum(bits)


def main():
    assert F(2,3)+F(2,20) == F(23,30) and 1-F(23,30) == F(7,30)
    assert F(1,2)-2*F(1,20) == F(2,5)
    for m in (9,15,25):
        cells, passed = check_modulus(m)
        print(f'm={m}, fine cells={cells}, origin-pass perturbations checked={passed}')


if __name__ == '__main__':
    main()
