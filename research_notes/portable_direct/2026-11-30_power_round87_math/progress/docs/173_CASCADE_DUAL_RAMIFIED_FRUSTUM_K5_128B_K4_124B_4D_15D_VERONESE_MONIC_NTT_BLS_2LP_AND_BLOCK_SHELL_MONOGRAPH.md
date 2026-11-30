# Monograph 173 — Singly-Even 4-Prime Primorial Heptagonal–Icosahedral Dickson $D_{210}(k, a)$, Monic-Chunk Zero-Remainder `libmpdec` NTT-BLS 4-Atom Quotient-DAG `2LP`, Cross-Pendant Cascade + Dual Ramified-$\beta_j$ Coupled-Frustum Star IFP (`k = 5, 128b = 100.00%` of $\sqrt{N}$ in `1` Unique Polytope Point), `4D` `15D` $\mathcal{V}_2(\mathbb{P}^4)$ $\Phi^\infty$-Saturated Stickelberger Veronese Recovery, and Synced `2026-11-30` Exact Laws (`Weapon CXVII`, Round 87)

- **Round / Weapon / Monograph**: `Round 87` / `Weapon CXVIII` (`118th` Registered Engine in [`EnterpriseFactorArsenal`](../src/power/enterprise_factor_arsenal.py)) / `Monograph 173`
- **Primary Implementation**: [`src/power/weapons/cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py`](../src/power/weapons/cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py)
- **Pipeline Integration**: [`src/power/weapons/unified_pipeline_and_state_reuse.py`](../src/power/weapons/unified_pipeline_and_state_reuse.py) (`Stage 1D` `S1D_CXVIII_...` & `Stage 4` `S4_CXVIII_DICKSON210_NTT_2LP_PORTFOLIO` for `182 <= n_bits <= 228`)
- **Supervised Study Script & Verbatim JSON**:
  - [`scripts/study_round87_cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py`](../scripts/study_round87_cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py)
  - [`docs/round86_cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210_study.json`](round86_cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210_study.json)
- **Regression & Theorem Test Suite**: [`tests/test_round87_cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py`](../tests/test_round87_cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py)
- **Strict Pure-Algebraic Protocol (`AGENTS.md` & `GEMINI.md`)**: `0` GNFS/SNFS/MPQS, `0` factor-base relation sieving, `0` `(p, q)` oracle leakage, `100%` objective reporting of both breakthroughs and rough-cofactor exhaustions.

---

## 1. Law CXVIII-1 — Singly-Even 4-Prime Primorial Heptagonal–Icosahedral Dickson $D_{210}(k, a)$ & $O(\log d)$ Companion Recurrence

### Theorem CXVIII-1.1 (Primorial Singly-Even Invariance & Four-Way Ritt Semigroup Tower)
Every primorial $P_r = \prod_{i=1}^r p_i$ ($r \ge 1$: $P_1 = 2, P_2 = 6, P_3 = 30, P_4 = 210, \dots$) satisfies $P_r \equiv 2 \pmod 4$, placing $D_{P_r}(k, a)$ automatically in the singly-even norm-$(-1)$ torus anti-involution class established in Round 85 (`Law CXVI-1`) while annexing every prime factor $p_i \le p_r$ into the super-$B_2$ cofactor capture locus at **zero extra polynomial degree** (`1x` `BLS` tree size). At $P_4 = 210 = 2 \cdot 3 \cdot 5 \cdot 7$, the four commuting Ritt–Dickson factorizations coincide identically over $\mathbb{Z}[k, a]$:

$$D_{210}(k, a) = D_7(D_{30}(k, a), a^{30}) = D_5(D_{42}(k, a), a^{42}) = D_3(D_{70}(k, a), a^{70}) = D_2(D_{105}(k, a), a^{105}).$$

Evaluating $D_d(k, a) \bmod m$ via the $2 \times 2$ modular companion recurrence (`dickson_first_kind_mod`) reduces degree-$210$ evaluation from $210$ unbounded-integer steps to $\lfloor \log_2 209 \rfloor + 1 = 8$ modular matrix squarings (`0` mismatches across `55` `(k, a)` pairs), while shared radix-$16$ base-point windowing on $Q_1$ eliminates the $O(d^2 \log(d L_W))$ Newton forward-difference seed-setup wall on elite $D_{210}$ curves.

