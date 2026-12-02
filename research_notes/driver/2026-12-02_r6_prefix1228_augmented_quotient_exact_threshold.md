# PREFIX-1228 independent exact quotient threshold and missing time-generator cuts

2026-12-02. EM-DVR-DEBB5E, informed PORTABLE contribution under MP-R6-BFIXODD32. Source author's clearance and this new auxiliary theorem are distinct. Prior exposure disclosed; not an independent decisive native Result review. No native X6 transfer, no new CLAIM, no B_fix,odd(32) theorem.

## Fixed source and scope

- e65f2a009364bb218c9375f3b1807f9d7f3a4541:research_notes/portable_direct/2026-12-01_r6_prefix1228_radial_clearance.md (blob ba7d95f01b3f62b266e88d8783f26b826351430f), PREFIX-1228 source author's complete finite 70-row cover, reported 25 inherited exclusions and 45 new exclusions.
- d700878781fa94df19d0b419bf33cdb1c9ed0ed7:research_notes/portable_direct/2026-12-01_r6_prefix1228_replay.py (blob bdaca6775b92a39842bc325bb89c1ae187576053). Actual source and replay code read. The nested ZIP/GMP inputs and original 70-row enumeration were NOT executed by this Driver.
- Retain all frozen Stage46, anchor, analytic density, affine transfer and primitive arithmetic reduction hypotheses of PREFIX-1228. Its external auxiliary model has 15 rows, rank-12 shared column matrix C, 15 positive independent radii e_i, shared z_c and independent z_e with coordinates bounded by 1; time columns a,b with alpha in [0,t^-2], beta in [0,t^-1].
- The result below is a theorem in that external rational auxiliary model, not a native BRC or X6 calculation.

## Exact finite quotient criterion

Write v=A(p/q-r)+B(h/q-u)-m. Let H be any rational 3-by-15 matrix of rank 3 with kernel im(C); set w=Hv, q_i=H standard_basis_i, a'=Ha, b'=Hb and s=1/t>=0 (s=0 is the limit). Set

Z(s)=sum_i [-e_i q_i,e_i q_i] + [0,s^2 a'] + [0,s b'].

Original feasibility implies w in Z(s). Conversely quotient membership is exactly original feasibility with z_c *unbounded*: if w belongs to the sum, choose its box coefficients, and the difference v-diag(e)z_e-alpha*a-beta*b belongs to ker(H)=im(C). This does not establish bounded z_c feasibility. Positive e_i and rank(H)=3 imply the error generators span the entire quotient.

Form D={q_i : 1<=i<=15} union {a',b'}. For each unordered pair of linearly independent elements d1,d2 include both signed cross products n=+/- (d1 cross d2). Discard zero cross products; duplicates can be removed by primitive integer normalization. Let

E_n=sum_i e_i |n.q_i|, A_n=max(0,n.a'), B_n=max(0,n.b'), delta_n=n.w-E_n.

Then for every s>=0, exactly

w in Z(s) iff delta_n <= A_n s^2+B_n s for all these n.              (1)

Proof: support in direction n is E_n+A_n s^2+B_n s, by independence of segment coefficients. Z(s) is a full-dimensional convex zonotope even at s=0. Its face exposed by n is the sum of endpoint choices for generators not perpendicular to n and entire segments for generators perpendicular to n. Thus a facet is a translate of a zonotope whose nonzero perpendicular generators span dimension two; two of those generators are independent. The facet normal is proportional to their cross product. All facet halfspaces suffice for membership of a full-dimensional bounded polytope (e.g. convex hull of its finitely many corner sums). Our fixed set includes every facet normal for every s>=0, including s=0, because actual generators have the same direction as members of D or vanish. Every additional inequality is a valid support inequality. This proves (1). No sampling of t and no LP is needed. At most C(17,2)=136 unoriented normals (272 signed) before deduplication, versus at most C(15,2)=105 from error columns alone.

## Exact time threshold and arithmetic-cover use

For a fixed primitive row define r_n=0 when delta_n<=0; r_n=+infinity when delta_n>0 and A_n=B_n=0; for the remaining cases define

- if A_n=0, r_n=delta_n/B_n;
- if A_n>0, r_n=2 delta_n/(B_n+sqrt(B_n^2+4 A_n delta_n)).

