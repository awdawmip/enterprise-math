# PREFIX-1179 — actual six-row refinement and eight permanent fibers

2026-11-29. R6 portable-direct line, existing EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322 provenance, TASK_RESEARCH without new authenticated CLAIM. AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / AFFINE_OUTER_MODEL_WITNESSES / CONDITIONAL_STAGE46_APPLICATION / NOT_REVIEWED. External auxiliary spectral observer, not native X6 geometry. Frozen P000 V5 f42f2906d77f24085c123f3ccfe9667d41caa96d; PREFIX-1178 49c0d84c5d46f19d77a7776af731f8027fe802d4; inherited complete 7768 enumeration PREFIX-1171 73b24744080e0e2af11a32c4399fb3f7c2a26947, complete classification PREFIX-1177 3dd82d7ad5ed1f2621acd0c01ec4f837e810c5b8. Stage46, radial representation, anchor, affine transfer, primitive-relation reduction inherited, not independently re-proved.

## Actual analytic refinement

Use the existing GMP exact recurrence and 600-term Frobenius expansions, R=36/25. Recompute all six channel-zero original moments at k=10800,11200,11600,14400,16000,20000 on the 10^169 quantization grid. All six recover original quantized integers exactly. The former integration rounding grid 10^285 failed interval positivity for k=20000; outward rounding at 10^500 succeeds, including the exact same-cell coefficient flooring checks and small-k direct integral tests. Frobenius tail bound 7.473262856574532e-269 (display). The six new radii are 2424 in units 10^-170. All 12 shared columns and nine other rows unchanged.

row | k | old radius | center displacement | new radius | actual total paid
---|---:|---:|---:|---:|---:
4 |10800|52419|31475|2424|33899
7 |11200|56649|-40033|2424|42457
8 |11600|51619|46155|2424|48579
10|14400|51219|-37014|2424|39438
11|16000|51219|-44954|2424|47378
12|20000|51219|-46854|2424|49278

The rowwise inequality abs(delta)+new_radius<=old_radius holds for each of the 15 rows (shared columns unchanged). The actual center shifts are large: none of these six total paid amounts meets the conservative 11.87% sufficient target in PREFIX-1178. Nevertheless direct exact signed-support tests at the new center exclude most remaining relations. This is an actual refinement rather than a hypothetical budget test.

## Exact complete classification

Let L0=10^158, t=L/L0>=1, v=A(p/q-r)+B(h/q-u)-m, a=-KA/L0^2, b=HB/L0, U=[C,diag(e)]. For any admissible residual v=Uz+alpha a+beta b with |z_i|<=1, 0<=alpha<=t^-2, 0<=beta<=t^-1, every oriented n has
n.v <= sum_j |n.U_j|+max(0,n.a)+max(0,n.b).
A strict violation excludes the candidate at every t>=1. The inequality is converted to an exact integer inequality by clearing positive rational denominators. The 91 shared-annihilator quotient normals (both signs) exclude 337 of 388 inherited survivors; 15 inverse pivot normals (both signs) exclude 42 further candidates. The extra n=-12341451291*N[5]-122682732158*N[8]+447257155179*N[11] (zero-based rows of the inverse on pivot columns [5,0,14,3,16,17,1,19,20,21,22,23,2,4,26]) excludes index 6859. All exclusions have real parameter response; use of floating LP only proposed directions or witnesses. Fixed exact standard-library verifier independently recalculates strict inequalities and complete remaining set.

For each of the eight remaining indices 359,1066,2013,3391,5152,5321,6053,7593, exact coefficients z satisfy U z=v and max |z_i|<1 with zero scale residual. Hence feasible for every t>=1. The minimum witness slack is 0.0019358838951165044 (display). The fixed verifier checks all 27 coefficients and all 15 observation equalities. Combined with 7380 earlier exclusions, the full list of 7768 has 7760 exclusions, 8 permanently feasible, zero unresolved. Minimum q:
3551929155389803368623934364911746456787521939621436230639408099623174020870354751798366349609043275395.
Thus under inherited analytic premises, L>=10^158 implies b-a>=q>=qstar (~3.551929155389803e102). No claim of unbounded separation or native transfer.

## Reproduction

The compact exact verifier was executed locally: "388 -> 51 -> 9 -> 8; permanent witnesses PASS 0.0019358838951165044 qstar 3551929155389803368623934364911746456787521939621436230639408099623174020870354751798366349609043275395". Published at research_notes/portable_direct/2026-11-29_r6_prefix1179_compact.py @ 5ac032ef8a10df5fb1e8311df658b1e23dc487ec; corrected the initial witness transcription; full readback matches submitted corrected text. Local executed SHA256 0850db0af335ffe63ef4620a61a3648628aba15930889d95435a06e835a34957; remote-byte hash reconciliation separately pending. All complete local evidence is in PREFIX-1179-execution-evidence.zip. It includes the executed sources, six exact raw integers, new grid, full signed and zero-scale classifications, independent compact fixed verifier, original frozen inputs and SHA256 manifest. The archive was checked by sha256sum and unzip -t.

To reconstruct analytic code from PREFIX-1175 sources: in moment1175.cpp replace main with:
int main(){auto m0=moments({0},{6},20000);for(int k:{10800,11200,11600,14400,16000,20000})cout<<beta(m0,k,0)<<endl;}
Save moment1179.cpp; compile g++ -O3 moment1179.cpp -lgmpxx -lgmp -o moment1179; execute ./moment1179 >moment1179.txt. In radial1175.py replace input grid1174.json with grid1175.json, selected row tuple (3,6,9) with (4,7,8,10,11,12), moment filename moment1175.txt with moment1179.txt and its row-index map {3:0,9:1,6:2} with {4:0,7:1,8:2,10:3,11:4,12:5}; set IGRID=10**500; output grid1179.json instead of grid1175.json. Run python radial1179.py. All dependencies are in evidence archive. Executed moment1179.cpp SHA256 32a0cc77b9763fb85d78a10f565c77b596373267d0241716811ac63e4633cef6; radial1179.py SHA256 f96fd35c4a7ad959c44e1864efafe09dfc16be2fd02f12b403344ef9d1652816; grid1179.json SHA256 b2e161ba37714f074ce7c7ee2324b538b6e4a2910ba600f0edac35cdb9ae612d. Compact verifier uses frozen PREFIX-1178 files and explicit six row deltas; classification does not depend on LP.

## Control and continuation

Owner read r6-20261129-1753-owner-read-v1 SUCCEEDED/error=null, Source a8c4d1687601996ad2eb566815c0f51a3ca55213, as_of 2026-11-29T09:54:25.138009+00:00, 550 tasks, LEASED empty, source and complete event pages revalidated. Existing Activity provenance read; no new CLAIM, no shared task mutation. Actual next problem: use the eight exact zero-scale witnesses and new centers to identify remaining useful observation precision or added moment directions. The uniform paid budget was sufficient, not necessary; do not rerun the completed six moments. Historical threshold-script reconciliation, inherited anchor confirmation and independent review pending. Unbounded separation and B_fix,odd(32) remain open.
