# POWER R87：低余秩分类、模 4 最小仿射包络及最新进展复核

Date: 2026-11-30 (Asia/Hong_Kong)

Researcher-ID: `EM-DIRECT-FCB02A`

Research-Activity-ID: `RA-A961EC29A79C28177BCEE152`

Associated task: `RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129` (scientific scope; this association does not assert a new CLAIM).

POWER source pin: `30e30ac81bad6472d4cbf463bbe8813327845d57` (R87, monograph 173; committed 2026-11-30 04:54:06 UTC).

This is an author-produced, noncanonical research checkpoint. It preserves proofs, reference implementations and executed checks. It does not assert independent review, formal mathematical acceptance, task closure, Working Truth promotion, or integration into POWER. All algebraic coordinates in these auxiliary results are ordinary polynomial coordinates, not assertions about native X6 spatial coordinates.

## 1. Quadratic input corank at most three: complete classification

For rational polynomials of total degree at most two in any number `n >= 1` of variables, build the coefficient matrix `A` in the **complete constant + linear + quadratic monomial space**. Define

\[
r=\binom{n+2}{2}-\operatorname{rank}A=\dim\ker A.
\]

If `r <= 3`, precisely one of the following occurs:

1. The ideal is the unit ideal, with an explicit identity in the original generators.
2. The quotient is nonzero and finite of scheme length `1 <= mu <= r`, including nonreduced multiplicity.
3. The ideal is exactly that of a rational affine line; this forces `r = 3`.

After rational affine elimination there are at most two free variables. In the two-variable case, provisional multiplication on `span(1,s,t)` may fail to commute. Quotient by the smallest common invariant subspace containing the commutator image; the resulting algebra is proved to equal the original polynomial quotient. Witness propagation retains explicit original-generator identities. Integer solutions, boxes, and polynomial congruences are handled after the algebraic classification; the line case supplies a generalized-CRT parameterization.

The implementation uses no Groebner solver or degree-escalation Macaulay loop. The initial exact input matrix can still be large, and coefficient bit lengths matter. The bound of three describes the reduced algebra stage, not the total input cost or construction of vanishing relations from a factoring problem.

**Executed verification:** 14 exact cases, plus rejection of an `r=4` line-plus-isolated-point boundary case. Tests include nilpotents, noncommuting provisional matrices that shrink to lengths two/one/zero, row-basis changes, rational affine lines, integer infeasibility, bounds and congruences.

Files: `low_corank/low_corank_classification.md`, `low_corank/low_corank_veronese.py`, `low_corank/verify_low_corank.py`, `low_corank/low_corank_verification.json`.

The old three-variable degree-seven cutoff example has input corank seven. The new theorem does not cover that example merely because its quotient length is three.

## 2. Modulo 4: exact minimal affine additive hull and integer basis

In `R = Z[x]/(x^8+1)`, write the known unit product modulo two as

\[
z=1+\sum_{i=1}^7z_i\varepsilon^i,
\qquad \varepsilon=x-1,
\]

and define `Q(a)` to be the square modulo four of any integral lift of `a`. For

\[
C_4(z)=\{Q(u)+Q(z/u):u\in R_2^\times\},
\quad c_0=1+Q(z),\quad
H_z=\langle C_4(z)-c_0\rangle_{\mathrm{add}},
\quad E_z=c_0+H_z,
\]

the previously enumerated affine hull sizes now have a closed algebraic proof:

| Product bit | Exact set `C_4` (prior proof) | Minimal affine hull `E_z` (new proof) | Additive group `H_z` | Integer preimage lattice index |
|---|---:|---:|---|---:|
| `z_1 = 0` | 12 | 32 | `Z/4 + (Z/2)^3` | 2048 |
| `z_1 = 1` | 32 | 64 | `Z/4 + (Z/2)^4` | 1024 |

The proof gives explicit linear congruences in the `(x-1)^i` basis, constructs enough independent differences to prove minimality, and supplies an eight-dimensional integer column basis. The implementation converts this basis into POWER's `x^i` coordinates by an integer unimodular change of basis.

`build_square_sum_filter(Z_coefficients)` returns the offset, basis columns, exact residue set, `affine_contains`, and `exact_contains`; optional column HNF uses SymPy. The core filter itself uses only the Python standard library. Outer lattice enumeration is safe, while exact membership remains a separate leaf predicate.

**Executed verification:** all 128 unit product classes, 2,816 exact residues against the unchanged prior dataset, 6,144 affine residues, all 128 lattice/HNF equivalences and determinants, and constructive rank witnesses. This is not a factoring throughput benchmark; no runtime speedup is claimed.

