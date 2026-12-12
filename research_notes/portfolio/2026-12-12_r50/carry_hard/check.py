"""Exact finite identities accompanying the single-cutoff argument."""
from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json


def carry_rows():
    # Avoid simultaneous internal jumps at integer atoms by a denominator 257.
    # This tests all 1_{z>=m} and z separately as primitives.
    rows = hits = half = 0
    for n in range(4, 101):
        x = Q(257 * n + 1, 257)
        for r in range(5, min(2 * n, 80) + 1):
            q = Q(r, 4)
            y = x / q
            half += r % 2 == 0
            # RHS in (15), coefficients of 1 and g.
            shifts = [(x, 0, -1)]
            for j in range(3, (r + 1) // 2):
                shifts.append((2 * x / j, (-1) ** (j + 1), 0))
            last = (r - 1) // 2
            shifts.append((y, -(last % 2), 1))
            terms = [(v.numerator // v.denominator, i, j)
                     for v, i, j in shifts]
            diffs = [0] * (n + 2)
            centers = [0] * (n + 2)
            for m, i, j in terms:
                diffs[1] += i
                diffs[m + 1] -= i
                centers[1] += j
                centers[m + 1] -= j
            w0 = w1 = 0
            for m in range(1, n + 1):
                w0 += diffs[m]
                w1 += centers[m]
                keep = 4 * (257 * n + 1) < r * 257 * m
                value = (2 * (257 * n + 1) // (257 * m)) % 2
                assert (w0, w1) == (int(keep) * value, -int(keep))
                hits += 1
            # LHS continuous length by disjoint positive-carry intervals.
            length = Q(0)
            for k in range(1, 22):
                lo, hi = max(y, x / (k + 1)), min(x, 2 * x / (2 * k + 1))
                length += max(Q(0), hi - lo)
            assert sum(t * u for t, u, _ in shifts) == length
            assert sum(t * u for t, _, u in shifts) == y - x
            rows += 1
    return dict(rows=rows, half_integer_q=half, atoms=hits,
                lebesgue_pairs=rows, max_n=100)


def extraction():
    # Exact complex arithmetic on a synthetic conjugate-pair spectrum.
    # All non-target nodes have rational modulus.
    def plus(z, v):
        return (z[0] + v[0], z[1] + v[1])

    def mul(z, v):
        return (z[0] * v[0] - z[1] * v[1],
                z[0] * v[1] + z[1] * v[0])

    def norm2(z):
        return z[0] ** 2 + z[1] ** 2

    def value(coeff, z):
        v = (Q(0), Q(0))
        for a in reversed(coeff):
            v = plus(a, mul(z, v))
        return v

    def node(j):
        r = Q(1000 + j, 1000)
        t = Q(j, 100)
        return (r * (1 - t * t) / (1 + t * t),
                2 * r * t / (1 + t * t)), r

    zero = (Q(0), Q(0))
    roots = []
    coeff = [(Q(1), Q(0))]
    for j in range(1, 13):
        w, r = node(j)
        for z in [w, (w[0], -w[1])]:
            assert norm2(z) == r * r
            roots.append(z)
            out = [zero] * (len(coeff) + 1)
            for i, a in enumerate(coeff):
                out[i] = plus(out[i], mul(a, (-z[0] / (1 + r),
                                                -z[1] / (1 + r))))
                out[i+1] = plus(out[i+1], mul(a, (1 / (1 + r), Q(0))))
            coeff = out
    assert all(a[1] == 0 for a in coeff)
    mass = sum(abs(a[0]) for a in coeff)
    assert mass <= 1
    for z in roots:
        assert value(coeff, z) == zero
    target, _ = node(14)
    scale = norm2(value(coeff, target))
    assert 0 < scale < 1
    bit = 0
    while (1 << bit) * scale < 1:
        bit += 1
    assert 2 ** (bit - 1) * scale < 1 <= 2 ** bit * scale
    return dict(nodes=len(roots), coefficients=len(coeff), exact_kill=True,
                mass=str(mass), target_squared_ge_2_to_minus=bit)


def sampling():
    # (28) and the prime-power comparison used in (29).
    bound = 1024
    changes = 0
    for n in range(1, bound + 1):
        for m in range(1, n + 1):
            a = (2*n // m) % 2
            b = ((2*n + 2) // m) % 2
            if a != b:
                assert (2*n + 1) % m == 0 or (2*n + 2) % m == 0
                changes += 1
    for a in range(1025):
        assert (a + 1)**2 * 6 <= (a + 1) * (a + 2) * (a + 3)
    n = 1024
    size = isqrt(n)
    blocks = [list(range(k, k + size)) for k in range(n, 2*n, size)]
    assert [i for block in blocks for i in block] == list(range(n, 2*n))
    return dict(n_max=bound, nontrivial_changes=changes, power_checks=1025,
                sample_block=n, sample_rows=len(blocks))


def panels():
    tested = 0
    for i in range(1, 251):
        for j in range(1, i+1):
            k = Q(i, j)
            a, b = 2*k, 4*k
            r = (a.numerator // a.denominator)
            if a - r > Q(1, 2):
                r += 1
            assert 2 <= r <= 4*k
            for t in [r, r+1]:
                length = min(b, t+1) - max(a, t)
                assert length >= Q(1, 2)
            tested += 1
    assert 6*(1 - Q(4, 5)) == 2 - Q(4, 5)
    return dict(shared_pairs=tested, density_break="4/5")


def main():
    assert __debug__
    root = Path(__file__).resolve().parent.parent
    anchors = ["carry_gram/identities.md", "carry_ports/cutoff.md",
               "carry_ports/aliases.md", "carry_ports/family.md"]
    result = dict(sha256={f: sha256((root / f).read_bytes()).hexdigest()
                          for f in anchors},
                  ratio=carry_rows(), filters=extraction(),
                  rows=sampling(), geometry=panels())
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