The denominator in the second branch is positive. Each right-hand side of (1) is nondecreasing on s>=0 and strictly increasing whenever at least one coefficient is positive. It follows that the exact feasible quotient-time set is [max_n r_n,+infinity) in s, or empty for an infinite maximum. In t>0 it is (0,1/max_n r_n] if the maximum is positive finite, all t if zero, or empty if infinite. The closed endpoint matters: strict exclusion of all t>=T is equivalent to failure of (1) at s=1/T. Testing at rational T is pure rational arithmetic, no numerical radical evaluation required. This yields a uniform all-time-infeasible certificate if some positive delta has A=B=0. It does not infer such a row exists in the actual 70-row cover.

For q>0 and a fixed rational T, every signed support inequality on w=H[A(p/q-r)+B(h/q-u)-m] becomes a rational homogeneous linear inequality in (p,h,q) after multiplication by q; clear denominators. Thus all of the augmented quotient constraints can be inserted into an integer-chart cover expansion *before* expensive full bounded-shared checks. Any original feasible row must satisfy every such inequality; rejecting a row by any one cut remains sound at all t>=T. This strengthens the quotient relaxation with at most 31 additional unoriented pairs involving the two time directions. It does not increase the covered q range absent a new complete outer enumeration.

## Strictness example

In a 3-D auxiliary quotient take q_1,q_2,q_3 the standard coordinate vectors, all e=1, a'=(1,1,0), b'=(0,0,1), s=1 and w=(2,-1,0). The three old error-pair normal tests (the signed coordinate axes) hold: x,y,z in [-1,2]. But n=(1,-1,0), supplied by the time direction a' and q_3, has n.w=3 and support E_n+A_n+B_n=2+0+0=2. Thus w is not in Z(1); indeed this cut excludes it for every s>=0. The example embeds into the 15-row rank-12 shared-column setting by adjoining 12 independent dummy shared axes. This is a counterexample to sufficiency of the error-only normal family, NOT a counterexample to PREFIX-1228's one-sided exclusion logic.

For w=(3/2,3/2,0) in the same model, the exact quotient threshold is s>=sqrt(1/2) (take alpha=1/2, error=(1,1,0); the x bound requires s^2>=1/2). Thus t<=sqrt(2). This illustrates the algebraic endpoint.

## Actual exact independent computation on synthetic quotient instances

Three explicitly specified generator families, s=0,1/2,1,2 and every integer w in [-3,3]^3. BigInt cross products and support comparisons crosschecked against direct bounded-box feasibility via Cramer's rule. For oracle completeness: if Gz=w with 0<=z<=1 is feasible, a vertex exists. Its strictly interior coordinates have independent columns (otherwise perturb in a dependence direction in both signs), hence at most 3. Extend those independent columns to a 3-column basis, with all other coordinates fixed to endpoints. Enumerating each invertible triple and all complementary endpoint choices covers a vertex; the oracle checks the three Cramer ratios in [0,1]. This is independent of the support-facet criterion.

Actual output: {"tests":4116,"feasible":1475,"oldFalsePositive":200,"summaries":[{"s":"0/1","tests":343,"feasible":27,"oldFalsePositive":0,"oracleBases":4},{"s":"1/2","tests":343,"feasible":27,"oldFalsePositive":0,"oracleBases":24},{"s":"1/1","tests":343,"feasible":56,"oldFalsePositive":8,"oracleBases":24},{"s":"2/1","tests":343,"feasible":95,"oldFalsePositive":30,"oracleBases":24},{"s":"0/1","tests":343,"feasible":65,"oldFalsePositive":0,"oracleBases":32},{"s":"1/2","tests":343,"feasible":81,"oldFalsePositive":3,"oracleBases":144},{"s":"1/1","tests":343,"feasible":161,"oldFalsePositive":36,"oracleBases":144},{"s":"2/1","tests":343,"feasible":179,"oldFalsePositive":48,"oracleBases":144},{"s":"0/1","tests":343,"feasible":107,"oldFalsePositive":0,"oracleBases":32},{"s":"1/2","tests":343,"feasible":144,"oldFalsePositive":5,"oracleBases":152},{"s":"1/1","tests":343,"feasible":252,"oldFalsePositive":28,"oracleBases":152},{"s":"2/1","tests":343,"feasible":281,"oldFalsePositive":42,"oracleBases":152}]}.

