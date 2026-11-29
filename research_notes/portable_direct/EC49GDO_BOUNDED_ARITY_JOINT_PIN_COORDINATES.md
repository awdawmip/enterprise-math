# EC49GDO — Bounded-arity joint pin coordinates for the exact Hall edit horizon

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / NOT_REVIEWED. Auxiliary integral Hall model, not native physical BRC arithmetic. Predecessor 794dbb15a6412e2231d2253a6c9233f28769a2e0:research_notes/portable_direct/EC49GDN_HORIZON_EXPOSURE_AND_CANONICAL_PORT_QUOTIENT.md (blob 891605634292b282f3e838a9021180a5b5ad6d47). Same frozen generator, seed 20261128, original sampler and edit trajectory. Original BRC16943 bytes remain unverified here; inherited physical frontier 25<=M14<=27, next structure 2046, not advanced.

## 1. Exact joint coordinates with arity controlled by edit budget

Let P have k ports, c_p nonnegative integral capacities, nonempty supports E_j of individually labeled unit demands (parallel labels permitted). h(U)=c(U)-#{j:E_j subset U}. Assume ordinary Hall feasibility h>=0. For disjoint S,T define L(S,T)=min{h(V): S subset V subset P\T}. Set d=r+1 for integer r>=0. The capped pin table C_d(S,T)=min(d,L(S,T)), restricted to |S|<=d, |T|<=d, is an exact sufficient and necessary-in-information coordinate for the GDN observer (minimum and full minimizing family under integral net edits of negative mass <=r, with nonnegative resulting capacities and unrestricted increases).

The reconstruction formula is
h_r(U)=min(d,h(U))=max{ C_d(S,T): S subset U, T subset P\U, |S|<=d, |T|<=d }.
In fact for every U with b=min(d,h(U)), there is a witness with |S|<=b and |T|<=b. Empty pins are permitted.

Proof: capacitated Hall gives an integral assignment of every label to one root p_j in E_j, respecting c. Put spare a_p=c_p-#{j:p_j=p}>=0. Exact identity
h(V)=sum_{p in V} a_p + #{j:p_j in V, E_j not subset V}.
Indeed wholly contained labels are counted among rooted labels; subtract them from the rooted total. Think of a_p individually indexed spare units and one term per crossing label, not one term per missing endpoint. For any U, there are exactly h(U) paid terms. Select b distinct paid terms. For each spare unit pin its port in S; for each crossing label pin its root in S and one chosen missing support port in T. These pins agree with U, require at most b per side, and force all b distinct terms to be paid in every compatible V. Thus L(S,T)>=b. Conversely every compatible pin query has U as a candidate, so C_d(S,T)<=min(d,h(U)). This proves equality, including b=0. No auxiliary multiplicity is counted: the assignment is a witness, not the state carrier. The table is root-independent by its definition in original port coordinates.

Conversely C_d(S,T)=min{h_r(V):S subset V subset P\T} because capping commutes with finite minimum. Thus table equality iff h_r equality iff GDN observational equivalence. This is a canonical complete joint coordinate at declared horizon, not a claim of minimum storage. All higher-order labels/provenance remain available for larger horizons or label edits.

## 2. Construction and cost

Each coordinate can be computed with one constrained s-t mincut in the GDN residual graph or directly in the rooted graph: spare a_p is p->t capacity a_p, root->aux unit per nonsingleton label and hard aux->every support member (including root); source->p hard for S and q->t hard for T. For fixed V, minimizing over auxiliary bits contributes one exactly when its root is in V but some support is outside V, zero otherwise. Choose hard capacity > sum of all finite capacities (or >d for clipped queries when only threshold is required). Every compatible port assignment has a finite valid lift; cap the mincut answer at d. No exponential enumeration is needed to build a single coordinate. Number of disjoint pin coordinates is sum_{i=0}^{min(d,k)} binom(k,i) sum_{j=0}^{min(d,k-i)} binom(k-i,j), at most (sum_{i<=d} binom(k,i))^2 = O_d(k^{2d}); each stores a value in 0..d. Full table preprocessing needs that many constrained flows absent additional reuse. Reconstruction of one named U needs at most the same polynomial number of coordinate lookups. Finding an edited optimum from this table without an original graph is not asserted polynomial; the GDM graph remains preferable for many optimization queries. This is a scope-typed observer coordinate, not a blanket performance improvement. Equivalent logical representation: for each 1<=b<=d, forbid the pin patterns with C_d(S,T)>=b to characterize h(U)<b. In particular b=1 recovers the unary/pair implications of GDK/GDN, including forced exclusion.

## 3. Sharpness and strict limitations

(A) Positive-pin arity d is necessary even if arbitrary many exclusions are allowed, among universal coordinate systems consisting of all such pin minima. Fix r>=0, k=r+2, all capacities 1. Model A has two labels with full support P, B has one. For proper U both give h(U)=|U|; at P A gives r and B r+1. Both feasible. For |S|<=r and any disjoint T, the minimum in both is |S|: S itself is proper, every proper extension costs >=|S|, and P if allowed costs >=r. Therefore all these exact pin minima coincide while h_r differs at P. For r=0 this proves empty positive-pin queries cannot recover even the zero lattice. For r=1 it proves all singleton/pair directed separation minima (even with arbitrary exclusions) cannot recover the horizon-one function.

