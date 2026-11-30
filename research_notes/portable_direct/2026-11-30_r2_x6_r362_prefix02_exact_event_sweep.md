# X6 R362 — prefix [0,2] closure by exact projective event sweep

2026-11-30. Informed independent TASK_RESEARCH; author proof and computation, NOT_REVIEWED. Auxiliary static observer algebra only, not native dynamics or native residual attribution. P000 unchanged. Researcher identity and Activity association unconfirmed. No shared Task/CLAIM/Result/Review mutation. Exact control read r2-20261130-1710-x6-read SUCCEEDED at 2026-11-30T09:11:08.213578Z, Source 29208c2eb82bbbd2c4885ec31fa3be248c9de6ed, NO_CANONICAL_PUBLICATION_DIRECTORY; native owner projection not evaluated and execution_authorized=false. Authenticated transport checked, no borrowed identity. Global main db611f8002f2e4548c0f7fd1a1d74c4892854418 entry blobs verified against main reads (25ae05640c7920104820dba91a1df5e9fafca25e,108cd58e0458070b5f1a8171d2f66c8c3d0aa613). P000 V4 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source V5 bcc2590d3168a28f72e8b9f0f9b1f76faadcd488, ACTIVE worldview, role, joint/residual and portable/continuation/method rules read. Parent R361 at f84f6ead56a3789145bdf27b4c9d3066a42b5dae:research_notes/portable_direct/2026-11-30_r2_x6_r361_prefix01_four_zero_cut_singleton.md, blob 3146a84914cab8577e1a42ab74275a74c1241eac matched main. Frozen executable pins:
- R354 134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md, blob 74919f1ff542f7d56ecb2f55025909937bd2506f.
- R360 969acf227e3bd521e4bd885cd2c42327550ce914:research_notes/portable_direct/2026-11-30_r2_x6_r360_five_zero_closure_four_zero_pilot.md, blob 7dd37154b7b1600a681a1da61c13a58e5529fb2f.
51 endpoints, 49 edge identities, 98 directed germs, 47 joint labels, 1028 rays and 2225 linear bank unchanged.

## Exact event sweep theorem

For an admissible four-set Z, use the R360 pencil U,W. In affine parameter lambda=t/s (s>0), for each directed germ the three lexicographic expressions are linear functions A_j+B_j lambda. Let j be the first not identically zero. On every open arc its sign determines the germ. At negative infinity the sign is sign(-B_j) if B_j !=0, and sign(A_j) otherwise. Every finite root of this leading function is simple. For each finite critical value r, store the exact directed bitset D_r of germs with a leading zero there, and E_r subset D_r whose first nonzero fallback at r is positive. Evaluate fallback by homogeneous integer substitution at the normalized rational root. Let P be the positive mask in the arc immediately to the left of r. Then
- singleton positive mask = (P minus D_r) union E_r, when the point is nonsingular and exactly-four;
- next open arc mask = P symmetric-difference D_r.
Proof: unaffected leading expressions have the same sign on both sides and at the root; each affected leading expression reverses sign across its simple root, and at that root only its lexicographic fallback controls its sign. Nonsingularity ensures the triple cannot all vanish at an admissible parameter: otherwise the conic contains the auxiliary connecting line. Outside-endpoint roots and the three singular members are marked before the sweep using R360; exactly those singletons are invalid (singular takes precedence in counts). Infinity W is singular, so there is no valid singleton there. All open arcs are valid by construction. The two finite tails are separate arcs because infinity is a removed singular member. Every bit of all 98 directed germs is preserved; the negative mask is the complement, and pair canonicalization only quotients simultaneous sign reversal. Thus all full joint masks and the R354 necessary recursion are unchanged, including the exceptional singleton states of R361.

The sweep eliminates repeated evaluation of every germ and every endpoint at every parameter representative: construct at most one leading event per germ and up to 47 outside-root and three singular-root insertions, sort exact rational roots, then update masks by bit operations. For G germs, R critical positions and coefficient bit length L, the representation phase has O(G+51) constant-dimension integer-form evaluations, O(R log R) rational comparisons (cross products, not float), O(R) bit-mask updates of width G; gcd normalization and bit costs depend on L. The original representative method evaluates O(R(G+51)) constant-dimension forms in this stage. This is a scoped reduction in repeated form evaluation, not a total runtime or bit-complexity bound for the unchanged capacity recurrence. The recurrence still handles each distinct canonical pair. No claim of measured wall-time speedup.

