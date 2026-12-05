#!/usr/bin/env python3
"""Replay Round20's new exact finite evidence; never execute an archived main."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import sympy as s


GENERATORS = [
    ("arithmetic/certify_rough_source_blocks.py", "arithmetic/rough_source_blocks_certificate.json"),
    ("diagonal/certify_second_order_structure.py", "diagonal/second_order_structure_certificate.json"),
    ("sampling/certify_positive_window_transfer.py", "sampling/positive_window_transfer_certificate.json"),
]
PROOFS = [
    "HARD_WINDOWS_AND_CUMULATIVE_ONE_SIDED_ENERGY.md",
    "arithmetic/ROUGH_ALMOST_PRIME_SIGNS_AND_POSITIVE_BLOCK.md",
    "diagonal/DICKMAN_SECOND_ORDER_AND_TRUE_SOURCE_CONSTANTS.md",
    "sampling/POSITIVE_WINDOW_INTEGER_ENERGY_TRANSFER.md",
]


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def identical(a, b):
    return s.simplify(s.expand_log(a-b, force=True)) == 0


def hard_window_probe():
    """Regenerate the predeclared two-source sample and check both Peano identities."""
    x = s.symbols("x", positive=True)

    def omega_piece(n, point):
        n = s.Integer(n)
        if point < n <= 2*point:
            return 2-2*x/n
        if 2*point < n < 4*point:
            return 4*x/n-1
        return s.Integer(0)

    g1 = s.expand(omega_piece(4, s.Rational(5, 2))
                  -omega_piece(6, s.Rational(5, 2)))
    g2 = s.expand(omega_piece(4, s.Rational(7, 2))
                  -omega_piece(6, s.Rational(7, 2)))
    assert g1 == 3-s.Rational(7, 6)*x and g2 == -x/6
    zero, = s.solve(g1, x)
    assert zero == s.Rational(18, 7)
    q1, q2 = s.expand((g1/x)**2), s.expand((g2/x)**2)
    plus = s.integrate(q1, (x, 2, zero))
    minus = s.integrate(q1, (x, zero, 3))+s.integrate(q2, (x, 3, 4))
    assert identical(plus, s.Rational(16, 9)-7*s.log(s.Rational(9, 7)))
    assert identical(minus, s.Rational(10, 9)-7*s.log(s.Rational(7, 6)))
    values = [(g1/x).subs(x, 2), (g1/x).subs(x, 3), (g2/x).subs(x, 4)]
    closed_plus = sum(max(v, 0)**2 for v in values)
    closed_minus = sum(max(-v, 0)**2 for v in values)
    trap_plus = closed_plus-(max(values[0], 0)**2+max(values[-1], 0)**2)/2
    trap_minus = closed_minus-(max(-values[0], 0)**2+max(-values[-1], 0)**2)/2
    assert [closed_plus, closed_minus] == [s.Rational(1, 9), s.Rational(1, 18)]
    assert [trap_plus, trap_minus] == [s.Rational(1, 18), s.Rational(1, 24)]
    jump = s.diff(q2, x).subs(x, 3)-s.diff(q1, x).subs(x, 3)
    assert jump == -s.Rational(1, 9)
    assert s.diff(q1, x).subs(x, zero) == 0
    assert -jump/12 == s.Rational(1, 108)

    # The integer atom in Peano form has coefficient zero. Fractional zero
    # crossings contribute zero derivative jump, so only these smooth pieces remain.
    peano2 = (x-2)*(3-x)/2
    peano3 = (x-3)*(4-x)/2
    smooth_plus = s.integrate(peano2*s.diff(q1, x, 2), (x, 2, zero))
    smooth_minus = (s.integrate(peano2*s.diff(q1, x, 2), (x, zero, 3))
                    +s.integrate(peano3*s.diff(q2, x, 2), (x, 3, 4)))
    assert identical(smooth_plus, trap_plus-plus)
    assert identical(smooth_minus, trap_minus-minus)
    assert F(14, 3)+6 == F(32, 3)
    assert F(32, 3)/8 == F(4, 3)
    assert F(4, 3)*47**2 == F(8836, 3) < 3000
    return {
        "status": "PASS_EXACT_SYMBOLIC_AND_RATIONAL",
        "source": "Omega_x(4)-Omega_x(6)",
        "window": [2, 4],
        "zero": "18/7",
        "positive_integral": "16/9 - 7 log(9/7)",
        "negative_integral": "10/9 - 7 log(7/6)",
        "closed_squares": ["1/9", "1/18"],
        "trapezoidal_squares": ["1/18", "1/24"],
        "negative_derivative_jump_at_3": "-1/9",
        "zero_derivative_jump_at_sign_change": "0",
        "bernoulli_atom": "1/108",
        "archived_main_programs_executed": 0,
    }


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path,
                        default=here/"previous/riemann_mixed_windows_dickman_integer_diagonal_20261205")
    args = parser.parse_args()
    previous = args.previous.resolve()
    frozen = json.loads((here/"REPLAY_DEPENDENCIES.json").read_bytes())
    verified = []
    for item in frozen["files"]:
        actual = digest((previous/item["path"]).read_bytes())
        if actual != item["sha256"]:
            raise ValueError("Frozen dependency changed: "+item["path"])
        verified.append(dict(item, status="VERIFIED"))

    root_probe = hard_window_probe()
    root_bytes = (json.dumps(root_probe, ensure_ascii=False, indent=2)+"\n").encode()
    if root_bytes != (here/"minimal_probe.json").read_bytes():
        raise ValueError("Root minimal probe byte mismatch")
    comparisons = [{
        "generator": "replay.py:hard_window_probe",
        "generator_sha256": digest(Path(__file__).read_bytes()),
        "certificate": "minimal_probe.json",
        "certificate_sha256": digest(root_bytes),
        "comparison": "BYTE_EXACT",
        "additional_check": "Both one-sided Peano identities, exact symbolic",
    }]
    results = {}
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory(prefix="em-r20-replay-") as temporary:
        for index, (generator, certificate) in enumerate(GENERATORS):
            output = Path(temporary)/(str(index)+".json")
            argv = [sys.executable, "-B", str(here/generator), "--output", str(output)]
            if generator.startswith("diagonal/"):
                argv += ["--previous", str(previous)]
            execution = subprocess.run(argv, cwd=here, env=environment,
                                       capture_output=True, text=True)
            if execution.returncode:
                raise RuntimeError(generator+"\n"+execution.stdout+"\n"+execution.stderr)
            generated = output.read_bytes()
            if generated != (here/certificate).read_bytes():
                raise ValueError("Certificate byte mismatch: "+certificate)
            result = json.loads(generated)
            assert result["status"].startswith("PASS")
            if "script_sha256" in result:
                assert result["script_sha256"] == digest((here/generator).read_bytes())
            results[certificate] = result
            comparisons.append({
                "generator": generator,
                "generator_sha256": digest((here/generator).read_bytes()),
                "certificate": certificate,
                "certificate_sha256": digest(generated),
                "comparison": "BYTE_EXACT",
            })
            print(json.dumps(comparisons[-1]), flush=True)

    diagonal = results["diagonal/second_order_structure_certificate.json"]
    assert diagonal["proof_sha256"] == digest((here/PROOFS[2]).read_bytes())
    assert diagonal["rational_structure"]["strict_second_order_coefficient_lower"] == "479/7200"
    sampling = results["sampling/positive_window_transfer_certificate.json"]
    assert sampling["bernoulli_atom_contribution"] == "1/16"
    assert sampling["fractional_bilinear_probe"]["integer_pairing"] == "1/10"

    # Keep the hard, positive, and bad-block regimes distinct.
    r, w = F(1, 2), F(1, 4)
    assert 3*r+2*w == 2 and 2*r+2*w-2 == -F(1, 2)
    r, w = F(2, 3), F(1, 12)
    assert 4*r+3*w-3 == -F(1, 12)
    assert 2*r+2*w-2 == -F(1, 2)
    r, w = F(3, 4), F(1, 16)
    assert 5*r+3*w-4 == -F(1, 16)
    assert 4*r+3*w-3 > 0

    result = {
        "schema": "EM_R20_UNIFIED_REPLAY_V1", "status": "PASS",
        "frozen_dependency_count": len(verified), "frozen_dependencies": verified,
        "certificate_count": len(comparisons), "certificates": comparisons,
        "proof_bindings": [
            {"path": path, "sha256": digest((here/path).read_bytes())} for path in PROOFS
        ],
        "cross_branch_bindings": {
            "hard_and_positive_endpoint_conventions": "DISTINCT_AND_PAID",
            "hard_one_sided_Peano_identities": "EXACT",
            "hard_G_error_coefficient": "8836/3 < 3000",
            "cumulative_integrable_quadrature_error": "WRITTEN_PROOF",
            "actual_divisor_second_order_lower": "479/7200",
            "fractional_positive_window_atoms": "EXACT",
            "three_fixed_parameter_regimes": "EXACT_RATIONAL",
        },
        "this_replay_cost": {
            "archived_main_programs_executed": 0,
            "new_branch_main_programs_executed": 3,
            "root_symbolic_definite_integral_calls": 6,
            "root_original_unit_sources": [4, 6],
            "root_integer_positions": [2, 3, 4],
            "arithmetic": results["arithmetic/rough_source_blocks_certificate.json"]["cost"],
            "diagonal": diagonal["cost"],
            "sampling_symbolic_definite_integral_calls": 17,
            "new_ordinary_prime_G_queries": 0,
            "new_ordinary_prime_prefix_sieves": 0,
            "new_certified_prime_logarithm_evaluations": 0,
            "Dickman_constant_integrals_recomputed": 0,
        },
        "runtime": {"python": sys.version.split()[0], "sympy": s.__version__},
        "scope": "Four new finite evidence records replayed byte exactly. Analytic all-parameter theorems use the accompanying written proofs and scoped author checks; no formal independent Review is claimed.",
    }
    (here/"REPLAY_RESULT.json").write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"status": "PASS", "certificate_count": len(comparisons),
                      "frozen_dependency_count": len(verified),
                      "archived_main_programs_executed": 0}), flush=True)


if __name__ == "__main__":
    main()
