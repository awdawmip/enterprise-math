# EC49GDQ — Weighted saturation kernel and tight explicit-incidence obstruction

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / NOT_REVIEWED. Auxiliary integral Hall model; not native physical BRC. Predecessor ba79caf4e5dc52335281e0838aa6993bc6e6edcd:research_notes/portable_direct/EC49GDP_QUADRATIC_HORIZON_INCIDENCE_KERNEL.md (blob f88718bf82fa043d17247aadcb01c33c516cab84). Frozen generator seed 20261128 and sampling/edits inherited exactly. No change to BRC16943 missing original bytes, inherited 25<=M14<=27 or next structure 2046.

## 1. Weighted heavy-pair saturation kernel

Let P be k labeled ports; ordinary Hall holds for unit-demand labeled supports E_j, capacities c integral nonnegative. Reuse GDP's legal integral root assignment p_j and spare a_p. Thus h(U)=sum_{p in U}a_p + #{j:p_j in U, E_j not subset U}. For horizon r>=0 let d=r+1. For distinct p,q let D_pq be the number of labels rooted at p containing q. A pair is heavy when D_pq>=d. Introduce ONE weighted rooted support (p,{q},d) for each heavy pair. For each original label rooted at p remove ALL heavy nonroot endpoints and retain its low-degree endpoint set F_j. Discard empty F_j from query kernel; group identical (p,F_j) by summing multiplicities. Cap spare at d.

Let W(U) be the sum of capped spares and positive weighted terms w*1[p in U, F not subset U]. Then min(d,W(U))=min(d,h(U)) for every U. Proof: if any heavy pair crosses U, at least d distinct original labels cross and the new heavy term alone is d, so both cap to d. Otherwise no heavy endpoint crosses, so every original crossing label is counted exactly once by its low-degree reduced support. The grouping changes no sums. Capped spare either leaves its contribution unchanged or already saturates d. This does NOT claim W<=h before capping: several heavy pairs may double-count a label only in an already saturated cut.

Let H be the number of heavy ordered pairs. The total number of nonroot incidences of distinct weighted terms is at most H+sum_{D_pq<d}D_pq, hence <= max(1,d-1)*k*(k-1). It is never larger than the GDP count sum min(d,D_pq); grouping may reduce it further. Every surviving nonheavy term has weight <=d-1 (pick any of its endpoints), so all weights <=d. Counting degrees and building sparse maps takes two input-incidence passes after integral matching, plus grouping cost (e.g. sort lists of retained endpoints then lexicographically sort/group by root and endpoints; a hash dictionary with exact collision comparison is another implementation). Input reading, matching, original capacities/label provenance storage and query graph construction are separate costs. No time or memory benchmark asserted.

For any net signed integral edit delta, negative mass <=r, c+delta>=0, with arbitrary positive mass, empty set gives optimum <=0. Cuts with h>=d have W>=d and edited values >=1; all cuts with h<d have W=h. Therefore minima and complete original-port minimizing families coincide, as in GDP. A weighted term is implemented by p->aux capacity w, aux->p and aux->each q in F hard; the fixed-port minimizing auxiliary assignment is unique for w>0. Add signed edit unaries and their constant; one maxflow obtains optimum and residual min-cut lattice. This is a reduction, not an actual performance comparison. Original c remains the admissible-edit check, and original labeled supports remain in Source. Neither support-change edits nor original label-identity observers descend through this quotient.

## 2. Tight obstruction even for arbitrary positive weighted explicit rooted supports

Representation class: on the SAME k original ports, any finite list of positive weighted terms (p,F,w) with p an original root, F a nonempty subset of other original ports, plus nonnegative unary spares. Real positive weights are allowed. Its sole obligation is equality of capped h at every U; the terms may be freely changed, not merely grouped from original labels. Cost is sum |F| across distinct terms, not bit length or general circuit complexity.

Partition P=A disjoint B with a,b ports. For d>=2 choose any integer 1<=t<=b with 2^t<=d. Partition gt endpoints of B into g=floor(b/t) disjoint groups G_j of size t; remaining endpoints unused. For every p in A and every nonempty S subset G_j introduce one unit label {p} union S. Set c_p=g*(2^t-1) on A and c_b=0 on B. All labels have a feasible assignment to p. This is an ordinary Hall model with zero spare.

