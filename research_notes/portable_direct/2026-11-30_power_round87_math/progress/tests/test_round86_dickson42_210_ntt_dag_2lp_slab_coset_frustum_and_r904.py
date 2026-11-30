"""Unit & mathematical verification tests for Round 86 (`Weapon CXVII` — 117th Weapon / `Monograph 172`)."""

from __future__ import annotations

from collections import Counter

import power
import power.weapons as pw
from power import (
    WHEEL_223092870,
    Dickson42Primorial210NttDag2LpSlabCosetFrustumEngine,
    EnterpriseFactorArsenal,
    PipelineInput,
    UnifiedAlgebraicPipeline,
    audit_hybrid_ntt_dag_2lp_and_wide_window_rescue,
    audit_primorial_dickson42_210_tower_and_heptagonal_rescue,
    audit_round86_r904_r284ma_prefix1195_ec49_r355_laws,
    audit_slab_coset_shear_frustum_k5_128b_and_k4_120b,
    generate_guarded_sha512_semiprime,
)
from power.weapons.bareiss_frustum_10d_veronese_kantorovich_zeta8_and_r856 import (
    _generate_guarded_star_ifp_instance,
)


def test_exports_and_enterprise_factor_arsenal_cxvii_registration() -> None:
    expected = (
        "WHEEL_223092870",
        "PrimorialDicksonSpectrumRow",
        "PrimorialDicksonHeptagonalReport",
        "HybridNttDag2LpAuditReport",
        "PrimorialDickson42NttDagBareNResult",
        "SlabCosetShearFrustumResult",
        "SlabCosetShearFrustumAuditReport",
        "Round86TransversalJetsRegridCutFlowReport",
        "Dickson42Primorial210NttDag2LpSlabCosetFrustumEngine",
        "dickson210_semigroup_tower_eval",
        "lucas_v_trace_mod",
        "audit_primorial_dickson42_210_tower_and_heptagonal_rescue",
        "hybrid_ntt_dag_pushdown_9channel_2lp_scan",
        "audit_hybrid_ntt_dag_2lp_and_wide_window_rescue",
        "primorial_dickson42_ntt_dag2lp_all8_bare_n_factor",
        "slab_coset_shear_mobius_frustum_ifp",
        "audit_slab_coset_shear_frustum_k5_128b_and_k4_120b",
        "audit_round86_r904_r284ma_prefix1195_ec49_r355_laws",
    )
    for sym in expected:
        assert hasattr(power, sym), f"Missing {sym} on `power`"
        assert hasattr(pw, sym), f"Missing {sym} on `power.weapons`"

    assert WHEEL_223092870 == 223_092_870
    assert [k for k, c in Counter(power.__all__).items() if c > 1] == []
    assert [k for k, c in Counter(pw.__all__).items() if c > 1] == []

    assert Dickson42Primorial210NttDag2LpSlabCosetFrustumEngine.WEAPON_ID == "CXVII"
    assert Dickson42Primorial210NttDag2LpSlabCosetFrustumEngine.WEAPON_NUMBER == 117
    assert Dickson42Primorial210NttDag2LpSlabCosetFrustumEngine.ROUND == 86
    assert (
        EnterpriseFactorArsenal.PrimorialDickson42And210HeptagonalTorus
        is Dickson42Primorial210NttDag2LpSlabCosetFrustumEngine
    )
    assert (
        EnterpriseFactorArsenal.HybridNttBls4AtomDagWide2Lp
        is Dickson42Primorial210NttDag2LpSlabCosetFrustumEngine
    )
    assert (
        EnterpriseFactorArsenal.PrimorialDickson42All8Wide2LpBareN
        is Dickson42Primorial210NttDag2LpSlabCosetFrustumEngine
    )
    assert (
        EnterpriseFactorArsenal.SlabCosetShearMobiusFrustumIfp
        is Dickson42Primorial210NttDag2LpSlabCosetFrustumEngine
    )
    assert (
        EnterpriseFactorArsenal.R904R284MaPrefix1195Ec49R355Laws
        is Dickson42Primorial210NttDag2LpSlabCosetFrustumEngine
    )


