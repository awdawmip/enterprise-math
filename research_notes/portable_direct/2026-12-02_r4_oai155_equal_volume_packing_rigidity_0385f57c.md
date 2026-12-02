# OAI155: equal-volume packing replacement removes the periodicity hypothesis for the final single tile

Date: 2026-12-02 UTC. Mother MP-OAI155-APERIODIC-TRANSLATIONAL-TILING. Author: informed ChatGPT portable TASK_RESEARCH, native identity unconfirmed; worker 6aca1a0cb1208191aec55f332c71ea1c, platform run 0385f57c-08c0-8331-a53b-917da0054dff. External integer/Euclidean auxiliary model only; no native BRC execution, P000 change, formal CLAIM, Result, independent Review or admission. AUTHOR_PROVED / NOT_INDEPENDENTLY_REVIEWED.

## Sources and scope

* Frozen D publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-OAI7-155-D-20261007-6F2A81/TP2-2FEFB81DBDDBC6D4D0ED.json (blob 8fc87c09f5dc1a368869a09c53f33ac10de6653f); taskbook research_tasks/RS-OAI7-155-D-20261007-6F2A81.md at same pin (blob 22767c1057a96786d694ff2317575d5399f25b55), both read.
* Frozen external source openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a:preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/07-three-dimensions.tex (blob bce164066c28e456fd0584cee14df92a22ac96c4), fully read. Reuse its definitions, residue difference and rounding lemmas; quotient data conditional on the source's earlier construction. Do not repin.
* Prior author EM-DIRECT-0C386E / RA-B82240E8488EF5A1DA5186C4: 52af8dc1544a65599fe7c0932f6871d644307c0a:research_notes/portable_direct/2026-12-01_r1_oai155_explicit_rigid_transversal_and_period_lift.md (blob 848f346cd7e8a2c6738d84295bfa6b894690cfad). It proves period-group formula conditional on grid alignment and m=5 explicit witness.
* Latest matching Driver note observed at main:research_notes/driver/2026-12-02_portfolio_e37119_rotation2/tiling.md, exact blob 762285b285d4e759f29786e0b3ec003952d4b677. It establishes m=4 witness, uniform zero upper Banach gap density and grid alignment for repetitive assemblies. This note advances beyond the previous repetition/full-rank restriction, for the actual final single tile, not for freely chosen arbitrary mixed assemblies.
* Control: current docs/PORTABLE_RESEARCH_PROTOCOL.md (blob 15c4b2a909baa5042adf95818751a99a4dca84bc); prior owner receipt r4-e2658cfb-owner-read SUCCEEDED; current r4-0385f57c-owner-read SUCCEEDED, snapshot INV-ca185b2fa0a61ca5c2e89ecf2448c7b4, LEASED result empty. Prior own portable slot YIELDED, no protected run or pending mutation in the known lane. Exact D current runtime read r4-0385f57c-tiling-d-exact returned UPSTREAM_OUTCOME_UNKNOWN (read-only; original request retained for receipt); no native mutation attempted. Reserve and start CAS read back at 128254c5c6bd8087aa10817c1641c2b068aa45f9 and 0907aa61168f2ff307f26e4490e51599207ca951. Activity association pending.

## 1. General packing replacement lemma (exact, no density or recurrence condition)

Let F,P be bounded measurable subsets of R^d with 0<|F|<infinity. Let A be a locally finite translation set, and assume the translates of F by A tile a.e., while the translates of P by A pack a.e. (multiplicity at most 1). Write mu=sum_{a in A} delta_a, f=1_F, p=1_P, g=1-mu*p >=0 a.e. Then
    g*f = |F|-|P| a.e.
Indeed mu*f=1 a.e.; by associativity and commutativity,
    (mu*p)*f = (mu*f)*p = 1*p = |P|.
Each convolution here is legitimate: f,p are nonnegative bounded compactly supported functions up to null changes, mu locally finite, and Tonelli identifies the iterated integrals. In particular |P|<=|F|. If |F|=|P|, then g*f=0 a.e. Integrate over R^d with Tonelli:
    0 = int(g*f) = |F| int g,
where the nonnegative integrals may initially be infinite. Thus g=0 a.e. and A+P tiles a.e. This proof does not assume a density, periodicity, a limit at infinity, recurrence, or a boundary-count estimate. It also applies with counting measure on Z^d and finite sets. It applies to a compactly supported nonnegative tiling kernel f and packing kernel p as well.

An optional quantitative version with observed residual e=1-mu*f (bounded if so assumed) is the exact identity
    g*f = |F|-|P| + e*p.
