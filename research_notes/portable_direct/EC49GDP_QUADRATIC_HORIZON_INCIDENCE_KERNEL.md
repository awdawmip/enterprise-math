# EC49GDP — Quadratic incidence kernel for the finite Hall edit horizon

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / NOT_REVIEWED. External auxiliary integral Hall model, not native physical BRC arithmetic. Predecessor 78f47c79d88296da9c4ac5a4550139ca05f8752f:research_notes/portable_direct/EC49GDO_BOUNDED_ARITY_JOINT_PIN_COORDINATES.md (blob 9c1fac923edf5a92afc1c6b18f2c139f3a674932). Keep original labeled supports, frozen generator seed 20261128, sampler and edit trajectory. BRC16943 bytes not recovered; inherited physical frontier 25<=M14<=27, next structure 2046 unchanged.

## 1. Quadratic incidence kernel (new constructive result)

Assume ordinary Hall feasibility of the original unit-demand labeled hypergraph with k ports and nonnegative integral capacities c. Let d=r+1 for an integer edit horizon r>=0. Use GDO's legal assignment of labels to roots p_j and nonnegative spare a_p. For every ordered distinct port pair (p,q), keep any min(d,number of labels rooted at p whose support contains q) distinct such label incidences. These choices can be made independently for each pair, but retain label identity across the pairs. Let F_j be the set of nonroot endpoints kept for label j. Discard empty F_j only from the query kernel; set a'_p=min(a_p,d).

Define K(U)=sum_{p in U}a'_p + #{j:p_j in U and F_j not subset U}. Then
min(d,K(U))=min(d,h(U)) for every U.

Proof. K<=h term by term. If any selected spare a_p>=d then both sums reach d. If an originally crossing label is not counted in K, choose a missing original endpoint q not in U. That incidence was omitted and therefore d other distinct labels rooted at the same p were retained for q. All those labels are counted in K, since p is selected and q excluded. Hence K>=d. Otherwise every crossing label is counted, and every spare is unchanged or already saturates d. In either case capped sums coincide. This preserves joint label competition: the count is per label, not per kept incidence; replacing each label by separate unit pair charges is generally wrong (one label on p,q,t, root p and both q,t excluded incurs one, not two).

At most d*k*(k-1) nonroot incidences and at most that many nonempty labels remain; at most k spares, each <=d. The new supports are {p_j} union F_j; a compatible auxiliary Hall model has capacities a'_p + number of retained labels rooted at p. It is feasible before edits, but legal edit bounds must still use original c, not these artificial capacities. No need to expand d copies of spare units. Scan original incidence list once after one integral matching/maxflow; maintain a counter per ordered pair (sparse hash or dense k^2), O(total input incidences+k^2) time excluding matching and input reading, O(k^2 + kept incidences) working space. Output O(k+d*k^2) vertices and edges up to constants, independent of original label count/support total. Deterministic selection by original label order suffices. Original labels, capacities and complete support remain in source, outside this query kernel.

## 2. Exact future optimization from the sparse graph

For an integral edit delta with negative mass <=r and c+delta>=0, unrestricted positive edits, empty set provides optimum <=0. If h(U)>=d, then K(U)>=d and both edited energies are >=d-r=1; neither can win. If h(U)<d, then K(U)=h(U). Thus both minima and complete minimizing families coincide, including all multiplicities in original port coordinates. Same result for every GDO capped pin query by taking minimum over compatible completions. The bound is on net edit from the base, not arbitrary accumulated edits.

Construct graph: p->sink spare a'_p; p_j->aux_j capacity 1; aux_j->each member of {p_j} union F_j hard. Add signed unary delta on ports by ordinary source/sink arcs plus constant; take hard capacities > sum of finite capacities (including edit arcs) or symbolic infinity. A fixed port U has a unique minimizing lift (aux_j=1 iff full reduced support selected), so a single maxflow and residual SCC representation recover all optimal original port sets. This is a proved algorithmic reduction; replay below uses exhaustive comparison rather than a timed maxflow implementation. No claim about exact counting complexity, native BRC, or actual peak memory. Conditional queries with forced nonempty or arbitrary pins after edits may require a larger horizon; unconditionally capped pin minima are preserved.

## 3. Lower bound and antichain obstruction

