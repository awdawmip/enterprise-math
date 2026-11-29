# EC49GDR — Shared auxiliary supports, projected cut lattice and symmetric implicit generator

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / NOT_REVIEWED. Auxiliary integral Hall model; not native physical BRC. Predecessor 512e9968b59a2d6cf551f50fc645cb89fb6b2a41:research_notes/portable_direct/EC49GDQ_WEIGHTED_SATURATION_AND_INCIDENCE_LOWER_BOUND.md (blob b60ff7abd120a1ba751d7d994596cf8b01e3c5d5). Same generator seed 20261128, sampler and capacity trajectory as GDQ; no changes to original inputs. BRC16943 original bytes still unverified; inherited physical 25<=M14<=27, next structure 2046.

## 1. Shared-support graph beyond explicit rooted support incidence

Take the GDQ weighted root supports (p,F,w>0), p not in nonempty F, nonnegative capped spare a_p. Let R_F be the set of roots carrying identical endpoint set F (aggregate repeated p,F). Introduce one auxiliary vertex z_F per distinct F, edges p->z_F of capacity w_{p,F}, and edges z_F->q for q in F of hard capacity M. Each spare is p->t of capacity a_p. The source side X contains s, excludes t, and U=X intersect P. Take M strictly larger than total finite capacity including signed edit unaries. For fixed U, selecting z_F costs M times the number of excluded endpoints; excluding z_F costs A_F(U)=sum_{p in U}w_{p,F}. Minimize independently in each z_F. The conditional minimum is A_F(U) if F is not subset U, otherwise zero. Thus the graph realizes W(U) exactly before capping, not merely on its minimizers. Signed edits add p->t of positive delta, or s->p of -delta when negative plus constant delta. By GDQ finite-horizon theorem the projected global minimizers and optimum equal those of h+delta for all integral admissible edits with total negative mass <=r; arbitrary positive edits allowed.

Let L be number of distinct (p,F) weighted terms, D number of distinct F, J=sum over distinct F |F|. Graph uses D auxiliary vertices and L+J+number of nonzero spares arcs before edits; canonical separate GDQ graph uses L auxiliary vertices and 2L+sum_{p,F}|F|+number of nonzero spares arcs. Even against separate noncanonical graph the new count is no larger (L+J versus L+sum_{p,F}|F|). Grouping exact endpoint lists uses ordinary sorting/hashing with exact equality; input scanning, original provenance and matching remain separate. This does not preserve support-change or label-identity queries through the quotient.

## 2. Exact projected minimum-cut lattice with nonunique auxiliary lifts

The shared graph can have multiple optimal lifts: if F subset U and A_F(U)=0, either value of z_F is optimal. Counting full network cuts is therefore invalid. However, for ANY finite nonnegative-capacity directed graph and any maximum flow, let R be the positive residual graph. A source-side cut is minimum iff it contains s, excludes t, and is forward closed in R. Let K=P union {s,t}. For a candidate U let I=U union {s}, O=(P minus U) union {t}. Then U belongs to the projected minimizing family iff no directed residual path goes from I to O.

Necessity is closure. Sufficiency: take the full reachability closure of I, which contains I and avoids O; it is a valid closed minimum cut. Consequently the reachability preorder restricted to K is a complete projected relation coordinate. Strongly connected classes on K (including fixed classes), with forward closure, encode each distinct original minimizing U exactly once. Pure auxiliary SCCs may be eliminated by retaining their induced reachability, NOT by simply deleting their edges. Counting ideals of the resulting free preorder counts original subsets, not lifts. Can store dense reachability O(k^2) bits, compute by k+1 searches O((k+1)(V+E)), or retain R for on-demand closure. This does not assert a polynomial-time counting algorithm for arbitrary posets. Projection retains union/intersection of original minima and avoids the need for a unique lift. The least lift of a fixed projected optimum is closure(I); largest is V minus reverse-closure(O). Example: one support F={q}, roots p1,p2 both excluded, q selected, spare zero; z_F can be selected or not; projected q-only state is one state, not two.

## 3. Implicit symmetric generator defeating GDQ explicit incidence obstruction on its own family