## Computation

All 1128 quadruples [0,2,k,l] with 3<=k<l<=50, none of the R360 pilots. Four disjoint ranges below; bank and memo shared inside blocks of at most 24 four-sets, reset between blocks/ranges. New sweep used throughout. On the first 24 sets, the old R360 full-representative algorithm was additionally executed with the same block size; per-set skip status and germRoots, allRoots, samples, singular, extra, direct, recursive, survive, uniqueMasks counts agreed exactly. This is an aggregate per-set crosscheck, not an independent review nor a per-mask equality test; the proof above establishes the exact representation equivalence. Every new distinct pair was crosschecked for the original joint-label capacity using the frozen tag masks. No midpoint refinement.

Rows [kLo,kHi,sets,skip,germRoots,allRoots,samples,singular,extra,direct,recursive,survive,uniqueMasksSum,validPoints,validArcs,novelPointMasksSum,cut,events,nonzeroFallbacks,capacityChecks,memoMisses]:
```json
[[3,8,267,22,12639,12885,25770,735,10403,13798,834,0,12641,1747,12885,2,1794,24010,23892,3376978,6612],[9,20,426,64,17790,18356,36712,1086,15192,19000,1434,0,17790,2078,18356,0,2123,35476,35324,3867976,7392],[21,35,330,47,14147,14541,29082,849,12001,14571,1661,0,14148,1691,14541,1,1772,27734,27456,4582493,8763],[36,49,105,14,4275,4432,8864,273,3666,4456,469,0,4276,493,4432,1,497,8918,8894,1492737,2954]]
```
Totals starting at sets:
```json
[1128,147,48851,50214,100428,2943,41262,51825,4398,0,48855,6009,50214,4,6186,96138,95566,13320184,25721]
```
All survivors empty. Four pencils had one canonical singleton mask absent from every open arc of that same pencil: [0,2,3,8], [0,2,7,15], [0,2,21,29], [0,2,37,39]. These were checked (not discarded), all excluded. No claim of globally unique masks or novel theorem from these four observations. The sum of uniqueMasks is per-pencil, not global. With R361's 1133 already completed admissible pencils, 2114 of 227577 admissible pencils now excluded, 225463 remain. The previously inventoried 22323 collinear four-sets remain geometrically impossible. Mother 1<=K6<=2 unchanged.

## Executed reproduction

