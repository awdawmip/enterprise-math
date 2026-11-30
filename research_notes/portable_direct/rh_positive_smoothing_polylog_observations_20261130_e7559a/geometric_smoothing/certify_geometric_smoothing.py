#!/usr/bin/env python3
"""Exact, deterministic author checks for the round13 geometric-box branch.

Run from any working directory.  The script locates the two predecessor
documents, verifies their fixed hashes, and writes the certificate next to
this script unless --output selects a replay destination.  --previous makes
the supplied predecessor tree authoritative.  It uses no third-party packages
and performs no actual
prime-source, zero, G, F_J, or high-order Gauss-node evaluation.
"""
from __future__ import annotations

from fractions import Fraction as Q
from hashlib import sha256
from math import comb, factorial, isqrt
from pathlib import Path
import argparse
import json


HERE = Path(__file__).resolve().parent
INPUT_PATH = HERE / "geometric_smoothing_inputs.json"
PROOF_PATH = HERE / "GEOMETRIC_BOX_SMOOTHING_AND_SUBPOWER_OBSERVATIONS.md"
OUTPUT_PATH = HERE / "geometric_smoothing_certificate.json"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def rational(q: Q) -> str:
    return f"{q.numerator}/{q.denominator}"


def resolve_dependency(item: dict, previous_root: Path | None = None) -> Path:
    if previous_root is not None:
        if not previous_root.is_dir():
            raise NotADirectoryError(f"Explicit predecessor tree is unavailable: {previous_root}")
        # An explicit archive tree is authoritative: never silently fall
        # back to a different working-tree copy if its fixed hash is absent.
        for candidate in sorted(previous_root.rglob(Path(item["path"]).name)):
            if candidate.is_file() and digest(candidate) == item["sha256"]:
                return candidate
        raise FileNotFoundError(
            f"Fixed predecessor hash not available in {previous_root}: "
            f"{item['path']} ({item['sha256']})"
        )
    for root in HERE.parents:
        direct = root / item["path"]
        if direct.is_file():
            if digest(direct) == item["sha256"]:
                return direct
        # Delivery packages may carry predecessors under a nested
        # previous_input tree instead of the working-tree layout.
        previous = root / "previous_input"
        if previous.is_dir():
            for candidate in previous.rglob(Path(item["path"]).name):
                if candidate.is_file() and digest(candidate) == item["sha256"]:
                    return candidate
    raise FileNotFoundError(f"Fixed predecessor hash not available: {item['path']}")


def trim(p: list[Q]) -> list[Q]:
    while len(p) > 1 and not p[-1]:
        p.pop()
    return p


def poly_add(p: list[Q], q: list[Q]) -> list[Q]:
    out = [Q(0)] * max(len(p), len(q))
    for i, v in enumerate(p):
        out[i] += v
    for i, v in enumerate(q):
        out[i] += v
    return trim(out)


def poly_scale(p: list[Q], c: Q) -> list[Q]:
    return trim([c * v for v in p])


def poly_mul(p: list[Q], q: list[Q]) -> list[Q]:
    out = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def integral_minus_one_one(p: list[Q]) -> Q:
    return sum((Q(2, i + 1) * c for i, c in enumerate(p) if i % 2 == 0), Q(0))


def ceil_sqrt(n: int) -> int:
    r = isqrt(n)
    return r + (r * r < n)


