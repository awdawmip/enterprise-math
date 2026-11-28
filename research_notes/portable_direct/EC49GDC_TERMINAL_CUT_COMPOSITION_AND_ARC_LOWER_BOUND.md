# EC49GDC — Exact terminal-cut interface, compositional quotient and sharp-dimensional obstruction

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_SUPPLEMENTAL_REPLAY / NOT_REVIEWED. Informed portable auxiliary discrete Hall research, not a native physical computation. Predecessor: 366ddd358edae6bb24a41b4a6da4b48899e4974a:research_notes/portable_direct/EC49GDB_RESIDUAL_BOUNDARY_TRANSFER_ORACLE.md (blob a68d801b10e30463263c7fa671e9dcd9fe1819f9). Its original frozen generator and previous outputs remain unchanged; this turn uses a separate supplemental generator for a different observer, not a repeat or replacement of the frozen replay. BRC16943 is not recovered; inherited historical 25<=M14<=27 and next structure 2046 not revalidated.

## 1. Exact compositional terminal-cut signature

Let S be k boundary ports. Each fixed local selection has a normalized allocation as in GDB, with integer boundary load l, minimum total D and no boundary-to-spare-interior residual path. Retain the unit-capacity labeled incidence graph G: assigned port -> label -> alternative port; the former arc enforces joint label capacity. Let F(T)=min{cap(delta+(U)): U intersect S=T}, T subset S, with F(empty)=F(S)=0. GDB's fixed incidence transfer theorem (integral flow, simultaneous reassignment) gives d(T)=l(T)-F(T), the exact joint deficit. Here F is a *directed* cut profile; complementary sides need not agree.

For fixed selections from independent blocks, identify corresponding boundary ports and leave all other nodes disjoint. Each cut with boundary trace T is a separate choice of local internal subsets. Thus F_union(T)=sum_i F_i(T); l_union=sum_i l_i; d_union=sum_i d_i. More generally any external directed network touching the blocks only at S can be attached: conditioned on its boundary trace, the minimizing internal cut is independent of the external cut. Hence equality of terminal cut profiles preserves all terminal cut values of any such gluing, even with further external nodes/terminals, arbitrary nonnegative capacities, and repeated composition. This is exact for cut values, not arbitrary interior reads, label identity, or changed selection. Retain original evidence for those observers and lift a requested allocation by replay on the original incidence graph.

For b>=0, L=sum_p (l_p-b_p)_+. Attach source to overloaded ports with their excess, and spare ports to sink with spare. The maxflow value is
M = min_T [ F(T) + sum_{p notin T}(l_p-b_p)_+ + sum_{p in T}(b_p-l_p)_+ ].
Consequently
L-M = max_{T subset S} [ l(T)-b(T)-F(T) ] = max_T [d(T)-b(T)] >=0.
This is an exact quantitative remaining-overload formula, not just a yes/no decision. Ordinary feasibility iff it vanishes; strict boundary reserve iff d(T)<=c(T)-1 for every nonempty T, assuming the GCZ local strict guards. A minimizing cut trace gives a violated inequality when L-M>0. Original-network replay lifts full labeled witnesses. No new local load enumeration is required.

## 2. Directed exact quotient and monotone signatures

For each T choose the inclusion-minimal mincut source side A_T with A_T intersect S=T. It exists and is unique: submodularity of directed outgoing cut capacity makes the intersection of two minima another minimum, because their union is admissible and cannot have lower cost. If T subset U, A_T intersect A_U is feasible for T and A_T union A_U for U; submodularity forces both to be optimal, so minimality yields A_T subset A_U. Thus each vertex's membership pattern across T is a monotone Boolean function.

Contract vertices with identical membership signatures over nonempty proper T, sum capacities of parallel arcs, delete loops. For k>=2 terminals stay distinct (their signatures differ). Each quotient cut lifts to an original cut, so its minimum cannot be smaller; each A_T is a union of classes, so the original minimum is attained in the quotient. Empty and full T have zero cuts independently. At most min(n,2^(2^k-2)) vertices (also bounded by the number of monotone signatures on the subset lattice). For k=1 the single-terminal interface needs no cut data. k=0 uses local guards. Construction can compute 2^k-2 terminal maxflows, extract canonical minimum source sides by residual reachability, construct signatures and aggregate arcs in O(2^k n + m) additional basic processing (plus signature storage/comparison and integer bit lengths); no universal speed guarantee. The replay below uses exhaustive cuts, not the maxflow production construction. This is an application of classical mimicking-network contraction, not a claim that the general method is novel: Krauthgamer & Rika, SODA 2013, DOI 10.1137/1.9781611973105.128, https://arxiv.org/abs/1207.6246; Khan et al., https://arxiv.org/abs/1207.6371. New scope here is the GDB residual class, its load/repair observer and the following specialized obstruction.