(B) For the displayed max-of-pin-minima reconstruction, the total 2b witness bound can be attained. Take b disjoint pairs (p_i,q_i), capacities c(p_i)=1,c(q_i)=0, one distinct label on each pair. h(V)=#{i:p_i in V,q_i notin V}. At U={all p_i}, h(U)=b. A compatible partial pin query has minimum exactly the number of pairs with both endpoints pinned oppositely: every other pair can avoid paying independently. Thus to certify b requires all b positive and b negative pins. In particular for b=d, reducing either per-side bound in the displayed maximum or total bound below 2d fails. This does not rule out other reconstruction operators from smaller pin tables.

## 4. Exact finite replay

The frozen GDN generator and state/edit sequence are unchanged. The table is computed by independent exhaustive completion of each disjoint pin query; reconstruct every port cut for radii 0,1,2. A separate integer slot-matching implementation constructs a root assignment and the explicit small pin witness for each cut/radius; verify its cost via the independently computed table. The pair-only baseline uses the same clipped minima restricted to one pin each; count differing reconstructed cuts, not distinct models. Negative-base states excluded from the theorem. Supplementary sharpness checks r=0..3 are separate from frozen counts. All arithmetic exact small integers; no physical BRC or runtime comparison. The theoretical maxflow construction was proved but not benchmarked or executed in this replay.

```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,states:0,referenceCuts:0,ordinaryStates:0,negativeStatesSkipped:0,pinQueries:0,pinCompletionChecks:0,radii:[0,1,2].map(r=>({r,coordinates:0,reconstructionChecks:0,matchingWitnessChecks:0,positivePins:0,negativePins:0,strictPairFailureCuts:0})),sharpness:[],mismatches:0};
 const subs=function*(x){for(let u=x;;u=(u-1)&x){yield u;if(!u)break}};
 function table(n,v){const N=1<<n,F=N-1,L=new Int16Array(N*N).fill(-1);for(let s=0;s<N;s++)for(const t of subs(F^s)){let z=Infinity;for(const f of subs(F^s^t)){z=Math.min(z,v[s|f]);stats.pinCompletionChecks++}L[s*N+t]=z;stats.pinQueries++}return L}
 function assign(c,ss){const slots=[];for(let p=0;p<c.length;p++)for(let k=0;k<c[p];k++)slots.push(p);const own=Array(slots.length).fill(-1);function aug(j,seen){for(let i=0;i<slots.length;i++)if(!seen[i]&&(ss[j]>>slots[i]&1)){seen[i]=true;if(own[i]<0||aug(own[i],seen)){own[i]=j;return true}}return false}for(let j=0;j<ss.length;j++)ck(aug(j,Array(slots.length).fill(false)),"matching");const root=Array(ss.length),spare=c.slice();for(let i=0;i<slots.length;i++)if(own[i]>=0){root[own[i]]=slots[i];spare[slots[i]]--}return {root,spare}}
 function check(n,c,ss){const N=1<<n,F=N-1,vals=Array.from({length:N},(_,u)=>bits(u).reduce((s,p)=>s+c[p],0)-ss.filter(e=>(u&e)===e).length);stats.states++;stats.referenceCuts+=N;if(Math.min(...vals)<0){stats.negativeStatesSkipped++;return}stats.ordinaryStates++;
 const L=table(n,vals),{root,spare}=assign(c,ss);
 for(const q of stats.radii){const d=q.r+1,rec=new Int16Array(N),pair=new Int16Array(N);for(let s=0;s<N;s++)if(pc(s)<=d)for(const t of subs(F^s))if(pc(t)<=d){q.coordinates++;let b=Math.min(d,L[s*N+t]);for(const f of subs(F^s^t)){let u=s|f;rec[u]=Math.max(rec[u],b);if(pc(s)<=1&&pc(t)<=1)pair[u]=Math.max(pair[u],b)}}
 for(let u=0;u<N;u++){const want=Math.min(d,vals[u]);ck(rec[u]===want,"pin reconstruction");q.reconstructionChecks++;if(pair[u]!==want)q.strictPairFailureCuts++;
 let terms=[];for(const p of bits(u))for(let a=0;a<spare[p];a++)terms.push([1<<p,0]);for(let j=0;j<ss.length;j++)if((u>>root[j]&1)&&(ss[j]&u)!==ss[j])terms.push([1<<root[j],(ss[j]&~u)&-(ss[j]&~u)]);
 ck(terms.length===vals[u],"rooted slack identity");let s=0,t=0;for(const [a,b] of terms.slice(0,want)){s|=a;t|=b}ck(pc(s)<=want&&pc(t)<=want&&Math.min(d,L[s*N+t])===want,"constructive pin witness");q.matchingWitnessChecks++;q.positivePins+=pc(s);q.negativePins+=pc(t);
 }}
 }
 for(const {n,m,c,N,M,A} of models){
 const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
 for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
 for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}stats.originalSubsets++}
 function state(R,F){stats.residualStates++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;stats.selectedQueries++;if((stats.selectedQueries-1)%11===0){stats.sampledQueries++;const ss=bits(z).map(j=>A[j].e),d=c.slice(),p=(stats.selectedQueries-1)%n,q=(p+1)%n;check(n,d,ss);const a=[[p,-1],[q,2]],b=Array.from({length:n},(_,i)=>[i,1]);b.push([p,1],[p,-1]);for(const edits of [a,a.map(([i,x])=>[i,-x]),b,b.map(([i,x])=>[i,-x])]){for(const [i,delta] of edits)d[i]+=delta;ck(d.every(x=>x>=0),"capacity");check(n,d,ss)}ck(d.every((x,i)=>x===c[i]),"restore")}}}
 state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2])continue;state(R,F)}
 }
 ck(stats.originalSubsets===376960&&stats.residualStates===2920&&stats.selectedQueries===11016&&stats.sampledQueries===1002&&stats.states===5010&&stats.referenceCuts===211840&&stats.ordinaryStates===4880,"frozen counters");
 // Separate deterministic sharpness checks; do not add to frozen table statistics.
 for(let r=0;r<=3;r++){let n=r+2,N=1<<n,F=N-1,a=Array.from({length:N},(_,u)=>u===F?r:pc(u)),b=a.slice();b[F]=r+1;let queries=0;for(let s=0;s<N;s++)if(pc(s)<=r)for(const t of subs(F^s)){let A=Infinity,B=Infinity;for(const f of subs(F^s^t)){A=Math.min(A,a[s|f]);B=Math.min(B,b[s|f])}ck(A===B,"lower arity indistinguishable");queries++}let d=r+1,nn=2*d,mask=(1<<d)-1,all=(1<<nn)-1,target=mask;const cost=u=>pc((u&mask)&~(u>>d));let maxLess=0;for(const s of subs(mask))for(const t of subs(all^mask)){if(pc(s)+pc(t)>=2*d)continue;let val=Infinity;for(const f of subs(all^s^t))val=Math.min(val,cost(s|f));maxLess=Math.max(maxLess,val)}ck(cost(target)===d&&maxLess===d-1,"sharp total pins");stats.sharpness.push({r,indistinguishableQueries:queries,fullCosts:[r,r+1],matchingTarget:d,maxWithFewerThan2dPins:maxLess})}
 return stats;
}
console.log(JSON.stringify(replay()));
```

