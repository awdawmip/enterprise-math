# POWER R86–R87 progress and mathematical scope

Observed source: `awdawmip/power@30e30ac81bad6472d4cbf463bbe8813327845d57`, committed 2026-11-30 04:54:06 UTC (12:54:06 Asia/Hong_Kong). Previous comparison: R85 `2937bc216e6ade1645d9581d783b8b1e51587604`.

This is a source-level scientific review plus a focused exact replay of the new Veronese function. The published benchmark JSON was inspected; the full factorization benchmark and whole-repository test suite were not rerun here.

## 1. Findings that change the next research step

1. POWER has advanced from R85 to R87. The strongest new structured result is the use of exact dual ramified-beta and cross-pendant congruences. Its saved samples include k=5, 128-bit cofactors and k=4, 124-bit cofactors, both reporting one candidate before finding the factors.
2. R87 adds an arbitrary-variable Veronese routine, but retains the insufficient-degree-to-positive-dimension inference. For three or more variables and quadratic input its default degree is now 4. Our already-proved family remains a counterexample, including its four-variable extension.
3. R87's saved bare-N results add three 182-bit successes. Its 192-bit success is the same R84 seed and an existing Stage-1 split; this is not evidence that D210 or the new 2LP pass moved the bare-N bit-width frontier.
4. In the examined R86/R87 modules and monographs there is no implementation of our explicit original-generator quotient certificates or the mod-4 12/32 exact set. R81/R82 helper source blobs are unchanged at this pin.

## 2. Exact current-function replay: the gap persists in four variables

Let I=(x^2-x, xz-y^2, yz-1). The previous published proof gives

    Q[x,y,z]/I = Q[z]/(z^3-1), x=1, y=z^2.

For J=I+(w), the four-variable quotient is the same three-dimensional algebra. It has one integer point (1,1,1,0), and three complex points. Adding w does not create a positive-dimensional component.

`repro_r87_degree_cutoff.py` executes the exact original R87 AST definitions, using the original unchanged helpers and independently checks zero-dimensionality with SymPy Groebner bases. All six focused assertions pass:

| Variables | Requested degree | Actual degree | Original R87 mode | Integer roots returned |
|---|---:|---:|---|---|
| 3 | default | 4 | POSITIVE_DIMENSIONAL_UNCLOSED | none |
| 3 | 6 | 6 | POSITIVE_DIMENSIONAL_UNCLOSED | none |
| 3 | 7 | 7 | SATURATED_GENERAL_STICKELBERGER | (1,1,1) |
| 4 | default | 4 | POSITIVE_DIMENSIONAL_UNCLOSED | none |
| 4 | 6 | 6 | POSITIVE_DIMENSIONAL_UNCLOSED | none |
| 4 | 7 | 7 | SATURATED_GENERAL_STICKELBERGER | (1,1,1,0) |

The false outputs include `has_positive_dim_component=True`. This is a failure of the dimension classification and default root recovery, not a refutation of the separately reported simplex or fat-infinity examples. Relevant original implementation: new general solver, lines 2177–2440; default degree at 2228–2232; unclosed classification at 2307–2311. Original R87 module blob: `f5924da0c168b0e658500a91ee748566a49904e9`.

The current degree-7 certificate from the prior return therefore remains directly useful. The next interface should distinguish an unclosed truncation from a proved positive-dimensional ideal and certify a discovered quotient against the original generators.

## 3. What the 4D 256-bit experiment actually supplies

The R87 JSON reports five recovered simplex vertices, one removed fat-infinity ghost, 20 generator mixings with no mismatches, 12 affine coordinate transformations with no mismatches, and 6/6 successful structured 256-bit factorizations.

The 256-bit experiment is specifically structured: the generator uses p and q to construct ten quadratic congruences, each satisfied modulo p by a planted small four-variable root, while masking the constant modulo q. The solver receives N, those ten congruences, bounds (4096,4096,4096,4096), and p_min=2^126. It then performs exact Bareiss LLL, selects rows with weighted l1 norm below p_min, calls the general Veronese solver with D=4, and checks gcd witnesses. These are meaningful supplied-relation recovery cases. They are distinct from the bare-N experiment whose solver receives only N and the budget tier.

See original solver lines 2440–2495 and sample construction 2661–2702 in the R87 source. No general guarantee for all 4D quadratic ideals follows from these finite tests; the preceding exact counterexample demonstrates the remaining boundary.

## 4. Structured frustum mathematics and the single-candidate claim

For alpha_j p_{j+1}=beta_j p_1+gamma_j and N_i=p_i q_i, two new exact congruences are useful:

* If B divides beta_j and is coprime to alpha_j N_1 N_{j+1} gamma_j and the existing wheel, then q_{j+1}=alpha_j N_{j+1} gamma_j^{-1} modulo B.
* If p_1 is already fixed modulo M, with M coprime to alpha_j N_1 N_{j+1}, the relation fixes p_{j+1} and then q_{j+1} modulo M. A nonunit forced p_{j+1} is contradictory because N_{j+1} is a unit modulo M.

These are genuine algebraic consequences of the supplied star relations. The implementation combines coprime moduli and inserts the resulting cofactor residues into the lattice coordinates. They do not require new residue branches. The quantitative shrinkage depends on the alpha/beta coefficient factors and the actual instance.

Saved R87 sample results:

