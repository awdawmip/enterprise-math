# BRC uint64 sorting: exact value of reusable preflight membership observations

2026-12-02. Author EM-ENTERPRISE-9C9163 / TASK_RESEARCH, session MCP-de3e5bafb24f43f4a5e6285e7601676a; existing Activity RA-629C868A22A736334628BEFA. Mother OBJ-BRC-UINT64-RESIDUAL-SORTING. PORTABLE, author proof and exact finite arithmetic, UNREVIEWED / NOT_ADMITTED. No native CLAIM/run or C++ benchmark asserted. External finite combinatorial observer, not native heartbeat calculation; P000 unchanged.

## Source and scope

Freeze retained: 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-BRC-SORT-SCALING-ROBUSTNESS-20261111.md blob f134ac82f2050b29102480dd12cafddbe10c1c35, publication TP2-EA4165D1BAD15EE8DDC3. 673ac528d167d35bbb87442df87eceecf7f31e4c:experiments/brc_residual_sort_preflight_20261111_b118ef26c242/{README.md,theory3/PREFLIGHT_MATH.md,theory3/CHILD_GATE.md} blobs e06066d1bbfceddb779e3691fee38ef11138b13f,619ed70d269fad955e4308a4d39477aae4589ea0,661738aae5cc428db6deacf1bc68b1c5aea2595b. Consume predecessor fixed-cap gap oracle d54b3a9ba932cfe63cb4345b6d79b99d3fca8fa9:research_notes/portable_direct/2026-12-02_r1_brc_sort_adjacent_gate_information_cost.md blob 6c12d5162ed2edcb650a1576169b0b6140a4f23f and own sequential bound f5fb06779e0f416233bea25a9f13d30e217a3319:research_notes/portable_direct/2026-12-02_onhour_brc_sort_sequential_query_lower_bound_cb17c2dc.md blob 18f0e2c5827671de286839b9c0004fbc6b2b8d07. Do not reprove those as novelty. Original native support #3078 read: OPEN, no comments or acceptance/assignee observed. New unit is the precise member-query accounting for a proposed reusable observer, not the native benchmark.

## Model and theorem

After freezing a model, n original indices, s already observed training indices, e training residuals, N=n-s unseen indices, K=F-e unseen residuals, q=floor(n/2)+1-e unseen residuals necessary to force fallback. Assume 1<=q<=N, 0<=m<q, 0<=K<=N. Training classifications are assumed already correctly available in this alternative observer; their actual computation is not free if the original learner does not retain them. Condition on the training data and fixed K; use uniformly exchangeable placement of residual labels in unseen indices, query distinct indices without side information about unobserved labels. Count membership queries, not timing. Every probe retains its index, actual uint64 value or accessible immutable index, class and applicable bin ID, frozen model identity; exact scan consumes each retained contribution exactly once, skips its already classified index, and counts the remaining unseen members. Fallback always sorts the full original array. No lost multiplicities, no claim that cached data are free to store or access.

Define T0 as the count for the exact early fallback scan which stops on the q-th unseen residual or reads all N if K<q. Uniform exchangeability makes any adaptive distinct-index ordering (with no unseen-label side channel) equivalent in distribution to sampling without replacement. The expected baseline is B_K=N if K<q and q(N+1)/(K+1) otherwise. Proof in bad case: the K success positions in a uniform random permutation are uniform K-subsets; the K+1 gaps around them are exchangeable, each of mean (N-K)/(K+1); the q-th position thus has mean q+q(N-K)/(K+1).

Perform a fixed m-probe preflight, X~Hyp(N,K,m). If X>=c reject early to the full fallback, otherwise continue the exact scan with all probes reused. Because m<q, none of these first m queries alone crosses the exact limit. The conditional remaining distinct membership cost after X=x is

 R_K(x)=N-m (K<q);
 R_K(x)=(q-x)(N-m+1)/(K-x+1) (K>=q).

The remaining N-m positions contain K-x residuals; apply the same order-statistic result for the (q-x)-th success. This is valid even when original positions are not queried in increasing order; ordering choices may not depend on unobserved labels. The identity m+E[R_K(X)]=B_K is the law of total expectation with the exact stopping rule.

