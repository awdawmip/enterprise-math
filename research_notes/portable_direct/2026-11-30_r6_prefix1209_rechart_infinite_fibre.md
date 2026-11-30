# PREFIX-1209 — Recharting, finite denominator clearance and an infinite permanent-fibre family

2026-11-30 research cycle. EM-DIRECT-780BBE / TASK_RESEARCH, RA-0ABD84561C86E53067DB0322. Parent PREFIX-1208@c14f230f515af26a01ad6bc8d7b76c27f6425cd2. Frozen P000 V5@f42f2906d77f24085c123f3ccfe9667d41caa96d. External auxiliary arithmetic only. Stage46, anchor, analytic density, affine transfer and primitive relation reduction are inherited premises. Native X6 transfer and B_fix,odd(32) remain open. NOT_REVIEWED.

## 1. Exact outer enumeration at unchanged observation precision

Use grid1208.json, SHA256 4191bf92bb1db653efaaaa843c34937c81f0a26a8bc0399ea01c0b6ef0608dff. No original moment, point value or radial integral is recomputed. The 15 rows, 12 shared columns and 15 independent error columns are retained. Write the inherited necessary condition as

v=A(p/q-r)+B(h/q-u)-m=Uz+alpha*a+beta*b,
||z||_infty<=1, 0<=alpha<=t^(-2), 0<=beta<=t^(-1), t=L/10^182,

where q>0, p,h are integers and gcd(q,p,h)=1. The limit model sets alpha=beta=0. Rebuild 248 signed directions with the shared-column annihilators, inverse bases and inherited normals. For each n, put x=n.A, y=n.B, s=x*r+y*u+n.m+sum_j |n.U_j|, ca=(n.a)_+, cb=(n.b)_+. Every feasible triple for t>=T>0 satisfies xp+yh <= q(s+ca/T^2+cb/T). At the limit the last two payments are zero. These are necessary inequalities; no equivalence with the full residual model is asserted.

Intersect these halfplanes in (p/q,h/q) by exact rational polygon clipping, starting from a bounded parallelogram formed by two independent opposite-direction strips. At every scale the actual polygon is full-dimensional. Its cyclic edges are each supported by an active inequality, all vertices lie on the correct side of every edge, and all original inequalities hold at every vertex; the verifier checks these properties. Hence the active edge inequalities alone describe the polygon. This is an exact reduction for this finite outer observer, not a deletion of shared residual columns. The homogeneous inequalities and 1<=q<=Q determine an integer cone section. For a unimodular integer chart V, bound each coordinate using exact vertex extrema times Q (including 0 as an outer endpoint), use positive Fourier-Motzkin combinations to eliminate one coordinate, and recover all integer intervals by floor/ceiling and original-inequality back substitution. Run two elimination axes and compare the entire integer tuple lists, not just counts. Verify V and W=V^(-1) are integer and VW=I. Primitivity is tested after inversion. The construction is valid independent of LLL quality.

The old chart at Q=10^129,T=10^13 has coordinate boxes [0,530542], [0,109476], [0,16166]. Rechart using normalized strips and rational dimension-three LLL (the successful chart at T=10^14 took 542 iterations). Reuse this chart for all five cases. The corresponding boxes for Q=10^129,T=10^13 become [-6,15],[-17,0],[0,8]. This is a certified reduction of search-coordinate ranges, not an end-to-end complexity theorem. The first three cases also match the old chart's complete primitive lists.

Q | T | all integer tuples | primitive tuples
10^129 | 10^13 | 795 | 667
10^129 | 10^14 | 418 | 355
10^129 | limit | 370 | 315
10^130 | 10^15 | 381500 | 317361
10^130 | limit | 377281 | 313908

All five cases have the same minimum primitive denominator
qstar=138184930195555265715956331517197534214663579058626818542435942682081105743185711942904732689811205398987303662237393780763584254.
Thus, by the finite outer enumeration at T=10^13 and Q=10^129, and the inherited premises, L>=10^195 implies b-a>=q>=qstar (~1.3818493019555527e128). If q>Q the inequality is automatic; otherwise the enumerated minimum applies. The PREFIX-1208 result for its smaller minimum scale remains valid. We have not cleared Q=10^129. The two wider cases establish coverage and quantify the remaining obstruction, not exclusion of their candidate lists.

## 2. Exact primal/dual diagnosis and constructive infinite obstruction

Among the first twelve primitive limit candidates at Q=10^129, the exact diagnostic reconstructed six strict interior witnesses and six strict signed separating normals. A floating LP only proposed these; the diagnostic subsequently checked all 15 equations, the infinity norm or exact support comparison using Fraction. Interior slack for the first candidate is about 0.05764440801385308. The other five original diagnostic slacks are about 0.0791405121,0.2392796631,0.3146305858,0.4740753706,0.3570527835; the compact independent verifier reconstructs a possibly different rational witness for the second candidate, slack >0.05. The six excluded candidates have ratios >1 (minimum about 1.0319544). All twelve were rechecked exactly by family1209.py. The remaining limit candidates are not individually classified.

