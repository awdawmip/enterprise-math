#!/usr/bin/env python3
"""Reproduce Round21's new finite certificates; do not run predecessor programs."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import json
from math import gcd
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import sympy as s


GENERATORS = [
    ("arithmetic/certify_fixed_factor_cancellation.py", "arithmetic/fixed_factor_cancellation_certificate.json"),
    ("joint/certify_joint_residual.py", "joint/joint_residual_certificate.json"),
    ("diagonal/diagonal_moments.py", "diagonal/diagonal_window_certificate.json"),
]
PROOFS = [
    "FULL_SEMIPRIME_ENTROPY_AND_SIGNED_BLOCKS.md",
    "arithmetic/FIXED_FACTOR_CANCELLATION.md",
    "joint/ALL_ORDER_CENTERING_AND_JOINT_RESIDUAL.md",
    "diagonal/SAME_WINDOW_CENTERING_AND_DYADIC_SPECTRAL_MEAN.md",
]


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def semiprime_probe() -> dict:
    """Actual small-factor filter, independent Ramanujan sum and six integrals."""
    R, n, p = 17, 69, 3
    mu = {q: int(s.mobius(q)) for q in range(1, R + 1)}
    phi = {q: int(s.totient(q)) for q in range(1, R + 1)}

    def h(bound: int, coprime_to: int = 1) -> F:
        return sum((F(mu[q] ** 2, phi[q]) for q in range(1, bound + 1)
                    if gcd(q, coprime_to) == 1), F())

    direct = sum((F(mu[q], phi[q]) * sum(d * mu[q // d]
                  for d in range(1, gcd(q, n) + 1) if gcd(q, n) % d == 0)
                  for q in range(1, R + 1)), F())
    divisors = [d for d in range(1, R + 1) if n % d == 0]
    divisor = sum((F(mu[d] * d, phi[d]) * h(R // d, d) for d in divisors), F())
    filtered = h(R, p) - h(R // p, p)
    assert direct == divisor == filtered == F(199, 240)
    assert h(R) == F(1009, 240) and h(R, p) == F(739, 240)
    assert h(R // p, p) == F(9, 4)
    assert h(R) == h(R, p) + h(R // p, p) / (p - 1)

    a, v, t = s.symbols("a v t", positive=True)
    r, log2 = s.Rational(2, 3), s.log(2)
    entropy = (s.integrate(1 / (1 - a), (a, 0, 1 - r))
               + (1 - r) * s.integrate(1 / (a * (1 - a)), (a, 1 - r, s.Rational(1, 2))))
    expected_entropy = s.log(3) - 2 * log2 / 3
    assert s.simplify(s.expand_log(entropy, force=True) - expected_entropy) == 0
    kernel_log = (s.integrate((2 - 2 / v) * s.log(v), (v, 1, 2))
                  + s.integrate((4 / v - 1) * s.log(v), (v, 2, 4)))
    expected_log = -2 * log2 + 5 * log2 ** 2
    assert s.simplify(s.expand_log(kernel_log, force=True) - expected_log) == 0
    psi = 2 * t ** 3 - 9 * t ** 2 + 12 * t - 4
    mass = (s.integrate(1 - psi.subs(t, 2 * t), (t, s.Rational(1, 2), 1))
            + s.integrate(psi, (t, 1, 2)))
    assert mass == s.Rational(3, 4)
    return {
        "status": "PASS",
        "inputs": {"R": R, "n": n, "p": p, "larger_prime": 23},
        "exact_source_value": str(direct),
        "filtered_interval_value": str(filtered),
        "entropy": str(expected_entropy),
        "kernel_log_moment": str(expected_log),
        "chi_mass": str(mass),
        "symbolic_definite_integral_calls": 6,
        "source_mu_phi_entries": R,
        "original_G_queries": 0,
        "old_main_executions": 0,
    }


def main() -> None:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path,
                        default=here / "previous/riemann_true_blocks_integer_energy_dickman_second_order_20261205")
    args = parser.parse_args()
    previous = args.previous.resolve()
    dependencies = json.loads((here / "REPLAY_DEPENDENCIES.json").read_bytes())
    verified = []
    for item in dependencies["files"]:
        actual = digest((previous / item["path"]).read_bytes())
        if actual != item["sha256"]:
            raise ValueError("Frozen dependency mismatch: " + item["path"])
        verified.append(dict(item, status="VERIFIED"))

    probe = semiprime_probe()
    raw = (json.dumps(probe, ensure_ascii=False, indent=2) + "\n").encode()
    if raw != (here / "minimal_probe.json").read_bytes():
        raise ValueError("Root finite probe byte mismatch")
    comparisons = [{"generator": "replay.py:semiprime_probe",
                    "generator_sha256": digest(Path(__file__).read_bytes()),
                    "certificate": "minimal_probe.json",
                    "certificate_sha256": digest(raw), "comparison": "BYTE_EXACT"}]
    results = {}
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory(prefix="em-r21-replay-") as temporary:
        for index, (generator, certificate) in enumerate(GENERATORS):
            output = Path(temporary) / (str(index) + ".json")
            execution = subprocess.run(
                [sys.executable, "-B", str(here / generator), "--output", str(output)],
                cwd=here, env=environment, capture_output=True, text=True)
            if execution.returncode:
                raise RuntimeError(generator + "\n" + execution.stdout + "\n" + execution.stderr)
            generated = output.read_bytes()
            if generated != (here / certificate).read_bytes():
                raise ValueError("Certificate byte mismatch: " + certificate)
            result = json.loads(generated)
            assert result["status"] == "PASS"
            for field in ("script_sha256", "program_sha256"):
                if field in result:
                    assert result[field] == digest((here / generator).read_bytes())
            results[certificate] = result
            comparisons.append({"generator": generator,
                                "generator_sha256": digest((here / generator).read_bytes()),
                                "certificate": certificate,
                                "certificate_sha256": digest(generated),
                                "comparison": "BYTE_EXACT"})
            print(json.dumps(comparisons[-1]), flush=True)

    arithmetic = results[GENERATORS[0][1]]
    joint = results[GENERATORS[1][1]]
    diagonal = results[GENERATORS[2][1]]
    assert arithmetic["actual_coprimality_correction"] == "5521/3600"
    assert arithmetic["subset_coefficients"]["logX_coefficient_at_r_two_thirds"] == "0"
    assert joint["moments"][1] == probe["kernel_log_moment"]
    assert diagonal["true_lower_edge"] == "1/9" and F(diagonal["true_upper_edge"]) > 0
    assert F(diagonal["sum_windows"]) == (F(diagonal["closed_cumulative_to_8"])
            + F(diagonal["true_upper_edge"]) - F(diagonal["true_lower_edge"]))
    h = s.log(3) - 2 * s.log(2) / 3
    vector = [-s.Rational(1, 3), h, s.Rational(1, 3) - h]
    assert s.simplify(sum(vector)) == 0
    assert s.simplify(-2 * s.log(2) ** 2 * h
                     + 2 * s.log(2) ** 2 * (h - s.Rational(1, 3))
                     + 2 * s.log(2) ** 2 / 3) == 0
    result = {
        "schema": "EM_R21_UNIFIED_REPLAY_V1", "status": "PASS",
        "frozen_dependency_count": len(verified), "frozen_dependencies": verified,
        "certificate_count": len(comparisons), "certificates": comparisons,
        "proof_bindings": [{"path": path, "sha256": digest((here / path).read_bytes())} for path in PROOFS],
        "cross_branch_bindings": {
            "semiprime_and_all_order_first_log_moment": "BYTE_IDENTICAL_SYMBOLIC_FORM",
            "critical_four_factor_coprimality_cost": "5521/3600",
            "three_actual_source_leading_vector_sum": "EXACT_ZERO",
            "two_composite_mixed_blocks_sum": "EXACT_MINUS_2_LOG2_SQUARED_OVER_3",
            "dyadic_partition_true_upper_and_lower_edges": "EXACT_RATIONAL",
        },
        "this_replay_cost": {
            "root_probe_runs": 1, "new_branch_main_programs_executed": 3,
            "root_symbolic_definite_integral_calls": 6,
            "root_source_mu_phi_entries": 17,
            "arithmetic": arithmetic["cost"], "joint": joint["costs"],
            "diagonal": diagonal["cost_per_generation"],
            "total_symbolic_definite_integral_calls": 16,
            "new_ordinary_prime_G_queries": 0, "new_prime_prefix_sieves": 0,
            "new_certified_prime_logarithm_evaluations": 0,
            "new_zero_queries": 0, "archived_main_programs_executed": 0,
            "Dickman_constant_integrals_recomputed": 0,
        },
        "runtime": {"python": sys.version.split()[0], "sympy": s.__version__},
        "scope": "Four new finite evidence records replayed byte exactly. Infinite-parameter theorems rely on the written proofs and scoped author checks. No formal independent Review is claimed.",
    }
    (here / "REPLAY_RESULT.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "certificate_count": len(comparisons),
                      "frozen_dependency_count": len(verified),
                      "archived_main_programs_executed": 0}), flush=True)


if __name__ == "__main__":
    main()
