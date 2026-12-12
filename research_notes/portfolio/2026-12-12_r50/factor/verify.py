"""Finite algebra in README, priors and local. No claim about the onset of asymptotics."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def parameters():
    theta, t, A = F(1, 20), F(101, 200), F(2401, 1000)
    high = 2 - (A + 1) * (theta + t) - 2 * theta
    low = F(4, 5) - 2 * theta - t
    tail = 400 * (t - F(1, 2)) - theta - t
    assert high == F(2489, 200000) and low == F(39, 200) and tail > 1
    assert (2 - (A + 1) / 2) / (A + 3) == F(599, 10802)
    print(f"exponent savings: high={high}, low={low}, tail={tail}")


def local_count(p, e):
    m = p ** (2 * e)
    counts = Counter(x * x % m for x in range(m))
    assert counts[0] == p**e
    weights = Counter()
    for d, cnt in counts.items():
        j, rem = 0, d
        while j < e and rem % (p * p) == 0:
            j += 1
            rem //= p * p
        if j < e:
            assert rem % p and cnt == 2 * p**j
        # Vary the lowest digit explicitly. The unit condition on u and the
        # shifted test at an odd exponent, for square d, need no further digit of v.
        for v in range(p):
            if (v * v - d) % p == 0:
                continue
            weights[j] += m // p
            for i in range(1, e + 1):
                for unit in range(1, p):
                    offset = p ** (2 * i - 1) * unit
                    assert (((d + 2 * v * offset + offset**2) % m) in counts) == (j < i)
    den = m * (m - m // p)
    expected = [F(p - 2, 2 * p)] + [F(p - 1, 2 * p ** (2 * j + 1)) for j in range(1, e)]
    expected.append(F(1, m))
    assert [F(weights[j], den) for j in range(e + 1)] == expected
    return expected


def full_traces():
    m = 225
    units = [x for x in range(m) if gcd(x, m) == 1]
    counts = Counter(x * x % m for x in range(m))
    half = pow(2, -1, m)
    pairs = Counter((x * y % m, (x + y) * half % m) for x, y in product(units, repeat=2))
    far, near = Counter(), Counter()
    for u, v in product(units, range(m)):
        bits = bytes((((v + t) ** 2 - u) % m) in counts for t in range(m))
        roots = counts[(v * v - u) % m]
        assert roots == pairs[u, v]
        assert bool(bits[0]) == bool(roots)
        assert (roots == 4) == bool(bits[0] and bits[15])
        far[bits] += 1
        near[bits] += roots
    phi = len(units)
    assert sum(far.values()) == m * phi and sum(near.values()) == phi**2
    ratios = {bits: F(m * near[bits], phi * n) for bits, n in far.items() if bits[0]}
    assert min(ratios.values()) == F(15, 2)
    assert ratios[bytes((t*t + 1) % m in counts for t in range(m))] == F(15, 2)
    assert all((r == F(15, 2)) == bool(bits[15]) for bits, r in ratios.items())
    bit = sum(F(n, m * phi) for bits, n in far.items() if bits[0])
    overlap = sum(min(F(near[b], phi**2), F(n, m * phi)) for b, n in far.items())
    assert bit == overlap
    print(f"m={m}, reference cells={m*phi}, ordered pairs={phi**2}, traces={len(far)}, "
          f"passing traces={len(ratios)}, minimum={min(ratios.values())}, B=O={bit}")


def fixed_probes():
    for e in (1, 2, 3):
        w3, w5 = local_count(3, e), local_count(5, e)
        layer = {(a, b): x*y for a, x in enumerate(w3) for b, y in enumerate(w5)}
        ratio = {
            (a, b): F(15, 8) * 3**a * 5**b * (1 if a == e else 2) * (1 if b == e else 2)
            for a, b in layer
        }
        assert sum(layer[t]*ratio[t] for t in layer) == 1
        print(f"e={e}, passing reference mass={sum(layer.values())}, levels={len(layer)}")
    for odds in [F(1), F(15, 2), F(8), F(45, 2), F(25), F(40), F(135, 2), F(90)]:
        # e = 3 has both axes beyond the relevant cutoffs for these prior odds,
        # with the zero fibers checked directly by the exact finite ratios.
        assert all(ratio[t] > odds for t in layer if 3 in t)
        low = {t for t in layer if ratio[t] <= odds}
        corners = {(a, b) for a, b in low if (a+1, b) not in low and (a, b+1) not in low}
        assert {(i, j) for i, j in layer if any(i <= a and j <= b for a, b in corners)} == low
        offsets = sorted(3**(2*a+1)*5**(2*b+1) for a, b in corners)
        risk = sum(layer[t] * min(odds, ratio[t]) for t in layer) / (1 + odds)
        limit = (odds*F(19, 288) - sum(layer[t]*(odds-ratio[t]) for t in low))/(1+odds)
        bit_only = min(1, odds*F(19, 288))/(1+odds)
        assert (bit_only > limit) == (odds > F(15, 2))
        print(f"odds={odds}, offsets after origin={offsets}, reference e=3 risk={risk}, limit={limit}")


if __name__ == "__main__":
    parameters()
    full_traces()
    fixed_probes()