Claim: every positive weighted explicit rooted representation preserving min(d,h) must have, for each p and group, exactly weight 1 on every support S (aggregating duplicate terms). Thus at least a*g*(2^t-1) distinct terms and a*g*t*2^(t-1) nonroot incidences.

Proof:
(i) h({q})=0 for q in B. Positivity forces all spares and nonempty rooted terms at q to vanish. Also h({p} union B)=0 for each p in A, forcing p's spare zero and every rooted support at p to be contained in B (no other A).
(ii) Fix p and use U={p} union (B minus T) for T subset B. The observed cut is the weighted coverage f(T)=sum_{F:F intersect T nonempty}w_F, capped at d. For a used endpoint q, f({q})=2^(t-1)<d; for unused q it is zero, excluding such support endpoints by positivity.
(iii) For q,s in distinct groups, true f({q,s})=2^t<=d. The alternative representation has uncapped union weight at most f({q})+f({s})=2^t. Since its capped observation agrees, equality holds even if 2^t=d. Hence overlap weight is zero. Positivity excludes any support meeting two groups.
(iv) Within one group G, the total weight f(G)=2^t-1<d and every subquery is unsaturated, so its exact coverage function is known. For S subset G, L(S)=f(G)-f(G minus S)=sum_{empty!=F subset S}w_F. Boolean-lattice Mobius inversion recovers w_S=sum_{T subset S}(-1)^(|S|-|T|)L(T)=1 for every nonempty S. No cross-group or other-root term can substitute. This proves the claim.

For a=floor(k/2), b=k-a, t=floor(log2 d)<=b, we have g*t>=b/2 and 2^(t-1)>d/4 (or >= for a non-strict bound). Therefore the worst-case explicit incidence cost is Omega(k^2*d) in this range, matching GDP's O(k^2*d) and the weighted upper bound up to absolute factors. For arbitrary d one may take t=min(b,floor(log2 d)), obtaining the precise displayed lower bound rather than an unbounded linear-in-d claim. For d=1 a separate construction puts a unit label {p,q} on each A x B pair with c_p=b, c_q=0. The zero cuts isolate roots as above and each q must occur in at least one term at each p (since its singleton exclusion reaches 1); at least a*b incidences. Thus the quadratic dependence is tight also for d=1. This is stronger than GDP's bit lower bound in its explicit representation class, NOT a lower bound against arbitrary auxiliary graphs, circuits, signed decompositions, implicit algorithms, or bits. In fact this symmetric family can have a much shorter formula than its explicit positive support list. No general graph-size impossibility is inferred.

## 3. Exact computation

Replay the same GDP generator, sampler and four capacity batch trajectory, same deterministic slot augmenting assignment, plus the same declared observer test edits. Independently compute each h directly from original capacities/supports, build GDP incidence counts and GDQ weighted kernel, compare every capped cut and the edited optima and memberships. Four supplementary explicit lower-bound families (two roots, two groups each of t=1..4) independently verify direct original Hall cuts, cross-group saturation identities and all recovered Mobius coefficients. Supplemental examples are separate from frozen inputs. All numbers used in replay are exact JS integers in range. No independent review or native arithmetic.