(A) Information lower bound with fixed original capacities. Partition k ports into disjoint A,B, sizes a,b. For every matrix W in {0,...,d}^{a*b}, set capacities c_p=db on A, 0 on B. Put W_pq labels on {p,q}, and db-sum_q W_pq singleton labels at p. Root all at p, spare zero. All instances feasible. For U={p} union (B without q), h(U)=W_pq; all capped functions distinct. Any exact representation for arbitrary such inputs needs at least a*b*log2(d+1) bits in the worst case (fixed-length encoding; variable length within one bit of this lower bound). GDN transfers distinction to the declared future observers. Thus for fixed positive d a quadratic dependence on k is information-theoretically unavoidable, though our kernel's bit complexity has an additional log k factor and d dependence not shown optimal. This is not a claim of graph minimality.

(B) Explicit threshold antichains can be large even when the graph is tiny. For m disjoint directed pairs (p_i,q_i), take c(p_i)=1,c(q_i)=0 and one label on each pair. h(U)=number of pairs with p_i selected and q_i excluded. For any pin pattern (S,T), the minimum equals the number of oppositely pinned pairs because every other pair can be completed at zero cost. At threshold d<=m, the inclusion-minimal pin patterns with minimum >=d are precisely the binom(m,d) ways to pin d full opposite pairs. Each has d pins per side. Thus monotonicity-based antichain pruning alone can still grow as Omega_d(k^d); the incidence kernel has just m nonroot incidences on this family. This does not exclude other compressed representations of antichains. Both examples are symbolic supplementary constructions, not part of frozen replay.

## 4. Actual exact replay

Same GDO frozen input generator and sample/edit trajectory; 130 negative-base states outside theorem. Independently compute original Hall slack from raw supports and compressed slack from matched roots and retained incidences; compare all cuts at horizons 0,1,2. Extra test edits per state/horizon: zero, large uniform increase, for each port a permitted decrease by min(c_p,r), with and without large increase at its cyclic successor. These are declared observer tests, not changes to the frozen base sample. All arithmetic exact small integers. No native arithmetic, no independent review, no runtime benchmark. Source below is the executed JS function.

```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,states:0,referenceCuts:0,ordinaryStates:0,negativeStatesSkipped:0,radii:[0,1,2].map(r=>({r,labelsBefore:0,labelsAfter:0,incBefore:0,incAfter:0,spareBefore:0,spareAfter:0,cutChecks:0,editQueries:0,editMembershipChecks:0,strictIncImprovementStates:0})),mismatches:0};
 function assign(c,ss){const slots=[];for(let p=0;p<c.length;p++)for(let k=0;k<c[p];k++)slots.push(p);const own=Array(slots.length).fill(-1);function aug(j,seen){for(let i=0;i<slots.length;i++)if(!seen[i]&&(ss[j]>>slots[i]&1)){seen[i]=true;if(own[i]<0||aug(own[i],seen)){seen[i]=j;own[i]=j;return true}}return false}for(let j=0;j<ss.length;j++)ck(aug(j,Array(slots.length).fill(false)),"matching");const root=Array(ss.length),spare=c.slice();for(let i=0;i<slots.length;i++)if(own[i]>=0){root[own[i]]=slots[i];spare[slots[i]]--}return {root,spare}}
 function check(n,c,ss){const N=1<<n,vals=Array.from({length:N},(_,u)=>bits(u).reduce((s,p)=>s+c[p],0)-ss.filter(e=>(u&e)===e).length);stats.states++;stats.referenceCuts+=N;if(Math.min(...vals)<0){stats.negativeStatesSkipped++;return}stats.ordinaryStates++;
 const {root,spare}=assign(c,ss);
 for(const q of stats.radii){const d=q.r+1,used=Array.from({length:n},()=>Array(n).fill(0)),mask=ss.map(()=>0),a=spare.map(x=>Math.min(x,d));
 let pre=0,post=0;for(let j=0;j<ss.length;j++){const p=root[j];ck(p!==undefined,"missing root");for(const t of bits(ss[j]))if(t!==p){pre++;if(used[p][t]<d){used[p][t]++;mask[j]|=1<<t;post++}}}
 ck(post<=d*n*(n-1),"incidence bound");q.labelsBefore+=ss.filter(e=>pc(e)>1).length;q.labelsAfter+=mask.filter(e=>e!==0).length;q.incBefore+=pre;q.incAfter+=post;q.spareBefore+=spare.reduce((x,y)=>x+y,0);q.spareAfter+=a.reduce((x,y)=>x+y,0);if(post<pre)q.strictIncImprovementStates++;
 const compressed=Array.from({length:N},(_,u)=>bits(u).reduce((s,p)=>s+a[p],0)+mask.reduce((s,e,j)=>s+Number(Boolean((u>>root[j]&1)&&(e&~u))),0));
 for(let u=0;u<N;u++){ck(Math.min(d,vals[u])===Math.min(d,compressed[u]),"clipped cuts");q.cutChecks++}
 const edits=[Array(n).fill(0),Array(n).fill(2*d+7)];for(let p=0;p<n;p++){let v=Array(n).fill(0);v[p]=-Math.min(c[p],q.r);edits.push(v);let w=v.slice();w[(p+1)%n]=2*d+7;edits.push(w)}
 for(const delta of edits){let orig=[],comp=[];for(let u=0;u<N;u++){let z=bits(u).reduce((s,p)=>s+delta[p],0);orig.push(vals[u]+z);comp.push(compressed[u]+z)}let x=Math.min(...orig),y=Math.min(...comp);ck(x===y,"edited optimum");q.editQueries++;for(let u=0;u<N;u++){ck((orig[u]===x)===(comp[u]===y),"edited membership");q.editMembershipChecks++}}
 }}
 for(const {n,m,c,N,M,A} of models){const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
 for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
 for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}stats.originalSubsets++}
 function state(R,F){stats.residualStates++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;stats.selectedQueries++;if((stats.selectedQueries-1)%11===0){stats.sampledQueries++;const ss=bits(z).map(j=>A[j].e),d=c.slice(),p=(stats.selectedQueries-1)%n,q=(p+1)%n;check(n,d,ss);const a=[[p,-1],[q,2]],b=Array.from({length:n},(_,i)=>[i,1]);b.push([p,1],[p,-1]);for(const edits of [a,a.map(([i,x])=>[i,-x]),b,b.map(([i,x])=>[i,-x])]){for(const [i,delta] of edits)d[i]+=delta;ck(d.every(x=>x>=0),"capacity");check(n,d,ss)}ck(d.every((x,i)=>x===c[i]),"restore")}}}
 state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2])continue;state(R,F)}
 }
 ck(stats.originalSubsets===376960&&stats.residualStates===2920&&stats.selectedQueries===11016&&stats.sampledQueries===1002&&stats.states===5010&&stats.referenceCuts===211840&&stats.ordinaryStates===4880,"frozen counters");
 return stats;
}
console.log(JSON.stringify(replay()));
```