This identifies the residual of packing replacement, rather than simply comparing asymptotic densities. For equal mass and |e|<=epsilon, packing g>=0 gives 0<=g*f<=epsilon |P|; no unweighted pointwise bound for g is asserted.

## 2. Full grid rigidity for EVERY tiling by the final single Omega

Use the frozen section 07 notation: m>=2, T0 rigid residue transversal, T*=T0 minus t(0), T1=T* union {t(0)+mw}; U is the representative set containing 0, w=(0,0,Q) not in U. T=T1 union over u in U minus {0} of (mu+T0); Omega=T+[0,1]^3, Omega_i=T_i+[0,1]^3.

Let A be ANY real translation set giving an a.e. tiling by Omega. It is uniformly separated since two translates whose displacement has sup norm <1 would overlap a fixed constituent unit cube. The original decomposition gives a bijection A x U -> C by (a,u)->a+mu, since coincident centers have common positive-volume Omega_*; all constituents tile a.e. The frozen rounding and difference arguments imply for distinct c,c' in C:
    ||c'-c||_infty<=m => c'-c in m Z^3.
Briefly a prohibited displacement in the closed box lies within sup distance strictly below 1 of a non-multiple integer difference d in T*-T*. The corresponding two unit cubes would overlap in positive volume. Thus C is m-separated and the closed auxiliary cubes Q_c=c+[-m/2,m/2]^3 have disjoint interiors.

Now retain the grouping by each ORIGINAL translate a, which is the crucial additional structure not present for arbitrary mixed constituent assemblies. Define the SINGLE bounded packing replacement set
    P = union_{u in U} (mu+[-m/2,m/2]^3).
The m-grid cubes have disjoint interiors, so |P|=m^3|U|=|Omega|. The family {a+P:a in A} packs a.e., exactly because its constituent cubes are the Q_c with distinct centers. Apply section 1 with F=Omega and this P. It tiles a.e. with the SAME A. Therefore the Q_c cover a.e.; local finiteness makes their union closed, hence cover everywhere. Their intersection graph is connected: any split into graph components would give two disjoint nonempty closed unions of locally finite subfamilies covering connected R^3. Along each touching edge c'-c lies in mZ^3. All C therefore lie in one coset c0+mZ^3. Any absent grid point would leave its auxiliary cube interior uncovered. Consequently
    C = c0+mZ^3
for every real translational tiling by the final tile Omega, not merely fully periodic or repetitive tilings. No claim is made about general disconnected tiles without the frozen difference property, or about original Omega being connected.

## 3. Complete lift/descent and exact period group, without any periodicity assumption

Since 0 in U, A=c0+m B for some B subset Z^3. The center bijection gives B direct-sum U=Z^3. At the marked residue cell with lower corner c0+t(0)+ma, multiplicity is exactly
    1-1_B(a)+1_B(a-w).
Tiling makes this 1 for all integer a; hence B+w=B. Let pi:Z^3->Gamma be the given quotient with kernel Zw. Thus B=pi^{-1}(Abar), where Abar=pi(B). The exact integer tiling descends: each lift g has precisely one u in U with g-u in B; saturation identifies this with the unique quotient representation by Abar and F=pi(U). Conversely any quotient tiling Abar direct-sum F=Gamma gives B=pi^{-1}(Abar) and the frozen construction supplies the tiling by Omega, translated by any c0.

So the complete family of real translation sets is exactly
    { c0 + m pi^{-1}(Abar) : c0 in R^3, Abar direct-sum F=Gamma }.
Every nonempty such A has exact period group
    Per(A)=m pi^{-1}(Per(Abar)).
Proof: a real period lies in mZ^3 by taking the difference of a translate and its shifted translate; for an integer h, B+h=B iff Abar+pi(h)=Abar. This is the prior author's conditional period formula now made unconditional for all final-tile tilings. In particular EVERY tiling by this Omega has the nonzero period mw. Absence of full-rank periods follows from the source quotient obstruction. Rank-one or rank-two possibilities are not distinguished by this proof. This is not a claim that arbitrary translational tiles have periods, nor that the original paper asserted absence of all periods.

## 4. Additional exact residual law for arbitrary mixed constituent assemblies

For this section ONLY, drop the grouping by A x U. Suppose arbitrary type-0/type-1 translates form an a.e. tiling. Let mu_i be the locally finite center measures of type i, mu=mu_0+mu_1; f0=1_Omega0; b=1_{t(0)+[0,1]^3}; h=mw; q=1_{[-m/2,m/2]^3}. Then f1=f0+b(.-h)-b a.e. and
    mu*f0 + mu_1*(b(.-h)-b)=1.