## 3. Full-dimensional lower bound within the Hall residual class

For k>=2, write r=2^k-2. Consider boundary-only labels with nonempty support E of size>=2, assigned to p in E. A single such label gives profile
f_(p,E)(T)=1[p in T]-1[E subset T].
Indeed, if p lies outside T, the label vertex may be put outside the source side at zero cost; if p lies in T, the cost is 0 when E subset T and exactly 1 otherwise. Parallel distinct labels add independently. Take one chosen root p(E) for every nonsingleton E (2^k-k-1 choices), with p({1,j})=1, and add the reverse-root type (j,{1,j}) for j=2,...,k. These r columns are linearly independent in the space of functions vanishing at empty and full sets. Proof: express them in the Boolean zeta basis 1[A subset T], A subset S, which is independent by Mobius inversion. A linear dependence forces zero coefficients for all supports E except the chosen pairs {1,j}; for those pairs the two coefficients must sum to zero. The remaining relation is a combination of 1[1 in T]-1[j in T], j>=2, independent by their singleton coefficients. Hence all coefficients are zero. The r types span the entire r-dimensional terminal-profile space.

The lower bound even holds for *real* nonnegative capacities in an arbitrary finite directed ordinary-arc mimicking network. Suppose all integer multiplicities in {0,...,N} for the r independent types could be represented by networks with <=m<r arcs. Delete isolated nonterminals; up to relabeling there are finitely many topologies with <=k+2m vertices. For any topology choose a minimum cut for each nonempty proper T. The profile is A w with A a binary r-by-m cut-incidence matrix and w the arc capacities. Only finitely many such matrices exist (independent of N), each image is a linear subspace of dimension <=m. Under the invertible r-column basis above, its inverse image is also a subspace of dimension <=m; some <=m coordinate projection is injective on it (choose independent rows of a basis). Thus it contains at most (N+1)^m integer grid points. A finite union cannot cover (N+1)^r as N grows. Therefore for each k>=2 some integer-labeled Hall residual graph requires at least 2^k-2 arcs in any exact ordinary directed-arc terminal-cut mimic, even allowing arbitrary auxiliary nodes and real capacities. The proof is existential, no claimed explicit minimal mimic for each instance. Capacity size, bit complexity and runtime not bounded by this count. Hyperedges, symbolic or query-only representations are outside this ordinary-arc lower bound.

Strengthening for future capacity observers: for a fixed N, pad each terminal with singleton labels assigned there until every instance has the same boundary load vector l* (take each coordinate rN). These labels add zero transfer profile; local empty-interior guards are vacuous. Set original capacities strictly above l*, so all instances are strict Hall feasible. Distinct profiles now give distinct deficits d=l*-F. For profiles differing on T, choose the instance with smaller d(T); by GDA its minimum feasible load attains d(T) on T. Taking that load as the future capacity vector b yields feasibility for this instance and infeasibility for the other. Thus even initially strict feasible states with identical load totals/coordinates can be distinguished by future capacity queries. This observer distinction does not assert a lower bound for arbitrary computational encodings.

## 4. Minimal concrete obstruction to deleting all hidden nodes

Three terminals p,q,r, one label supported on all three, assigned to p. F({p})=F({p,q})=F({p,r})=1; F({q})=F({r})=0. With only ordinary directed terminal arcs, the latter equations force all outgoing arcs of q,r to be zero; F({p,q}) forces p->r=1 and F({p,r}) forces p->q=1. Hence F({p})=2, contradiction. Hidden capacity-sharing is not generally representable by independent pairwise channels. The original one auxiliary label vertex realizes the profile exactly.

## 5. Actual supplemental replay

Exact bounded integer enumeration of allocations and all vertex cuts on 300 newly generated small modules, paired at shared boundaries, and rank of the explicit column matrices modulo prime 1009 for k=2..8. Full rank mod prime implies full rank over Q; the unbounded theorem is proved above, not inferred from tests. No native BRC/physical attribution, no performance extrapolation. Frozen original 350-model replay not rerun; its raw output at 5efe6aac8a359ac821c7e09e63d696a4da57068c:research_artifacts/portable_direct/EC49GDB/replay_output.json was read. Code and raw output below are the executed function and its result. Reproduce by extracting the JS block and running Node.

