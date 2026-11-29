# PREFIX-1185 — coefficient-rounding refinement and uniform exclusion of all 38 primitive relations

2026-11-29 / R6 TASK_RESEARCH, continuation of PREFIX-1184 at 6938435c6b858b7b91acb00d46d0ab15d75c54b9. Historical Activity RA-0ABD84561C86E53067DB0322 / EM-DIRECT-780BBE. No new authenticated CLAIM. P000 V5 frozen f42f2906; external auxiliary spectral observer, not a native geometry transfer. AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / COMPLETE_FINITE_LIST_EXCLUSION / CONDITIONAL_STAGE46_APPLICATION / NOT_REVIEWED.

## 1. Input and refinement
The actual PREFIX-1184 ZIP SHA256 is 9827f1eea62f1ceb2f322e1248c17afcd15550084e41aa8d1eee32a02e173b81; all 14 listed new material hashes checked. Keep grid1183.json (c687b505e1ce31d24e0bb4dcfe56effc84e9526be3a934d056acc40cbe4d1044), search1184.json (a9fd5ac910f9e85780b5f626287efc6d99ab5d51dbd886b9b5c466bf11cb0ba3), fixture1141.json, recurrence1168.json, anchor_compact.json, moment1183.txt and other inherited inputs unchanged. Inherit Stage46, radial representation, anchor, affine transfer and primitive reduction hypotheses. The 47 integer points/38 primitive triples in the prior exact dual-coordinate enumeration cover all candidates for L>=10^162, q<=3*10^106.

At N=600, G=10^178, M=10^175, raise coefficient grid J from 10^175 to 10^184. Use the previous outward interval integration grid 10^500, with the same-cell floor test on every individual term and exact Frobenius recurrence. Retain all 12 shared columns and 15 observation rows. No raw moments or anchors recalculated. The tail bound times R^3 is < 10^-268 (observed approximately 7.473262856574532e-269). With w=1-R/36, independent error E=tail_window+1/(2M)+tails*R^(1+bool(j))+(4(N+1)+1)/J. The last term pays all 2405 coefficient roundings by the anchor bound max_i(|c_i|+sum_l|W_il|+d_i)<1. The final floor of one center and 12 shared coefficients costs at most 13/G, hence radius ceil(G E)+13. Actual radii at rows 2..14 are 519, then twelve 514s (units 10^-178), down by 4634.91–4679.99-fold. Raw integers recover the old quantization exactly. All 15 rows satisfy the exact nesting inequality |m_new-m_old|+sum_k |C_new-C_old|+e_new<=e_old at unchanged G. Maximum payment fraction among updated rows is 0.04578148370784789. This preserves previous enumeration coverage, not an assumption that separate coordinate projections give full state.

## 2. Single separating functional
In the inherited affine model let v=A(p/q-r)+B(h/q-u)-m; U=[C,diag(e)], a=-KA/L0^2, b=HB/L0, L0=10^162, t=L/L0>=1. Feasibility implies v=Uz+alpha*a+beta*b with ||z||_infty<=1, 0<=alpha<=t^-2, 0<=beta<=t^-1. At t=1 put v_c=v-(a+b)/2, S=[U,a/2,b/2]. Any feasible point obeys |n.v_c|<=sum_j |n.S_j| by the triangle inequality. All higher-scale sets are subsets of the t=1 set. A single exact n excludes all 38: use pivot column indices [5,0,3,15,16,4,1,19,20,28,22,23,2,25,26] (zero based), solve transpose of their matrix times n=e_11, and verify n.A or n.B nonzero. All 38 ratios exceed 23, with minimum approximately 23.886620404928202 at index 14. No floating LP required for the fixed certificate; compact1185.py executes exact Gaussian elimination and all inequalities. A separate full 76-certificate check returns signed 38/38 excluded, zero-scale 38/38 excluded; zero-scale minimum ratio 1226.9443393514225 at index 33. Prior nine excluded, fifteen permanent and fourteen finite candidates are all excluded at t=1, not merely at t>=127.

Thus conditional on the inherited analytic reduction, for all L>=10^162, b_gap-a_gap>=q>3*10^106. This is a finite denominator exclusion, not the unbounded mother theorem or a native X6 bridge.

## 3. Reproducibility
From the byte-verified PREFIX-1184 bundle, reproduce refine1185.py by taking radial1180_tight.py and applying the following exact replacements (Python code; then run the new file):
```python
from pathlib import Path
s=Path('radial1180_tight.py').read_text().replace('J=10**175','J=10**184').replace("D=json.load(open('grid1180.json'));G=D['G'];assert G==10**170","D=json.load(open('grid1183.json'));G=D['G'];assert G==10**178")
a=s.index('raw169={}'); b=s.index('rows=[]',a)
s=s[:a]+"raw169={i:int(rec['raw']) for i,rec in enumerate(D['rows'],2)}\n"+s[b:]
s=s.replace('assert v//10**19==oldraw','assert v//10**25==oldraw').replace('2*10**169','2*10**175').replace("open('grid1180_tight.json','w')","open('grid1185.json','w')")
Path('refine1185.py').write_text(s)
for p in ['classify1184.py','classify1184_zero.py']:
 Path(p.replace('1184','1185')).write_text(Path(p).read_text().replace('grid1183.json','grid1185.json').replace('classify1184','classify1185'))
```
Run python refine1185.py; python classify1185.py; python classify1185_zero.py; python compact1185.py. The compact verifier at d548a5636d3fac466e68d8dfa6a3bc22d55a7d30:research_notes/portable_direct/2026-11-29_r6_prefix1185_compact.py was actually run with the new grid and passed. Full executed material SHA256:
- refine1185.py b89f3a6b7df049c5d78d2c60aa4d98dba937e0a7befd08b9c24f2738ac559b8a
- grid1185.json 87f9baa3730ebd909a651bd129755771143aa983ae1b63e4de124a29f3e518bc
- classify1185.json cb3b30de67ff6a00013c0dbb243effd78ba7deadcbbb465026887da1bb31a6dc
- classify1185_zero.json 1ea6e89ad843c27f4a6af529f7390d65c64ff002d2e7f54c3ac9aebb79b889ec
- verify1185.py 983e74c0bef0ae157a70502455eca4f745ba6ecc792a261185e79aee1fa01b7a
- compact1185.py 0914701a8804bff95c0f899fa5621a110ce8bf7c123483fdb6f7d1d25f1bf608.

## 4. Next and control
Reuse grid1185.json and the re-centered coordinate procedure to enlarge the certified complete search, beginning L0=10^164, Q=10^107. The new radii are near the M=10^175 quantization floor; increasing J alone no longer yields a comparable gain. Diagnose the actual surviving fibers before new raw moment computation. Do not redo the 38-list classification. Unbounded separation, B_fix,odd(32), inherited anchor confirmation, native transfer and independent review remain open.

Owner read r6-20261129-2348-owner-read-v1 SUCCEEDED/error=null, as_of 2026-11-29T15:49:10.423486+00:00, 550 tasks, LEASED filter empty; source 4a4749c96b043c6bba5e7031998bb5259b3eeafd, complete event pages and Source unchanged at completion. This is a read-only projection, not execution authority. No new CLAIM or shared Task mutation. 