For a root p and a group G of t endpoints, GDQ lower-bound family has one label for every nonempty subset S of G. With s=|G minus U|, its exact contribution is 1[p in U]*g(s), g(s)=2^t-2^(t-s). More generally any nonnegative nondecreasing discrete concave g on {0,...,t}, g(0)=0, with slopes b_l=g(l)-g(l-1) and b_(t+1)=0, is sum_{l=1}^t alpha_l min(s,l), alpha_l=b_l-b_(l+1)>=0. This follows by taking first differences, which telescope to b_s. Gate each l<t with one auxiliary z, arc p->z capacity l*alpha_l and z->q capacity alpha_l for each q in G; conditional minimization gives min(l*alpha_l*1[p in U],alpha_l*s). For l=t, use direct p->q arcs alpha_t, yielding alpha_t*s when p selected. Zero alpha terms omitted. Exact for all U, not only a finite horizon. The symmetric family has alpha_l=2^(t-l-1) for l<t and alpha_t=1. Per root/group uses t-1 auxiliaries and (t-1)(t+1)+t=t^2+t-1 arcs versus 2^t-1 auxiliaries and t*2^(t-1)+2*(2^t-1) canonical explicit arcs. Weights have O(t) bits. For a roots and g groups this is O(a*g*t^2) arcs; explicit incidence lower bound is a*g*t*2^(t-1). This is a strict asymptotic separation as t grows, not a universal graph-size bound. If symmetry is not supplied by an implicit generator, detecting it from explicit input still costs at least reading that input; no runtime speedup claimed. The general projected lattice lemma handles ties in this gadget too. Original joint label provenance remains in source; no native interpretation or extra spatial dimension is inferred.

## 4. Executed exact author checks

The immutable GDQ JS was extended by inserting sharedCheck at each existing q loop; old frozen counters/edits retained. The new graph solver is independent Edmonds–Karp using integer residual capacities, with a residual reachability membership test. For each ordinary state and r=0,1,2, compare all original-port cuts against direct grouped W, solve one deterministic legal edit using the shared graph, and compare projected membership for all cuts with brute original Hall h+delta. The new edit choices are supplemental observer queries on unchanged frozen states, not replacements for old edits. Separately for two roots, two disjoint groups of t=1..4, compare every fixed-port mincut of the implicit graph with the exact symmetric formula, then two signed edits with every projected membership. Initial implementation failed shared flow value because hard-edge sentinel -1 was incorrectly included in finite capacity sum for M; corrected sum to exclude sentinel (max(0,w)), then reran successfully. All operations exact JS integers within safe range; no native BRC, formal checker, independent review, time/memory benchmarking, or arbitrary-support universal improvement claimed.

