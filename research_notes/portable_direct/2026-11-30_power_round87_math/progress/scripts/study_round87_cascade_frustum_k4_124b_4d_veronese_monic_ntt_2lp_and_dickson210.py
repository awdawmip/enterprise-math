#!/usr/bin/env python3
r"""Supervised Round 87 (`Weapon CXVIII` — 118th Weapon / `Monograph 173`) study script.

Evaluates all five Round 87 algebraic laws (`Laws CXVII-1 .. CXVII-5`) via exact intrinsic
mathematical invariants (`power/AGENTS.md` §4.3) plus zero-cheating guarded SHA-512 bare-`N`
benchmarks (`182b` standard `0..2`, `184b` `r84-bench-184-0` carryover causal audit, `188b`
`r86-bench-188-0`, `192b` `r84-bench-192-0` & `r84-bench-192-1`, `196b` `r85-bench-196-0`
heavy carryover probe, and `5` exact `256-bit` negative controls) with parallel execution
and atomic checkpointing, writing verbatim output to
`docs/round86_cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210_study.json`.
"""

from __future__ import annotations

from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from dataclasses import asdict
import json
import os
from pathlib import Path
import time
from typing import Any, Dict, List, Tuple

from power import (
    WHEEL_6469693230,
    PipelineInput,
    UnifiedAlgebraicPipeline,
    audit_4d_15d_saturated_veronese_and_sl5,
    audit_cascade_dual_ramified_frustum_k5_128b_and_k4,
    audit_monic_chunk_ntt_bls_dag_2lp_vs_r81,
    audit_primorial_dickson210_companion_and_rescue,
    audit_round87_r902_ec49_r284ma_block_shell_bernstein_laws,
    dickson210_monic_ntt_2lp_all8_bare_n_factor,
    exact_continued_fraction_anti_farey_bits,
    generate_guarded_sha512_semiprime,
)


def _eval_bare_n_worker(spec: Tuple[int, str, str, bool]) -> Tuple[str, Dict[str, Any]]:
    bits, seed_label, tier, via_pipeline = spec
    gs = generate_guarded_sha512_semiprime(bits, seed_label)
    cf_bits = exact_continued_fraction_anti_farey_bits(gs.p, gs.q)
    fermat_gap_bits = abs(gs.p - gs.q).bit_length()
    if via_pipeline:
        pipe = UnifiedAlgebraicPipeline()
        t_b = time.perf_counter()
        cert = pipe.factor(PipelineInput(n=gs.n, budget_tier=tier))
        el_ms = round((time.perf_counter() - t_b) * 1000.0, 2)
        ok = bool(cert.success and cert.verified and set(cert.prime_factors) == {gs.p, gs.q})
        return seed_label, {
            "bits_requested": bits,
            "actual_n_bits": gs.n.bit_length(),
            "seed_label": seed_label,
            "mode": f"UnifiedAlgebraicPipeline({tier})",
            "fermat_gap_bits": fermat_gap_bits,
            "exact_cf_anti_farey_bits": cf_bits,
            "success": ok,
            "winning_stage": cert.winning_stage,
            "elapsed_ms": el_ms,
        }
    res = dickson210_monic_ntt_2lp_all8_bare_n_factor(gs.n, budget_tier=tier)
    ok = bool(res.success and res.factors is not None and set(res.factors) == {gs.p, gs.q})
    return seed_label, {
        "bits_requested": bits,
        "actual_n_bits": gs.n.bit_length(),
        "seed_label": seed_label,
        "mode": f"dickson210_monic_ntt_2lp_all8_bare_n_factor({tier})",
        "fermat_gap_bits": fermat_gap_bits,
        "exact_cf_anti_farey_bits": cf_bits,
        "success": ok,
        "winning_stage": res.winning_stage,
        "b1_ec_used": res.b1_ec_used,
        "r_max_linear_b2": res.r_max_linear_b2,
        "d210_trajectories_evaluated": res.d210_trajectories_evaluated,
        "d42_trajectories_evaluated": res.d42_trajectories_evaluated,
        "d30_trajectories_evaluated": res.d30_trajectories_evaluated,
        "d12_trajectories_evaluated": res.d12_trajectories_evaluated,
        "d10_trajectories_evaluated": res.d10_trajectories_evaluated,
        "elite_dual_reuse_trajectories": res.elite_dual_reuse_trajectories,
        "packets_evaluated": res.packets_evaluated,
        "stage1_curves_evaluated": res.stage1_curves_evaluated,
        "pass2_edwards_2lp_curves": res.pass2_edwards_2lp_curves,
        "pass2_weierstrass_2lp_curves": res.pass2_weierstrass_2lp_curves,
        "pass2_s_window": res.pass2_s_window,
        "pass2_d_window": res.pass2_d_window,
        "poly_muls": res.poly_muls,
        "poly_rems": res.poly_rems,
        "elapsed_ms": res.elapsed_ms,
    }


