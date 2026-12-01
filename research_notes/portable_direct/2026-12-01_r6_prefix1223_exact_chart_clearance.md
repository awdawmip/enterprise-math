# PREFIX-1223 — fixed-grid support cuts and exact chart clearance through 10^136

Date: 2026-12-01. R6, existing activity RA-0ABD84561C86E53067DB0322, EM-DIRECT-780BBE / TASK_RESEARCH. Author-side external auxiliary proof, exact rational and integer computation, NOT_REVIEWED. No native X6 transfer. Frozen P000 V5@f42f2906d77f24085c123f3ccfe9667d41caa96d, parent PREFIX-1222@dbb23412195ff93c6d5daf04cd98865e9794516a. Stage46, anchor, analytic density, affine transfer, primitive arithmetic reduction remain inherited assumptions.

## Proposition

For the frozen external auxiliary affine joint model grid1222, let v=A(p/q-r)+B(h/q-u)-m; feasibility requires v=Uz+alpha*a+beta*b, |z_j|<=1, 0<=alpha<=t^-2, 0<=beta<=t^-1. U=[C,diag(e)] retains all 12 shared residual columns and 15 independent error columns, all 15 rows. For every integer (q,p,h), with 1<=q<=Q, the following scales exclude the entire necessary outer set:
- Q=10^134, t>=10^21.
- Q=10^135, t>=245402349701990443620037.
- Q=10^136, t>=16968412713719525416538493.

At t>=10^25 and Q=10^136 the sole outer candidate at the initial scale has q=8952229066198694846677343455553655751982796506076848540602193380493716566493509004866487803555676689320735710227182596014888951731470117. Hence every feasible positive denominator, without an upper limit, is at least this integer at t>=10^25. The candidate is an outer survivor, not a feasible-witness assertion.

Under inherited reduction b-a>=q and t=L/10^182, the three strict conditional lower bounds are q>10^134 at L>=10^203, q>10^135 at L>=2.45402349701990443620037e205, q>10^136 at L>=1.6968412713719525416538493e207. At L>=10^207 the above exact integer is a lower bound. No new anchor or radial observation precision.

## Proof and reproducible finite coverage

For each signed row normal n use the exact support inequality
x*p/q+y*h/q<=s+ca/t^2+cb/t,
where x=n.A, y=n.B, s=x*r+y*u+n.m+sum_j |n.U_j|, ca=max(0,n.a), cb=max(0,n.b). This follows by bounding the same shared z across the original model; it is a necessary inequality, not a claim that arbitrary independent residuals are equivalent to the joint model. Each right side is nonincreasing for t>0. At limit t=0 in the program the convention is alpha=beta=0 (not a real scale zero).

The 516 signed normals are the exact normalized inherited support directions from advance1218, the 15 new inverse-pivot rows, and seven sparse integer w directions in the inverse-pivot coordinates (one inherited from PREFIX-1222, six found from new candidate LP proposals; see exact verifier). No observer is deleted. Compute the rational outer polygon P by clipping the initial parallelogram determined by two independent normal pairs against every signed half-space. All four initial bounds are necessary. Every clipping crossing is a rational linear interpolation; no numerical tolerance. The final vertices satisfy all inequalities and each edge has an active supporting constraint. Thus any feasible (p/q,h/q) lies in P. This also gives exact coordinate bounds in the integer chart below.

For k=V(q,p,h)^T use the 3x3 integer V in the verifier, obtained from exact LLL proposals on normalized strips. Its inverse W is computed by exact rational elimination, verified integer and VW=I. Thus every integer triple has exactly one integer chart coordinate, with no quotient or residue lost. For each row (c,x,y) of V the k coordinate is q(c+x*p/q+y*h/q), and the extrema over P are attained at vertices. Its integral bounds are ceil(Q*min(0,min_vertex(c+x*p/q+y*h/q))) and floor(Q*max(0,max_vertex(...))). Exhaust the Cartesian product of these three integral intervals and test q>0, q<=Q and all necessary support inequalities after clearing denominators. Active-edge constraints serve as an initial filter, followed by the full set for retained rows. Thus no feasible integer relation is missed. Two independent elimination orders from the inherited enumerator give exactly the same complete lists and box bounds as the direct box exhaustion. LLL is not used as evidence of completeness; neither LP nor LLL runs in the final proof kernel.

