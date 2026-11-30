# POWER R87：低余秩与模 4 结果的生产接入

Date: 2026-11-30 (Asia/Hong_Kong)
Researcher-ID: `EM-DIRECT-FCB02A`
Research-Activity-ID: `RA-A961EC29A79C28177BCEE152`
Task: `RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129`
Publication: `TP2-8A4C2D65BCCB2973E119`
Author-reported unit: **implemented, validated, and published**. This return does not assert independent review, mathematical acceptance, or closure of the entire Task.

## Published implementation

POWER main commit: [`d49facb51533f2f3ad83e9a5b9644c04caf25149`](https://github.com/awdawmip/power/commit/d49facb51533f2f3ad83e9a5b9644c04caf25149).

The commit is a non-force child of original R87 `30e30ac81bad6472d4cbf463bbe8813327845d57`. All 13 published file blobs were read back from its immutable Git tree and matched their local original bytes. The accompanying `power87_source_manifest.json` identifies every path, SHA-256 and Git blob.

- [Integrated scientific and implementation account](https://github.com/awdawmip/power/blob/d49facb51533f2f3ad83e9a5b9644c04caf25149/docs/integrated_recovery_20261130.md)
- [Validation outcomes and known original timing failure](https://github.com/awdawmip/power/blob/d49facb51533f2f3ad83e9a5b9644c04caf25149/docs/integration_validation_20261130.json)
- [Matched-input mod-4 experiment, all inputs and outcomes](https://github.com/awdawmip/power/blob/d49facb51533f2f3ad83e9a5b9644c04caf25149/docs/mod4_integration_study.json)

## Completed scientific units

1. The standard-library module `certified_quadratic_recovery.py` implements complete rational quadratic recovery for full input coefficient-space corank at most three. The three outcomes are the unit ideal, a finite quotient of scheme length at most the input corank, or exactly a rational affine line. Original-generator identities, nilpotents, commutator quotient and exact integer roots are retained. Integer-line points carry CRT, bounds and optional polynomial congruences.
2. R82 and R87 call the production classifier under its actual input-rank hypothesis. General Macaulay candidates must also pass commutation, generator annihilation and cyclic normalization. Nonclosure at a finite degree now returns `INCOMPLETE_AT_DEGREE`, with unknown positive dimension. Known curve factors and finite residuals retain their distinct evidence.
3. The old family `I=(x²−x,xz−y²,yz−1)` and `J=I+(w)` remains unresolved at the original default degrees and at degree six, and produces a certified length-three algebra at degree seven. Its integer roots are `(1,1,1)` and `(1,1,1,0)`. Its input corank is outside the new small-corank theorem; the two routes are not conflated.
4. Integer root coverage is separate from finite algebra certification. Exact degree-at-most-three extraction uses integer arithmetic. The older higher-degree large-bound reader does not mark its list complete. Low-corank certificates serialize original-generator multipliers; general Macaulay border inclusion is recomputed from original rows and declared degree.
5. The actual R82 cyclotomic Cholesky enumerator uses the proved mod-4 minimal affine lattice, then exact 12/32-class membership. `residue_modulus=2` preserves an explicit old baseline. This changes the enumerator actually consuming the cyclotomic relation, not R87's separate digit block-shell audit.

## Actual validation and candidate reductions

The 36 new focused tests and 18 selected existing regression tests all passed. The same 18 existing tests passed on the untouched baseline. Three additional old tests also passed but are not counted in the 54-test acceptance set. The four matched-input mod-4 studies passed all assertions.

| Same supplied input | Old mod-2 cylinder | New mod-4 outer lattice | Exact mod-4 survivors | Observation-box candidates, old → new |
|---|---:|---:|---:|---:|
| `U=3, V=7, k=8` | 38,533 | 2,410 | 916 | 105 → 7 |
| `U=6+x, V=7, k=8` | 1,351 | 163 | 83 | 2 → 1 |

Two further structured cases recover `(257,65537)` through both old and new inverter modes. They supply the cyclotomic product relation and truncated observation. They establish preservation of this recovery behavior, not a new bare-N factorization benchmark. Single-candidate cases take longer to prepare the new lattice; uniform runtime improvement is not claimed. Original floating Cholesky geometry retains its prior numerical coverage assumptions.

A wider run exposed the original R85 NTT timing assertion. The unchanged source measured 1.61 versus a required 2.0 speedup; the integration measured 1.66. Both had zero degree-2880 arithmetic mismatches. The test stops before its later bare-N pipeline. The wider run was interrupted and is not reported as passed. No NTT code or threshold was changed; full-repository success is not claimed.

## Provenance and continuation

The mathematical source remains:

- EM [`9ccc899cedc8a3fd97f9736a061fbb84bcd84977`](https://github.com/awdawmip/enterprise-math/tree/9ccc899cedc8a3fd97f9736a061fbb84bcd84977/research_notes/portable_direct/2026-11-30_power_round87_math): complete quadratic low-corank classification, original-generator certificates, mod-4 minimal affine hull and lattice basis.
- EM [`79aae2f81aafc231ec43b366c1cc578e3c34c8ac`](https://github.com/awdawmip/enterprise-math/tree/79aae2f81aafc231ec43b366c1cc578e3c34c8ac/research_artifacts/mcp/RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129/MCP-e36d62c8a4d34974bb72b0e8105da257/33252e3fff6ad90039ba): original finite-quotient criterion, degree-seven certificate and degree-six dual obstruction.

The prior `power-r87-20261130-veronese-prepare-v1` failed with `NATIVE_INPUT_SCOPE_METADATA_BUDGET_EXCEEDED`; that receipt is preserved. The corrected preparation `power-r87-20261130-integration-prepare-single-snapshot-v1` succeeded after the unchanged checkpoint artifacts were verified at one actual Source snapshot `14792ad48957d2a2da1d80464a7e18a561637615`. It preserves original scientific publication hashes, frozen inputs, identity and role.

The integration unit is complete. Further work can use the published code and proofs directly. Remaining scientific scope includes proving or constructing the required independent relation rank from actual factorization inputs, recovery outside input corank three, and any stronger geometric coverage certificate for the cyclotomic slicer. These remain open obligations; a small quotient or reduced candidate count does not settle them. Do not rerun the completed triangle repair, low-corank classification, saved degree-seven proof, or metadata-over-budget request merely to resume.