def main() -> None:
    t_start = time.perf_counter()
    repo_root = Path(__file__).resolve().parent.parent
    ckpt_path = repo_root / "docs" / ".r87_bare_n_ckpt.json"
    out_path = (
        repo_root
        / "docs"
        / "round86_cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210_study.json"
    )
    print("=== Round 87 / Weapon CXVII Supervised Intrinsic & Guarded Bare-N Study ===", flush=True)

    bare_specs: Tuple[Tuple[int, str, str, bool], ...] = (
        (182, "r86-unit-182-0", "standard", True),
        (182, "r86-unit-182-1", "standard", True),
        (182, "r86-unit-182-2", "standard", True),
        (184, "r84-bench-184-0", "heavy", True),
        (188, "r86-bench-188-0", "standard", True),
        (192, "r84-bench-192-0", "heavy", False),
        (192, "r84-bench-192-1", "heavy", False),
        (196, "r85-bench-196-0", "standard", False),
    )

    ckpt: Dict[str, Dict[str, Any]] = {}
    if ckpt_path.exists():
        ckpt = json.loads(ckpt_path.read_text(encoding="utf-8"))

    pending = [sp for sp in bare_specs if sp[1] not in ckpt]
    if pending:
        print(f"[Bare-N Sequential] Running {len(pending)} pending targets with atomic checkpointing...", flush=True)
        for sp in pending:
            s_lbl, row_d = _eval_bare_n_worker(sp)
            ckpt[s_lbl] = row_d
            ckpt_path.write_text(json.dumps(ckpt, indent=2), encoding="utf-8")
            print(
                f"[Bare-N {row_d['bits_requested']}b {s_lbl}] success={row_d['success']} "
                f"stage={row_d['winning_stage']} ({row_d['elapsed_ms']} ms)",
                flush=True,
            )

    bare_n_rows = [ckpt[sp[1]] for sp in bare_specs]

    t0 = time.perf_counter()
    law1 = audit_primorial_dickson210_companion_and_rescue()
    print(
        f"[Law CXVIII-1] Primorial Dickson-D210 & Heptagonal Rescue ({time.perf_counter() - t0:.2f}s): "
        f"d210_ap1={law1.cxviii_d210_ap1_super_6x_hits} ({law1.d210_over_r85_d30_gain_ratio}x R85, "
        f"{law1.d210_over_r83_d6_gain_ratio}x R83) dual=+{law1.dual_d210_pm1_expansion_pct}% "
        f"triple=+{law1.triple_d210_union_expansion_pct}% "
        f"rescue=({law1.r81_linear_heptagonal_hits},{law1.r82_monomial_k6_heptagonal_hits},"
        f"{law1.r83_dickson_d6_heptagonal_hits},{law1.r84_dickson_d12_heptagonal_hits},"
        f"{law1.r85_dickson_d30_heptagonal_hits})->({law1.cxviii_dickson_d42_heptagonal_hits},"
        f"{law1.cxviii_dickson_d210_heptagonal_hits})",
        flush=True,
    )

    t0 = time.perf_counter()
    law2 = audit_monic_chunk_ntt_bls_dag_2lp_vs_r81()
    print(f"[Law CXVIII-2] Hybrid NTT-BLS 4-Atom DAG 2LP ({time.perf_counter() - t0:.2f}s): {law2}", flush=True)

    t0 = time.perf_counter()
    law3 = audit_cascade_dual_ramified_frustum_k5_128b_and_k4()
    print(f"[Law CXVIII-3] Cascade Dual-Ramified Frustum k=5 128b & k=4 ({time.perf_counter() - t0:.2f}s): {law3}", flush=True)

    t0 = time.perf_counter()
    law4 = audit_4d_15d_saturated_veronese_and_sl5()
    print(f"[Law CXVIII-4] 4D 15D Saturated Veronese & SL5/SL6 ({time.perf_counter() - t0:.2f}s): {law4}", flush=True)

    t0 = time.perf_counter()
    law5 = audit_round87_r902_ec49_r284ma_block_shell_bernstein_laws()
    print(f"[Law CXVIII-5] Synced 2026-11-30 Cross-Domain Laws ({time.perf_counter() - t0:.2f}s): {law5}", flush=True)

    pipe = UnifiedAlgebraicPipeline()
    neg_ctrl_rows: List[Dict[str, Any]] = []
    for idx in range(5):
        gs256 = generate_guarded_sha512_semiprime(256, f"r86-ctrl-256-{idx}")
        t_c = time.perf_counter()
        cert256 = pipe.factor(PipelineInput(n=gs256.n, budget_tier="fast"))
        neg_ctrl_rows.append(
            {
                "seed_label": f"r86-ctrl-256-{idx}",
                "actual_n_bits": gs256.n.bit_length(),
                "fermat_gap_bits": abs(gs256.p - gs256.q).bit_length(),
                "exact_cf_anti_farey_bits": exact_continued_fraction_anti_farey_bits(gs256.p, gs256.q),
                "success": cert256.success,
                "winning_stage": cert256.winning_stage,
                "elapsed_ms": round((time.perf_counter() - t_c) * 1000.0, 2),
            }
        )

    payload = {
        "round": 87,
        "weapon_id": "CXVIII",
        "weapon_number": 118,
        "monograph_number": 173,
        "constants": {"WHEEL_6469693230": WHEEL_6469693230},
        "law_cxviii_1_primorial_dickson210_heptagonal_torus": asdict(law1),
        "law_cxviii_2_hybrid_ntt_bls_dag_2lp": asdict(law2),
        "law_cxviii_3_cascade_dual_ramified_frustum_ifp": asdict(law3),
        "law_cxviii_4_quadrivariate_4d_15d_veronese": asdict(law4),
        "law_cxviii_5_cross_domain_20261130_laws": asdict(law5),
        "guarded_bare_n_benchmarks": bare_n_rows,
        "guarded_256b_negative_controls": neg_ctrl_rows,
        "total_study_elapsed_s": round(time.perf_counter() - t_start, 3),
    }

    out_path.write_text(json.dumps(payload, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    if ckpt_path.exists():
        ckpt_path.unlink()
    print(f"=== Wrote {out_path} in {payload['total_study_elapsed_s']}s ===", flush=True)


if __name__ == "__main__":
    main()