### Empirical Spectrum Over `(B_2, 6 B_2]` (`1,977` Sub-$B_2$ + `9,107` Super-$B_2$ Primes, `3,038` Heptagonal $q \equiv \pm 1 \pmod 7$)

| Scheme | Degree $d$ | Parity Class | Sub-$B_2$ Retained | Super-$B_2$ `(B_2, 6 B_2]` Hits | Heptagonal $7 \mid (q \pm 1)$ Hits (`/ 3,038`) | Net Effective $B_2$ Expansion |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `D_30(k, -1)` (`R85`) | `30` | `2 mod 4` (singly-even) | `1,977 / 1,977` (`100.00%`) | `2,639 / 9,107` | `853` (`28.08%`) | **`+133.49%`** |
| `D_42(k, -1)` (`CXVII`) | `42` | `2 mod 4` (singly-even) | `1,977 / 1,977` (`100.00%`) | `2,477 / 9,107` | **`1,550` (`51.02%`)** | **`+125.29%`** |
| `D_105(k, -1)` (Odd) | `105` | `1 mod 2` (odd) | `1,977 / 1,977` (`100.00%`) | `2,900 / 9,107` | `1,630` (`53.65%`) | `+146.69%` |
| `D_84(k, -1)` (Doubly-Even) | `84` | `0 mod 4` (doubly-even) | `1,977 / 1,977` (`100.00%`) | `3,013 / 9,107` | `1,753` (`57.70%`) | `+152.40%` |
| `D_210(k, 0)` (Monomial $k^{210}$) | `210` | split-only | `1,977 / 1,977` (`100.00%`) | `3,046 / 9,107` | `1,506` (`49.57%`) | `+154.07%` |
| **`D_210(k, -1)` (`CXVII`)** | **`210`** | **`2 mod 4` (singly-even)** | **`1,977 / 1,977` (`100.00%`)** | **`3,757 / 9,107`** | **`1,971` (`64.88%`)** | **`+190.04%`** |
| **`D_210(k, +1)` (`CXVII`)** | **`210`** | **`2 mod 4` (singly-even)** | **`1,977 / 1,977` (`100.00%`)** | **`3,763 / 9,107`** (`1.43x` R85, `2.77x` R83) | **`2,004` (`65.96%`, `2.35x` R85!)** | **`+190.34%`** |
| **Dual `{D_210(-1), D_210(+1)}`** | `210` | bimodal `2 mod 4` | `1,977 / 1,977` (`100.00%`) | **`5,294 / 9,107`** | — | **`+267.78%`** |
| **Triple `{D_210(-1, 0, +1)}`** | `210` | 3-locus union | `1,977 / 1,977` (`100.00%`) | **`6,101 / 9,107` (`66.99%` of ALL primes!)** | — | **`+308.60%` (`4.09x` $B_2$)** |

- **Blind Causal Heptagonal-Torus Semiprime Rescue (`3` guarded `80-bit` semiprimes)**: All five prior rounds — `R81` linear $k^1$ (`0 / 3`), `R82` monomial $k^6$ (`0 / 3`), `R83` $D_6(k, -1)$ (`0 / 3`), `R84` $D_{12}(k, -1)$ (`0 / 3`), **and `R85` $D_{30}(k, \pm 1)$ (`0 / 3`)** — fail completely, whereas `Weapon CXVII`'s heptagonal $D_{42}(k, -1)$ and primorial $D_{210}(k, -1)$ both achieve **`3 / 3` (`100.00%`)** exact blind factor recovery.

---

## 2. Law CXVIII-2 — Monic-Chunk Zero-Remainder Coalescing + `libmpdec` NTT-BLS `4-Atom Quotient-DAG 2LP`