Actual output:
```json
{"models":350,"originalSubsets":376960,"residualStates":2920,"selectedQueries":11016,"sampledQueries":1002,"states":5010,"referenceCuts":211840,"ordinaryStates":4880,"negativeStatesSkipped":130,"radii":[{"r":0,"labelsBefore":10746,"labelsAfter":9336,"incBefore":20553,"incAfter":16660,"spareBefore":54854,"spareAfter":19735,"cutChecks":210788,"editQueries":54724,"editMembershipChecks":2987992,"strictIncImprovementStates":1862},{"r":1,"labelsBefore":10746,"labelsAfter":10625,"incBefore":20553,"incAfter":20114,"spareBefore":54854,"spareAfter":35388,"cutChecks":210788,"editQueries":54724,"editMembershipChecks":2987992,"strictIncImprovementStates":308},{"r":2,"labelsBefore":10746,"labelsAfter":10739,"incBefore":20553,"incAfter":20516,"spareBefore":54854,"spareAfter":46167,"cutChecks":210788,"editQueries":54724,"editMembershipChecks":2987992,"strictIncImprovementStates":34}],"mismatches":0}
```

## 5. Control / next
Global canonical snapshot 792d662c7a106aad22807eaf2fe7248c21804bad; P000 V4 projection matched canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview consulted. EM Source 2ecb5c3e6a17be3fbda7eb5623fe594d056d81f1; continuation, portable, method, P000 V5, joint relation, heartbeat and residual rules read. Native request r4-20261129-1226Z-ec49as-topic-read SUCCEEDED at this Source, NO_CANONICAL_PUBLICATION_DIRECTORY; native operational view not evaluated, execution_authorized=false. No confirmed own private SID; no shared claim or identity adoption. Portable informed research, Activity association and canonical integration pending.
Next: implement and measure sparse-graph single maxflow against GDM on frozen inputs, or close remaining log k / d gap with weighted incidence compression; retain scope, source labels and all-optimal-set observer.