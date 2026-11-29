# PREFIX-1189: scale-only exhaustion and exact parameter-rectangle envelope

Date: 2026-11-30. Informed direct TASK_RESEARCH continuation of R6 Activity RA-0ABD84561C86E53067DB0322 (recorded researcher EM-DIRECT-780BBE). No new authenticated CLAIM, Result or review. P000 V5 frozen at f42f2906, global ACTIVE worldview preserved. This is external auxiliary rational observer arithmetic, not a native geometry/Heartbeat execution. The native transfer and inherited anchor confirmation remain open.

## Inputs and statement

Frozen predecessor PREFIX-1188: d497c33917ee42d4567b1ba755367e3dc44e7ef2:research_notes/portable_direct/2026-11-30_r6_prefix1188_regrid_wide_exclusion.md. The provided PREFIX-1188-execution-evidence.zip has verified SHA256 a8e49ceac2eff8bb387a653a3109d935d200fefe87fb1b52884c15d8eea32f57. PREFIX1188_SHA256SUMS checked. Reuse grid1188.json (616742edf27d6ea88963c81212f35b33c6b7dd4fe4465333b81e51e8fea14db6), fixture1141.json (cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a). All 15 rows and 12 shared residual generators retained; no new moment/integral/anchor computation. Current normative context read separately, account immutable main ddf2b1035136e83805b64f051a5f0d2e2ec03c8e.

Set L0=10^168, Q=3*10^111, t=L/L0>=1, X=p/q, Y=h/q, gcd(q,p,h)=1. In inherited model v=A(X-r)+B(Y-u)-m=Uz+alpha*a+beta*b, U=[C,diag(e)], ||z||inf<=1, 0<=alpha<=t^-2, 0<=beta<=t^-1, a=-KA/L0^2, b=HB/L0. K,H positive in fixture. Conditional on inherited Stage46, radial representation, anchoring, affine transfer, primitive relation reduction: L>=2.486508804*10^169 implies b-a>=q>3*10^111 (b,a here anomaly positions, not vector names). These prerequisites are not reproved.

## Exact finite coverage

Use 91 shared-residual annihilator directions and 15 inverse-pivot rows, retaining all original observations. Pivot columns of centered S=[U,a/2,b/2] are zero-based [5,0,14,3,16,4,1,19,20,21,28,23,2,25,26]. Each direction n gives signed necessary inequality n.A*X+n.B*Y <= n.A*r+n.B*u+n.m+sum|n.U_j|+max(0,n.a)+max(0,n.b). Clip an initial exact parallelogram given by two independent opposite pairs by all these halfplanes. Eight vertices, widths approximately 1.5686206494e-166 and 7.7187785231e-166. Recenter lattice at 10^168 using inherited unimodular construction. For k=V(q,p,h)^T, inverse W, verify VW=I and all six extrema with nonnegative two-active-normal rational dual certificates. Q=3*10^111 yields k in [0,669] x [0,443] x [0,32], volume 9816840 versus old coordinate box 11687755784310658983680880000. Integer inequalities obtained by clearing denominators. Enumerate two integer coordinates, solve the third via exact floor/ceil bounds including 1<=q<=Q. First enumeration eliminates coordinate 0; independent standard-library verifier eliminates coordinate 1. Both yield exactly 30 integer points, 28 primitive; list equality checked. Separate searches Q=10^110 and Q=10^111 yielded no integer points. Minimum primitive denominator in full list:
1069459373413852966130852657540683523878243612072501828400260090700581448792368973549885495107299724961496855668.

## Full-model classifications and scale threshold

Check every full-model certificate against v-(a+b)/2 and S, every zero-scale certificate against v and U. Feasible: exact equality and infinity norm <=1. Excluded: strict signed-centered support inequality. Exact standard-library verifier checked all 56 certificates: full-scale 22 feasible, 6 excluded; zero-scale all 28 excluded. Therefore no permanent candidate in this finite list; 22 finite-scale candidates and 6 excluded at all t>=1. Floating LP only proposes witnesses; it is not used as proof.

For each finite-scale candidate choose its oriented zero-scale separating normal, with d=n.v-sum|n.U_j|>0, c_a=max(0,n.a), c_b=max(0,n.b). Any feasible t must satisfy d*t^2<=c_b*t+c_a. Integer bisection at denominator 10^8 gives the first grid point strictly excluding it under this direction; preceding grid point fails that strict inequality if within domain. Monotone supports make the common threshold 2486508804/10^8=24.86508804 sufficient for all candidates. This is not asserted globally optimal for the full model. At t=1 the smallest remaining q is the integer above. At t>=24.86508804 all q<=Q excluded. No new precision was needed.

## Exact parameter-rectangle identity and improved envelope

Let Z0={(X,Y): A(X-r)+B(Y-u)-m in U[-1,1]^27}. Then the exact full auxiliary parameter set at t is
Z_t=Z0+[-K/(L0*t)^2,0] x [0,H/(L0*t)].
Indeed moving the a and b terms to the left gives (X+K*alpha/L0^2,Y-H*beta/L0) in Z0; conversely choosing the rectangle displacement determines admissible alpha,beta and preserves the same z. The identity concerns the parameter observer and preserves the entire joint residual witness. No native plane or native transfer is claimed.