Executed code (standalone JS via Function wrapper; replace final return by console.log(JSON.stringify(...)) or execute as shown):
```js
function graphSolve(n,aux,arcs,delta,forced=null){
 const s=n+aux,t=s+1,L=t+1,M=1+arcs.reduce((z,e)=>z+Math.max(0,e[2]),0)+delta.reduce((z,x)=>z+Math.abs(x),0);
 const a=Array.from({length:L},()=>Array(L).fill(0));let offset=0;
 const add=(i,j,w)=>{if(i!==j)a[i][j]+=w};
 for(const [i,j,w] of arcs)add(i,j===-1?t:j,w===-1?M:w);
 for(let i=0;i<n;i++){if(delta[i]>=0)add(i,t,delta[i]);else{add(s,i,-delta[i]);offset+=delta[i]}}
 if(forced!==null)for(let i=0;i<n;i++){if(forced>>i&1)add(s,i,M);else add(i,t,M)}
 let flow=0;
 for(;;){const prev=Array(L).fill(-1);prev[s]=s;const Q=[s];for(let k=0;k<Q.length&&prev[t]<0;k++){let u=Q[k];for(let v=0;v<L;v++)if(a[u][v]>0&&prev[v]<0){prev[v]=u;Q.push(v)}}if(prev[t]<0)break;let d=Infinity;for(let v=t;v!==s;v=prev[v])d=Math.min(d,a[prev[v]][v]);for(let v=t;v!==s;v=prev[v]){let u=prev[v];a[u][v]-=d;a[v][u]+=d}flow+=d}
 const reach=Array.from({length:n+1},(_,i)=>{const u=i===n?s:i,seen=Array(L).fill(false),Q=[u];seen[u]=true;for(let k=0;k<Q.length;k++)for(let v=0;v<L;v++)if(a[Q[k]][v]>0&&!seen[v]){seen[v]=true;Q.push(v)}return seen});
 return {v:flow+offset,member:u=>{for(let i=0;i<=n;i++)if(i===n||(u>>i&1)){if(reach[i][t])return false;for(let j=0;j<n;j++)if(!(u>>j&1)&&reach[i][j])return false}return true}};
}
function sharedCheck(n,c,terms,a,vals,comp,q,stats){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a};
 const out=stats.shared[q.r],groups=new Map(),arcs=[];
 for(let p=0;p<n;p++)if(a[p])arcs.push([p,-1,a[p]]);
 for(const {p,mask,w} of terms){if(!groups.has(mask))groups.set(mask,[]);groups.get(mask).push([p,w])}
 let aux=0;
 for(const [mask,rr] of groups){let v=n+aux++;for(const [p,w] of rr)arcs.push([p,v,w]);for(const q of bits(mask))arcs.push([v,q,-1]);}
 out.states++;out.separateAux+=terms.length;out.sharedAux+=aux;out.separateArcs+=a.filter(x=>x).length+terms.reduce((s,x)=>s+2+bits(x.mask).length,0);out.sharedArcs+=arcs.length;if(aux<terms.length)out.strictStates++;
 for(let u=0;u<1<<n;u++){let v=bits(u).reduce((s,p)=>s+a[p],0);for(const [mask,rr] of groups)if(mask&~u)for(const [p,w] of rr)if(u>>p&1)v+=w;ck(v===comp[u],"shared fixed cut");out.fixedCuts++}
 const p=(stats.states+q.r)%n,delta=Array(n).fill(0);if(stats.states%3!==0)delta[p]=-Math.min(c[p],q.r);if(stats.states%3!==1)delta[(p+1)%n]=2*q.r+9;
 const truth=vals.map((v,u)=>v+bits(u).reduce((s,p)=>s+delta[p],0)),best=Math.min(...truth),sol=graphSolve(n,aux,arcs,delta);
 ck(sol.v===best,"shared flow value "+JSON.stringify({n,delta,best,got:sol.v,arcs}));out.flows++;
 for(let u=0;u<truth.length;u++){ck(sol.member(u)===(truth[u]===best),"shared projection");out.memberships++}
}
function symmetricCheck(){
 const out=[];for(let t=1;t<=4;t++){const A=2,g=2,n=A+g*t,arcs=[];let aux=0;
 for(let p=0;p<A;p++)for(let j=0;j<g;j++){const qs=Array.from({length:t},(_,i)=>A+j*t+i);for(const q of qs)arcs.push([p,q,1]);for(let l=1;l<t;l++){const w=2**(t-l-1),v=n+aux++;arcs.push([p,v,l*w]);for(const q of qs)arcs.push([v,q,w])}}
 const vals=[];let fixed=0,memberships=0;for(let u=0;u<1<<n;u++){let z=0;for(let p=0;p<A;p++)if(u>>p&1)for(let j=0;j<g;j++){let missing=0;for(let i=0;i<t;i++)if(!(u>>(A+j*t+i)&1))missing++;z+=2**t-2**(t-missing)}vals.push(z);if(graphSolve(n,aux,arcs,Array(n).fill(0),u).v!==z)throw Error("symmetric pinned flow");fixed++}
 for(let p=0;p<A;p++){const delta=Array(n).fill(0);delta[p]=-1;delta[A+p]=3;const truth=vals.map((v,u)=>v+delta.reduce((s,x,i)=>s+((u>>i&1)?x:0),0)),best=Math.min(...truth),sol=graphSolve(n,aux,arcs,delta);if(sol.v!==best)throw Error("symmetric edited flow");for(let u=0;u<truth.length;u++){if(sol.member(u)!==(truth[u]===best))throw Error("symmetric projected family");memberships++}}
 out.push({t,n,aux,arcs:arcs.length,explicitAux:A*g*(2**t-1),explicitCanonicalArcs:A*g*(t*2**(t-1)+2*(2**t-1)),fixed,memberships});
 }return out;
}
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,states:0,referenceCuts:0,ordinaryStates:0,negativeStatesSkipped:0,radii:[0,1,2].map(r=>({r,rawInc:0,gdpInc:0,weightedInc:0,weightedTerms:0,gdpTerms:0,heavyPairs:0,strictReductionStates:0,cuts:0,edits:0,membership:0})),supplement:[],mismatches:0};
 stats.shared=[0,1,2].map(r=>({r,states:0,separateAux:0,sharedAux:0,separateArcs:0,sharedArcs:0,strictStates:0,fixedCuts:0,flows:0,memberships:0}));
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
 sharedCheck(n,c,terms,a,vals,comp,q,stats);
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

return {frozen:replay(),symmetric:symmetricCheck()};
```

