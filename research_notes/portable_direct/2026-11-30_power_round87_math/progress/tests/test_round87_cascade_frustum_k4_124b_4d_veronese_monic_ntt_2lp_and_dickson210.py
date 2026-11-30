r"""Unit & mathematical verification tests for Round 87 (`Weapon CXVIII` — 118th Weapon / `Monograph 173`)."""

from __future__ import annotations

from collections import Counter

import power
import power.weapons as pw
from power import (
    CascadeFrustumK4124b4dVeroneseMonicNtt2LpEngine,
    EnterpriseFactorArsenal,
    PipelineInput,
    UnifiedAlgebraicPipeline,
    audit_4d_15d_saturated_veronese_and_sl5,
    audit_cascade_dual_ramified_frustum_k5_128b_and_k4,
    audit_monic_chunk_ntt_bls_dag_2lp_vs_r81,
    audit_primorial_dickson210_companion_and_rescue,
    audit_round87_r902_ec49_r284ma_block_shell_bernstein_laws,
    generate_guarded_sha512_semiprime,
)
from power.weapons.bareiss_frustum_10d_veronese_kantorovich_zeta8_and_r856 import (
    _generate_guarded_star_ifp_instance,
)


def test_exports_and_enterprise_factor_arsenal_cxviii_registration() -> None:
    expected = (
        "WHEEL_6469693230",
        "PrimorialCompanionDicksonRow",
        "PrimorialDickson210Report",
        "MonicChunkNttBlsDag2LpAuditReport",
        "Dickson210MonicNtt2LpBareNResult",
        "CascadeDualRamifiedFrustumResult",
        "CascadeDualRamifiedFrustumAuditReport",
        "Quadrivariate4dVeroneseAuditReport",
        "Round87BlockShellBernsteinCutFlowReport",
        "CascadeFrustumK4124b4dVeroneseMonicNtt2LpEngine",
        "dickson_first_kind_mod",
        "audit_primorial_dickson210_companion_and_rescue",
        "monic_chunk_ntt_bls_dag_9channel_2lp_scan",
        "audit_monic_chunk_ntt_bls_dag_2lp_vs_r81",
        "dickson210_monic_ntt_2lp_all8_bare_n_factor",
        "cascade_dual_ramified_mobius_frustum_ifp",
        "audit_cascade_dual_ramified_frustum_k5_128b_and_k4",
        "graded_general_monomials",
        "solve_general_saturated_veronese_scheme",
        "quadrivariate_15d_etale_veronese_semiprime_factor",
        "audit_4d_15d_saturated_veronese_and_sl5",
        "audit_round87_r902_ec49_r284ma_block_shell_bernstein_laws",
    )
    for sym in expected:
        assert hasattr(power, sym), f"Missing {sym} on `power`"
        assert hasattr(pw, sym), f"Missing {sym} on `power.weapons`"

    assert [k for k, c in Counter(power.__all__).items() if c > 1] == []
    assert [k for k, c in Counter(pw.__all__).items() if c > 1] == []

    assert CascadeFrustumK4124b4dVeroneseMonicNtt2LpEngine.WEAPON_ID == "CXVIII"
    assert CascadeFrustumK4124b4dVeroneseMonicNtt2LpEngine.WEAPON_NUMBER == 118
    assert CascadeFrustumK4124b4dVeroneseMonicNtt2LpEngine.ROUND == 87
    assert CascadeFrustumK4124b4dVeroneseMonicNtt2LpEngine.MONOGRAPH == 173
    assert (
        EnterpriseFactorArsenal.PrimorialDickson210HeptagonalTorus
        is CascadeFrustumK4124b4dVeroneseMonicNtt2LpEngine
    )
    assert (
        EnterpriseFactorArsenal.HybridNttBlsDag2LpAll8BareN
        is CascadeFrustumK4124b4dVeroneseMonicNtt2LpEngine
    )
    assert (
        EnterpriseFactorArsenal.CascadeDualRamifiedFrustumK5128b
        is CascadeFrustumK4124b4dVeroneseMonicNtt2LpEngine
    )
    assert (
        EnterpriseFactorArsenal.Quadrivariate15dSaturatedVeronese
        is CascadeFrustumK4124b4dVeroneseMonicNtt2LpEngine
    )
    assert (
        EnterpriseFactorArsenal.R904Ec49CutFlowR284MaBlockShellLaws
        is CascadeFrustumK4124b4dVeroneseMonicNtt2LpEngine
    )


def test_law_cxviii_1_primorial_dickson210_heptagonal_torus_and_rescue() -> None:
    rep1 = audit_primorial_dickson210_companion_and_rescue()
    assert rep1.companion_matrix_mismatches == 0
    assert rep1.four_way_ritt_semigroup_mismatches == 0
    for row in rep1.spectrum_rows:
        assert row.sub_b2_primes_captured == row.sub_b2_primes_tested
    assert rep1.cxviii_d210_am1_super_6x_hits > rep1.cxviii_d84_doubly_even_super_6x_hits
    assert rep1.cxviii_d84_doubly_even_super_6x_hits > rep1.cxviii_d105_odd_super_6x_hits
    assert rep1.cxviii_d210_ap1_super_6x_hits > rep1.r85_d30_super_6x_hits
    assert rep1.cxviii_d210_heptagonal7_hits >= 1950
    assert rep1.d210_over_r85_d30_gain_ratio >= 1.40
    assert rep1.d210_over_r83_d6_gain_ratio >= 2.70
    assert rep1.dual_d210_pm1_expansion_pct >= 260.0
    assert rep1.triple_d210_union_expansion_pct >= 300.0
    assert rep1.causal_heptagonal_semiprime_trials == 3
    assert rep1.r81_linear_heptagonal_hits == 0
    assert rep1.r82_monomial_k6_heptagonal_hits == 0
    assert rep1.r83_dickson_d6_heptagonal_hits == 0
    assert rep1.r84_dickson_d12_heptagonal_hits == 0
    assert rep1.r85_dickson_d30_heptagonal_hits == 0
    assert rep1.cxviii_dickson_d42_heptagonal_hits == 3
    assert rep1.cxviii_dickson_d210_heptagonal_hits == 3


