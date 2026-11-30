#!/usr/bin/env python3
"""Supervised Round 86 (`Weapon CXVII` — 117th Weapon / `Monograph 172`) study script.

Evaluates all five Round 86 algebraic laws (`Laws CXVII-1 .. CXVII-5`) via exact intrinsic
mathematical invariants (`power/AGENTS.md` §4.3) plus zero-cheating guarded SHA-512 bare-`N`
benchmarks (`184b`, `188b`, `192b`, `196b`, and `5` exact `256-bit` negative controls) with
parallel execution and atomic checkpointing, writing verbatim output to
`docs/round86_dickson42_210_ntt_dag_2lp_slab_coset_frustum_and_r904_study.json`.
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
    WHEEL_223092870,
    PipelineInput,
    UnifiedAlgebraicPipeline,
    audit_hybrid_ntt_dag_2lp_and_wide_window_rescue,
    audit_primorial_dickson42_210_tower_and_heptagonal_rescue,
    audit_round86_r904_r284ma_prefix1195_ec49_r355_laws,
    audit_slab_coset_shear_frustum_k5_128b_and_k4_120b,
    exact_continued_fraction_anti_farey_bits,
    generate_guarded_sha512_semiprime,
    primorial_dickson42_ntt_dag2lp_all8_bare_n_factor,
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
    res = primorial_dickson42_ntt_dag2lp_all8_bare_n_factor(gs.n, budget_tier=tier)
    ok = bool(res.success and res.factors is not None and set(res.factors) == {gs.p, gs.q})
    return seed_label, {
        "bits_requested": bits,
        "actual_n_bits": gs.n.bit_length(),
        "seed_label": seed_label,
        "mode": f"primorial_dickson42_ntt_dag2lp_all8_bare_n_factor({tier})",
        "fermat_gap_bits": fermat_gap_bits,
        "exact_cf_anti_farey_bits": cf_bits,
        "success": ok,
        "winning_stage": res.winning_stage,
        "b1_ec_used": res.b1_ec_used,
        "r_max_linear_b2": res.r_max_linear_b2,
        "torus_d210_seeds_evaluated": res.torus_d210_seeds_evaluated,
        "d42_trajectories_evaluated": res.d42_trajectories_evaluated,
        "d30_trajectories_evaluated": res.d30_trajectories_evaluated,
        "d12_trajectories_evaluated": res.d12_trajectories_evaluated,
        "d10_trajectories_evaluated": res.d10_trajectories_evaluated,
        "d6_trajectories_evaluated": res.d6_trajectories_evaluated,
        "elite_dual_reuse_trajectories": res.elite_dual_reuse_trajectories,
        "packets_evaluated": res.packets_evaluated,
        "stage1_curves_evaluated": res.stage1_curves_evaluated,
        "pass2_edwards_wide_2lp_curves": res.pass2_edwards_wide_2lp_curves,
        "pass2_weierstrass_wide_2lp_curves": res.pass2_weierstrass_wide_2lp_curves,
        "poly_muls": res.poly_muls,
        "poly_rems": res.poly_rems,
        "elapsed_ms": res.elapsed_ms,
    }


def main() -> None:
    t_start = time.perf_counter()
    repo_root = Path(__file__).resolve().parent.parent
    ckpt_path = repo_root / "docs" / ".r86_bare_n_ckpt.json"
    laws_ckpt_path = repo_root / "docs" / ".r86_laws_ckpt.json"
    out_path = (
        repo_root
        / "docs"
        / "round86_dickson42_210_ntt_dag_2lp_slab_coset_frustum_and_r904_study.json"
    )
    print("=== Round 86 / Weapon CXVII Supervised Intrinsic & Guarded Bare-N Study ===", flush=True)

    if laws_ckpt_path.exists():
        laws_d = json.loads(laws_ckpt_path.read_text(encoding="utf-8"))
        law1_d = laws_d["law1"]
        law2_d = laws_d["law2"]
        law4_d = laws_d["law4"]
        law5_d = laws_d["law5"]
        print("[Laws CXVII-1,2,4,5] Loaded certified intrinsic audit checkpoint.", flush=True)
    else:
        t0 = time.perf_counter()
        law1 = audit_primorial_dickson42_210_tower_and_heptagonal_rescue()
        print(
            f"[Law CXVII-1] Primorial Dickson-D42/D210 & Heptagonal Rescue ({time.perf_counter() - t0:.2f}s): "
            f"d42_hits={law1.cxvii_d42_am1_super_6x_hits} d210_hits={law1.cxvii_d210_am1_super_6x_hits} "
            f"({law1.d210_over_r83_d6_gain_ratio}x R83, {law1.d210_over_r85_d30_gain_ratio}x R85) "
            f"hetero_30_42=+{law1.cxvii_hetero_d30_d42_expansion_pct}% "
            f"dual_210=+{law1.cxvii_dual_d210_pm1_expansion_pct}% "
            f"hept_rescue=({law1.r81_linear_heptagonal_hits},{law1.r82_monomial_k6_heptagonal_hits},"
            f"{law1.r83_dickson_d6_heptagonal_hits},{law1.r84_dickson_d12_heptagonal_hits},"
            f"{law1.r85_dickson_d30_heptagonal_hits})->{law1.cxvii_dickson_d42_heptagonal_hits}",
            flush=True,
        )

        t0 = time.perf_counter()
        law2 = audit_hybrid_ntt_dag_2lp_and_wide_window_rescue()
        print(
            f"[Law CXVII-2] Hybrid NTT DAG 2LP & Wide-Window Rescue ({time.perf_counter() - t0:.2f}s): {law2}",
            flush=True,
        )

        t0 = time.perf_counter()
        law4 = audit_slab_coset_shear_frustum_k5_128b_and_k4_120b()
        print(f"[Law CXVII-4] Slab-Coset Shear Frustum IFP ({time.perf_counter() - t0:.2f}s): {law4}", flush=True)

        t0 = time.perf_counter()
        law5 = audit_round86_r904_r284ma_prefix1195_ec49_r355_laws()
        print(f"[Law CXVII-5] Cross-Domain Exact Laws ({time.perf_counter() - t0:.2f}s): {law5}", flush=True)
        law1_d, law2_d, law4_d, law5_d = asdict(law1), asdict(law2), asdict(law4), asdict(law5)
        laws_ckpt_path.write_text(
            json.dumps({"law1": law1_d, "law2": law2_d, "law4": law4_d, "law5": law5_d}, indent=2),
            encoding="utf-8",
        )

    bare_specs: Tuple[Tuple[int, str, str, bool], ...] = (
        (184, "r84-bench-184-0", "heavy", True),
        (184, "r86-unit-184-0", "standard", True),
        (188, "r86-bench-188-0", "standard", True),
        (192, "r84-bench-192-0", "heavy", False),
        (192, "r86-bench-192-0", "standard", False),
        (196, "r86-bench-196-0", "standard", False),
    )

    ckpt: Dict[str, Dict[str, Any]] = {}
    if ckpt_path.exists():
        ckpt = json.loads(ckpt_path.read_text(encoding="utf-8"))

    pending = [sp for sp in bare_specs if sp[1] not in ckpt]
    if pending:
        workers = max(1, min(len(pending), os.cpu_count() or 2))
        with ProcessPoolExecutor(max_workers=workers) as pool:
            futs = {pool.submit(_eval_bare_n_worker, sp): sp for sp in pending}
            while futs:
                done, _ = wait(futs.keys(), return_when=FIRST_COMPLETED)
                for f in done:
                    futs.pop(f)
                    s_lbl, row_d = f.result()
                    ckpt[s_lbl] = row_d
                    ckpt_path.write_text(json.dumps(ckpt, indent=2), encoding="utf-8")
                    print(
                        f"[Bare-N {row_d['bits_requested']}b {s_lbl}] success={row_d['success']} "
                        f"stage={row_d['winning_stage']} ({row_d['elapsed_ms']} ms)",
                        flush=True,
                    )

    bare_n_rows = [ckpt[sp[1]] for sp in bare_specs]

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
        "round": 86,
        "weapon_id": "CXVII",
        "weapon_number": 117,
        "monograph_number": 172,
        "constants": {"WHEEL_223092870": WHEEL_223092870},
        "law_cxvii_1_primorial_dickson42_210_and_heptagonal_rescue": law1_d,
        "law_cxvii_2_hybrid_ntt_dag_2lp_and_wide_window_rescue": law2_d,
        "law_cxvii_4_slab_coset_shear_frustum_ifp": law4_d,
        "law_cxvii_5_cross_domain_laws": law5_d,
        "guarded_bare_n_benchmarks": bare_n_rows,
        "guarded_256b_negative_controls": neg_ctrl_rows,
        "total_study_elapsed_s": round(time.perf_counter() - t_start, 3),
    }

    out_path.write_text(json.dumps(payload, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    if ckpt_path.exists():
        ckpt_path.unlink()
    if laws_ckpt_path.exists():
        laws_ckpt_path.unlink()
    print(f"=== Wrote {out_path} in {payload['total_study_elapsed_s']}s ===", flush=True)


if __name__ == "__main__":
    main()
