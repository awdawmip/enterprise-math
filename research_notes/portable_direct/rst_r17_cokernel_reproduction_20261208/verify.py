"""Exact independent certificate for the merged R17 coefficient map (stdlib only)."""

import argparse
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
import json
from math import gcd, lcm
from pathlib import Path


FROZEN_CERTIFICATE = "f218cd4b2cfaaabc5ecc96c7f60ddb94e78740bf04ef30cf5b7c52deb3a9118e"
SETTINGS = (
    (64, 16, 6, 21, 14, (
        "058630e31ab15582a3862b7c3e2d8d3919b4144f81444874fbe9a428d5d8995c",
        "936c855d22f4791ca2574a1df4ced05381da79c51e55410e6d941e01a898ac72",
        "ff6bb432e09c097883b19a8345434e2f812ede857f2d9800c8612ef0f5634fa1",
    )),
    (128, 32, 30, 91, 30, (
        "85e9d119f2ff0ddba7374b2a2d36f95e90adc62b4d561161fcceb440f2c49f04",
        "739c7c9bf0566a772b0e505157a586ad7231178e15f26b53e3689bc2895410e0",
        "24b1176f4f4b468419b3eb5c0075f5b150fc0912378a1c0bbff23db21fc36834",
    )),
    (256, 64, 30, 169, 62, (
        "843392f77006f639e0167fe6f92e5039b5de177d33a8811aa09a4ddd5fb554cd",
        "3fdbac9d8d03dddb48e60774fdc01006d0ec7272d4e0efe9cc9e2715ebcd25e7",
        "8b9f7fddcb38e3645e3b1dfdb01cc596ecf0d27e1e54625e82343fc72517ef17",
    )),
)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


@lru_cache(maxsize=None)
def mu(n):
    return 1 if n == 1 else -sum(mu(d) for d in divisors(n)[:-1])


@lru_cache(maxsize=None)
def phi(n):
    return sum(gcd(k, n) == 1 for k in range(1, n + 1))


def unit(place):
    return {place: F(1)}


def rat(value):
    return f"{value.numerator}/{value.denominator}"


def digest(data):
    return sha256(data.encode("ascii")).hexdigest()


