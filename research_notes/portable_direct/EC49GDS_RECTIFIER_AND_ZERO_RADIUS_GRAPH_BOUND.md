# EC49GDS — Rectifier compression for arbitrary support incidence and tight zero-radius graph size

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / NOT_REVIEWED. Informed portable auxiliary integral Hall model; not native physical BRC. Predecessor immutable 0d14b2b1f7e092fa9ec63b1db71e76a5e7568827:research_notes/portable_direct/EC49GDR_SHARED_SUPPORT_PROJECTED_LATTICE.md, blob 1d12c1acf7225c4144ece46e7671c890b89d7305. GDR projected-lattice theorem reused; no original label provenance erased. Same frozen generator, sampler and trajectory. Current project rules read at 374d4db3e21e334f3a507ad295eccf72bffa76cd, global at a3648e13260b80f9abae30d1c538f2f5adac2dc6. Topic lookup r4-20261129-1528Z-ec49as-topic-read SUCCEEDED: no canonical publication directory at that Source, no native owner projection or shared authority. Own identity unconfirmed; no shared claim or role mutation. BRC16943 bytes remain unverified, historical physical 25<=M14<=27 and next structure 2046 unchanged.

## 1. Non-symmetric support factorization with exact energy preservation

Use GDR's grouped weighted root-support terms (p,F,w>0), one z_F per distinct nonempty F, arcs p->z_F of weight w and hard arcs z_F->q for q in F. Original nonnegative spares are p->t. Let k be the number of terminals, D the number of distinct F, L the number of root-support terms. Partition the terminals into ceil(k/b) blocks of size <=b. For each nonempty subset Q of a block, singleton Q is its terminal; for |Q|>=2 create a shared auxiliary v_Q with hard arcs to the singleton {min Q} and to v_(Q minus {min Q}). By induction the reachable terminals from v_Q are exactly Q. Add hard arcs z_F->v_(F intersect B) for each nonempty intersection. Build only used subsets and their recursively needed descendants if desired. Choose all hard capacities M > sum of all finite capacities (including edits and any imposed pin costs treated separately as hard constraints). For every fixed terminal subset U, feasible hard-closed lifts exist (e.g. no auxiliaries). A z_F may be selected in such a lift iff F subset U: necessity follows by reachability, sufficiency by selecting the union of the corresponding downward closures for all desired z_F. Because all hard arcs cost zero on a feasible lift, the minimum finite energy is exactly GDR's W(U), with no independence or symmetry requirement on the support family. Any imposed terminal subset is feasible without hard violation, so the statement also holds for pinned optimization. With edits, add the same signed unaries and offset as GDR; projection of all minimizing cuts and their multiplicities are recovered by GDR residual reachability restricted to terminals, not full auxiliary lift counts.

Let J=sum_F |F|. The number of hard arcs in the factored graph is bounded by sum_F number of nonempty blocks met by F + 2 ceil(k/b)(2^b-1-b) (last block only decreases the latter). Finite arcs remain L + nonzero spares + edit arcs. Hence total relation arcs O(L + D ceil(k/b) + ceil(k/b) 2^b), excluding unaries. For D>=2, choose b=min(k,max(1,floor(log2 D))) to get O(L + D ceil(k/b)); if D=1 choose direct. For dense arbitrary support families with D polynomial in k and J=Theta(kD), this improves the hard-incidence part by a logarithmic factor, provided L does not dominate. Choose smaller of direct and factored graph after actual edge counting; sparse small cases may favor direct. Construction scans input O(J+L) plus dictionary/subset handling, and retains source label identities externally. This is an exact graph factoring certificate, not a general bit-complexity or speed improvement. For unbounded b the enumeration can be huge; the bound is about graph size, not implicit input reading.

## 2. Tight zero-radius graph size even with arbitrary auxiliary nodes

For an ordinary Hall-legal integer model, choose a legal label-root assignment and spare a_p as in GDP. h(U)=sum_{p in U}a_p + number of labels rooted in U with at least one endpoint outside U. Therefore h(U)=0 iff U is closed under every implication p->q induced by a rooted label and excludes every p with a_p>0. Introduce sink t and edges p->t for these forbidden p. At r=0 all admissible updates are nonnegative; empty remains optimal, and the new minima are exactly zero sets avoiding ports with strictly positive edit. Thus the whole observable state is the zero-cut relation, not positive energy magnitude.