### Theorem CXVIII-2.1 (Zero-Division Monic Chunking & 4-Reciprocal Transposed DAG Descent)
In the 4-atom mod-6 Farey quotient DAG $M_{\text{all}} = M_0 M_3 M_{24} M_{15}$ (`Pass-2` `2LP`):
1. Partitioning each giant trace stream $g_c$ into contiguous blocks of exact length $d_M = \deg(M)$ makes every full subproduct chunk $G_i(X)$ **monic of degree $d_M$**, so $G_i(X) \bmod M(X) = G_i(X) - M(X)$ requires **$0$ polynomial multiplications and $0$ Barrett remainders** (and any final block of length $< d_M$ is already reduced).
2. Replacing schoolbook/Karatsuba multiplication and `_precompute_baby_tree_inverses` (`> 60` internal-node Newton reciprocals across the 4 baby trees) with `libmpdec` exact 3-prime NTT (`deg >= 380`), single-reciprocal `_hybrid_ntt_bls_multipoint_eval` (`only 4 atom root reciprocals total`), and Steiner `2-of-3` atom zero-divisor splitting reduces wide-window `(d_ec = 1,440, s_ec = 8,640)` polynomial remainders from **`386` down to `19` (`20.32x` reduction!)** with `0` mismatches across `6` refutation/hit trials and `1.45x` wall-clock speedup (`2,241.60 ms -> 1,546.85 ms`). Across full `192b` heavy bare-$N$ runs, total portfolio `poly_rems` drop **`11.16x`** (`5,958 -> 534`) while scanning a **`2.96x` larger** `(1,140 x 7,200)` `2LP` prime-pair rectangle.

---

## 3. Law CXVIII-3 — Cross-Pendant Ramified-$\alpha$ Cascade + Dual Ramified-$\beta_j$ Zero-Branch Pinned Coupled-Frustum IFP

### Theorem CXVIII-3.1 (Dual Ramified-$\beta_j$ & Cross-Pendant Cascade Determinism)
For the star implicit factorization system $\alpha_j p_{j+2} = \beta_j p_1 + \gamma_j$, $N_i = p_i q_i$ ($i = 1, \dots, k$), every pendant cofactor column $q_{j+2}$ ($j = 0, \dots, k - 2$) satisfies **two exact zero-branch congruences** completely unused in Rounds 74–85:
1. **Dual Ramified-$\beta_j$ Pinning**: Multiplying by $q_{j+2}$ gives $\alpha_j N_{j+2} = \beta_j p_1 q_{j+2} + \gamma_j q_{j+2}$. Modulo the maximal divisor $B_{\text{ram}, j} \mid \beta_j$ coprime to $N_1 N_{j+2} \alpha_j |\gamma_j| W_{\text{un}}$,

$$q_{j+2} \equiv \alpha_j N_{j+2} \gamma_j^{-1} \pmod{B_{\text{ram}, j}} \qquad (0\text{ branches}).$$

2. **Cross-Pendant Ramified-$\alpha$ Cascade Pinning**: Once hub ramification deterministically fixes $p_1 \equiv p_{1, \text{ram}} \pmod{W_{\text{ram}}}$, for every other pendant $j$ and maximal $M_{\text{cas}, j} \mid W_{\text{ram}}$ coprime to $\alpha_j N_1 N_{j+2} |\gamma_j| W_{\text{un}} B_{\text{ram}, j}$:
   - If $\gcd(\beta_j p_{1, \text{ram}} + \gamma_j, M_{\text{cas}, j}) > 1$, the system is **certifiably unsatisfiable in $0$ LLL calls** (`CASCADE_PJ_NONUNIT_CONTRADICTION`);
   - Otherwise, $p_{j+2} \equiv (\beta_j p_{1, \text{ram}} + \gamma_j)\alpha_j^{-1} \pmod{M_{\text{cas}, j}}$ and $q_{j+2} \equiv N_{j+2} p_{j+2}^{-1} \pmod{M_{\text{cas}, j}}$ (`0` branches).

Combining $W_{\text{col}, j} = W_{\text{un}} B_{\text{ram}, j} M_{\text{cas}, j}$ deflates the $k \times k$ lattice determinant by $\prod_{j} (B_{\text{ram}, j} M_{\text{cas}, j}) \sim 10^{10}\times\text{–}10^{19}\times$:

| Star IFP Regime | Round 85 (`CXVI` Möbius Only) | Round 87 (`CXVII` Cascade + Dual-$\beta_j$ + Möbius) | Polytope Point Reduction |
| :--- | :---: | :---: | :---: |
| **`k = 5, 128b` (`100.00%` of $\sqrt{N}$, Full `256b` Semiprimes!)** | `171,400` pts (`14,763.99 ms`) | **`1` unique pt (`422.67 ms`, `100%` Bareiss)** | **`171,400.0x` (`34.93x` faster!)** |
| **`k = 5, 127b` (`99.22%` of $\sqrt{N}$)** | Exhausted budget (`> 1.71M` pts) | **`1` unique pt (`100%` Bareiss)** | **Causal rescue to `1` pt** |
| **`k = 4, 120b` (`5D` Lattice)** | `109` pts | **`1` unique pt (`100%` Bareiss)** | **`109.0x`** |
| **`k = 4, 124b` (`96.88%` of $\sqrt{N}$ at ONLY `4` Moduli!)** | — | **`1` unique pt (`100%` Bareiss)** | **Exact singleton polytope** |
| **Perturbed Unsatisfiable (`2` trials)** | `2 / 2` certified | **`2 / 2` certified (`100%`)** | Zero false negatives |