class WheelMap:
    def __init__(self, cutoff, wheel):
        self.cutoff = cutoff
        self.divisors = divisors(wheel)[1:]
        assert mu(wheel) != 0
        self.input = range(1, cutoff)
        self.output = sorted({lcm(a, d) for a in self.divisors for d in self.input})
        self.columns = {d: self.raw_column(d) for d in self.input}
        self.inner = [d for d in self.input if gcd(d, wheel) > 1]
        self.coprime = [d for d in self.input if gcd(d, wheel) == 1]
        self.sign = {a: -mu(a) for a in self.divisors}
        self.tails = {
            q: [q * a for a in self.divisors if q * a >= cutoff]
            for q in self.coprime
        }
        self.anchored = {q: tail[0] for q, tail in self.tails.items() if tail}
        support = {ell for column in self.columns.values() for ell in column}
        self.zero_rows = sorted(set(self.output) - support)
        self.constraints = dict.fromkeys(self.zero_rows)
        for q, a in self.anchored.items():
            for ell in self.tails[q][1:]:
                self.constraints[ell] = (a, self.sign[ell // q] * self.sign[a // q])
        self.kernel_q = [q for q in self.coprime if not self.tails[q]]

    def raw_column(self, d):
        column = {}
        for a in self.divisors:
            ell = lcm(a, d)
            column[ell] = column.get(ell, 0) - mu(a)
        return {ell: c for ell, c in column.items() if c}

    def apply(self, weights):
        output = dict.fromkeys(self.output, F(0))
        for d, value in weights.items():
            for ell, coefficient in self.columns[d].items():
                output[ell] += coefficient * value
        return output

    def obstruction(self, values):
        result = {}
        for ell, relation in self.constraints.items():
            result[ell] = values.get(ell, F(0))
            if relation is not None:
                anchor, sign = relation
                result[ell] -= sign * values.get(anchor, F(0))
        return result

    def lift(self, values):
        weights = {d: values.get(d, F(0)) for d in self.inner}
        for q, anchor in self.anchored.items():
            value = self.sign[anchor // q] * values.get(anchor, F(0))
            weights[q] = value
            for a in self.divisors:
                if q * a < self.cutoff:
                    weights[q * a] -= self.sign[a] * value
        return weights


def rank(columns):
    pivots = {}
    for column in columns:
        work = {i: F(c) for i, c in column.items() if c}
        while work:
            first = min(work)
            if first not in pivots:
                pivots[first] = {i: c / work[first] for i, c in work.items()}
                break
            factor = work[first]
            for i, c in pivots[first].items():
                entry = work.get(i, 0) - factor * c
                if entry:
                    work[i] = entry
                else:
                    work.pop(i, None)
    return len(pivots)


def prefix(values, power):
    result = [F(0)]
    for n in range(1, len(values)):
        result.append(result[-1] + values[n] / n ** power)
    return result


def scaled_kernel(y, harmonic):
    lo, mid, hi = int(y), int(2 * y), int(4 * y)
    return (3 * mid - 2 * lo - hi
            + y * (2 * harmonic[lo] - 6 * harmonic[mid] + 4 * harmonic[hi]))


def observe_window(x0, cutoff, wheel, coordinate_map):
    # R17 §1.1 exact divisor weights on the fixed source.
    lam = {
        d: d * sum((F(mu(j) * mu(d * j), phi(d * j)) for j in range(1, cutoff // d + 1)), F(0))
        for d in range(1, cutoff + 1)
    }
    assert lam.pop(cutoff) == 0
    target = coordinate_map.apply(lam)
    assert sum((value / ell for ell, value in target.items()), F(0)) == 0
    repaired = coordinate_map.lift(target)
    assert coordinate_map.apply(repaired) == target
    assert all(repaired[d] == lam[d] for d in coordinate_map.anchored)
    # The chosen gauge changes formal coefficient representations only.
    # Keep the native source weights for all diagonal and off-diagonal reads.
    limit = 8 * x0
    source = [F(0)] * (limit + 1)
    for d, value in lam.items():
        for n in range(d, limit + 1, d):
            if gcd(n, wheel) > 1:
                source[n] += value
    p0, p1 = [prefix(source, power) for power in (0, 1)]
    squares = [a * a for a in source]
    q0, q1, q2 = [prefix(squares, power) for power in (0, 1, 2)]
    harmonic = prefix([F(1)] * (limit + 1), 1)
    energy = diagonal = F(0)
    support = {ell: value for ell, value in target.items() if value}
    for x in range(x0, 2 * x0 + 1):
        via_source = (3 * p0[2*x] - 2 * p0[x] - p0[4*x]
                      + x * (2 * p1[x] - 6 * p1[2*x] + 4 * p1[4*x]))
        via_merge = sum((v * scaled_kernel(F(x, ell), harmonic)
                         for ell, v in support.items()), F(0))
        assert via_source == via_merge
        a, b, c = [q[2*x] - q[x] for q in (q0, q1, q2)]
        i, j, k = [q[4*x] - q[2*x] for q in (q0, q1, q2)]
        energy += via_source ** 2 / x ** 2
        diagonal += (4*a - 8*x*b + 4*x*x*c + i - 8*x*j + 16*x*x*k) / x ** 2
    return [rat(v) for v in (energy, diagonal, energy - diagonal)], len(support)


def verify_window(x, cutoff, wheel, output_dimension, expected_rank, expected_digests):
    dmap = WheelMap(cutoff, wheel)
    for d in dmap.input:
        closed_form = ({d: 1} if d in dmap.inner else
                       {a * d: c for a, c in dmap.sign.items()})
        assert dmap.columns[d] == closed_form
    gaussian_rank = rank(dmap.columns.values())
    assert len(dmap.output) == output_dimension
    assert gaussian_rank == expected_rank == len(dmap.input) - len(dmap.kernel_q)
    assert expected_rank == len(dmap.inner) + len(dmap.anchored)
    assert output_dimension - expected_rank == len(dmap.constraints)
    assert len(dmap.kernel_q) == 1
    for q in dmap.kernel_q:
        witness = {q: 1, **{q * a: mu(a) for a in dmap.divisors}}
        assert not any(dmap.apply(witness).values())
    for ell in dmap.output:
        f = unit(ell)
        p = dmap.obstruction(f)
        assert all(abs(v) <= 1 for v in p.values())
        projected = {i: f.get(i, 0) - p.get(i, 0) for i in dmap.output}
        assert not any(dmap.obstruction(projected).values())
        assert dmap.obstruction(p) == p
        lift = dmap.lift(f)
        assert len(lift) <= expected_rank
        assert dmap.apply(lift) == projected
    witness = None
    if cutoff == 16 and wheel == 6:
        assert {18, 24} <= set(dmap.zero_rows)
        g = {18: F(3), 24: F(-4)}
        assert sum((v / i for i, v in g.items()), F(0)) == 0
        assert dmap.obstruction(g)[18] == 3 and dmap.obstruction(g)[24] == -4
        assert rank([*dmap.columns.values(), g]) == expected_rank + 1
        y = {2: F(2), 3: F(-3)}
        assert sum((v / i for i, v in y.items()), F(0)) == 0
        assert not any(dmap.obstruction(y).values())
        assert dmap.apply(dmap.lift(y)) == {
            i: y.get(i, F(0)) for i in dmap.output
        }
        f = {**y, **g}
        assert dmap.obstruction(f) == dmap.obstruction(g)
        assert dmap.apply(dmap.lift(f)) == {
            i: y.get(i, F(0)) for i in dmap.output
        }
        witness = {"g": {"18": "3/1", "24": "-4/1"}, "coarse_inverse_index_moment": "0/1",
                   "full_obstruction_coordinates": [18, 24], "augmented_rank": expected_rank + 1,
                   "legal_mean_zero_target": {"2": "2/1", "3": "-3/1"}}
    grams, support = observe_window(x, cutoff, wheel, dmap)
    assert tuple(digest(v) for v in grams) == expected_digests
    return {
        "X": x, "R": cutoff, "wheel": wheel,
        "input_dim": len(dmap.input), "output_dim": output_dimension,
        "rank": expected_rank, "kernel_dim": len(dmap.kernel_q),
        "full_cokernel_dim": len(dmap.constraints), "tail_anchors": dmap.anchored,
        "zero_rows": dmap.zero_rows, "basis_checks": output_dimension,
        "frozen_observation_checks": x + 1, "native_merged_nonzero_terms": support,
        "gram_exact_sha256": list(expected_digests), "witness": witness,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write the local verification receipt")
    parser.add_argument("--r17-certificate", type=Path, help="also check the entire frozen input")
    args = parser.parse_args()
    if args.r17_certificate:
        raw = args.r17_certificate.read_bytes()
        assert sha256(raw).hexdigest() == FROZEN_CERTIFICATE
        rows = {row["X"]: row for row in json.loads(raw)["rows"]}
        for x, _, _, _, _, digests in SETTINGS:
            fields = ("energy", "diagonal", "off_diagonal")
            assert tuple(digest(rows[x][f"actual_closed_integer_{f}_exact"])
                         for f in fields) == digests
    report = {"schema": "EM_R17_LCM_REPRESENTATION_COKERNEL_V1",
              "arithmetic": "stdlib fractions.Fraction and exact integers",
              "frozen_source_certificate_sha256": FROZEN_CERTIFICATE,
              "windows": [verify_window(*settings) for settings in SETTINGS],
              "status": "PASS"}
    data = json.dumps(report, indent=2) + "\n"
    path = Path(__file__).with_name("verification_output.json")
    if args.write:
        path.write_text(data, encoding="utf-8")
    else:
        assert json.loads(path.read_text(encoding="utf-8")) == json.loads(data)
    for w in report["windows"]:
        print(f"PASS X={w['X']} R={w['R']} W={w['wheel']} "
              f"dims={w['input_dim']},{w['output_dim']} rank={w['rank']} "
              f"cokernel={w['full_cokernel_dim']} nodes={w['frozen_observation_checks']}")


if __name__ == "__main__":
    main()