```js
function replay(){
 const seed=20261129;let x=seed>>>0; const rnd=n=>{x=(Math.imul(x,1664525)+1013904223)>>>0;return x%n};
 const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
 const add=(a,b)=>a.map((v,i)=>v+b[i]);
 const sum=(a,T)=>a.reduce((s,v,i)=>s+((T>>i)&1?v:0),0);
 const assert=(v,m)=>{if(!v)throw Error(m)};
 function profile(k,n,edges){
  const full=(1<<k)-1, H=1<<(n-k), f=[],w=[];
  for(let T=0;T<=full;T++){
   let best=Infinity, meet=0;
   for(let h=0;h<H;h++){
    const U=T|(h<<k);
    let c=0;for(const [a,b,z] of edges)if((U>>a&1)&&!(U>>b&1))c+=z;
    if(c<best){best=c;meet=U}else if(c===best)meet&=U;
   }
   f.push(best);w.push(meet);
  }return {f,w}
 }
 function quotient(k,n,edges,w){
  const map=new Map(),id=Array(n);let q=k;
  for(let p=0;p<k;p++){const s=w.map(U=>(U>>p)&1).join("");assert(!map.has(s),"terminal distinction");map.set(s,p);id[p]=p}
  for(let p=k;p<n;p++){const s=w.map(U=>(U>>p)&1).join("");if(!map.has(s))map.set(s,q++);id[p]=map.get(s)}
  const c=new Map();for(const [a,b,z]of edges){const u=id[a],v=id[b];if(u!==v){const key=u+","+v;c.set(key,(c.get(key)||0)+z)}}
  return {n:q,edges:[...c].map(([s,z])=>[...s.split(",").map(Number),z])}
 }
 function module(k){
  const h=rnd(4),n=k+h,m=1+rnd(5),cap=Array.from({length:h},()=>1+rnd(2)),E=[];
  for(let j=0;j<m;j++){let a=0;while(!a)a=rnd(1<<n);E.push(a)}
  const full=(1<<k)-1;
  for(let V=1;V<(1<<h);V++)if(E.filter(e=>(e&~(V<<k))===0).length>=sum(cap,V))return null;
  let best=Infinity,alloc=null,loads=new Map();const l=Array(n).fill(0),a=[];
  function rec(j){if(j===m){const b=l.slice(0,k),D=b.reduce((s,v)=>s+v,0);if(D<best){best=D;alloc=a.slice();loads.clear()}if(D===best)loads.set(b.join(","),b);return}
   for(let p=0;p<n;p++)if((E[j]>>p&1)&&(p<k||l[p]<cap[p-k])){a[j]=p;l[p]++;rec(j+1);l[p]--}
  }rec(0);if(!alloc)return null;
  const initial=Array(k).fill(0),edges=[];
  for(let j=0;j<m;j++){const p=alloc[j];if(p<k)initial[p]++;edges.push([p,n+j,1]);for(let q=0;q<n;q++)if(q!==p&&(E[j]>>q&1))edges.push([n+j,q,1])}
  const {f,w}=profile(k,n+m,edges),q=quotient(k,n+m,edges,w),f2=profile(k,q.n,q.edges).f,d=[];
  for(let T=0;T<=full;T++){
   let z=-Infinity;for(let V=0;V<(1<<h);V++)z=Math.max(z,E.filter(e=>(e&~(T|(V<<k)))===0).length-sum(cap,V));
   d.push(z);assert(z===Math.min(...[...loads.values()].map(b=>sum(b,T))),"deficit enumeration");assert(f[T]===sum(initial,T)-z,"terminal cut");assert(f2[T]===f[T],"quotient cut");
   for(let U=0;U<=full;U++)if((T&U)===T)assert((w[T]&w[U])===w[T],"nested minimum cuts");
  }
  return {initial,loads:[...loads.values()],d,f,n:n+m,q:q.n,edges:edges.length,qe:q.edges.length};
 }
 const stats={seed,pairs:0,modules:0,rejectedModules:0,terminalCutChecks:0,nestedChecks:0,compositionCapacityChecks:0,inputNodes:0,quotientNodes:0,inputArcs:0,quotientArcs:0,rank:[],mismatches:0};
 for(let i=0;i<150;i++){
  const k=2+(i%3),full=(1<<k)-1;let A,B;while(!A){A=module(k);if(!A)stats.rejectedModules++}while(!B){B=module(k);if(!B)stats.rejectedModules++}
  stats.pairs++;for(const Z of [A,B]){stats.modules++;stats.terminalCutChecks+=1<<k;stats.nestedChecks+=3**k;stats.inputNodes+=Z.n;stats.quotientNodes+=Z.q;stats.inputArcs+=Z.edges;stats.quotientArcs+=Z.qe}
  const l=add(A.initial,B.initial),d=add(A.d,B.d),f=add(A.f,B.f);
  for(let j=0;j<24;j++){
   const b=Array.from({length:k},()=>rnd(7));const actual=A.loads.some(a=>B.loads.some(c=>a.every((v,p)=>v+c[p]<=b[p])));
   let delta=0,delta2=0;for(let T=0;T<=full;T++){delta=Math.max(delta,d[T]-sum(b,T));delta2=Math.max(delta2,sum(l,T)-sum(b,T)-f[T])}
   assert(delta===delta2&&(delta===0)===actual,"composition");stats.compositionCapacityChecks++;
  }
 }
 const prime=1009,inv=a=>{let r=1,b=a,e=prime-2;while(e){if(e&1)r=r*b%prime;b=b*b%prime;e>>=1}return r};
 for(let k=2;k<=8;k++){
  const full=(1<<k)-1,types=[];for(let E=1;E<=full;E++)if(pop(E)>=2)types.push([E,E&-E]);
  for(let j=1;j<k;j++)types.push([1|(1<<j),1<<j]);
  const A=Array.from({length:full-1},(_,i)=>types.map(([E,p])=>((i+1)&p?1:0)-(((i+1)&E)===E?1:0)));
  let r=0;for(let c=0;c<types.length;c++){let i=r;while(i<A.length&&!A[i][c])i++;if(i===A.length)continue;[A[r],A[i]]=[A[i],A[r]];const z=inv(A[r][c]);for(let j=c;j<types.length;j++)A[r][j]=A[r][j]*z%prime;for(let i=r+1;i<A.length;i++){const z=A[i][c];if(z)for(let j=c;j<types.length;j++)A[i][j]=(A[i][j]-z*A[r][j]%prime+prime)%prime}r++}
  assert(r===2**k-2,"rank");stats.rank.push({k,rank:r,columns:types.length,prime});
 }
 const h=profile(3,4,[[0,3,1],[3,1,1],[3,2,1]]).f;
 assert(h[1]===1&&h[3]===1&&h[5]===1&&h[2]===0&&h[4]===0,"three-terminal counterexample");
 stats.threeTerminalCut=h;return stats;
}
console.log(JSON.stringify(replay(),null,2));
```