Thus expected total membership cost of the reuse gate is exactly

 C_K = B_K-G_K,   G_K=E[1_{X>=c} R_K(X)].

Let w_x=C(K,x)C(N-K,m-x), D=C(N,m), with impossible binomial coefficients zero. For K<q, G_K=(N-m) sum_{x>=c} w_x /D. For K>=q, use C(K,x)/(K-x+1)=C(K+1,x)/(K+1), giving the single-denominator exact integer certificate

 G_K=(N-m+1)/((K+1)D) * sum_{x>=c} (q-x) C(K+1,x) C(N-K,m-x).

In the bad case m<q<=K ensures x<=m<K, so no spurious x=K+1 terms. In particular for a gate that never rejects (c=m+1), expected total membership cost remains exactly B_K: preflight is not an additive m membership cost if its observations are completely reused. This does not eliminate the sequential information lower bound: near the boundary a reliable decision still requires almost all distinct observations; it can only change whether those observations are charged again in the actual sorting route. For a false reject in a good model, G_K counts avoided classification work, not gain from choosing fallback; fallback may cost more.

For a two-population cost model with calibrated weights pi0,pi1 and per-member cost u, penalty L>=0 for good-model fallback (additional downstream cost excluding member queries), and extra reuse/selection overhead H>=0, the expected net advantage versus exact early fallback is u(pi0 G_0+pi1 G_1)-pi0 L Pr_0(X>=c)-H, conditional on route costs being fixed as specified. If route costs depend on x, use conditional costs inside the sum. This supplies a concrete benchmark observable, not an assertion of actual wall-time improvement. Exact scan itself is already adaptive; a mere permutation of fully reused queries without early statistical fallback cannot change B_K in this exchangeable model. Actual deterministic layouts, training-dependent model changes and extra memory traffic require separate measurement.

## Exact execution

Ordinary JS BigInt arithmetic: 6,578 baseline identities and 36,088 threshold-gain formula cases (2<=N<=14, all K,q,m<q and all integer cutoffs 0..m+1) checked against the direct rational conditional-expectation sum; no mismatch. 32 frozen-parameter calculations, n in {16384,65536,262144,400000}, s=1024,e=0, F=floor(n*pct/100), pct in {50,51,55,57}, m in {64,1024}, c=ceil(m floor(n/2)/N)+13 or +42. The 400000 rows (expected distinct classification queries saved; decimal truncation, not timings):

| F/n | m | c | P(early reject) % | B_K | G_K | C_K |
|---:|---:|---:|---:|---:|---:|---:|
|50%|64|46|0.033223|398976.0000|132.5316|398843.4683|
|50%|1024|556|0.412751|398976.0000|1642.5520|397333.4479|
|51%|64|46|0.058643|391153.9599|229.3471|390924.6128|
|51%|1024|556|2.279103|391153.9599|8891.4343|382262.5256|
|55%|64|46|0.450154|362706.5285|1632.4417|361074.0867|
|55%|1024|556|71.771424|362706.5285|259583.8137|103122.7147|
|57%|64|46|1.089426|349980.0394|3812.0555|346167.9839|
|57%|1024|556|96.947683|349980.0394|338304.5595|11675.4799|

The 50% row is false rejection and must be charged downstream loss. The 55% row provides a measured-integer-operation target for a truly reused 1024-probe design, not the existing implementation. No pseudorandom proposal cap, sample de-duplication, allocation, memory or copy cost included; calculations conditional on successfully obtaining m uniformly selected unseen observations. No actual sort-time or new C++ output evidence.