Construct an arbitrary directed implication network on k terminals by splitting destinations into blocks of b=floor(log2 k), k>=2. For each block subset use the same two-edge subset DAG; each root p connects to exactly one subset node per nonempty block of its outgoing neighbors. All edges may have unit capacity. Reachability on terminals is precisely the transitive closure of the original implication graph: each newly factored path between terminals realizes an original edge; conversely every original edge has such a path. The sink exclusions remain direct. Min over auxiliary lifts of capped cut cost min(1,cost) is exactly min(1,h(U)), because a zero cut exists iff the terminal assignment is closed; all nonzero integer costs saturate. The all-optimal projected family is therefore exactly preserved after any positive unary edit. Number of edges <= k ceil(k/b)+2 ceil(k/b)(2^b-1-b)+k=O(k^2/log k). Source and sink do not change the bound. No physical interpretation or full positive-layer preservation claimed.

Lower bound: split k ports into A,B of sizes floor(k/2),ceil(k/2). For each binary matrix W on A x B, fix c_p=|B| for p in A and c_q=0 for q in B. Create a pair label {p,q} for each W_pq=1 and enough singleton {p} labels to make |B| labels at p. All models are Hall legal by assigning labels to their root p; h(U)=sum_{p in A intersect U,q in B minus U}W_pq. Thus the zero family recovers each W_pq by U={p} union (B minus {q}). There are 2^(|A||B|) distinct zero families even with identical original capacities. Consider ANY nonnegative-capacity directed network with e arcs, arbitrary auxiliary vertices, arbitrary real capacities, and arbitrary source/sink, whose projected minimum family realizes one such zero family. Remove isolated auxiliaries; at most 2e remain. After any maximum flow its positive residual relation has at most 2e arcs, and by GDR projected-lattice theorem the family depends only on that directed graph and the fixed terminal labels. Label auxiliaries 1..2e and pad with isolated ones. The number of directed residual graphs with at most 2e arcs on k+2+2e vertices is <= (2e+1)(k+2+2e)^(4e). If e<=k^2 its logarithm is O(e log k); otherwise the desired lower bound is immediate. Distinguishing the family forces e=Omega(k^2/log k) in the worst case. Combined with the construction this gives Theta(k^2/log k) worst-case arcs for arbitrary auxiliary nonnegative cut representations of the r=0 observer. This lower bound is information-theoretic over a family (not per-instance), including real weights because optimal-family information is purely residual reachability. It is not a claim of literature priority; it is the rectifier construction applied to this Hall observer with an exact matching lower bound.

## 3. Positive radius boundary and weighted graph lower bound

The zero-family compression does not extend unchanged to r>=1. Two distinct binary pair labels {p,q1},{p,q2}, assigned to p with capacity 2, q1,q2 capacity 0, yield h({p})=2. Replacing the two crossing relations by one unit p->v followed by v->q1,v->q2 can give conditional minimum 1, so min(2,h) is wrong. A legal update delta_p=-1 with large positive edits at q1,q2 makes {p} a false optimum in the merged model; in the original it is not optimal. Section 1 avoids this by preserving EACH finite weighted root-support term, factoring only hard incidence. Thus Boolean reachability and positive branch multiplicity remain distinct carriers.

For integer-capacity networks with arbitrary auxiliary nodes and exact capped conditional cut energy up to d=r+1, a further lower bound follows. Use the same bipartite family with W_pq independently in {0,...,d}, capacity c_p=d|B| and singleton fillers. The capped conditional values on {p} union (B minus {q}) recover every W_pq. If the network has a global additive offset, normalize by its minimum cut value and pass to maximum-flow residual capacities: each conditional minimum gap equals the min residual cut cost over its lifts. Clip every residual capacity to d; capped conditional values unchanged since all capacities nonnegative. For integer capacities, encode at most 2e residual arcs each with endpoints among k+2+2e vertices and weight in {1,...,d}. At most (2e+1)((k+2+2e)^2 d)^(2e) such encodings. For e<=k^2, this forces e=Omega(k^2 log(d+1)/(log k+log(d+1))); if e>k^2 the same bound is automatic. Integer capacities are needed for this weighted counting argument; no unrestricted-real positive-radius lower bound beyond the zero-family lower bound is asserted. For d>=1 the zero family remains a valid subfamily. Upper and lower for positive radius arbitrary graph complexity remain separated.