Executed JS:
```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,states:0,referenceCuts:0,ordinaryStates:0,negativeStatesSkipped:0,radii:[0,1,2].map(r=>({r,rawInc:0,gdpInc:0,weightedInc:0,weightedTerms:0,gdpTerms:0,heavyPairs:0,strictReductionStates:0,cuts:0,edits:0,membership:0})),supplement:[],mismatches:0};
 function assign(c,ss){const slots=[];for(let p=0;p<c.length;p++)for(let k=0;k<c[p];k++)slots.push(p);const own=Array(slots.length).fill(-1);function aug(j,seen){for(let i=0;i<slots.length;i++)if(!seen[i]&&(ss[j]>>slots[i]&1)){seen[i]=true;if(own[i]<0||aug(own[i],seen)){own[i]=j;return true}}return false}for(let j=0;j<ss.length;j++)ck(aug(j,Array(slots.length).fill(false)),"matching");const root=Array(ss.length),spare=c.slice();for(let i=0;i<slots.length;i++)if(own[i]>=0){root[own[i]]=slots[i];spare[slots[i]]--}return {root,spare}}
 function check(n,c,ss){const N=1<<n,vals=Array.from({length:N},(_,u)=>bits(u).reduce((s,p)=>s+c[p],0)-ss.filter(e=>(u&e)===e).length);stats.states++;stats.referenceCuts+=N;if(Math.min(...vals)<0){stats.negativeStatesSkipped++;return}stats.ordinaryStates++;
 const {root,spare}=assign(c,ss);const deg=Array.from({length:n},()=>Array(n).fill(0));let raw=0;for(let j=0;j<ss.length;j++)for(const t of bits(ss[j]))if(t!==root[j]){deg[root[j]][t]++;raw++}
 for(const q of stats.radii){const d=q.r+1,used=Array.from({length:n},()=>Array(n).fill(0)),gdp=ss.map(()=>0),a=spare.map(x=>Math.min(x,d)),maps=Array.from({length:n},()=>new Map());let gi=0,heavy=0;
 for(let p=0;p<n;p++)for(let t=0;t<n;t++)if(deg[p][t]>=d){maps[p].set(1<<t,d);heavy++}
 for(let j=0;j<ss.length;j++){const p=root[j];let mask=0;for(const t of bits(ss[j]))if(t!==p){if(used[p][t]<d){used[p][t]++;gdp[j]|=1<<t;gi++}if(deg[p][t]<d)mask|=1<<t}if(mask)maps[p].set(mask,(maps[p].get(mask)||0)+1)}
 const terms=[];for(let p=0;p<n;p++)for(const [mask,w] of maps[p])terms.push({p,mask,w});
 const wi=terms.reduce((s,x)=>s+pc(x.mask),0);ck(wi<=gi&&gi<=d*n*(n-1),"bound");q.rawInc+=raw;q.gdpInc+=gi;q.weightedInc+=wi;q.weightedTerms+=terms.length;q.gdpTerms+=gdp.filter(x=>x).length;q.heavyPairs+=heavy;if(wi<gi)q.strictReductionStates++;
 const comp=Array.from({length:N},(_,u)=>bits(u).reduce((s,p)=>s+a[p],0)+terms.reduce((s,{p,mask,w})=>s+(((u>>p&1)&&(mask&~u))?w:0),0));
 for(let u=0;u<N;u++){ck(Math.min(d,vals[u])===Math.min(d,comp[u]),"capped cut");q.cuts++}
 const edits=[Array(n).fill(0),Array(n).fill(2*d+7)];for(let p=0;p<n;p++){let v=Array(n).fill(0);v[p]=-Math.min(c[p],q.r);edits.push(v);let w=v.slice();w[(p+1)%n]=2*d+7;edits.push(w)}
 for(const delta of edits){let orig=[],newv=[];for(let u=0;u<N;u++){let z=bits(u).reduce((s,p)=>s+delta[p],0);orig.push(vals[u]+z);newv.push(comp[u]+z)}let x=Math.min(...orig),y=Math.min(...newv);ck(x===y,"edited optimum");q.edits++;for(let u=0;u<N;u++){ck((orig[u]===x)===(newv[u]===y),"edited membership");q.membership++}}
 }}
 for(const {n,m,c,N,M,A} of models){const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
 for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
 for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}stats.originalSubsets++}
 function state(R,F){stats.residualStates++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;stats.selectedQueries++;if((stats.selectedQueries-1)%11===0){stats.sampledQueries++;const ss=bits(z).map(j=>A[j].e),d=c.slice(),p=(stats.selectedQueries-1)%n,q=(p+1)%n;check(n,d,ss);const a=[[p,-1],[q,2]],b=Array.from({length:n},(_,i)=>[i,1]);b.push([p,1],[p,-1]);for(const edits of [a,a.map(([i,x])=>[i,-x]),b,b.map(([i,x])=>[i,-x])]){for(const [i,delta] of edits)d[i]+=delta;ck(d.every(x=>x>=0),"capacity");check(n,d,ss)}ck(d.every((x,i)=>x===c[i]),"restore")}}}
 state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2])continue;state(R,F)}
 }
 ck(stats.originalSubsets===376960&&stats.residualStates===2920&&stats.selectedQueries===11016&&stats.sampledQueries===1002&&stats.states===5010&&stats.referenceCuts===211840&&stats.ordinaryStates===4880,"frozen counters");
 // Separate exact lower-bound families: two roots, two disjoint endpoint groups of size t.
 for(let t=1;t<=4;t++){const d=1<<t,b=2*t,A=2,n=A+b,allB=(1<<b)-1,terms=[];for(let p=0;p<A;p++)for(let j=0;j<2;j++)for(let m=1;m<d;m++)terms.push({p,mask:m<<(j*t)});const C=2*(d-1);const cap=Array.from({length:n},(_,i)=>i<A?C:0),ss=terms.map(({p,mask})=>(1<<p)|(mask<<A));
 let cuts=0,weights=0,pairs=0;const direct=u=>bits(u).reduce((s,p)=>s+cap[p],0)-ss.filter(e=>(u&e)===e).length;
 for(let u=0;u<1<<n;u++){const x=terms.reduce((s,{p,mask})=>s+Number(Boolean((u>>p&1)&&(mask&~(u>>A)))),0);ck(direct(u)===x&&x>=0,"family direct cut");cuts++}
 for(let p=0;p<A;p++){const obs=T=>Math.min(d,direct((1<<p)|((allB^T)<<A)));for(let q=0;q<t;q++)for(let s=t;s<2*t;s++){ck(obs(1<<q)===d/2&&obs(1<<s)===d/2&&obs((1<<q)|(1<<s))===d,"cross disjointness");pairs++}
 for(let j=0;j<2;j++){const z=Array.from({length:d},(_,S)=>obs((d-1)<<(j*t))-obs(((d-1)^S)<<(j*t)));for(let S=1;S<d;S++){let w=0;for(let T=S;;T=(T-1)&S){w+=((pc(S)-pc(T))%2?-1:1)*z[T];if(T===0)break}ck(w===1,"mobius weight");weights++}}}
 const inc=terms.reduce((s,x)=>s+pc(x.mask),0);ck(inc===A*2*t*(d/2),"lower bound count");stats.supplement.push({t,d,n,cuts,weights,pairs,terms:terms.length,inc})
 }
 return stats;
}
console.log(JSON.stringify(replay()));
```

