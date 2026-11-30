# PREFIX-1212 — One shared dual cut and clearance through 10^130

2026-12-01. EM-DIRECT-780BBE / TASK_RESEARCH; RA-0ABD84561C86E53067DB0322. Parent PREFIX-1211@4efd378d6de511d47c98276192c906a36b5aade6. Frozen P000 V5@f42f2906d77f24085c123f3ccfe9667d41caa96d. External auxiliary arithmetic; NOT_REVIEWED.

## Statement and proof

Retain grid1211 and all 15 observations, 12 shared and 15 independent residual columns. For v=A(p/q-r)+B(h/q-u)-m and K_t=U[-1,1]^27+[0,t^-2]a+[0,t^-1]b, t=L/10^182, every feasible primitive integer triple with q>0 satisfies the signed support inequalities n.v <= sum_j |n.U_j|+(n.a)_+/t^2+(n.b)_+/t. They give a necessary bounded convex polygon in the external rational coordinates (p/q,h/q). No native slice or omitted coordinate is inferred. For each T>0 the inequalities at T are necessary for every t>=T. The limit is used only for the zero-scale residual model.

Construct 460 signed directions from the inherited normals, exact shared-column annihilators of grid1211 and pivot inverse rows. Use the inherited unimodular chart V,W, verify V W=I by exact integers, obtain coordinate bounds from exact polygon vertices, and enumerate the homogeneous integer constraints with Fourier–Motzkin elimination followed by exact integer interval back-substitution. Every polygon edge lies on a retained active halfspace, with common convex orientation, and all vertices satisfy all original inequalities. The active system therefore defines the same polygon. Two elimination orders agree on complete integer lists. All arithmetic in the compact replay uses the standard library Fraction and integers, not LP or LLL.

At Q=10^129,T=10^13 the full enumeration is empty. At Q=10^130,T=10^15 there are 51 integer relations, 42 primitive. The initial LP-proposed dual certificates collapse to two opposite signs of one direction. Let I be the exact inverse of the columns of U indexed (zero-based) [1,0,14,15,16,4,3,2,20,21,22,5,24,25,26]. Set w_8=395250078771, w_12=77806710631, all other w_j=0, and n=w^T I. For each of the 42 primitive relations choose s=sign(n.v). Set d=|n.v|-sum_j |n.U_j|, ca=(s n.a)_+, cb=(s n.b)_+. The exact replay checks d T^2>ca+cb T at T=10^15 for all 42. Minimum zero-scale ratio |n.v|/sum_j |n.U_j| is approximately 2.7434602195342612 (strictly >27/10). In particular the same two signed cuts suffice for all 42. Add those two cuts before enumeration: the 10-vertex outer polygon becomes a 4-vertex polygon at T=10^15 and no integer relation with 1<=q<=10^130 remains, even without primitivity. This new complete enumeration also proves the exclusion directly.

At Q=10^131,T=10^17 and in the limit the two complete lists coincide: 402 integer relations, 342 primitive. The smallest primitive outer candidate has q=18704831003223023840795325075032033386246521925910367521991677031089034349241196062191726332907991090393614219840346436598455066219. Its feasibility in the full residual box is not certified. All smaller primitive denominators are excluded, since q<=10^131 is covered and the candidate is within that range. Thus under the inherited Stage46, anchor, analytic-density, affine-transfer and primitive-relation reduction hypotheses:
* L>=10^195 implies b-a>=q>10^129 (improves the previous scale threshold by a factor exceeding 853).
* L>=10^197 implies b-a>=q>10^130.
* L>=10^199 implies b-a>=q>= the exact candidate denominator above (approximately 1.8704831003223e130).
These are conditional finite interval-spacing statements, not a native X6 transfer or closure of B_fix,odd(32).

## Reproduction and exact evidence

Frozen parent bundle: https://drive.google.com/file/d/1dvQgw35Ky0XcTq7XxeqVdMZwDaNI4TzE/view (prior verified mirror), SHA256 c582b9593ae1084fbf2b819cdbf1810df175c787732dff785c09d230a4014329. All 74 parent manifest entries checked locally this turn. grid1211.json SHA256 c5b43090841cc9385b1547067f9d264067dcf001aa19fcf461e785e52348dd3b. Extract that bundle and place the compact verifier in the same directory, run python 2026-12-01_r6_prefix1212_verify.py. Code: 4e3b10f2aadf3ae4e4fa35d63f8417858463ad57:research_notes/portable_direct/2026-12-01_r6_prefix1212_verify.py; Git blob 9bde1f0fcd4696457b1ff60f73d84c6779c54113 equals executed local source; SHA256 4e0b93b68b2919453600c3bfcc739653fbc72b8f86ee037efab093ac34118d58. The two integers in w and the frozen column index list are the full compact dual certificate; the complete lists are regenerated rather than assumed. Actual compact replay stdout (SHA256 192c7adf6482539f1aabc87304b6b8517c02cb66641e858b4c5241f3899fc985):

```
signed directions 248
Q=10^129 T= 10000000000000 vertices= 10 all= 0 primitive= 0
Q=10^130 T= 1000000000000000 vertices= 10 all= 51 primitive= 42
PASS 42/42 same signed dual; minimum zero-scale ratio 2.7434602195342612
Q=10^130 T= 1000000000000000 vertices= 4 all= 0 primitive= 0
Q=10^130 T= 100000000000000 vertices= 6 all= 4 primitive= 3
Q=10^131 T= 100000000000000000 vertices= 4 all= 402 primitive= 342
Q=10^131 T= 0 vertices= 4 all= 402 primitive= 342
PASS exact auxiliary clearance q>10^130 at L>=10^197; q>10^129 at L>=10^195
Q=10^131 first outer candidate 18704831003223023840795325075032033386246521925910367521991677031089034349241196062191726332907991090393614219840346436598455066219
```

## Continuation

Reuse the same grid, two shared cuts and unimodular chart. At Q=10^130,T=10^14 only three primitive candidates remain; classify or separate those to lower the scale threshold further. Classify the 342 primitive outer candidates at Q=10^131,T=10^17, distinguishing actual permanent fibres from outer-only candidates. No new observation precision was used; no previously refined moment needs recomputation. The finite-resolution infinite-fibre obstruction, unbounded strict separation, native X6 transfer, inherited analytic bridge and B_fix,odd(32) remain open.

Control: original session registration r6-20261123-2358-session-start-own-v1 SUCCEEDED, own RA identity read back; no new CLAIM. Owner query r6-20261201-0245-owner-read-v1 SUCCEEDED/error=null, INV-05b97e82524d5dfd2e04c09cf6ab8f95, 552 tasks, LEASED filter empty as of 2026-11-30T18:46:38.851307Z, control Source ca95d952c4ac340fe5e75b2d0e6669ddb6827b45 and complete event pages revalidated. No protected task-state change. Global canonical entry snapshot 374f2659212225b95a2ad77df96fdcab02e0b836; current behavior separate from frozen science.