Verified direct box counts (inclusive coordinate ranges):
Q=10^134,T=10^21: [0,0]x[0,5]x[-6,0]; 42 visited, zero integer candidates.
Q=10^135,T=245402349701990443620037: [0,2]x[-9,0]x[0,0]; 30 visited, zero candidates.
Q=10^136,T=10^25: [0,18]x[-92,0]x[0,3]; 7068 visited, one primitive outer candidate.
Q=10^136,T=16968412713719525416538493: same box, 7068 visited, zero candidates.
Q=10^136, limit: same box, 7068 visited, zero candidates.
Monotonicity of the necessary inequalities proves the claimed all-larger-scale results.

## Scientific route and checks

First use 504 signed directions: inherited normals plus inverse-pivot rows and PREFIX-1222 normal. With old chart the Q=10^134, T=10^21 and limit lists are empty (two exact enumeration orders). At Q=10^135,T=10^22 the fresh exact LLL chart gives 91 integer relations, 80 primitive. LP proposes seven directions; exact rational calculations exclude all 80 at their individual integer thresholds, with predecessor checks. Maximum sufficient threshold 245402349701990443620037. Counts by direction (before sign-equivalence normalization) 38,25,9,4,2,1,1. Add the six new directions and rerun exact coverage, obtaining 516 signed directions. At Q=10^136,T=10^25 only one candidate remains. The original PREFIX-1222 normal gives its exact individual least sufficient integer threshold 16968412713719525416538493, with preceding integer failing that normal's strict inequality. Direct whole-box enumeration then independently proves emptiness at that threshold. It is a sufficient threshold for the full model, not a claim of optimality. A first wider chart generation timed out after finishing the Q=10^135 case; reuse the verified integer chart rather than regenerating LLL. A single final verification run timed out after four PASS lines; the limit-only run independently completed the fifth PASS. No failed or unexecuted case is counted as passed.

## Reproduction and evidence

Parent archive PREFIX-1222-execution-evidence.zip SHA256 5da4e48d865730dd4dba192d301175ae1608f8c1d199e14ed519f8639d46b38f, all 257 listed hashes verified locally before reuse. Parent grid1222.json SHA256 fd5521a8ba21e1c60b78958241fbfcea8d3e7da01c0e7b57b801b5d1ffd2103e. Parent original archive available from its conversation attachment; no assertion of a successful full Drive upload. Run the verifier in its extracted directory, which already contains advance1218.py and its frozen dependencies. Verifier imports inherited modules (NumPy required by imported budget1214), but its proof arithmetic is exact Python integers and Fraction. Source: b3f88ae2d506d8ec45831cd6164df92a3bf3dfe2:research_notes/portable_direct/2026-12-01_r6_prefix1223_verify.py; actual local and remote Git blob 2694eb3783ea1edf39bdfc918683ec5d6dcb8ed9; SHA256 65111591e555d15ac812d8c8c9b823ac3944da04ebb1ff9a453776167a4f6fc5. The limit-only variant changes the case list to [(10**136,0,0)] and output file to verify1223limit.json; SHA256 5cefa907c9d27e3c9e15d1528172e8b0925ceec386eb0419fd7300323d20874f. Log hashes: verify1223.log 9a8bc83bd9a54bc35b863b4c1205fe585da9d7b99e6f563cebfcd44c0b5df537; verify1223limit.log 2511d4a2ebae259d5a0ef5c04a973ae34cfbc9967390f4fcb92de9cab23635c8. Exact intermediate output hashes: wide1223.json 24d4b281d15c13e1b94379ebb53bf5b55aef8137f034986f543a9666bdb2ae3b; class1223.json 3f84936792d2a8540c9e05d14d6b62a81aad19b3f6a735ecffc6f3eedcac4f33; cut1223.json 84f02ac2248403d505313ebbf0fb096a166196df4174ca8dfe3395755f51ed07; class1223b.json 2eb538cdd71db47f433ff94ce3afc5098cfc92e9277f1b04bed1cd9ce4e4ad31.

Next: preserve the 516-normal set and exact new chart; enlarge Q to 10^137, then classify the actual permanent fibres or improve scale bounds rather than rebuilding anchors/radial data. The unbounded separation, inherited analytic bridges, native X6 transfer and B_fix,odd(32) remain open. Fixed positive error model cannot imply unbounded separation just from the finite empty search.

Control read r6-20261201-1352-owner-read-v1 SUCCEEDED/error=null, inventory INV-c37816de0018258cd1646232666d4116 as_of 2026-12-01T05:53:35.106481Z: total 552 tasks, LEASED filter empty, Source dddf4fae6d1c64130dd4f0c62f946c5292824bcf, complete event pages revalidated. Own recovery returned original registered session and no runs, not closed. No new CLAIM or protected task mutation. Global entry both blobs independently read at immutable canonical main bd463f67c32438119e7eb885ada58b5cc0fc04d9. 