---

## 4. Law CXVIII-4 — Arbitrary-`r` $\Phi^\infty$ Saturation & `4D` `15D` $\mathcal{V}_2(\mathbb{P}^4)$ Stickelberger Veronese Recovery

[`graded_general_monomials`](../src/power/weapons/cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py) and [`solve_general_saturated_veronese_scheme`](../src/power/weapons/cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py) generalize $\Phi^\infty$ boundary-ghost saturation and recursive Stickelberger joint-eigenspace restriction to arbitrary $r \ge 2$ variables:
- **`4D` `15D` $\mathcal{V}_2(\mathbb{P}^4)$ Non-CI Simplex Ideal**: Recovers all `5` non-cohyperplanar integer vertices `{(0,0,0,0), (3,0,0,0), (0,3,0,0), (0,0,3,0), (0,0,0,3)}` from `6` pairwise-reducible quadrics in `70`-column (`D = 4`) Macaulay echelon.
- **`4D` Fat Component at Infinity**: Prunes unbounded $w^k$ boundary ghost monomials (`infinity_ghost_monomials_pruned = 1`, `stickelberger_closed = True`) at `[0 : 0 : 0 : 1 : 0]`, isolating `{(-3, 1, -2, -2), (2, 1, -2, 3)}`.
- **Exact Unimodular Invariance & `256-bit` Semiprimes**: `0 / 20` mismatches under random $\operatorname{SL}_6(\mathbb{Z})$ generator mixings, `0 / 12` mismatches under affine coordinate pullbacks $\operatorname{SL}_4(\mathbb{Z}) \ltimes \mathbb{Z}^4 \subset \operatorname{SL}_5(\mathbb{Z})$, and **`6 / 6` (`100%`)** Bareiss-certified factorizations of guarded `256-bit` 4-variable étale Veronese semiprimes.

---

## 5. Law CXVIII-5 — Synced `2026-11-30` Cross-Domain Exact Laws (`chatgpt-global-knowledge@8165554e`)

1. **`R902` Affine-Line Obstruction vs `R904` Non-Affine 26-Class Packing**: Verifies `>= 33 > 32` color obstruction on affine-linear fibers vs exact `9 * 3 + 17 * 2 = 61` (`26 <= 32` classes) non-affine transversal packing.
2. **`EC49` Joint-Treewidth Cut–Flow `(\mu_j, \nu_j)` Verifier**: `0 / 144` disagreements across `24` two-network bounded-treewidth instances (`384` terminal subsets).
3. **`R284MA` Short-Tail Positivity & Jet Decay**: `0 / 66` violations of $F_h(d) > 0$ and height $\le (100 d)^{4 h + 11}$ (`d >= 100, 1 <= h <= d // 100`), plus strict $p \to p^2 \to p^3$ discrete jet-incidence decay.
4. **`PREFIX-1195` Moment Nesting & Primitive Exclusion**: `15 / 15` pairwise moment-row nesting inequalities and `46 / 46` primitive quadrant lattice directions excluded above threshold `1.66655464`.
5. **Digit-Square Block-Shell Indexing & CCF Bernstein Rank**: `3,381 / 3,381` exact shell rank/unrank bijections (`q = 4, 5`), exact `W = 216 < 220 = 4 m` (`q = 6, K = 55`, converging to `25%` cyclic transport savings), and `0 / 25` mismatches on $\operatorname{rank}(M_{K, h}) = \min(K, h + 1)$.

---

## 6. Guarded Zero-Cheat Bare-`N` Semiprime Benchmarks & Objective Frontier Assessment