## 4. Executed author checks

Exact JS integer replay copied GDR's frozen generator, sampler, matching and GDQ weighted kernel formulas. Original RNG includes p and s draws even though only e is used here. All 4,880 ordinary states checked by (i) zero network reachability and one supplemental nonnegative edit per state, (ii) hard-reachable support sets and full capped energy checks for r=0,1,2, (iii) actual independent Edmonds-Karp checks on every 17th ordinary state (one legal signed edit and one fixed-port query per radius), including all projected member tests for edited flow. Separate dense random bipartite relation cases n=32,64,128,256 use on-demand subset factoring (supplemental, not frozen data). All 512 fixed-capacity binary 3x3 models tested for distinct signature. No physical calculation, performance benchmark, formal checker or independent review claimed. Counts below are actual author-run output. New queries supplement, not replace, frozen capacity trajectory.

```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)}, bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let n=0;for(;x;x&=x-1)n++;return n};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const st={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,states:0,referenceCuts:0,ordinaryStates:0,zeroCuts:0,positiveEdits:0,zeroEditMemberships:0,zeroDirectArcs:0,zeroBlockArcs:0,zeroAdaptiveArcs:0,zeroStrictStates:0,radii:[0,1,2].map(r=>({r,directArcs:0,factoredArcs:0,adaptiveArcs:0,strictStates:0,supportChecks:0,cutChecks:0,flowChecks:0,membershipChecks:0})),supplement:[],lowerBoundFamily:0,mismatches:0};
 function assign(c,ss){const slots=[];for(let p=0;p<c.length;p++)for(let k=0;k<c[p];k++)slots.push(p);const own=Array(slots.length).fill(-1);function aug(j,seen){for(let i=0;i<slots.length;i++)if(!seen[i]&&(ss[j]>>slots[i]&1)){seen[i]=true;if(own[i]<0||aug(own[i],seen)){own[i]=j;return true}}return false}for(let j=0;j<ss.length;j++)ck(aug(j,Array(slots.length).fill(false)),"matching");const root=Array(ss.length),spare=c.slice();for(let i=0;i<slots.length;i++)if(own[i]>=0){root[own[i]]=slots[i];spare[slots[i]]--}return {root,spare}}
 // Sink is n; source is appended after all auxiliary vertices. -1 denotes a hard edge.
 function builder(n,b){let next=n+1;const edges=[],nodes=new Map(),blocks=[];for(let i=0;i<n;i+=b){let m=0;for(let j=i;j<Math.min(n,i+b);j++)m|=1<<j;blocks.push(m)}
 function subset(m){if(pc(m)===1)return bits(m)[0];if(nodes.has(m))return nodes.get(m);const v=next++;nodes.set(m,v);let lo=m&-m;edges.push([v,subset(lo),-1],[v,subset(m^lo),-1]);return v}
 return {edges,blocks,subset,newNode:()=>next++,size:()=>next}}
 function reach(n,edges,from,hard=false){const seen=new Set([from]),q=[from],adj=new Map();for(const [u,v,w] of edges){if(hard&&w!==-1)continue;if(w===0)continue;if(!adj.has(u))adj.set(u,[]);adj.get(u).push(v)}for(let i=0;i<q.length;i++)for(const v of adj.get(q[i])||[])if(!seen.has(v)){seen.add(v);q.push(v)}return seen}
 function zeroGraph(n,ss,root,spare,b){const D=Array(n).fill(0);for(let j=0;j<ss.length;j++)D[root[j]]|=ss[j]&~(1<<root[j]);let a=builder(n,b),direct=[];for(let p=0;p<n;p++){if(spare[p]){direct.push([p,n,1]);a.edges.push([p,n,1])}for(const q of bits(D[p]))direct.push([p,q,1]);for(const block of a.blocks){const mask=D[p]&block;if(mask)a.edges.push([p,a.subset(mask),1])}}
 return {direct,block:a.edges}}
 function weighted(n,ss,root,spare,d){const deg=Array.from({length:n},()=>Array(n).fill(0)),maps=Array.from({length:n},()=>new Map());for(let j=0;j<ss.length;j++)for(const q of bits(ss[j]&~(1<<root[j])))deg[root[j]][q]++;for(let p=0;p<n;p++)for(let q=0;q<n;q++)if(deg[p][q]>=d)maps[p].set(1<<q,d);
 for(let j=0;j<ss.length;j++){let p=root[j],m=0;for(const q of bits(ss[j]&~(1<<p)))if(deg[p][q]<d)m|=1<<q;if(m)maps[p].set(m,(maps[p].get(m)||0)+1)}
 const groups=new Map();for(let p=0;p<n;p++)for(const [m,w] of maps[p]){if(!groups.has(m))groups.set(m,[]);groups.get(m).push([p,w])}return {groups,a:spare.map(x=>Math.min(x,d))}}
 function factor(n,groups,a,b){const B=builder(n,b),direct=[],zs=[];let dn=n+1;for(let p=0;p<n;p++)if(a[p]){B.edges.push([p,n,a[p]]);direct.push([p,n,a[p]])}
 for(const [m,rr] of groups){const v=B.newNode(),u=dn++;zs.push([v,m,rr]);for(const [p,w] of rr){B.edges.push([p,v,w]);direct.push([p,u,w])}for(const q of bits(m))direct.push([u,q,-1]);for(const block of B.blocks){let mask=block&m;if(mask)B.edges.push([v,B.subset(mask),-1])}}
 return {edges:B.edges,size:B.size(),direct,zs}}
 function flow(n,G,delta,forced=null){const s=G.size,t=n,L=s+1,M=1+G.edges.reduce((a,e)=>a+Math.max(0,e[2]),0)+delta.reduce((a,x)=>a+Math.abs(x),0),a=Array.from({length:L},()=>Array(L).fill(0));let offset=0;function add(u,v,w){if(u!==v)a[u][v]+=w}for(const [u,v,w] of G.edges)add(u,v,w<0?M:w);for(let p=0;p<n;p++){let x=delta[p];if(x<0){add(s,p,-x);offset+=x}else add(p,t,x);if(forced!==null){if(forced>>p&1)add(s,p,M);else add(p,t,M)}}let f=0;for(;;){let prev=Array(L).fill(-1),Q=[s];prev[s]=s;for(let i=0;i<Q.length&&prev[t]<0;i++)for(let v=0;v<L;v++)if(a[Q[i]][v]>0&&prev[v]<0){prev[v]=Q[i];Q.push(v)}if(prev[t]<0)break;let d=Infinity;for(let v=t;v!==s;v=prev[v])d=Math.min(d,a[prev[v]][v]);for(let v=t;v!==s;v=prev[v]){let u=prev[v];a[u][v]-=d;a[v][u]+=d}f+=d}let rs=Array.from({length:n+1},(_,i)=>{let q=[i===n?s:i],seen=new Set(q);for(let j=0;j<q.length;j++)for(let v=0;v<L;v++)if(a[q[j]][v]>0&&!seen.has(v)){seen.add(v);q.push(v)}return seen});return {v:f+offset,member:u=>{for(let p=0;p<=n;p++)if(p===n||(u>>p&1)){if(rs[p].has(t))return false;for(let q=0;q<n;q++)if(!(u>>q&1)&&rs[p].has(q))return false}return true}}}
 function check(n,c,ss){const N=1<<n,vals=Array.from({length:N},(_,u)=>bits(u).reduce((s,p)=>s+c[p],0)-ss.filter(e=>(u&e)===e).length);st.states++;st.referenceCuts+=N;if(Math.min(...vals)<0)return;st.ordinaryStates++;const {root,spare}=assign(c,ss);const Z=zeroGraph(n,ss,root,spare,Math.max(1,Math.floor(Math.log2(n))));st.zeroDirectArcs+=Z.direct.length;st.zeroBlockArcs+=Z.block.length;st.zeroAdaptiveArcs+=Math.min(Z.direct.length,Z.block.length);if(Z.block.length<Z.direct.length)st.zeroStrictStates++;
 const rz=Array.from({length:n},(_,p)=>reach(n,Z.block,p));let p=st.states%n;for(let u=0;u<N;u++){let good=true;for(const x of bits(u))if(rz[x].has(n)||bits((N-1)^u).some(q=>rz[x].has(q)))good=false;ck(good===(vals[u]===0),"zero block");st.zeroCuts++;ck((good&&!(u>>p&1))===(vals[u]+((u>>p&1)?9:0)===0),"positive edit");st.zeroEditMemberships++}st.positiveEdits++;
 for(const S of st.radii){const d=S.r+1,{groups,a}=weighted(n,ss,root,spare,d),G=factor(n,groups,a,Math.max(1,Math.floor(Math.log2(n))));S.directArcs+=G.direct.length;S.factoredArcs+=G.edges.length;S.adaptiveArcs+=Math.min(G.direct.length,G.edges.length);if(G.edges.length<G.direct.length)S.strictStates++;
 const resolved=G.zs.map(([v,m,rr])=>{const rrch=reach(n,G.edges,v,true);let mask=0;for(let p=0;p<n;p++)if(rrch.has(p))mask|=1<<p;ck(mask===m,"hard reach");S.supportChecks++;return [mask,rr]});
 for(let u=0;u<N;u++){let val=bits(u).reduce((s,p)=>s+a[p],0);for(const [m,rr] of resolved)if(m&~u)for(const [p,w] of rr)if(u>>p&1)val+=w;ck(Math.min(d,val)===Math.min(d,vals[u]),"factored capped cut");S.cutChecks++}
 if(st.ordinaryStates%17===1){const delta=Array(n).fill(0);delta[p]=-Math.min(c[p],S.r);delta[(p+1)%n]=7;let truth=vals.map((v,u)=>v+bits(u).reduce((s,p)=>s+delta[p],0)),best=Math.min(...truth),sol=flow(n,G,delta);ck(sol.v===best,"edited flow");S.flowChecks++;for(let u=0;u<N;u++){ck(sol.member(u)===(truth[u]===best),"projected membership");S.membershipChecks++}
 // A fixed-pin check against the uncapped compressed function, not against uncapped original h.
 const u=(st.states*13+S.r)%N;let w=bits(u).reduce((s,p)=>s+a[p],0);for(const [m,rr] of groups)if(m&~u)for(const [p,v] of rr)if(u>>p&1)w+=v;ck(flow(n,G,Array(n).fill(0),u).v===w,"fixed flow");S.flowChecks++}
 }}
 for(const {n,m,c,N,M,A} of models){const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
 for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}st.originalSubsets++}
 function state(R,F){st.residualStates++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;st.selectedQueries++;if((st.selectedQueries-1)%11===0){st.sampledQueries++;const ss=bits(z).map(j=>A[j].e),d=c.slice(),p=(st.selectedQueries-1)%n,q=(p+1)%n;check(n,d,ss);const a=[[p,-1],[q,2]],b=Array.from({length:n},(_,i)=>[i,1]);b.push([p,1],[p,-1]);for(const edits of [a,a.map(([i,x])=>[i,-x]),b,b.map(([i,x])=>[i,-x])]){for(const [i,delta] of edits)d[i]+=delta;ck(d.every(x=>x>=0),"capacity");check(n,d,ss)}ck(d.every((x,i)=>x===c[i]),"restore")}}}
 state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2])continue;state(R,F)}}
 ck(st.originalSubsets===376960&&st.residualStates===2920&&st.selectedQueries===11016&&st.sampledQueries===1002&&st.states===5010&&st.referenceCuts===211840&&st.ordinaryStates===4880,"frozen counters");
 // Independent dense non-symmetric Boolean adjacency tests (use sets, not bitmasks).
 for(const n of [32,64,128,256]){const b=Math.floor(Math.log2(n)),a=Math.floor(n/2),adj=Array.from({length:n},()=>new Set()),add=(p,q)=>{adj[p].add(q)},D=Array.from({length:a},()=>new Set());for(let p=0;p<a;p++)for(let q=a;q<n;q++)if(rnd(2))D[p].add(q);let direct=D.reduce((s,x)=>s+x.size,0),memo=new Map();
 function node(Q){if(Q.length===1)return Q[0];const key=Q.join(",");if(memo.has(key))return memo.get(key);const v=adj.length;adj.push(new Set());memo.set(key,v);add(v,node(Q.slice(1)));add(v,Q[0]);return v}
 for(let p=0;p<a;p++)for(let j=a;j<n;j+=b){const Q=[];for(let q=j;q<Math.min(n,j+b);q++)if(D[p].has(q))Q.push(q);if(Q.length)add(p,node(Q))}
 let checks=0;for(let p=0;p<a;p++){let seen=new Set([p]),Q=[p];for(let i=0;i<Q.length;i++)for(const v of adj[Q[i]])if(!seen.has(v)){seen.add(v);Q.push(v)}for(let q=0;q<n;q++){ck(seen.has(q)===(p===q||D[p].has(q)),"dense reach");checks++}}st.supplement.push({n,b,direct,block:adj.reduce((s,x)=>s+x.size,0),aux:adj.length-n,checks})}
 // Every binary 3x3 matrix is distinguishable through fixed-capacity Hall zero observations.
 const sig=new Set();for(let m=0;m<512;m++){const c=[3,3,3,0,0,0],ss=[];for(let p=0;p<3;p++){let count=0;for(let q=0;q<3;q++)if(m>>(p*3+q)&1){ss.push((1<<p)|(1<<(q+3)));count++}for(let i=count;i<3;i++)ss.push(1<<p)}let s="";for(let p=0;p<3;p++)for(let q=0;q<3;q++){const u=(1<<p)|(56^(1<<(q+3))),h=bits(u).reduce((z,i)=>z+c[i],0)-ss.filter(e=>(u&e)===e).length;s+=h}sig.add(s)}ck(sig.size===512,"distinct matrices");st.lowerBoundFamily=sig.size;return st
}
console.log(JSON.stringify(replay(),null,2));
```