def test_law_cxviii_2_ntt_bls_dag_2lp_and_pipeline_stage4_182b() -> None:
    rep2 = audit_monic_chunk_ntt_bls_dag_2lp_vs_r81()
    assert rep2.refutation_and_hit_trials == 6
    assert rep2.mismatches_vs_r81_dag == 0
    assert rep2.simultaneous_collision_split_verified is True
    assert rep2.cxviii_ntt_bls_dag_wide_rems <= 25
    assert rep2.r81_dag_wide_rems >= 350
    assert rep2.wide_window_speedup_ratio >= 1.25

    pipe = UnifiedAlgebraicPipeline()
    gs182 = generate_guarded_sha512_semiprime(182, "r86-unit-182-0")
    cert182 = pipe.factor(PipelineInput(n=gs182.n, budget_tier="standard"))
    assert cert182.success is True and cert182.verified is True
    assert set(cert182.prime_factors) == {gs182.p, gs182.q}
    assert "CXVIII" in cert182.winning_stage

    gs256 = generate_guarded_sha512_semiprime(256, "r86-unit-256-ctrl")
    cert256 = pipe.factor(PipelineInput(n=gs256.n, budget_tier="fast"))
    assert cert256.success is False


def test_law_cxviii_3_cascade_dual_ramified_frustum_k5_128b_and_stage1d() -> None:
    rep3 = audit_cascade_dual_ramified_frustum_k5_128b_and_k4()
    assert rep3.k5_128b_cxviii_solved is True
    assert rep3.k5_128b_cxviii_pts == 1
    assert rep3.k5_128b_point_reduction_ratio >= 100_000.0
    assert rep3.k5_128b_column_deflation_product >= 10**12
    assert rep3.k5_127b_cxviii_solved is True
    assert rep3.k5_127b_cxviii_pts == 1
    assert rep3.k4_120b_r85_pts >= 50
    assert rep3.k4_120b_cxviii_solved is True
    assert rep3.k4_120b_cxviii_pts == 1
    assert rep3.k4_124b_cxviii_solved is True
    assert rep3.k4_124b_cxviii_pts == 1
    assert rep3.unsatisfiable_certified_exhaustions == 2

    mods, als, bes, gms, pqs = _generate_guarded_star_ifp_instance(5, 128, "r86-proto-k5-128")
    pipe = UnifiedAlgebraicPipeline()
    cert = pipe.factor(
        PipelineInput(
            n=mods[0],
            budget_tier="standard",
            affine_ifp_hint={
                "pendant_moduli": mods[1:],
                "alphas": als,
                "betas": bes,
                "gammas": gms,
                "q_bit_bound": 128,
                "cascade_dual_ramified_frustum": True,
            },
        )
    )
    assert cert.success is True and cert.verified is True
    assert set(cert.prime_factors) == set(pqs[0])
    assert "S1D_CXVIII_" in cert.winning_stage


def test_laws_cxviii_4_and_5_4d_15d_veronese_and_20261130_laws() -> None:
    rep4 = audit_4d_15d_saturated_veronese_and_sl5()
    assert rep4.monomial_15d_70d_126d_counts == (15, 70, 126)
    assert rep4.non_ci_4d_simplex_roots_found == 5
    assert rep4.fat_infinity_4d_ghosts_pruned >= 1
    assert rep4.fat_infinity_4d_stickelberger_closed is True
    assert rep4.sl6_generator_transforms_checked == 20
    assert rep4.sl6_generator_mismatches == 0
    assert rep4.affine_sl5_coord_transforms_checked == 12
    assert rep4.affine_sl5_coord_mismatches == 0
    assert rep4.guarded_4d_256b_semiprime_trials == 6
    assert rep4.guarded_4d_256b_semiprime_successes == 6

    rep5 = audit_round87_r902_ec49_r284ma_block_shell_bernstein_laws()
    assert rep5.r902_affine_line_obstruction_min_colors == 33
    assert rep5.r904_nonaffine_61_level_26_class_verified is True
    assert rep5.r904_nine_triples_plus_17_pairs_sum == 61
    assert rep5.ec49_cut_flow_cases_checked == 24
    assert rep5.ec49_mu_nu_queries_checked == 144
    assert rep5.ec49_cut_flow_dp_mismatches == 0
    assert rep5.r284ma_short_tail_fh_positive_checks >= 60
    assert rep5.r284ma_short_tail_fh_violations == 0
    assert rep5.r284ma_padic_jet_mod_p1_p2_p3_decay_verified is True
    assert rep5.prefix1195_moment_nesting_rows_verified == 15
    assert rep5.prefix1195_primitive_relations_excluded == 46
    assert rep5.block_shell_q6_k55_cost_w == 216
    assert rep5.block_shell_q6_tree_cost == 220
    assert rep5.block_shell_rank_unrank_bijection_checks == 3381
    assert rep5.ccf_bernstein_observer_rank_mismatches == 0