Actual output:
```json
{"models":350,"originalSubsets":376960,"residualStates":2920,"selectedQueries":11016,"sampledQueries":1002,"states":5010,"referenceCuts":211840,"ordinaryStates":4880,"negativeStatesSkipped":130,"radii":[{"r":0,"rawInc":20553,"gdpInc":16660,"weightedInc":16660,"weightedTerms":16660,"gdpTerms":9336,"heavyPairs":16660,"strictReductionStates":0,"cuts":210788,"edits":54724,"membership":2987992},{"r":1,"rawInc":20553,"gdpInc":20114,"weightedInc":16660,"weightedTerms":11436,"gdpTerms":10625,"heavyPairs":3454,"strictReductionStates":1862,"cuts":210788,"edits":54724,"membership":2987992},{"r":2,"rawInc":20553,"gdpInc":20516,"weightedInc":18951,"weightedTerms":10269,"gdpTerms":10739,"heavyPairs":402,"strictReductionStates":772,"cuts":210788,"edits":54724,"membership":2987992}],"supplement":[{"t":1,"d":2,"n":4,"cuts":16,"weights":4,"pairs":2,"terms":4,"inc":4},{"t":2,"d":4,"n":6,"cuts":64,"weights":12,"pairs":8,"terms":12,"inc":16},{"t":3,"d":8,"n":8,"cuts":256,"weights":28,"pairs":18,"terms":28,"inc":48},{"t":4,"d":16,"n":10,"cuts":1024,"weights":60,"pairs":32,"terms":60,"inc":128}],"mismatches":0}
```

## 4. Control and next

Global canonical snapshot 5044dce7318361af7c4d02053759899e2a9b2ba1; entry blob readback matched; P000 V4 canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview, P000 V5, joint preservation, heartbeat, residual rules, method and portable protocol consulted. Source receipt c12c6412a726f5fc7af4940be212c785680bf55c, request r4-20261129-1333Z-ec49as-topic-read SUCCEEDED / NO_CANONICAL_PUBLICATION_DIRECTORY, native owner projection not evaluated, execution_authorized=false. Own private SID unconfirmed; no shared CLAIM or identity adoption. Independent portable informed research; Activity association and canonical integration pending.

Next: exploit implicit/shared support generators or auxiliary graph factorization beyond the explicit positive rooted support class; compare maxflow implementations against GDM and GDP on frozen inputs. The new obstruction rules out a universal improvement in explicit incidence order merely by weighting; it motivates looking for different representations rather than discarding joint observations.