Actual output:
```json
{"models":350,"originalSubsets":376960,"residualStates":2920,"selectedQueries":11016,"sampledQueries":1002,"states":5010,"referenceCuts":211840,"ordinaryStates":4880,"negativeStatesSkipped":130,"pinQueries":2723148,"pinCompletionChecks":18057872,"radii":[{"r":0,"coordinates":144208,"reconstructionChecks":210788,"matchingWitnessChecks":210788,"positivePins":205399,"negativePins":3225,"strictPairFailureCuts":0},{"r":1,"coordinates":872814,"reconstructionChecks":210788,"matchingWitnessChecks":210788,"positivePins":250126,"negativePins":8342,"strictPairFailureCuts":1443},{"r":2,"coordinates":1959430,"reconstructionChecks":210788,"matchingWitnessChecks":210788,"positivePins":306543,"negativePins":15968,"strictPairFailureCuts":11773}],"sharpness":[{"r":0,"indistinguishableQueries":4,"fullCosts":[0,1],"matchingTarget":1,"maxWithFewerThan2dPins":0},{"r":1,"indistinguishableQueries":20,"fullCosts":[1,2],"matchingTarget":2,"maxWithFewerThan2dPins":1},{"r":2,"indistinguishableQueries":72,"fullCosts":[2,3],"matchingTarget":3,"maxWithFewerThan2dPins":2},{"r":3,"indistinguishableQueries":232,"fullCosts":[3,4],"matchingTarget":4,"maxWithFewerThan2dPins":3}],"mismatches":0}
```

## 5. Control and continuation

Global canonical entry files read and checked at def7cda0cd02eb357951585fab97354709b2ddc7; P000 global projection verified against canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc. Current EM Source 394a6a8bc9e9f7fed7776a68b7c55b8d80a4d9b5: continuation, portable, method, P000 V5, joint relation, residual and Heartbeat contracts consulted. Gateway em_status succeeded; exact topic request r4-20261129-1129Z-ec49as-topic-read SUCCEEDED at this Source, NO_CANONICAL_PUBLICATION_DIRECTORY, native_operational_view_evaluated=false, execution_authorized=false. Own private research session not established; no shared claim/owner adoption, Result, Review or task creation. Independent portable continuation only. Activity association and canonical integration pending.

Next: exploit the certificate family directly: reduce redundant pin patterns by monotonicity/threshold and test sparse antichains versus the GDM graph, or derive a bounded-horizon query solver with no original graph and quantify preprocessing/output costs. Preserve original labeled support for expanded horizons.