Read frozen R354 and R360 as UTF-8 strings. Extract first JS fence using /\x60\x60\x60js\n([\s\S]*?)\x60\x60\x60/. Take R354 prefix before " const col=" as base. The following is the executed new body:
```js

const z=first;
if(z.some((i,a)=>z.some((j,b)=>b>a&&z.some((k,c)=>c>b&&!dot(L[i][j],P[k])))))return {z,skip:"collinear"};
const [i,j,k,l]=z,U=prod(L[i][j],L[k][l]),W=prod(L[i][k],L[j][l]),uv=h=>[dot(U,h),dot(W,h)];
const roots=new Map(),get=v=>{v=norm(v);let k=v.join();if(!roots.has(k))roots.set(k,{v,bits:0n,plus:0n,extra:false,singular:false});return roots.get(k)},root=([a,b])=>a||b?get([b,-a]):null;
const full=(1n<<BigInt(germs.length))-1n;let pos=0n,events=0,pointFallbacks=0;
for(const [a,b,bit,h] of germs){
 let forms=[M[a],h,M[b]].map(uv),idx=forms.findIndex(v=>v.some(Boolean));assert(idx>=0,"zero germ");
 let [A,B]=forms[idx];if(sg(B?-B:A)>0)pos|=bit;
 let r=root(forms[idx]);r.bits|=bit;events++;
 let [s,t]=r.v,sgn=0;for(let n=idx+1;n<3&&!sgn;n++)sgn=sg(s*forms[n][0]+t*forms[n][1]);
 if(sgn>0)r.plus|=bit;
 if(sgn)pointFallbacks++;
}
const germRoots=roots.size;
for(let n=0;n<P.length;n++)if(!z.includes(n)){let r=root(uv(M[n]));assert(r,"extra basepoint");r.extra=true}
const q3=prod(L[i][l],L[j][k]);let p=-1,q=-1;for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)if(p<0&&U[a]*W[b]!==U[b]*W[a]){p=a;q=b}
assert(p>=0,"independent");get([q3[p]*W[q]-q3[q]*W[p],U[p]*q3[q]-U[q]*q3[p]]).singular=true;get([1n,0n]).singular=true;get([0n,1n]).singular=true;
const finite=[...roots.values()].filter(r=>r.v[0]).sort((a,b)=>sg(a.v[1]*b.v[0]-b.v[1]*a.v[0]));
let singular=0,extra=0,direct=0,recursive=0,survive=0,masks=new Map(),survivors=[],arcKeys=new Set(),pointKeys=new Set(),validArcs=0,validPoints=0;
function check(pos,kind){let [a,b]=canon(pos,full^pos),k=key(a,b);if(kind==="arc"){arcKeys.add(k);validArcs++}else{pointKeys.add(k);validPoints++}
let state=masks.get(k);if(state===undefined){let ca=count(a),cb=count(b);assert(ca===tags.filter(t=>t&a).length&&cb===tags.filter(t=>t&b).length,"count crosscheck");state=Math.max(ca,cb)>31?"direct":!(can(a,5)&&can(b,5))?"recursive":"survive";masks.set(k,state)}
if(state==="direct")direct++;else if(state==="recursive")recursive++;else{survive++;survivors.push({mask:k,kind})}}
check(pos,"arc");
for(const r of finite){if(r.singular)singular++;else if(r.extra)extra++;else{assert(r.bits,"no event at valid point");check((pos&~r.bits)|r.plus,"point")}pos^=r.bits;check(pos,"arc")}
const inf=roots.get("0,1");assert(inf&&inf.singular,"infinity");singular++;
let cut=E.filter(([a,b])=>z.includes(a)!==z.includes(b)).length;assert(roots.size<=50+cut&&validPoints<=cut,"cut bound");
return {z,germRoots,allRoots:roots.size,samples:2*roots.size,singular,extra,direct,recursive,survive,uniqueMasks:masks.size,checks,calls,survivors,validPoints,validArcs,novelPointMasks:[...pointKeys].filter(k=>!arcKeys.has(k)).length,cut,events,pointFallbacks};
}

```
Use the following wrapper with the body above (as a string) and the extracted base. The old comparison uses the unmodified first R360 JS fence as body.
```js
const make=body=>new Function("sets",base+"\nconst results=[];for(const first of secondStart){let c0=checks,m0=calls;const r=(()=>{"+body.trimEnd().slice(0,-1)+"})();if(!r.skip){r.checks-=c0;r.calls-=m0;}results.push(r)}return results;}\nreturn run(P,E,N,0,sets,0);");
const go=make(body),orig=make(old);let sets=[];for(let k=3;k<51;k++)for(let l=k+1;l<51;l++)sets.push([0,2,k,l]);
let fields=["germRoots","allRoots","samples","singular","extra","direct","recursive","survive","uniqueMasks","validPoints","validArcs","novelPointMasks","cut","events","pointFallbacks"];
let test=sets.slice(0,24),n=go(test),o=orig(test);for(let i=0;i<n.length;i++){for(const f of ["skip",...fields.slice(0,9)])if(n[i][f]!==o[i][f])throw Error("mismatch "+JSON.stringify([n[i],o[i],f]))}
for(const [lo,hi] of [[3,8],[9,20],[21,35],[36,49]]){let ss=sets.filter(z=>z[2]>=lo&&z[2]<=hi),rows=[];for(let i=0;i<ss.length;i+=24)rows.push(...go(ss.slice(i,i+24)));let vals=Object.fromEntries([...fields,"checks","calls"].map(k=>[k,rows.reduce((s,r)=>s+(r[k]??0),0)]));console.log({lo,hi,sets:ss.length,skip:rows.filter(r=>r.skip).length,...vals,survivors:rows.flatMap(r=>r.survivors??[]),novel:rows.filter(r=>r.novelPointMasks).map(r=>[r.z,r.novelPointMasks])})}
```
Next prefix [0,3], excluding any completed R360 pilots if they appear. Do not repeat [0,1], [0,2], six pilots or the five-zero closure. Consider a cross-pencil exact full-mask memo or geometry-based rejection of endpoint configurations before invoking the recurrence. Activity and independent review remain pending.