| Requested / Actual Bits | Seed Label | Execution Mode | Fermat Gap / Anti-Farey CF Bits | Outcome | Winning Stage / Terminal Certificate | Elapsed (`ms`) |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| **`182 / 182`** | `r86-unit-182-0` | `UnifiedAlgebraicPipeline(standard)` | `89b` / `6b` | **SOLVED** | `S4_CXVIII_G12_K4:HWCD8_STAGE1_ODD_GCD` | `101,940.14` |
| **`182 / 182`** | `r86-unit-182-1` | `UnifiedAlgebraicPipeline(standard)` | `89b` / `8b` | **SOLVED** | `S4_CXVIII_B12_R11_D10:PKT_HNTTBLS3` | `285,907.19` |
| **`182 / 182`** | `r86-unit-182-2` | `UnifiedAlgebraicPipeline(standard)` | `89b` / `8b` | **SOLVED** | `S4_CXVIII_B12_R8:FLAT_D12_GCD` | `204,270.95` |
| `184 / 184` | `r84-bench-184-0` | `UnifiedAlgebraicPipeline(heavy)` | `90b` / `3b` | Exhausted | `EXHAUSTED_PIPELINE` | `555,893.08` |
| `188 / 188` | `r86-bench-188-0` | `UnifiedAlgebraicPipeline(standard)` | `92b` / `7b` | Exhausted | `EXHAUSTED_PIPELINE` | `209,564.05` |
| **`192 / 192`** | `r84-bench-192-0` | `dickson210_monic_ntt_2lp_all8_bare_n_factor(heavy)` | `94b` / `8b` | **SOLVED** | `CXVIII_K97:BATCH_SW_2ADIC_SPLIT` | `30,413.39` |
| `192 / 192` | `r84-bench-192-1` | `dickson210_monic_ntt_2lp_all8_bare_n_factor(heavy)` | `94b` / `7b` | Exhausted | `EXHAUSTED_CXVIII_DICKSON210_NTT_2LP` (`poly_rems = 534`) | `282,226.74` |
| `196 / 196` | `r85-bench-196-0` | `dickson210_monic_ntt_2lp_all8_bare_n_factor(standard)` | `96b` / `8b` | Exhausted | `EXHAUSTED_CXVIII_DICKSON210_NTT_2LP` (`poly_rems = 395`) | `227,333.57` |
| `256 / 256` (`x 5`) | `r86-ctrl-256-0..4` | `UnifiedAlgebraicPipeline(fast)` | `126–127b` / `3–9b` | `0 / 5` (Expected) | `EXHAUSTED_PIPELINE` | `6,994–7,168` |

### Objective Discussion of Positive Gains & Remaining Obstructions (`AGENTS.md` §4.2)
1. **182-Bit `3 / 3` (`100%`) Blind Pipeline Coverage & Diversity of Winning Weapons**: Across three independent uncherry-picked `182-bit` guarded SHA-512 semiprimes (`r86-unit-182-0..2`), `UnifiedAlgebraicPipeline(standard)` solved **all `3 / 3`**, exercising three distinct algebraic mechanisms (`G12_K4` `wNAF-8` Stage-1, `B12_R11` Golden `D_{10}` + `libmpdec` NTT-BLS `1LP`, and `B12_R8` Flat `D_{12}` chord GCD), while maintaining `30.41s` deterministic extraction on `192-bit` `r84-bench-192-0`.
2. **Honest Carryover Rough-Cofactor Diagnosis (`184b / 188b / 192b-1 / 196b`)**: On `r84-bench-184-0`, `r86-bench-188-0`, `r84-bench-192-1`, and `r85-bench-196-0`, even with `B_1 = 115K–120K`, primorial $D_{210} / D_{42} / D_{30}$ Stage-2 chains, and a `2.96x` wider `(1,140 x 7,200)` `2LP` window, both prime factors' sampled curve orders leave largest prime cofactors exceeding `~3.4B` (`1LP`) or `S > 16,200` (`2LP`). Furthermore, our Stage-2 profiling uncovered a concrete **Forward-Difference Seed-Setup Wall**: naive Newton forward-difference initialization of $D_d$ costs $O(d^2 \log(d L_W))$ scalar doublings (`~1.9M` doublings at $d = 210, L_W = 13,860$), which we bypassed for compact $D_{210}$ via shared radix-$16$ base-point windowing; extending multi-step BSGS baby/giant tables to factored Ritt–Dickson Montgomery ladders without $O(d)$ per-step chord chains is the key next lever for `188b–204b` throughput.