For any bounded convex polygon P containing Z0, Z_t is contained in P+R_t. For nondegenerate P and positive finite t, the exact polygon P+R_t is described by its support bounds at all edge normals of P and the four signed coordinate axes. Proof: exposed faces of a Minkowski sum equal the sums of corresponding exposed faces, by independent maximization of a linear functional over each summand. Any exposed edge requires an edge of at least one summand, so its normal is in the stated union. Conversely the supporting halfplanes of those edge normals describe the bounded polygon. For normal (x,y), write z=max_{P}(xX+yY); its exact support at scale t is z+max(0,-x)*K/(L0^2*t^2)+max(0,y)*H/(L0*t). Thus the first excluded grid point for a candidate is the minimum of the individual quadratic thresholds over this finite direction list. This is sharp for the constructed polygon outer model on the stated grid, not necessarily for the full observer.

Use all search normals and all separating witnesses from the 56 certificates to form exact zero-scale necessary halfplanes; polygon clipping yields 7 vertices. Include active edge normals and four axes, reduce by positive integer gcd; 9 directions. Exact rational support maxima, bisection and predecessor-grid tests give improved sufficient thresholds for four indices (0-based): 4: 1.07363919 -> 1.07343244; 5: 9.85167256 -> 9.78082890; 15: 1.65331447 -> 1.65074645; 24: 6.65304650 -> 6.64195162. The final common threshold remains 24.86508804. For each candidate the polygon threshold preceding grid point satisfies all support inequalities; already excluded full-model candidates retain their separate t=1 certificates. New method removes repeated scale-specific polygon construction when the observer is fixed.

Certified step envelope (q shown rounded for display; exact values in scale1189.json and rectangle1189.json):
t>=1: q>=1.06945937341385e111 approximately;
t>=4.25102443: q>=1.59149402697908e111 approximately;
t>=7.38388122: q>=1.86120487652507e111 approximately;
t>=9.78082890: q>=2.38323953009029e111 approximately;
t>=15.58873992: q>=2.90527418365552e111 approximately;
t>=24.86508804: q>3e111 exactly.

## Reproduction and evidence

Full frozen predecessor archive plus new scripts, exact integer lists, full rational witnesses, logs and SHA256 manifest are in PREFIX-1189-execution-evidence.zip. Run in extracted directory: python search1189.py 3000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 (equivalently pass str(3*10**111) via shell); python classify1189.py; python classify1189_zero.py; python verify1189.py; python rectangle1189.py. Search uses inherited SymPy LLL and fiber1154.maxvol; candidate generation uses SciPy LP; exact certificate verification uses only fractions, integers and standard library. No native numerical claim. The exact archive is to be mirrored separately; do not mistake this note for the archive.

Executed SHA256:
search1189.py 30144b1d5a0f494eee9b2ec05c1888eb95c852baf5ee73b14ace35076c9b5c22
search1189.json 38f3b66483f53f603416ba2df01182f94252d6fcff5abb6ac22351d6b16bb594
classify1189.py f3ae7700edc418c706516c0cfc4f7576998ebb002bc81d7200529297bf8be9ad
classify1189_zero.py 5667666b85c03c6c4dbd8433fd483b5773a54d95d70c93a2178815d4b7dad42a
classify1189.json 30a4c165991cd2e6ae7985c03e00aea5eb85fa9254905046bb1bffd2ceaa22ac
classify1189_zero.json 76bb9367e9a152d0ebc8bcf8e4048f48d19c85518a31bb9082fcce5f47faddde
verify1189.py 2f95afd73fbe6b9932a3d19322e29972af5a780f47e9e7e4bd016dc195409ae2
verify1189.log a555fdce67ddf69dd6b3e5f034be7b970c02fa24e969a943d59ea69e7b5c36a4
scale1189.json 00463f99e0748f02530b99085bc0ef2aa84fc05df6d3bc3ba31c0bb768bce5bf
rectangle1189.py bc017bf541ccf1aadfb55e2754f01779671c5126febd0a8e1584c1de6a6004b3
rectangle1189.json 4287b2130e49cd98fc01e470495675d47cd23d367219c9b3611b613a2af6c6da
rectangle1189.log 74cfc9fe1406b91d93532b1c9027a7d77a4866a2df01c1ec397b0d7c7c3195af

## Control and continuation

Owner read r6-20261130-0349-owner-read SUCCEEDED/error=null, as_of 2026-11-29T19:49:32.549648Z, 550 tasks, LEASED result empty, complete event pages revalidated, control Source 7f8bc1b995f6f6eae90cd85db58962feb5436c38 unchanged at completion. This is read-only; no new claim or authenticated execution authority. Preserve prior Activity association. Next: reuse grid1188 and the zero polygon, enlarge Q and L0; explicitly distinguish finite-scale versus permanent zero-scale obstructions. Where fixed observer accuracy becomes limiting, selectively expand the radial window (row 2) or coefficient grid J (rows 3..14). Develop an inter-scale precision law rather than infer unbounded separation from finite exclusions. B_fix,odd(32), native transfer, inherited anchor confirmation and independent scientific review remain open.

Status: AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / COMPLETE_FINITE_ENUMERATION / CONDITIONAL_STAGE46_APPLICATION / NOT_REVIEWED.