Actual output:
```json
{
  "models": 350,
  "originalSubsets": 376960,
  "residualStates": 2920,
  "selectedQueries": 11016,
  "sampledQueries": 1002,
  "states": 5010,
  "referenceCuts": 211840,
  "ordinaryStates": 4880,
  "zeroCuts": 210788,
  "positiveEdits": 4880,
  "zeroEditMemberships": 210788,
  "zeroDirectArcs": 36395,
  "zeroBlockArcs": 38373,
  "zeroAdaptiveArcs": 36380,
  "zeroStrictStates": 15,
  "radii": [
    {
      "r": 0,
      "directArcs": 48591,
      "factoredArcs": 48591,
      "adaptiveArcs": 48591,
      "strictStates": 0,
      "supportChecks": 12196,
      "cutChecks": 210788,
      "flowChecks": 576,
      "membershipChecks": 12756
    },
    {
      "r": 1,
      "directArcs": 46658,
      "factoredArcs": 47842,
      "adaptiveArcs": 46658,
      "strictStates": 0,
      "supportChecks": 10369,
      "cutChecks": 210788,
      "flowChecks": 576,
      "membershipChecks": 12756
    },
    {
      "r": 2,
      "directArcs": 48139,
      "factoredArcs": 49840,
      "adaptiveArcs": 48129,
      "strictStates": 10,
      "supportChecks": 9660,
      "cutChecks": 210788,
      "flowChecks": 576,
      "membershipChecks": 12756
    }
  ],
  "supplement": [
    {
      "n": 32,
      "b": 5,
      "direct": 128,
      "block": 138,
      "aux": 43,
      "checks": 512
    },
    {
      "n": 64,
      "b": 6,
      "direct": 540,
      "block": 503,
      "aux": 158,
      "checks": 2048
    },
    {
      "n": 128,
      "b": 7,
      "direct": 2025,
      "block": 1841,
      "aux": 617,
      "checks": 8192
    },
    {
      "n": 256,
      "b": 8,
      "direct": 8276,
      "block": 6616,
      "aux": 2289,
      "checks": 32768
    }
  ],
  "lowerBoundFamily": 512,
  "mismatches": 0
}
```

## 5. Next unresolved problem

Find a positive-radius multiplicity-safe sparse network for general weighted root supports that improves O(d k^2) worst-case arcs without assuming explicit symmetry. Investigate bounded-cut decomposition and sharing hard suffixes with finite branch capacity accounting, and compare actual solving time against GDR on larger instances. Zero-radius arbitrary-graph bound is closed within the stated observer and representation class; do not re-prove it merely for continuation. Frozen physical archive and native attribution remain open. Activity association and canonical integration pending.
