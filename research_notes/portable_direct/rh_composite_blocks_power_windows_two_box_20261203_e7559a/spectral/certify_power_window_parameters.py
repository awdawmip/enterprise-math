#!/usr/bin/env python3
"""Exact finite checks for the Round17 power-window parameter construction.

No prime values, G values, zeta zeros, or old certificate generators are queried.
The universal inequalities are proved in the companion notes.  This certificate
audits the explicit rational selection algorithm, both weight directions, the
critical-exponent identity, and one finite target-Schur-complement calculation.
"""

from fractions import Fraction as F
from hashlib import sha256
import argparse
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def rational(q):
    q = F(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def one_case(alpha, theta, lam, depth, v, mode):
    kappa = 2 * theta - 1
    depth_for_b = depth if mode == "point" else depth / lam
    assert alpha in (F(1), F(1, 4))
    assert F(1, 2) < theta <= 1 and lam > 1
    assert depth_for_b < theta and v < lam * kappa
    lower = max(depth_for_b, F(1, 2), (1 + v / lam) / 2)
    b = (lower + theta) / 2
    q = 2 * b - 1
    m = lam * q - v
    options = [(lam - 1) / 2]
    if q > alpha:
        options.append(m / (2 * (q - alpha)))
    if mode == "base":
        options.append((lam * b - depth) / (2 * b))
    delta = min(options)
    s = lam - delta
    target = lam * alpha
    early_exponent = s * alpha
    if q >= alpha:
        branch = "nondecreasing_weight"
        damage_exponent = v - s * (q - alpha)
        assert target - damage_exponent == m - delta * (q - alpha)
        assert target - damage_exponent >= m / 2
    else:
        branch = "decreasing_weight"
        damage_exponent = v - lam * (q - alpha)
        assert target - damage_exponent == m
    assert b > lower and b < theta
    assert q > 0 and m > 0
    assert 0 < delta < lam - 1 and 1 < s < lam
    assert target > early_exponent and target > damage_exponent
    if mode == "base":
        assert s * b > depth
        energy_s = (max(F(1), 2 * depth - lam * kappa) + lam) / 2
        assert 1 < energy_s < lam
        shallow_energy_exponent = 2 * depth - energy_s
    else:
        energy_s = None
        shallow_energy_exponent = lam * max(F(0), 2 * depth - 1)
    assert shallow_energy_exponent < lam * kappa
    critical_cost = v + lam * (1 + alpha) - 2 * lam * theta
    assert critical_cost == target - (lam * kappa - v)
    result = {
        "input": {
            "alpha": rational(alpha), "theta": rational(theta),
            "lambda": rational(lam), "depth": rational(depth),
            "error_exponent_v": rational(v), "mode": mode,
        },
        "chosen": {
            "b": rational(b), "q": rational(q), "m": rational(m),
            "delta": rational(delta), "s": rational(s),
        },
        "branch": branch,
        "target_count_exponent": rational(target),
        "early_removal_gap": rational(target - early_exponent),
        "bad_label_removal_gap": rational(target - damage_exponent),
        "shallow_energy_gap": rational(lam * kappa - shallow_energy_exponent),
        "critical_observed_count_exponent": rational(critical_cost),
        "status": "PASS_EXACT_RATIONAL",
    }
    if energy_s is not None:
        result["chosen"]["energy_suffix_s"] = rational(energy_s)
    return result


def build(dependency_root=ROOT):
    cases = []
    for alpha in (F(1), F(1, 4)):
        for theta in (F(3, 5), F(3, 4), F(1)):
            for lam in (F(6, 5), F(2)):
                kappa = 2 * theta - 1
                for mode in ("point", "base"):
                    depth = theta - F(1, 20) if mode == "point" else lam * theta - F(1, 20)
                    for v in (F(-1), lam * kappa / 2, lam * kappa - F(1, 1000)):
                        cases.append(one_case(alpha, theta, lam, depth, v, mode))
    # These include the equality q=alpha, distinct from both strict directions.
    for mode in ("point", "base"):
        cases.append(one_case(F(1, 4), F(3, 4), F(2), F(0), F(0), mode))
    assert len(cases) == 74
    assert any(c["chosen"]["q"] == c["input"]["alpha"] for c in cases)
    assert all(c["status"] == "PASS_EXACT_RATIONAL" for c in cases)

    r = F(3, 4)
    schur = 1 - r * r
    smallest = 1 - r
    assert schur == F(7, 16) and smallest == F(1, 4)
    assert schur >= smallest and schur / smallest == F(7, 4)
    vectors = [(F(x), F(y)) for x in range(-5, 6) for y in range(-5, 6)]
    for x, y in vectors:
        quadratic = x * x + 2 * r * x * y + y * y
        assert quadratic == (y + r * x) ** 2 + schur * x * x
        assert quadratic >= schur * x * x

    dependencies = {}
    for rel in (
        "research_round16/spectral/GAUSSIAN_PACKETS_AND_FULL_CUMULATIVE_EXPONENTS.md",
        "research_round16/CUMULATIVE_CHECKPOINT_CRITERIA.md",
        "research_round16/NEGATIVE_COUNTS_WITH_MEAN_SQUARE_ERRORS.md",
        "research_round15/arithmetic/UNATTAINED_EDGE_DEPTH_AND_DENSITY.md",
    ):
        dependencies[rel] = sha256((dependency_root / rel).read_bytes()).hexdigest()
    notes = {}
    for name in ("POWER_WINDOWS_DEEP_COUNTS_AND_ERROR_THRESHOLD.md", "TARGETED_GRAM_CERTIFICATE.md"):
        notes[name] = sha256((HERE / name).read_bytes()).hexdigest()
    return {
        "status": "PASS_EXACT_RATIONAL",
        "scope": "Finite rational parameter and algebra checks; no prime/G/zero queries and no old replay",
        "source": "27c758e11b3d34d8da630223b6b36fbc382b5c97",
        "parameter_cases": len(cases),
        "cases": cases,
        "target_schur_example": {
            "matrix": [["1", "3/4"], ["3/4", "1"]],
            "target_schur_complement": rational(schur),
            "smallest_eigenvalue": rational(smallest),
            "ratio": rational(schur / smallest),
            "rational_vectors_checked": len(vectors),
            "not_an_actual_zeta_packet": True,
        },
        "proof_sha256": notes,
        "fixed_dependency_sha256": dependencies,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="compare generated bytes with the saved certificate")
    parser.add_argument("--dependency-root", type=Path, default=ROOT,
                        help="directory containing the frozen research_round15 and research_round16 paths")
    args = parser.parse_args()
    payload = (json.dumps(build(args.dependency_root), ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()
    path = HERE / "power_window_certificate.json"
    if args.check:
        assert path.read_bytes() == payload, "certificate differs"
        print("BYTE_EXACT", sha256(payload).hexdigest())
    else:
        path.write_bytes(payload)
        print("PASS_EXACT_RATIONAL", sha256(payload).hexdigest())


if __name__ == "__main__":
    main()