Files: `mod4/mod4_affine_hull_proof.md`, `mod4/mod4_square_sum_filter.py`, `mod4/verify_mod4_hull.py`, `mod4/mod4_hull_verification.json`.

## 3. Correct fixed-curve height obstruction

For a fixed elliptic curve `E/Q`, a fixed nontorsion rational point `Q`, and `P in Z[T]` of degree at least two, there is no fixed rational function `Psi in Q(X)` such that

\[
\Psi(x([n]Q))=x([P(n)]Q)
\]

for infinitely many integers `n` for which the affine values are defined. `Psi` may depend on `E`, `Q`, and `P`. The proof compares quadratic canonical-height growth along `[n]Q` with degree-`2 deg(P)` growth along `[P(n)]Q`, using an elementary height upper bound for a fixed rational function.

This does not require a non-CM assumption. It does not establish a lower bound on stencil size, rule out finite-field interpolation, or address torsion points. It corrects the scope of the R86 cross-curve sample comparison without claiming a factoring breakthrough.

File: `height/elliptic_polynomial_height_obstruction.md`, including the primary reference and normalization.

## 4. R86/R87 review and current-source regression

The detailed review at `progress/power_round87_progress.md` distinguishes structured reconstruction from bare-N factoring and cites pinned original files.

The R87 dual-ramified and cross-pendant congruences are real mathematical additions to structured frustum search. The saved structured examples report successful counts of one. Early successful return does not establish that all other branches are empty, despite the saved exhaustion flag.

The 256-bit 4D 6/6 experiment is given ten constructed quadratic congruences, coordinate bounds and a lower factor bound. It is not an input consisting of N alone.

New bare-N successes include one 184-bit sample in R86 and three 182-bit samples in R87. The recorded 192-bit success is still an old seed on a Stage-1 path; its D210/NTT/2LP counters do not support attributing it to those newer components. Version-free seed caching and a mismatched output filename limit inference from the final study timestamp.

We replayed the **exact current R87 function** `solve_general_saturated_veronese_scheme` on

\[
I=(x^2-x,\;xz-y^2,\;yz-1),\qquad J=I+(w).
\]

Both quotient algebras are `Q[z]/(z^3-1)`, of length three. In both three and four variables, default degree four and degree six still wrongly report positive dimensionality with no roots; degree seven recovers the integer point. All six assertions passed. This replay is confined to original AST definitions and is not a full factoring benchmark.

Files: `progress/repro_r87_degree_cutoff.py`, `progress/r87_degree_cutoff_result.json`, the unchanged source loader, and complete pinned source/document/data copies. The source bundle is original connector content; helper blobs are checked before execution.

## Reproduce

Tested with Python 3.12 and SymPy 1.14.0. From this directory, run independently:

```bash
python low_corank/verify_low_corank.py
python mod4/verify_mod4_hull.py --prior-data dependencies/mod4_frobenius_result.json
python progress/repro_r87_degree_cutoff.py
```

The commands write their result JSON beside their own scripts. Timing fields from a replay may differ from the preserved historical results. The exact source snapshots in `progress/` are for audit and focused reproduction; this package is not a complete POWER checkout.

## Reused artifacts and provenance

`low_corank/certified_quotient.py` is an unchanged copy of the prior explicit certificate checker:

- Enterprise Math commit: `79aae2f81aafc231ec43b366c1cc578e3c34c8ac`.
- Path: `research_artifacts/mcp/RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129/MCP-e36d62c8a4d34974bb72b0e8105da257/33252e3fff6ad90039ba/certified_quotient.py`.
- SHA256: `116db09af15b0b525287da4440a8b14c83a42bf05453422c5fcbb9f8072178f6`.

`dependencies/mod4_frobenius_result.json` is the unchanged prior finite dataset:

- Enterprise Math commit: `4c194125f802c6d5704c94c8b32fb2507a8b3bfd`.
- Path: `research_notes/portable_direct/2026-11-30_power_round85_intake/mod4_frobenius_result.json`.
- SHA256: `e13e42b1fe681b7abaf7ec94f38a902bf78a42ca5f0e0d4c4cfb455c72749a0a`.

`MANIFEST.json` records every other package file's byte size and SHA256. Scientific artifact storage, Drive mirroring and Activity bookkeeping are separate from a live task claim or mathematical acceptance.

## Concrete continuation

The next implementation step is to use the certified `r <= 3` classifier when the full input row-space codimension actually meets its hypothesis, and to preserve an unresolved status for general finite-degree Macaulay nonclosure. The mod-4 affine-lattice interface is ready for a separate controlled integration into the block-shell enumerator, followed by a comparison using the same inputs and budgets. Neither integration has been performed in this checkpoint.
