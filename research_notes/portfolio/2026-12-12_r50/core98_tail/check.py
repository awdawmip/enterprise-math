"""Exhaustive small checks for the mixed-block argument. No sample of P11 inputs."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, gcd, prod
import json
from pathlib import Path
from hashlib import sha256

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Assertions required")


def parity(x):
    return x.bit_count() % 2


def multiply(rows, w):
    return sum(parity(row & w) << i for i, row in enumerate(rows))


def inner_blocks():
    # Large A and B are columns (0,1) and (2,3), small columns come last.
    for u in range(16):
        yield ((u & 3) << 2, (u >> 2) << 2,
               (u & 1) | ((u & 4) >> 1), ((u & 2) >> 1) | ((u & 8) >> 2))


def fixed_parts(n):
    # Include offsets on both large and small entries. No assumptions on the
    # diagonal of the symmetric form are needed by the count.
    yield [0]*n
    yield [1 << i for i in range(n)]
    yield [2**n-1]*n
    yield [sum(1 << j for j in range(n) if ((i+j)**2 + i*j + 1) % 7 < 3)
           for i in range(n)]


def matrix_cases(small_d, small_c):
    n = 4 + small_d
    all_j = good = legal = beta_tests = 0
    dist = Counter()
    by_support = Counter()
    worst = 0
    counts = Counter()
    for j in product(range(2**n), repeat=2):
        all_j += 1
        # Large C rows are last. Require no kernel on the small columns.
        if any(not multiply(j[small_c:], w << 4) for w in range(1, 2**small_d)):
            continue
        if small_c and (not (j[0] & 3) or not (j[0] & 12)):
            continue
        good += 1
        if any({multiply(j, w << shift) for w in range(4)} != set(range(4))
               for shift in (0, 2)):
            continue
        legal += 1
        ker = [w for w in range(2**n) if not multiply(j, w)]
        assert len(ker) == 2**(n-2)
        assert len({w & 15 for w in ker}) == len(ker)
        assert all(len({(w >> i) & 3 for w in ker}) == 4 for i in (0, 2))
        perp = {v for v in range(2**n) if all(not parity(v & w) for w in ker)}
        assert perp == {0, j[0], j[1], j[0] ^ j[1]}
        for fixture in fixed_parts(n):
            assert all(parity((fixture[i] >> k) & 1) == ((fixture[k] >> i) & 1)
                       for i in range(n) for k in range(n))
            hits = Counter()
            for u in inner_blocks():
                block = list(u) + [0]*small_d
                radical = [w for w in ker
                           if multiply(block, w) ^ multiply(fixture, w) in perp]
                assert 0 in radical and len(radical).bit_count() == 1
                hits.update(radical)
                dist[len(radical)] += 1
                beta_tests += 1
            for w in ker[1:]:
                both = bool(w & 3) and bool(w & 12)
                by_support[("both" if both else "one", hits[w])] += 1
                bound = 32 // len(ker) if both else 4
                assert hits[w] in (0, bound)
            worst = max(worst, sum(hits.values()))
            counts[sum(hits.values())] += 1
            assert sum(hits.values()) <= 16 * (3 + 2 * Fraction(len(ker), 16))
    assert legal
    return dict(small_d=small_d, small_c=small_c, candidates=all_j,
                mixed_ok=good, projections_ok=legal, radical_tests=beta_tests,
                radical_order=dict(sorted(dist.items())),
                ordered_support_hits=[[side, h, count] for (side, h), count in sorted(by_support.items())],
                sum_of_orders=dict(sorted(counts.items())), max_mean=str(Fraction(worst, 16)))


def block_sieve():
    # Pointwise Bonferroni inequalities in three finite blocks.
    worst = 0
    for nu in product(range(10), repeat=3):
        k = (2, 4, 6)
        u = [sum((-1)**a * comb(n, a) for a in range(b+1)) for n, b in zip(nu, k)]
        t = [comb(n, b+1) for n, b in zip(nu, k)]
        upper = prod(u)
        loss = sum(x * prod(u[:i] + u[i+1:]) for i, x in enumerate(t))
        assert upper - loss <= int(not any(nu)) <= upper
        worst = max(worst, loss)
    return dict(patterns=1000, maximum_width=worst)


def characters():
    # On a full period test both signs in each of the four odd classes
    # modulo eight and the four character twists.
    out = []
    for factors in [(19,), (41,), (19, 23), (19, 41), (41, 73)]:
        m = prod(factors)
        sums = Counter()
        residues = Counter()
        for p in range(1, 8*m, 2):
            if gcd(p, m) != 1:
                continue
            v = (-1)**(((m-1)//2)*((p-1)//2))
            for q in factors:
                value = pow(p, (q-1)//2, q)
                assert value in {1, q-1}
                v *= 1 if value == 1 else -1
            residues[p % 8, v] += 1
            a, b = (-1)**((p-1)//2), (-1)**((p*p-1)//8)
            for i, t in enumerate((1, a, b, a*b)):
                sums[i] += t*v
        assert len(residues) == 8 and len(set(residues.values())) == 1
        assert all(x == 0 for x in sums.values())
        out.append(dict(m=m, units=sum(residues.values()),
                        negative_1mod8=residues[1, -1], twists=[sums[i] for i in range(4)]))
    return out


if __name__ == "__main__":
    source = HERE.parent / "core98_normal"
    deps = {name: sha256((source / name).read_bytes()).hexdigest()
            for name in ("arithmetic.md", "labels.md", "symbols.md", "probability.md")}
    print(json.dumps(dict(earlier_lemmas=deps,
                          sieve=block_sieve(), characters=characters(),
                          matrix=[matrix_cases(*p) for p in ((1, 1), (2, 0))]), indent=2))