def ceil_log2(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--previous", type=Path, default=None,
        help="Authoritative predecessor tree; resolve each filename by its fixed SHA-256."
    )
    parser.add_argument(
        "--output", type=Path, default=OUTPUT_PATH,
        help="Certificate destination; use a temporary path for archival replay."
    )
    args = parser.parse_args()
    previous_root = args.previous.resolve() if args.previous is not None else None
    output_path = args.output.resolve()
    inputs = json.loads(INPUT_PATH.read_text(encoding="utf-8"))
    verified_dependencies = []
    for item in inputs["dependencies"]:
        actual = digest(resolve_dependency(item, previous_root))
        assert actual == item["sha256"], item["path"]
        verified_dependencies.append({"path": item["path"], "sha256": actual})

    # log(1+a) >= a/(1+a) >= 2^(-j-2); only the rational second inequality
    # is certified here, while the logarithmic integral inequality is proved
    # in the paper for all j.
    width_count = 0
    for j in range(1, inputs["width_max_j"] + 1):
        a = Q(1, 1 << (j + 1))
        assert a / (1 + a) >= Q(1, 1 << (j + 2))
        width_count += 1

    r4 = Q(1)
    for j in range(1, 5):
        r4 *= 1 + Q(1, 1 << (j + 1))
    support_upper = r4 / (1 - Q(1, 32))
    assert r4 == Q(25245, 16384)
    assert support_upper == Q(25245, 15872)
    assert support_upper < Q(8, 5)
    assert Q(8, 5) * Q(5, 8) == 1
    inherited_T = 3 * 10**19
    inherited_centre_limit = inherited_T * Q(5, 8)
    assert inherited_centre_limit == 18750000000000000000

    # Exact form of binom(r,l) A_(r-l)/A_r <= 4^-l/l!.
    leibniz_count = 0
    for r in range(inputs["derivative_max_r"] + 1):
        for ell in range(r + 1):
            exponent = (r * (r + 7) - (r - ell) * (r - ell + 7)) // 2
            assert comb(r, ell) * factorial(ell) * 4**ell <= 1 << exponent
            leibniz_count += 1

    window_count = 0
    selected_rows = []
    display = set(inputs["display_window_k"])
    for k in range(1, inputs["window_max_k"] + 1):
        x = 1 << k
        m = ceil_sqrt(2 * k)
        q_log2 = 2 * m + 3
        q = 1 << q_log2
        n = m * q
        quadrature_binary_exponent = 2 * m * m + 5 * m - 2 * m * q_log2
        assert quadrature_binary_exponent == -2 * m * m - m
        assert quadrature_binary_exponent <= -4 * k
        m_weight_bits = 4 * k + ceil_log2(n) + 2
        weight_m = 1 << m_weight_bits
        assert weight_m >= 4 * n * x**4
        assert Q(4 * n, weight_m) <= Q(1, x**4)
        # The 8/5 support estimate gives <8L0/5 for J=k truncation,
        # and <6L0/5 for centre displacement <=3/4.
        truncation_l0_units = Q(4, 5) * (2 * x) * Q(1, 1 << k)
        rounding_l0_units = Q(8, 5) * Q(3, 4)
        assert truncation_l0_units == Q(8, 5)
        assert truncation_l0_units + rounding_l0_units == Q(14, 5) < 3
        assert Q(64, 5) * x < 16 * x
        if k in display:
            selected_rows.append({
                "k": k,
                "X": str(x),
                "finite_box_count_J": k,
                "Gauss_order_m": m,
                "composite_segments_q": str(q),
                "outer_observations_N_upper": str(n),
                "weight_precision_M_power_of_2": m_weight_bits,
                "quadrature_binary_exponent": quadrature_binary_exponent,
                "required_binary_exponent_at_most": -4 * k,
                "source_upper_rational": rational(Q(64, 5) * x),
                "safe_source_B": str(16 * x),
                "truncation_plus_rounding_L0_units_strict_upper": "14/5"
            })
        window_count += 1

    # Legendre recurrence: (m+1)P_(m+1)=(2m+1)xP_m-mP_(m-1).
    # Exact orthogonality and norm checks exercise the polynomial ingredient
    # behind Gauss positivity/exactness. No algebraic roots are approximated.
    legendre = [[Q(1)], [Q(0), Q(1)]]
    for m in range(1, inputs["legendre_max_m"]):
        p_next = poly_scale(poly_add(
            poly_scale([Q(0)] + legendre[m], Q(2 * m + 1)),
            poly_scale(legendre[m - 1], Q(-m))), Q(1, m + 1))
        legendre.append(p_next)
    orthogonality_count = 0
    norm_count = 0
    for m in range(1, inputs["legendre_max_m"] + 1):
        p = legendre[m]
        assert len(p) == m + 1 and p[-1] > 0
        assert sum(p, Q(0)) == 1
        for j in range(m):
            assert integral_minus_one_one([Q(0)] * j + p) == 0
            orthogonality_count += 1
        assert integral_minus_one_one(poly_mul(p, p)) == Q(2, 2 * m + 1)
        norm_count += 1

    # Main polynomial-width route's compact-grid exponent: after log2<7/10,
    # 9log2/8<4/5 and (16/25)^8<1/32.
    assert Q(9, 8) * Q(7, 10) < Q(4, 5)
    assert 32 * 16**8 < 25**8

    certificate = {
        "schema": "enterprise_math_r13_geometric_smoothing_certificate_v1",
        "status": "all_exact_checks_passed",
        "author": inputs["author"],
        "scientific_predecessor_source": inputs["scientific_predecessor_source"],
        "input_sha256": digest(INPUT_PATH),
        "script_sha256": digest(Path(__file__).resolve()),
        "proof_sha256": digest(PROOF_PATH),
        "verified_dependencies": verified_dependencies,
        "counts": {
            "rational_width_lower_bounds": width_count,
            "leibniz_coefficient_inequalities": leibniz_count,
            "window_parameter_rows": window_count,
            "legendre_orthogonality_moments": orthogonality_count,
            "legendre_squared_norms": norm_count,
            "polynomial_branch_compact_grid_crosscheck": 2
        },
        "support": {
            "R4": rational(r4),
            "R_infinity_strict_upper": rational(support_upper),
            "simplified_R_infinity_strict_upper": "8/5",
            "centre_window_source_ratio_strict_upper": "64/5",
            "safe_matching_source_ratio": 16,
            "inherited_finite_G_positive_limit_T": str(inherited_T),
            "inherited_F_positive_centre_limit": rational(inherited_centre_limit)
        },
        "display_windows": selected_rows,
        "scope": {
            "arithmetic": "Python exact int and Fraction only",
            "performed": [
                "fixed predecessor hashes",
                "rational constants and parameter inequalities",
                "Legendre polynomial orthogonality and norms"
            ],
            "not_performed": [
                "prime or zero table generation",
                "actual G or F_J source evaluation",
                "Gauss node and weight numerical generation",
                "large-window acquisition or timing experiment",
                "independent Review or formal Result"
            ],
            "analytic_proof": "The unbounded claims are proved in the companion paper; finite checks do not infer them."
        }
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(certificate, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": certificate["status"],
        "counts": certificate["counts"],
        "certificate": str(output_path),
        "certificate_sha256": digest(output_path)
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
