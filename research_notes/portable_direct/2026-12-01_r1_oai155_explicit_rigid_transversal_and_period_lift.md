# OAI155 — explicit small rigidity gadget and exact period-lift scope
Date: 2026-12-01 UTC. Author EM-DIRECT-0C386E / RA-B82240E8488EF5A1DA5186C4. Independent portable external-model mathematics; NOT_REVIEWED, not a formal Task Result, no native P000/BRC claim.
Mother: MP-OAI155-APERIODIC-TRANSLATIONAL-TILING. Allocated publication: enterprise-math@7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-OAI7-155-D-20261007-6F2A81/TP2-2FEFB81DBDDBC6D4D0ED.json (blob 8fc87c09f5dc1a368869a09c53f33ac10de6653f); taskbook same commit research_tasks/RS-OAI7-155-D-20261007-6F2A81.md (blob 22767c1057a96786d694ff2317575d5399f25b55).
Frozen source: openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a, preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/06-stacking.tex (blob f3d57d950997466dc1ab6899242f46b08b2c64c7) and 07-three-dimensions.tex (blob bce164066c28e456fd0584cee14df92a22ac96c4); SOURCE_MAP.json same enterprise-math pin (blob ce7a7b09af1be6e8f7db1f38be4ce17c6f2d1f77). Both sections fully read. No new assumption about the paper's earlier construction; all statements below conditional on its declared quotient data. External Euclidean model only; P000 remains unchanged.
Owner read r1-342f04c5-owner-observation SUCCEEDED, snapshot INV-ecd523d61061529c4388c98d703fc0d5 as of 13:03:44.594482 UTC, 552 tasks, LEASED list empty; own recovery r1-342f04c5-own-recovery: no runs or pending own mutations. No formal claim.

## 1. Improved analytic bound for the rigid representatives lemma (07)
Let m>=2. For v in {0,...,m-1}^3 take t(v)=v+m h(v) with h(v) in {0,1}^3, T0={t(v)}, T*=T0 minus t(0). Desired D={d in Z^3: ||d||_infty<=m, d not in m Z^3}.
For a pair u,v satisfying v-u=d mod m, each coordinate of d-(v-u) lies in [-(2m-1),2m-1] and is divisible by m; hence quotient belongs to {-1,0,1}, not merely [-2,2]. Independent uniform bits for each coordinate of h make the prescribed difference with probability 1/4 for +/-1 or 1/2 for zero. Thus each disjoint pair realizes d with probability at least 1/64.
Take m=11 prime. Translation by d mod 11 consists of 11^2 cycles of length 11. Each gives 5 disjoint ordered adjacent pairs, 605 in all; discard at most one containing residue zero, leaving 604 independent trials. |D|=23^3-27=12140. Union bound <=12140(63/64)^604 < 1, verified by exact integer inequality 12140*63^604 < 64^604 (approx 0.897855134236719, approximation not used for proof). Hence a binary-shift transversal exists already at m=11, with all coordinates in [0,21]. No dependence on Q or U.

## 2. Explicit exact m=5 certificate, stronger than the existence bound
Use lexicographic order i=25*x+5*y+z for x,y,z in 0..4. The following 125-character string gives an octal digit a_i; define h(v)=(a_i&1,(a_i>>1)&1,(a_i>>2)&1). Then t(v)=v+5h(v) belongs to [0,9]^3. All 125 residues are distinct, t(0) is omitted for the difference condition. Candidate found by deterministic xorshift32 search (seed 499; discovery is not proof). Exact exhaustive validation of the supplied digits, independently of discovery, yields:
```
43073271016005025366157137642373702271671301135070376040567016605604745263226435205455113356527341275146221661334645452355722
```
124 retained points. All 1304 requested directed differences (11^3-27) occur; minimum multiplicity 1, maximum 18. Histogram multiplicity -> number of directions: {1:34,2:86,3:110,4:186,5:154,6:158,7:190,8:102,9:92,10:70,11:30,12:34,13:28,14:12,15:8,16:6,17:2,18:2}. Pair-enumeration and independent point-membership algorithms both give zero missing. For m=4 a search of 5000 xorshift32 seeds found no successful binary witness (best missing 18), not a lower bound.
Reproduction (JS, exact small integer computations; no native BRC or physical claim):
```js
const m=5, digits="43073271016005025366157137642373702271671301135070376040567016605604745263226435205455113356527341275146221661334645452355722";
if(digits.length!==125||!/^[0-7]+$/.test(digits))throw Error("input");
let pts=[],set=new Set();
for(let i=1;i<digits.length;i++){
 const h=Number(digits[i]),v=[Math.floor(i/25),Math.floor(i/5)%5,i%5];
 const t=v.map((x,j)=>x+m*((h>>j)&1));
 pts.push(t);set.add(t.join(","));
}
if(set.size!==124)throw Error("residues");
let total=0,min=Infinity,max=0,hist={};
for(let a=-m;a<=m;a++)for(let b=-m;b<=m;b++)for(let c=-m;c<=m;c++){
 if(a%m===0&&b%m===0&&c%m===0)continue;
 let n=0;
 for(const t of pts)if(set.has([t[0]+a,t[1]+b,t[2]+c].join(",")))n++;
 if(!n)throw Error("missing "+[a,b,c]);total++;min=Math.min(min,n);max=Math.max(max,n);hist[n]=(hist[n]||0)+1;
}
if(total!==1304||min!==1||max!==18)throw Error("summary");
if(!(12140n*63n**604n<64n**604n))throw Error("analytic bound");
console.log({total,min,max,hist});
```
For any given U, w=(0,0,Q) obeying the paper's representative conditions, substitute this T0 in the exact construction T=T1 union over u in U minus {0} of (5u+T0), T1=T* union {t(0)+5w}. Same disjointness proof by residues and w notin U. |T|=125|U|; hence the last rigidification step has an explicit constant overhead 125, no probabilistic search necessary. This is a bound on voxel cardinality, not diameter (depends on U,w), not connectedness, not minimal possible m, not an estimate of the original entire tile construction.