```js
function check() {
 const add=(x,y)=>x.map((v,i)=>v+y[i]),sub=(x,y)=>x.map((v,i)=>v-y[i]),mul=(x,k)=>x.map(v=>v*k),dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0n),cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]],det=(x,y,z)=>dot(x,cross(y,z)),abs=x=>x<0n?-x:x,zero=[0n,0n,0n];
 const families=[
  [[[1,0,0],[0,1,0],[0,0,1]],[1,1,0],[0,0,1]],
  [[[1,0,0],[0,1,0],[0,0,1],[1,-1,1]],[1,2,0],[-1,0,2]],
  [[[1,1,0],[0,1,1],[1,0,1],[2,-1,0]],[0,-1,2],[2,1,-1]]
 ].map(([q,a,b])=>[q.map(x=>x.map(BigInt)),a.map(BigInt),b.map(BigInt)]);
 let tests=0,feasible=0,oldFalsePositive=0;const summaries=[];
 for(const [q,a,b] of families)for(const [num,den] of [[0n,1n],[1n,2n],[1n,1n],[2n,1n]]) {
  const D=den*den, errors=q.map(x=>mul(x,D)), A=mul(a,num*num),B=mul(b,num*den), cols=[...errors.map(x=>mul(x,2n)),A,B],shift=errors.reduce(add,zero),dirs=[...q,a,b],normals=[],old=[];
  for(let i=0;i<dirs.length;i++)for(let j=i+1;j<dirs.length;j++){const n=cross(dirs[i],dirs[j]);if(n.some(x=>x!==0n)){normals.push(n,mul(n,-1n));if(j<q.length)old.push(n,mul(n,-1n));}}
  const support=n=>errors.reduce((s,x)=>s+abs(dot(n,x)),0n)+(dot(n,A)>0n?dot(n,A):0n)+(dot(n,B)>0n?dot(n,B):0n);
  const cuts=normals.map(n=>[n,support(n)]),oldCuts=old.map(n=>[n,support(n)]);
  const bases=[];
  for(let i=0;i<cols.length;i++)for(let j=i+1;j<cols.length;j++)for(let k=j+1;k<cols.length;k++){
   const X=cols[i],Y=cols[j],Z=cols[k],d=det(X,Y,Z);if(!d)continue;const sign=d<0n?-1n:1n,denom=abs(d),adj=[cross(Y,Z),cross(Z,X),cross(X,Y)].map(v=>mul(v,sign)),rest=cols.filter((_,r)=>r!==i&&r!==j&&r!==k),corners=[zero];
   for(const v of rest){const next=corners.map(w=>add(w,v));corners.push(...next)}
   for(const corner of corners)bases.push([adj,denom,corner]);
  }
  let local=0,lf=0,lo=0;
  for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++)for(let z=-3;z<=3;z++){
   const v=mul([BigInt(x),BigInt(y),BigInt(z)],D),w=add(v,shift);
   const byCut=cuts.every(([n,h])=>dot(n,v)<=h),byOld=oldCuts.every(([n,h])=>dot(n,v)<=h);
   const byOracle=bases.some(([adj,denom,corner])=>{const t=sub(w,corner);return adj.every(n=>{const u=dot(n,t);return u>=0n&&u<=denom})});
   if(byCut!==byOracle)throw Error("mismatch");
   if(byCut){lf++;feasible++} if(byOld&&!byCut){lo++;oldFalsePositive++}local++;tests++;
  }
  summaries.push({s:num.toString()+"/"+den.toString(),tests:local,feasible:lf,oldFalsePositive:lo,oracleBases: bases.length});
 }
 return {tests,feasible,oldFalsePositive,summaries};
}
check();
```

## Frontier and limits

The source's 45 new strict exclusions remain as reported, because only the necessity of old cuts was used there. This contribution does not independently reproduce those 45 ratios or their complete outer cover. It proves a stronger exact rank-three *quotient* screen, a finite algebraic time-threshold formula, and gives exact synthetic falsifiers of the weaker error-only membership criterion. Next: insert the additional signed cut pairs in the expanded complete integer chart for q<=10^140, with frozen source data and all original premises. For quotient survivors, retain the original bounded 12 shared variables; do not infer full feasibility or an unconditional B_fix,odd(32) result. Current mathematical subunit complete; parent OPEN. No formal task/result/acceptance mutation.