```json
{
  "seed": 20261129,
  "pairs": 150,
  "modules": 300,
  "rejectedModules": 13,
  "terminalCutChecks": 2800,
  "nestedChecks": 11700,
  "compositionCapacityChecks": 3600,
  "inputNodes": 2101,
  "quotientNodes": 1356,
  "inputArcs": 1824,
  "quotientArcs": 985,
  "rank": [
    {
      "k": 2,
      "rank": 2,
      "columns": 2,
      "prime": 1009
    },
    {
      "k": 3,
      "rank": 6,
      "columns": 6,
      "prime": 1009
    },
    {
      "k": 4,
      "rank": 14,
      "columns": 14,
      "prime": 1009
    },
    {
      "k": 5,
      "rank": 30,
      "columns": 30,
      "prime": 1009
    },
    {
      "k": 6,
      "rank": 62,
      "columns": 62,
      "prime": 1009
    },
    {
      "k": 7,
      "rank": 126,
      "columns": 126,
      "prime": 1009
    },
    {
      "k": 8,
      "rank": 254,
      "columns": 254,
      "prime": 1009
    }
  ],
  "mismatches": 0,
  "threeTerminalCut": [
    0,
    1,
    0,
    1,
    0,
    1,
    0,
    0
  ]
}
```

## 6. Next

Investigate structurally bounded support arity/treewidth or boundary interaction depth, where a polynomial-size exact interface may exist despite the general exponential lower bound. Develop a demand solver using adaptive violated-cut separation/column generation or certified approximate terminal profiles with strict feasibility kept exact. GDB fixed-network maxflow implementation on the original frozen replay and GCY prefix/suffix executor remain unimplemented in this turn. Preserve original label evidence; contraction is observer-specific.

Current control: topic query r4-20261129-0730-ec49as-topic-read SUCCEEDED at d1c9ac6fd505ea41020130de9a870efcb73b07f4 with NO_CANONICAL_PUBLICATION_DIRECTORY, native owner projection not evaluated. Sites status did not establish this lane's private identity. No shared claim, new research identity, formal task or schedule change. Current global main entries read and verified at d1115239c33567ffaaea1a3eb8922707ae355804; P000 V4 projection blob matched canonical 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; frozen Source V5 and joint/heartbeat companions read, active worldview and residual rule, continuation/portable and research method read. Activity association and canonical integration pending.