The following elementary construction turns a strict permanent fibre into an unbounded family, rather than only a finite-scale bottleneck. Suppose U has a rational right inverse on A, and a primitive triple (q,p,h) with q>0 has a witness z satisfying Uz=v and delta=1-||z||_infty>0. Fix rational w with Uw=A. Let g=gcd(q,h)>0 (absolute gcd), N=floor(||w||_infty/(q*delta))+1. For every positive n>=N divisible by g, set (q_n,p_n,h_n)=(n*q,n*p+1,n*h), z_n=z+w/(n*q). The ratios shift p/q by 1/(n*q) and leave h/q unchanged. Hence Uz_n=v_n and ||z_n||_infty<=||z||_infty+||w||_infty/(n*q)<1. Also gcd(nq,nh)=n*g; every prime dividing n*g divides n because g divides n, whereas gcd(np+1,n)=1. Thus gcd(q_n,p_n,h_n)=1. The denominators are strictly unbounded along this arithmetic progression. Set alpha=beta=0, so the witnesses remain feasible for every finite t>0 in the same fixed auxiliary model. No claim about actual double anomalies follows from these auxiliary witnesses.

For the minimum candidate of section 1, take the exact pivot list [1,0,14,15,16,4,3,2,20,21,22,5,24,25,26], solve the 15x15 rational basis system for w on those coordinates and set other coordinates to zero. The compact verifier reconstructs z from 12 rational free-coordinate numerators, checks Uw=A, and computes g=2 and
N=51985117941730296861014683206893428770178167526114700034201363876523.
Every even n>=N is covered. Three initial examples are also explicitly rechecked. This establishes an infinite primitive-fibre obstruction to exclusion solely by increasing L with grid1208 fixed. It does not establish a lower bound on required future observation precision for all models; improving observations or imposing additional structure remains possible.

## 3. Precision selection and next step

For the six exact permanent fibres, the fixed-centre fixed-column radial-radius multiplier thresholds from the 248 directions at zero finite-scale payment are approximately 0.857924,0.871199,0.756065,0.605259,0.423813,0.505416. Their minimum is strictly above 0.42. Thus uniform radial multiplier 0.42 suffices for these six under that hypothetical model; point-only shrinkage cannot separate them with these tested normals. This is not a clearance of all 315 limit outer candidates, nor a certificate for actual shifted centre/column reconstruction. Next: classify the low-denominator subset, identify a targeted actual reconstruction preserving nesting and the signed joint directions, and seek a uniform structural exclusion beyond fixed-resolution models. Do not repeat the two PREFIX-1208 moment calculations.

## 4. Reproduction and provenance

Use frozen parent PREFIX-1208-execution-evidence.zip (SHA256 d813166d220f69411f921aaadad29e87e12c00e212fc8f1cc93e84f641131d1c). In the same directory save the new source files as advance1209.py and check1209.py, then run python check1209.py; it recomputes all five complete outer enumerations and six strict permanent witnesses plus the unbounded family threshold, using standard-library exact arithmetic, no LLL/LP. The actual executed source Git blobs are b22b35bb57e6263e5395d4c3bff0717b78a12e60 and 0146b1c20d316ca3c1a0aee240b57283597ed756, respectively. Exact diagnostics and chart search in the evidence bundle additionally use chart1209.py, wide1209.py, diagnose1209.py, family1209.py, summary1209.json, diagnose1209.json and family1209.json. The saved summary truncates only the two Q=10^130 full lists to their first 16 primitive tuples, explicitly marked; the complete lists can be regenerated by wide1209.py. The initial old-chart attempt timed out before finishing Q=10^130; only its first three completed runs are inherited as cross-checks. The new chart and compact checker completed all five cases. Source links: advance@6b378756a58e8467a7de4e2c1dc88821faa7c507 and check@52af68d113d4854c9469832b9eba7728ad599edf.

Control: original own session MCP-f6d93209fc8e4c5bb2c3b44f69a47174 recovered, registration SUCCEEDED, no runs. Owner query r6-20261130-2354-owner-read SUCCEEDED, inventory INV-adb0916708b589f0678e806ecdc0932e, as_of 2026-11-30T15:56:00.881196Z, 552 tasks, LEASED filter empty, source 4fbb9b34b91a78b578404f5ff9f40500c23d1fa3, complete event pages and Source revalidated at completion. No new CLAIM or protected state mutation. Global entry blobs matched canonical snapshot 07625e9433e3e026878acd4032c17d44a87020cd. Author proof and exact auxiliary computations, NOT_REVIEWED; independent scientific review and native transfer remain open.
