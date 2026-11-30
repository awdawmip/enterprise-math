#!/usr/bin/env python3
"""Small exact reproduction of the R85 CF denominator-label defect.

The project function below is copied verbatim from the fixed source. Only the
independent comparison changes the denominator test; it preserves the actual
lo >> 8 residual threshold. No factorization benchmark or external package is
used. This is a small counterexample, not a claim of globally minimum inputs.
"""
from __future__ import annotations

import hashlib
import inspect
import json
from math import isqrt
from pathlib import Path

PINNED_COMMIT = "2937bc216e6ade1645d9581d783b8b1e51587604"
SOURCE_PATH = "src/power/weapons/macaulay_stickelberger_veronese_lipschitz_zeta16_and_r880.py"
SOURCE_BLOB = "31b8976f281978ef5db8293a8699f62713a30360"

# BEGIN verbatim project function.
def exact_continued_fraction_anti_farey_bits(p: int, q: int) -> int:
    """Compute the exact bit-length of the smallest nontrivial continued-fraction convergent
    denominator `k_n >= 2` of `max(p, q) / min(p, q)` with `|k_n p - l_n q| < min(p, q) // 4`
    (without any `a_1 <= 256 -> 32` shortcut, resolving the `2026-11-29` sampler audit note!).
    """
    hi, lo = max(abs(p), abs(q)), min(abs(p), abs(q))
    if lo <= 1 or hi == lo:
        return 1
    a, b = hi, lo
    k_prev, k_cur = 0, 1
    l_prev, l_cur = 1, 0
    best_bits = lo.bit_length()
    while b != 0:
        quot, rem = divmod(a, b)
        a, b = b, rem
        k_prev, k_cur = k_cur, quot * k_cur + k_prev
        l_prev, l_cur = l_cur, quot * l_cur + l_prev
        if 2 <= k_cur < lo:
            err = abs(k_cur * lo - l_cur * hi)
            # Nontrivial close rational approximation if `err * k_cur < hi` (always true for CF)
            # AND small denominator `k_cur` relative to `sqrt(lo)`:
            if err < (lo >> 8):
                best_bits = min(best_bits, k_cur.bit_length())
    return best_bits
# END verbatim project function.


def is_prime_small(n: int) -> bool:
    """Deterministic trial division, sufficient for these 17-bit inputs."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def true_convergents(hi: int, lo: int) -> list[dict]:
    a, b = hi, lo
    numerator_previous, numerator = 0, 1
    denominator_previous, denominator = 1, 0
    rows = []
    while b:
        quotient, remainder = divmod(a, b)
        a, b = b, remainder
        numerator_previous, numerator = numerator, quotient * numerator + numerator_previous
        denominator_previous, denominator = denominator, quotient * denominator + denominator_previous
        error = abs(numerator * lo - denominator * hi)
        rows.append({
            "numerator": numerator,
            "denominator": denominator,
            "residual_absolute": error,
            "numerator_bits": numerator.bit_length(),
            "denominator_bits": denominator.bit_length(),
            "accepted_by_project_function": 2 <= numerator < lo and error < (lo >> 8),
            "accepted_with_true_denominator": 2 <= denominator < lo and error < (lo >> 8),
        })
    return rows


def main() -> None:
    p, q = 131071, 65537
    hi, lo = max(p, q), min(p, q)
    assert is_prime_small(p) and is_prime_small(q)
    rows = true_convergents(hi, lo)
    accepted = [row for row in rows if row["accepted_with_true_denominator"]]
    corrected_bits = min(row["denominator_bits"] for row in accepted)
    smallest_denominator = min(row["denominator"] for row in accepted)
    reported = exact_continued_fraction_anti_farey_bits(p, q)
    assert reported == 2
    assert corrected_bits == 15 and smallest_denominator == 21845
    assert any(row["numerator"] == 2 and row["denominator"] == 1
               and row["accepted_by_project_function"] for row in rows)
    result = {
        "pinned_commit": PINNED_COMMIT,
        "source_path": SOURCE_PATH,
        "source_blob": SOURCE_BLOB,
        "source_url": f"https://github.com/awdawmip/power/blob/{PINNED_COMMIT}/{SOURCE_PATH}",
        "copied_function_sha256": hashlib.sha256(
            inspect.getsource(exact_continued_fraction_anti_farey_bits).encode("utf-8")
        ).hexdigest(),
        "inputs": {"p": p, "q": q, "p_bits": p.bit_length(), "q_bits": q.bit_length(),
                   "p_prime": True, "q_prime": True, "n": p*q, "n_bits": (p*q).bit_length()},
        "actual_residual_threshold_lo_shift_8": lo >> 8,
        "docstring_residual_threshold_lo_div_4": lo // 4,
        "project_function_reported_bits": reported,
        "corrected_true_denominator_bits_same_residual_threshold": corrected_bits,
        "smallest_accepted_true_denominator": smallest_denominator,
        "convergents": rows,
        "all_assertions_passed": True,
        "scope": (
            "Exact local counterexample to the reported nontrivial convergent-denominator "
            "interpretation; no claim about the minimum counterexample or factoring performance."
        ),
    }
    output = Path(__file__).with_name("cf_denominator_repro_result.json")
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"project_bits": reported, "true_denominator_bits": corrected_bits,
                      "smallest_true_denominator": smallest_denominator,
                      "all_assertions_passed": True, "output": str(output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()