def test_law_cxvii_1_primorial_dickson42_210_tower_and_heptagonal_rescue() -> None:
    rep1 = audit_primorial_dickson42_210_tower_and_heptagonal_rescue()
    assert rep1.tower_210_semigroup_mismatches == 0
    assert rep1.torus_vs_elliptic_obstruction_checks == 24
    assert rep1.elliptic_non_cm_polynomial_obstruction_verified is True
    for row in rep1.spectrum_rows:
        assert row.sub_b2_primes_captured == row.sub_b2_primes_tested
    assert rep1.cxvii_d42_am1_super_6x_hits == 2477
    assert rep1.cxvii_d210_am1_super_6x_hits == 3757
    assert rep1.d210_over_r83_d6_gain_ratio >= 2.75
    assert rep1.d210_over_r85_d30_gain_ratio >= 1.40
    assert rep1.cxvii_hetero_d30_d42_hits > rep1.r85_dual_d30_pm1_hits
    assert rep1.cxvii_hetero_d30_d42_expansion_pct >= 218.0
    assert rep1.cxvii_dual_d210_pm1_hits == 5294
    assert rep1.cxvii_dual_d210_pm1_expansion_pct >= 267.0
    assert rep1.causal_heptagonal_semiprime_trials == 3
    assert rep1.r81_linear_heptagonal_hits == 0
    assert rep1.r82_monomial_k6_heptagonal_hits == 0
    assert rep1.r83_dickson_d6_heptagonal_hits == 0
    assert rep1.r84_dickson_d12_heptagonal_hits == 0
    assert rep1.r85_dickson_d30_heptagonal_hits == 0
    assert rep1.cxvii_dickson_d42_heptagonal_hits == 3


def test_laws_cxvii_2_and_3_hybrid_ntt_dag_2lp_and_stage4_routing() -> None:
    rep2 = audit_hybrid_ntt_dag_2lp_and_wide_window_rescue()
    assert rep2.equivalence_checks_vs_r78_dag == 5
    assert rep2.equivalence_mismatches_vs_r78_dag == 0
    assert rep2.wide_window_speedup_ratio >= 1.35
    assert rep2.wide_area_expansion_over_r85_ratio >= 6.40
    assert rep2.causal_wide_gap_2lp_trials == 3
    assert rep2.r85_narrow_660_2lp_hits == 0
    assert rep2.cxvii_wide_1980_2lp_hits == 3

    pipe = UnifiedAlgebraicPipeline()
    gs184 = generate_guarded_sha512_semiprime(184, "r86-unit-184-0")
    cert184 = pipe.factor(PipelineInput(n=gs184.n, budget_tier="standard"))
    assert cert184.success is True and cert184.verified is True
    assert set(cert184.prime_factors) == {gs184.p, gs184.q}
    assert "CXVII" in cert184.winning_stage

    gs256 = generate_guarded_sha512_semiprime(256, "r86-unit-256-ctrl")
    cert256 = pipe.factor(PipelineInput(n=gs256.n, budget_tier="fast"))
    assert cert256.success is False


def test_law_cxvii_4_slab_coset_shear_frustum_k5_128b_k4_120b_and_stage1d() -> None:
    rep4 = audit_slab_coset_shear_frustum_k5_128b_and_k4_120b()
    assert rep4.k5_128b_trials == 3
    assert rep4.k5_128b_r85_default_hits == 0
    assert rep4.k5_128b_cxvii_hits == 3
    assert max(rep4.k5_128b_polytope_pts_per_seed) <= 10
    assert max(rep4.k5_128b_lll_calls_per_seed) <= 8
    assert rep4.k4_120b_solved is True
    assert rep4.k4_120b_polytope_pts <= 3
    assert rep4.k4_120b_lll_calls <= 8
    assert rep4.unsatisfiable_certified_exhaustions == 2

    mods, als, bes, gms, pqs = _generate_guarded_star_ifp_instance(5, 128, "r86-frust-k5-128-0")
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
                "slab_coset_shear_frustum": True,
            },
        )
    )
    assert cert.success is True and cert.verified is True
    assert set(cert.prime_factors) == set(pqs[0])
    assert "S1D_CXVII_" in cert.winning_stage


def test_law_cxvii_5_r904_r284ma_prefix1195_ec49_r355_laws() -> None:
    rep5 = audit_round86_r904_r284ma_prefix1195_ec49_r355_laws()
    assert rep5.r904_levels_folded == 61
    assert rep5.r904_classes_total == 26
    assert rep5.r904_disjoint_triples_and_pairs == (9, 17)
    assert rep5.r904_k4_clique_count == 0
    assert rep5.r284ma_short_tail_positivity_checks == 12
    assert rep5.r284ma_exceptional_prime_cap_violations == 0
    assert rep5.r284ma_padic_jet_decay_verified is True
    assert rep5.prefix1195_two_order_lattice_points == 51
    assert rep5.prefix1195_primitive_relations == 48
    assert rep5.prefix1195_order_mismatches == 0
    assert rep5.prefix1195_regridded_all_excluded is True
    assert rep5.ec49_cut_flow_models_checked == 24
    assert rep5.ec49_mu_nu_duality_mismatches == 0
    assert rep5.x6_r355_depth_monotonicity_mismatches == 0
    assert rep5.x6_r355_antichain_dominated_removed > 0
