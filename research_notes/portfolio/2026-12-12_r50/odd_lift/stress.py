"""Exact dimension envelopes, separation orbits, and coefficient sizes.
Large rows are symbolic budgets only, not realized allocations.
"""
from collections import Counter
from itertools import product
from fractions import Fraction
from math import factorial, isqrt
import json


def multiplicities(N, q):
    if q == 1:
        yield (N,)
        return
    for i in range(N+1):
        for rest in multiplicities(N-i, q-1):
            yield (i,)+rest


def separation(N, q, a):
    # Fix the final coordinate to zero to quotient by translations.
    hist = Counter()
    for t in product(range(q), repeat=N-2):
        v = t+((a-sum(t)) % q, 0)
        hist[tuple(sorted((v.count(i) for i in range(q)), reverse=True))] += 1
    other = Counter()
    for counts in multiplicities(N, q):
        if sum(i*c for i, c in enumerate(counts)) % q == a:
            m = factorial(N)
            for c in counts:
                m //= factorial(c)
            other[tuple(sorted(counts, reverse=True))] += m
    assert all(v % q == 0 for v in other.values())
    assert hist == {k: v//q for k, v in other.items()}
    assert sum(hist.values()) == q**(N-2)
    return [dict(degrees=k, orbits=v) for k, v in sorted(hist.items())]


def weights(N, q):
    e, t = 0, N
    while t % q == 0:
        e += 1
        t //= q
    m = 1+(q-1)*e
    W = [-N, N]+[0]*(q-2)
    bits = []
    for i in range(m):
        bits.append(max(abs(t).bit_length() for t in W))
        U = [0]
        for j in range(1, q):
            U.append(U[-1]+W[j])
        a, r = divmod(sum(U), q)
        if i == m-1:
            assert r
            break
        assert not r
        W = [t-a for t in U]
        assert sum(W) == 0
    # In Lambda/(1-sigma)Lambda the map e_j-e_0 -> j is well-defined.
    residue = sum(i*t for i, t in enumerate(W)) % q
    assert residue
    return e, m, residue, max(bits)


def envelope(N, q, L, d=None):
    assert N % q == 0 and q > 2 and all(q % i for i in range(2, isqrt(q)+1))
    r, m, residue, bits = weights(N, q)
    max_d = (q-1)*q**r
    if d is None:
        d = max_d
    assert d <= max_d
    K = q*q
    U = N*K
    C = N*q*(q+1)//2
    E = N-N//q
    return dict(N=N, q=q, L=L, field_degree_bound=d, r=r, m=m,
                W_peak_bits=bits, final_residue=residue, tower_grid_columns=U,
                branch_constraints=C, twist_zero_columns=C+K,
                max_negative_twist=E, correction_reduction_steps=K*K*(E+1),
                correction_row_max_degree=2*N-N//q,
                dense_residue_matrix_bits=U*C*d*L, simultaneous_matrix_bits=U*C*d*L*N,
                gate_bits=K*K*(2*N-N//q+1)*d*L)


def run():
    checks = []
    for N, q in [(3, 3), (5, 5), (9, 3)]:
        _, m, a, _ = weights(N, q)
        Q = q**(N-2)
        p = {j: Fraction(Q-1, Q**(j-1)) for j in range(2, m)}
        p[m] = Fraction(1, Q**(m-2))
        assert sum(p.values()) == 1
        checks.append(dict(N=N, q=q, first={k: str(v) for k, v in p.items()},
                           internal=separation(N, q, 0), terminal=separation(N, q, a)))
    # Binary lengths are supplied parameters for these dimension bounds.
    rows = [envelope(9, 3, 4, 9)]
    for N, q, L in [(9, 3, 4), (27, 3, 64), (81, 3, 128), (243, 3, 256),
                    (125, 5, 128), (343, 7, 256), (101, 101, 256),
                    (257, 257, 512), (1009, 1009, 1024)]:
        rows.append(envelope(N, q, L))
    return dict(orbit_checks=checks, dimension_envelopes=rows)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(run(), sort_keys=True, indent=2))
