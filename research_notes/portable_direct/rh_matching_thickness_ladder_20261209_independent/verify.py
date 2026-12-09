#!/usr/bin/env python3
"""Exact-check the a=1/(Z (log Z)^k) matching tradeoff thresholds.

Independent author check for RS-RH-MATCHING-PRECISION-TRADEOFF-20261122.
Only standard library; the analytic bound is taken from the frozen
matching note (2.10)-(2.11), not re-proved here.
"""

from __future__ import annotations

import hashlib
import json
import math
from decimal import Decimal, getcontext
from pathlib import Path

getcontext().prec = 60
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = ROOT / "research_notes" / "portable_direct" / "rh_matching_isotonic_anchors_20261124_e7559a"
FILES = {
    "ACTUAL_MATCHING_SCALE_AND_LAPLACE.md": BASE / "matching" / "ACTUAL_MATCHING_SCALE_AND_LAPLACE.md",
    "REPORT.md": BASE / "REPORT.md",
}
EXPECTED = {
    "ACTUAL_MATCHING_SCALE_AND_LAPLACE.md": "3999fc1fa9dd1f715ead39fb772b7db6638a66ce41c046ebae8613531f161b71",
    "REPORT.md": "46698bbeea109423fdada42c488cd823ad52ee682800d6d0fcf3d8fbd546bc6d",
}
HASHES = {}
for name, path in FILES.items():
    raw = path.read_bytes()
    digest = hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()
    HASHES[name] = {"bytes": len(raw), "sha256": digest,
                    "matches_frozen": digest == EXPECTED[name]}

C_DEC = 4 * Decimal(2).ln()
BUDGETS = [Decimal("0.5"), Decimal("0.25"), Decimal("0.125"), Decimal("0.0625")]


def eps_dec(Z: int, k: int) -> Decimal:
    L = Decimal(Z).ln()
    scale = L ** k
    aS = (L + C_DEC) / (Decimal(Z) * scale)
    return (L * (L + C_DEC) + (L + C_DEC) ** 2 * aS.exp()) / (2 * Decimal(Z) * scale)


def eps_float(Z: int, k: int) -> float:
    L = math.log(Z)
    c = 4 * math.log(2)
    aS = (L + c) / (Z * L ** k)
    return (L * (L + c) + (L + c) ** 2 * math.exp(aS)) / (2 * Z * L ** k)


def min_Z(k: int, budget: Decimal) -> int:
    Z = 16
    target = float(budget)
    while eps_float(Z, k) > target and Z < 10 ** 7:
        Z += 1
    return Z


rows = []
for k in (0, 1, 2, 3):
    for budget in BUDGETS:
        Z = min_Z(k, budget)
        rows.append({
            "k": k, "budget": str(budget), "min_Z": Z,
            "eps_at_Z": str(eps_dec(Z, k)),
            "eps_at_Z_minus_1": str(eps_dec(Z - 1, k)) if Z > 16 else None,
            "thickness_bits": math.log2(Z * math.log(Z) ** k) if k else math.log2(Z),
            "passes": eps_dec(Z, k) <= budget and (Z == 16 or eps_dec(Z - 1, k) > budget),
        })

# Sampling at large Z to certify the strict k-ladder improvement.
ladder = []
for Z in (16, 100, 1000, 10 ** 6):
    ladder.append({
        "Z": Z,
        "eps": [str(eps_dec(Z, k)) for k in (0, 1, 2, 3)],
        "bits": [math.log2(Z * math.log(Z) ** k) if k else math.log2(Z)
                 for k in (0, 1, 2, 3)],
    })

checks = {
    "frozen_matching_source_hashes": all(v["matches_frozen"] for v in HASHES.values()),
    "all_thresholds_certified": all(r["passes"] for r in rows),
    "k_ladder_strictly_decreasing": all(
        eps_dec(Z, 0) > eps_dec(Z, 1) > eps_dec(Z, 2) > eps_dec(Z, 3)
        for Z in (16, 100, 1000, 10 ** 6)
    ),
    "larger_k_higher_thickness_bits": all(
        b[0] < b[1] < b[2] < b[3] for b in (r["bits"] for r in ladder)
    ),
}

print("frozen hashes:", {k: v["matches_frozen"] for k, v in HASHES.items()})
for r in rows:
    print(f"  k={r['k']} eps0={r['budget']:<7} Z={r['min_Z']:<7} "
          f"bits={r['thickness_bits']:.2f} certified={r['passes']}")
for r in ladder:
    print(f"  Z={r['Z']:<8} eps(k=0..3)={[round(float(v), 9) for v in r['eps']]}")
for name, ok in checks.items():
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")

payload = {
    "schema": "EM_RH_MATCHING_THICKNESS_LADDER_V1",
    "task": "RS-RH-MATCHING-PRECISION-TRADEOFF-20261122",
    "role": "INDEPENDENT_AUTHOR_CHECK_NOT_FORMAL_RESULT",
    "frozen_inputs": HASHES,
    "bound": {
        "source": "ACTUAL_MATCHING_SCALE_AND_LAPLACE.md (2.10)-(2.11)",
        "thickness": "a_{Z,k} = 1 / (Z (log Z)^k)",
        "epsilon": "[L(L+C)+(L+C)^2 exp((L+C)/(Z L^k))] / (2 Z L^k), L=log Z, C=4 log 2",
        "condition_number": 1,
        "nodes": 1,
    },
    "thresholds": rows,
    "large_Z_ladder": ladder,
    "checks": checks,
    "all_passed": all(checks.values()),
}
(HERE / "verification_output.json").write_text(
    json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
raise SystemExit(0 if all(checks.values()) else 1)