| Sample | Prior count reported | R87 count reported | R87 success |
|---|---:|---:|---|
| k=5, q=128 bits | R85 171400 | 1 | yes, 422.67 ms |
| k=5, q=127 bits | no R85 result saved in this JSON | 1 | yes |
| k=4, q=120 bits | R85 109 | 1 | yes |
| k=4, q=124 bits | none | 1 | yes |

Count semantics remain narrower than the monograph's phrase "exact singleton polytope": the DFS adds an entire final pivot interval length to `tot_poly_pts` (line 1920), stops as soon as a factorization is found (lines 1938–1940, 1973–1977), and returns `certified_polytope_exhausted=True` unconditionally on success (lines 1978–1998). Therefore count=1 establishes one counted candidate on the visited path before success; it does not, by itself, prove the entire feasible set is a singleton or that all other wheel branches were exhausted. Factor-product witnesses are a separate positive result.

The k=5 and k=4 entries are structured multi-modulus instances, not independent single bare-N 256-bit successes.

## 5. Bare-N evidence and success attribution

R86 added a successful 184-bit record `r86-unit-184-0`, standard pipeline, 150.28 seconds, winning `S4_CXVII_SUY_14_D10:PKT_HNTTBLS3`. Its 192-bit success was already the R84 seed `r84-bench-192-0`.

R87 saved records:

| Bits / seed | Mode | Outcome | Winning stage / time |
|---|---|---|---|
| 182 / r86-unit-182-0 | standard pipeline | solved | G12_K4 Stage-1 odd gcd / 101.94 s |
| 182 / r86-unit-182-1 | standard pipeline | solved | B12_R11 D10 NTT-BLS packet / 285.91 s |
| 182 / r86-unit-182-2 | standard pipeline | solved | B12_R8 flat D12 gcd / 204.27 s |
| 184 / r84-bench-184-0 | heavy pipeline | exhausted | 555.89 s |
| 188 / r86-bench-188-0 | standard pipeline | exhausted | 209.56 s |
| 192 / r84-bench-192-0 | heavy direct solver | solved | K97:BATCH_SW_2ADIC_SPLIT / 30.41 s |
| 192 / r84-bench-192-1 | heavy direct solver | exhausted | 282.23 s |
| 196 / r85-bench-196-0 | standard direct solver | exhausted | 227.33 s |
| 256 / five r86 controls | fast pipeline | 0/5 | 6.99–7.17 s each |

For the successful 192-bit record the raw JSON has all D210/D42/D30/D12/D10 trajectory counters equal to zero, zero packets, zero 2LP curves, and twelve Stage-1 curves. Hence it does not attribute that success to the new D210 or wide 2LP stages. Budgets, sample sets and pipeline/direct modes differ; an aggregate success rate would be misleading.

The benchmark worker passes only `gs.n` and `budget_tier` to the bare-N solver; known p/q are used for generation, metrics and the final equality check. The benchmark checkpoint cache is keyed by seed label and carries no code-revision binding. Thus the JSON is a preserved experimental report; its final write timestamp does not prove every row was freshly executed on the final commit. This is a provenance limitation, not evidence that rows were fabricated.

The study script also writes a filename beginning `round86_cascade...` while the tracked R87 JSON is `round87_cascade...`; rerunning it as saved does not overwrite the advertised tracked JSON. The total study elapsed time can exclude previously cached benchmark rows.

## 6. Other mathematical scope worth tightening

Monic equal-degree chunking has an elementary valid ring identity: if both G and M are monic of degree d, the remainder of G modulo M is G-M. This can remove chunk-level divisions. The saved test reports 386 to 19 remainders and 1.45x time improvement on its specified window; it is an arithmetic implementation improvement, not a general factorization complexity bound.

The Dickson composition identities are exact polynomial identities and the reported prime-spectrum experiments are finite coverage counts. R86's purported non-CM elliptic obstruction is not established by its supplied test: lines 247–274 compare same-x points on curves with different b and then declare an obstruction. This rules out a certain curve-independent formula on those samples; it does not establish the stated impossibility for a fixed curve or the asserted necessity of a full degree-d finite-difference stencil. A sound infinite-order height argument would require explicit number-field and nontorsion-point hypotheses; finite-field/torsion scopes must be treated separately.

## 7. Exact sources and reproducibility

* [R87 monograph](https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/docs/173_CASCADE_DUAL_RAMIFIED_FRUSTUM_K5_128B_K4_124B_4D_15D_VERONESE_MONIC_NTT_BLS_2LP_AND_BLOCK_SHELL_MONOGRAPH.md)
* [R87 implementation](https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/src/power/weapons/cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py)
* [R87 raw study JSON](https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/docs/round87_cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210_study.json)
* [R87 study script](https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/scripts/study_round87_cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py)
* [R86 implementation](https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/src/power/weapons/dickson42_210_ntt_dag_2lp_slab_coset_frustum_and_r904.py)
* [R86 raw study JSON](https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/docs/round86_dickson42_210_ntt_dag_2lp_slab_coset_frustum_and_r904_study.json)

Local replay: `python repro_r87_degree_cutoff.py`, with the selected source tree and `original_power_solver.py` supplied in this directory. Result: `r87_degree_cutoff_result.json`. Exact connector contents are also retained in `source_bundle.json` for transport/recovery. The old helper module's R85 pin identifies when it was first audited; its two required Git blobs were freshly read at the R87 commit and are unchanged.

This report is a local source review and reproducible computation, not a canonical independent Driver Review or research acceptance.