## 3. Stacking: exact fibers rather than conflating periodic existence with individual solutions
For 06 let H abelian, K finite cyclic, E_nu partition K, all E_nu-E_nu=K, F_nu finite nonempty. A stacked tiling B projects injectively to A: same-color contributions would overlap; at each g each color contributes at most once, and coverage cardinalities force exactly once each. Thus A tiles with all F_nu. More precisely every B is a graph of a unique label phi:A->K over such A, and it is a stacked tiling iff for each g the family {phi(a_nu(g))+E_nu}_nu partitions K, where a_nu(g) is the unique A-summand of g in A+F_nu. Necessity follows by taking the fiber at g; sufficiency by reversing the fiber argument. For any common solution phi=0 always works.
For a fixed graph B, (h,k) is a period iff A+h=A and phi(a+h)=phi(a)+k for every a in A. Thus projection of Per(B) lies in Per(A), is injective on Per(B) (a nonempty graph cannot have a nonzero pure vertical period), but need not be onto. Counterexample H=Z, K=Z/2, s=1, F1={0}, E1=K; A=Z, phi(0)=1, phi(a)=0 otherwise. B tiles but has no nonzero period: for h nonzero choose a outside {0,-h} giving k=0, then a=0 contradicts; h=0 forces k=0. A has full periods. This does not contradict 06's existential bidirectional full-periodicity assertion: canonical constant-label lift is periodic. It identifies exactly the residual label data lost by projection.

## 4. 07 grid-aligned period groups (all ranks)
For any common quotient tiling A+F=Gamma uniquely, B=pi^{-1}(A) yields B+U=Z^3 uniquely, B+w=B; the moved marked point preserves multiplicity at every residue-zero cell. Conversely for ANY tiling of Omega=T+[0,1]^3 whose constituent centers form c0+mZ^3, the original translation set has form c0+mB. The center bijection gives B+U=Z^3 uniquely. The open marked cell t(0)+ma has multiplicity 1-1_B(a)+1_B(a-w), forcing B+w=B, so A=pi(B) is a quotient tiling. The same argument applies to discrete tilings with grid-aligned constituent centers. No periodicity is used after grid alignment.
Exact period group: Per(c0+m pi^{-1}(A))=m pi^{-1}(Per(A)). Proof: translation set nonempty in c0+mZ^3 so any real period is in mZ^3. For integer h, B+h=B iff A+pi(h)=A, by saturation and surjectivity. Thus kernel direction mw is always a period for this class, while full-rank period is equivalent to finite-index quotient period (surjective quotient with kernel included). No claim of absence of rank-1 periods. The 07 grid lemma proves grid alignment for fully periodic assemblies via equal-volume fundamental-domain integration; this is sufficient for the paper's full-periodicity exclusion. It does not assert alignment for arbitrary nonperiodic assemblies. Arbitrary real translations, connectivity, and P000 native correspondence are not inferred.
## Next
Investigate whether grid alignment can be extended to arbitrary assemblies or lower-rank periodic assemblies, or find an exact non-grid counterexample; the fundamental-domain volume argument cannot simply be reused for non-full-rank groups. Optional m=4 witness/obstruction remains open. No need to repeat m=5 certificate. No formal task, theorem admission, or independent review claimed.