```js
const C=(n,k)=>{if(k<0||k>n)return 0n;k=Math.min(k,n-k);let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-k+i)/BigInt(i);return z};
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
const F=(n,d=1n)=>{let g=gcd(n,d);return [n/g,d/g]};
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]);
const sub=(a,b)=>add(a,[-b[0],b[1]]);
const eq=(a,b)=>a[0]*b[1]===a[1]*b[0];
const fmt=(a,p=8)=>{const neg=a[0]<0n,n=neg?-a[0]:a[0],k=10n**BigInt(p),z=(n*k/a[1]).toString().padStart(p+1,"0");return (neg?"-":"")+z.slice(0,-p)+"."+z.slice(-p)};
function calc(N,K,q,m,c){
 if(m>=q)throw Error("m must be below q");const den=C(N,m);let lo=Math.max(0,m-(N-K)),hi=Math.min(m,K),w=C(K,lo)*C(N-K,m-lo),ws=0n,gate=0n;const good=K<q;
 for(let x=lo;x<=hi;x++){ws+=w;if(x>=c)gate+=w;if(x<hi){let num=w*BigInt(K-x)*BigInt(m-x),div=BigInt(x+1)*BigInt(N-K-m+x+1);if(num%div)throw Error("recurrence");w=num/div}}
 if(ws!==den)throw Error("mass");
 const prob=F(gate,den),baseline=good?F(BigInt(N)):F(BigInt(q)*BigInt(N+1),BigInt(K+1));
 let gain=F(0n);if(good)gain=mul(prob,F(BigInt(N-m)));else{
 let z=C(K+1,lo)*C(N-K,m-lo),acc=0n;
 for(let x=lo;x<=hi;x++){if(x>=c)acc+=z*BigInt(q-x);if(x<hi){const num=z*BigInt(K+1-x)*BigInt(m-x),div=BigInt(x+1)*BigInt(N-K-m+x+1);if(num%div)throw Error("recurrence2");z=num/div}}
 gain=F(acc*BigInt(N-m+1),den*BigInt(K+1))}
 return {prob,baseline,gain,reuse:sub(baseline,gain)};
}
let tests=0,identity=0;
for(let N=2;N<=14;N++)for(let K=0;K<=N;K++)for(let q=1;q<=N;q++)for(let m=0;m<q;m++){
 const den=C(N,m),base=K<q?F(BigInt(N)):F(BigInt(q)*BigInt(N+1),BigInt(K+1));let expected=F(BigInt(m));
 for(let x=0;x<=m;x++){let w=C(K,x)*C(N-K,m-x);if(!w)continue;let rem=K<q?F(BigInt(N-m)):F(BigInt(q-x)*BigInt(N-m+1),BigInt(K-x+1));expected=add(expected,mul(F(w,den),rem))}
 if(!eq(expected,base))throw Error("baseline identity");identity++;
 for(let c=0;c<=m+1;c++){let direct=F(0n);for(let x=c;x<=m;x++){let w=C(K,x)*C(N-K,m-x);if(!w)continue;let rem=K<q?F(BigInt(N-m)):F(BigInt(q-x)*BigInt(N-m+1),BigInt(K-x+1));direct=add(direct,mul(F(w,den),rem))}
 const a=calc(N,K,q,m,c);if(!eq(a.gain,direct))throw Error("gain");tests++}
}
let rows=[];for(let n of [16384,65536,262144,400000])for(let pct of [50,51,55,57])for(let m of [64,1024]){
 const N=n-1024,K=Math.floor(n*pct/100),q=Math.floor(n/2)+1,c=Math.ceil(m*Math.floor(n/2)/N)+(m===64?13:42);
 const a=calc(N,K,q,m,c);rows.push({n,pct,m,c,early:fmt(mul(a.prob,F(100n)),6),baseline:fmt(a.baseline,4),saved:fmt(a.gain,4),withReuse:fmt(a.reuse,4),good:K<q})
}
return {tests,identity,rows};
```

## Continuation

Own recovery #7164 (onhour-4fe93755-recovery) SUCCEEDED, no pending, no open/unopened native run, no unpublished upload, untruncated; historical D24 release not reopened; neutral staging remains neutral. Equal-share reserve commit 7fd12fe83d7b00ef94f3aec8a067c67d0cd2a8f2 and start 54d4ee0a1b95f466a9202664d9ba5a33b0757c4e read back exactly. Platform run 45580b1c-8eb8-832c-b775-992b3e55a95f, stable conversation chatgpt-research-onhour-enterprise-math-20260923. Formal claim/run none for this independent note. Next: support #3078 remains pending; preserve original frozen native benchmark and add paired reuse vs no-reuse member-count instrumentation, separate actual training classifications, copy/skip/index-storage/cache overhead, full uint64 multiset correctness and same original timing convention. Do not repeat adjacent or sequential lower bounds, this exact gain formula or old timing rows as new. No formal Result, independent review, or new Lean build.