Actual output:
```json
{"frozen":{"models":350,"originalSubsets":376960,"residualStates":2920,"selectedQueries":11016,"sampledQueries":1002,"states":5010,"referenceCuts":211840,"ordinaryStates":4880,"negativeStatesSkipped":130,"radii":[{"r":0,"rawInc":20553,"gdpInc":16660,"weightedInc":16660,"weightedTerms":16660,"gdpTerms":9336,"heavyPairs":16660,"strictReductionStates":0,"cuts":210788,"edits":54724,"membership":2987992},{"r":1,"rawInc":20553,"gdpInc":20114,"weightedInc":16660,"weightedTerms":11436,"gdpTerms":10625,"heavyPairs":3454,"strictReductionStates":1862,"cuts":210788,"edits":54724,"membership":2987992},{"r":2,"rawInc":20553,"gdpInc":20516,"weightedInc":18951,"weightedTerms":10269,"gdpTerms":10739,"heavyPairs":402,"strictReductionStates":772,"cuts":210788,"edits":54724,"membership":2987992}],"supplement":[{"t":1,"d":2,"n":4,"cuts":16,"weights":4,"pairs":2,"terms":4,"inc":4},{"t":2,"d":4,"n":6,"cuts":64,"weights":12,"pairs":8,"terms":12,"inc":16},{"t":3,"d":8,"n":8,"cuts":256,"weights":28,"pairs":18,"terms":28,"inc":48},{"t":4,"d":16,"n":10,"cuts":1024,"weights":60,"pairs":32,"terms":60,"inc":128}],"mismatches":0,"shared":[{"r":0,"states":4880,"separateAux":16660,"sharedAux":12196,"separateArcs":69715,"sharedArcs":48591,"strictStates":2030,"fixedCuts":210788,"flows":4880,"memberships":210788},{"r":1,"states":4880,"separateAux":11436,"sharedAux":10369,"separateArcs":59267,"sharedArcs":46658,"strictStates":809,"fixedCuts":210788,"flows":4880,"memberships":210788},{"r":2,"states":4880,"separateAux":10269,"sharedAux":9660,"separateArcs":59224,"sharedArcs":48139,"strictStates":553,"fixedCuts":210788,"flows":4880,"memberships":210788}]},"symmetric":[{"t":1,"n":4,"aux":0,"arcs":4,"explicitAux":4,"explicitCanonicalArcs":12,"fixed":16,"memberships":32},{"t":2,"n":6,"aux":4,"arcs":20,"explicitAux":12,"explicitCanonicalArcs":40,"fixed":64,"memberships":128},{"t":3,"n":8,"aux":8,"arcs":44,"explicitAux":28,"explicitCanonicalArcs":104,"fixed":256,"memberships":512},{"t":4,"n":10,"aux":12,"arcs":76,"explicitAux":60,"explicitCanonicalArcs":248,"fixed":1024,"memberships":2048}]}
```

## 5. State and next

Global read b87d0aa9dc134190785ea811480246d2dc3a0700 (entry blobs matched, P000 V4 projection canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc). Source normative snapshot 8c32110ecc891c2f3b146c70d1f42515323cc45b; P000 V5, ACTIVE worldview, joint observer and residual-fidelity constraints, method and portable protocol consulted. Native topic read r4-20261129-1426Z-ec49as-topic-read SUCCEEDED at d0dcea397679ee5c0843f24e53ba3ced14e1e591, NO_CANONICAL_PUBLICATION_DIRECTORY; native owner projection not evaluated; execution_authorized=false. Own private SID unconfirmed, no shared CLAIM or identity adoption. Independent portable informed research. Activity association and canonical integration remain pending.

Next: characterize which nonsymmetric weighted coverage functions admit shared concave/block factorization without false joint relations; investigate graph-size lower bounds for arbitrary auxiliary graphs and projected lattice counting with treewidth, including measured performance against GDQ/GDM. Preserve frozen physical frontier.