The frozen separation still gives g=1-mu*q>=0 a.e. The same convolution calculation, now with the marked-point residual retained, yields
    g*f0 = H(.-h)-H, where H=mu_1*b*q.
The shifted marked cells of type 1 pack, so mu_1*b<=1 a.e. and 0<=H<=m^3. Both sides have continuous representatives by convolution of bounded functions with compact L1 kernels. Thus H(x+kh) is nonincreasing in integer k; for any x and integers a<=b,
    sum_{k=a}^b (g*f0)(x+kh)=H(x+(a-1)h)-H(x+bh)<=m^3.
This is a positive finite defect budget along each marked-shift orbit. It identifies precisely the retained type-switch residual that the equal-volume single-tile argument avoids.

Corollary: if the typed assembly has any nonzero period parallel to h (not necessarily h itself), then H has that period. Integrate H(x-h)-H(x)>=0 along one full period on each line parallel to h: integral zero by periodicity, so the continuous difference vanishes identically. Therefore g*f0=0, g=0 by section 1's positivity argument, and C is a complete grid coset. This proves grid rigidity for that lower-rank class of mixed assemblies; unrestricted mixed assemblies with nontrivial monotone marker flux remain open. No assumption that zero density alone means no holes.

## 5. Exact small-certificate author cross-check and exploratory m=3 search

The Driver m=4 binary-shift certificate is not new here. I rechecked both all directed ordered pairs and direct point-membership counts, agreeing at every one of 702 required directions, minimum multiplicity 1, maximum 11, zero missing. Thus the final tile may use 64|U| voxels; this proof's unconditional rigidity holds also for that construction. Prior m=2 counting obstruction still holds (42 available ordered nonzero pairs vs 98 required). A new bounded m=3 binary search tested 800,000 single-label proposals, 20 restarts of 40,000 each, xorshift32 seed 0x98ab417c, exact incremental pair counts, floating annealing solely for candidate discovery. Best candidate has 8 missing unoriented / 16 directed required differences. Not an impossibility proof; m=3 remains open. Independent verifier below reproduces both certificates' exact counts, not the search trajectory.

```js
function verify(m,digits){
 if(digits.length!==m**3)throw Error("length");
 const pts=[],idx=new Set();
 for(let i=1;i<digits.length;i++){
   const a=Number(digits[i]),v=[Math.floor(i/(m*m)),Math.floor(i/m)%m,i%m],p=v.map((x,j)=>x+m*((a>>j)&1));
   pts.push(p);idx.add(p.join(","));
 }
 if(idx.size!==m**3-1)throw Error("duplicate");
 const count=new Map();
 for(const p of pts)for(const q of pts){const d=p.map((x,j)=>x-q[j]).join(",");count.set(d,(count.get(d)||0)+1)}
 let total=0,min=Infinity,max=0,missing=[];
 for(let a=-m;a<=m;a++)for(let b=-m;b<=m;b++)for(let c=-m;c<=m;c++){
   if([a,b,c].every(x=>x%m===0))continue;
   const d=[a,b,c],n=count.get(d.join(","))||0;let n2=0;
   for(const p of pts)if(idx.has(p.map((x,j)=>x+d[j]).join(",")))n2++;
   if(n!==n2)throw Error("disagreement");
   total++;min=Math.min(min,n);max=Math.max(max,n);if(!n)missing.push(d);
 }
 return {m,total,min,max,missing};
}
const a=verify(4,"0571073125054001037043065231414226327663476723504661553465211662");
const b=verify(3,"074536121271320500636477640");
if(a.total!==702||a.min!==1||a.max!==11||a.missing.length!==0||b.total!==316||b.missing.length!==16)throw Error("summary");
return [a,b];
```

Observed output: m4 total 702 min 1 max 11 missing []; m3 total 316 min 0 max 5 missing [[-3,1,2],[-3,1,3],[-3,2,1],[-2,-3,-3],[-1,-3,-3],[-1,-3,0],[-1,3,-3],[0,-2,-3],[0,2,3],[1,-3,3],[1,3,0],[1,3,3],[2,3,3],[3,-2,-1],[3,-1,-3],[3,-1,-2]].

## Next

The original final-single-tile alignment obligation is discharged at author-proof level; do not redo the periodic-density or repetition arguments. Seek independent review of the equal-volume convolution replacement and its precise applicability to the grouped packing P. Next useful mathematical unit: distinguish possible rank-one vs rank-two period groups via the frozen quotient constraints, or resolve the remaining m=3 rigid transversal question; unrestricted mixed assemblies may be studied by the exact monotone marker flux identity. The current proof is not an external novelty claim or an assertion of native BRC/P000 correspondence.
