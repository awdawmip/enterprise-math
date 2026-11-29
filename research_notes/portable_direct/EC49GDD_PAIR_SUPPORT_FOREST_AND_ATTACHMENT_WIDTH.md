# EC49GDD — Pair-support forest obstruction and bounded attachment-width exact interface

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_SUPPLEMENTAL_REPLAY / NOT_REVIEWED. Independent informed portable auxiliary discrete Hall research; no native physical attribution. Predecessor verified: e49ea3a6b55b09c79fdda7095eb4b6cda873ba95:research_notes/portable_direct/EC49GDC_TERMINAL_CUT_COMPOSITION_AND_ARC_LOWER_BOUND.md. Original frozen input BRC16943 remains unrecovered; original 350-model generator and raw outputs unchanged. Inherited 25<=M14<=27, next structure 2046 not revalidated. This turn's separate supplemental generator tests a new structural question, not a replacement or repeat of the frozen experiment.

## 1. Pair-support binary-tree realization

Fix k>=2 terminals S, non-singleton E subset S and p in E. Recall GDC's independent generator f_(p,E)(T)=1[p in T]-1[E subset T]. Construct a directed rooted binary tree with leaf set E minus {p}, attached to p via one incoming unit arc into its root; if there is just one leaf use the direct unit arc p->q. Each internal tree vertex has one incoming and two outgoing unit arcs. Each arc u->v is one distinct Hall label with support {u,v}, assigned to u. (The full GDB residual incidence graph subdivides each such arc by its label node with two unit-capacity arcs. Minimizing over that node is exactly the direct arc cut cost, including in any future gluing confined to ports.) Set each internal port capacity to 2, so its assigned load saturates it. Set terminal capacities to their total assigned loads plus one, after taking all desired disjoint copies; singleton padding is allowed.

If p not in T, choose all internal tree nodes outside the cut, at cost zero. If E subset T, put all tree nodes inside, at cost zero. Otherwise p in T and some leaf q outside T, hence every cut separates a directed unit path p->q and costs at least one; putting all internal tree nodes outside gives exactly one. Thus this pair-support tree has precisely f_(p,E).

For any nonempty set V of internal ports, the number of labels wholly supported there is at most the assigned load c(V) minus one: follow a directed path from any vertex of V to a terminal and take its first outgoing arc leaving V. This proves the local strict Hall guard. For a set including any terminal, the assigned load is at most c(U)-1, so the original entire selection is strict Hall feasible. Each internal port is saturated, so the allocation already attains minimum boundary load (all labels assigned, no further interior capacity). There is no boundary-to-spare-interior path. All internal ports have undirected degree 3, capacity 2, and the graph induced by internal ports is a disjoint forest. Terminal degrees/capacities may grow; this is not a bounded treewidth theorem for the full graph including terminals. Distinct copies share only terminals. Singleton terminal padding adds no transfer cut, preserves arity <=2, and yields a common load vector exactly as in GDC.

Consequently GDC's 2^k-2 linearly independent profiles are realized in this severely restricted strict Hall class. By its finite-topology/rank argument, for every k>=2 some such graph requires at least 2^k-2 ordinary directed arcs in every exact terminal-cut mimic, even real capacities and arbitrary auxiliary vertices. The original arity restriction alone, bounded internal degree and capacity, and forest structure *after deleting terminals* cannot ensure polynomial exact ordinary-arc compression. Higher-order boundary interaction can be created by compositions of binary local relations. No claim that the abstract rank argument itself is new.

## 2. Positive theorem: bounded attachment width

For a finite directed nonnegative-capacity network with k terminals, delete S and find weakly connected components of the remaining graph (isolated vertices count). For each component C let A(C) subset S be the terminals adjacent in either direction. Let r=max |A(C)|, also counting the two endpoints of any direct terminal-terminal arc. Components touching zero or one terminal contribute zero to every terminal cut (assign the whole component the same side as its only terminal, or entirely outside if none). Their deletion is safe for terminal-cut observations and arbitrary further boundary-only gluing, not for internal/label readouts.

Group all remaining components having exactly the same attachment A, retaining their internal graphs disjoint. Direct terminal arcs can be included in their pair group. Conditional on a global boundary trace T, each component cut minimization is independent, so
F(T)=sum_{A} F_A(T intersect A).
For each group apply GDC's canonical minimum cut signature quotient on its a=|A| terminals. There are at most Q(a)=2^(2^a-2) quotient vertices; merge parallel arcs and remove loops. For a=2 an even smaller exact mimic consists of the two direct arcs with capacities F_A({u}), F_A({v}); zero capacities omitted. Therefore a global mimic exists with at most
k + sum_{a=2}^r binom(k,a)(Q(a)-a) vertices,
sum_{a=2}^r binom(k,a) Q(a)(Q(a)-1) arcs,
with the sharper pair-group bound of 2 arcs and zero hidden nodes. For fixed r, this is O(k^r) arcs, independent of original number of internal nodes or labels. r=0 or 1 (no direct terminal arcs) has zero profile. r=2 has at most k(k-1) arcs, no auxiliary vertices; the capacity of p->q is the sum of local cuts that place p on source side and q on sink side. Construction: identify components/attachment sets by linear graph scan; for each nontrivial A group compute 2^a-2 minimum cuts in the original group, obtain canonical minimum sides by residual reachability, contract equal signatures. Additional basic signature processing O(sum_A 2^a n_A + m_A), plus maxflow, storage, capacity bit lengths and output costs. Fixed r ensures polynomial size but does not itself bound runtime speedup versus direct repeated queries. Retain original graph and labels for lift/recovery and future changes in selection. Group widths computed on port residual graph after exact pair-label series reduction where applicable; zero/singleton modules may still matter to non-cut observers.

## 3. Matching exponent lower bound

For 2<=r<=k take one f_(p(E),E) for each E of size 2..r, choosing p({1,j})=1, and add the reverse-root type f_(j,{1,j}), j>=2. As in GDC, compare coefficients in the Boolean zeta basis 1[A subset T]: supports of size>=2 force the coefficients to vanish except root-paired differences, which are independent by singleton coefficients. The number of independent columns is
d(k,r)=sum_{a=2}^r binom(k,a)+k-1.
Use Section 1's tree copies for each multiplicity and the terminal load padding. Each nontrivial internal component attaches to exactly its E; direct pairs attach to two terminals. Thus r is at most the prescribed bound, and the graph still has pair supports, internal degree 3, capacity 2, internal forest and strict feasibility. Applying the finite-topology argument within the d-dimensional subspace gives some instance needing at least d(k,r) ordinary arcs. Explicitly, for each candidate m<d, finitely many arc-cut incidence matrices of width m describe all such profiles as a union of <=m-dimensional subspaces; the inverse images in the independent multiplicity coordinates contain at most (N+1)^m points each, and cannot cover the (N+1)^d integer grid for large N. For every fixed r>=2, worst-case arc count is Theta(k^r). At r=2, d(k,2)=binom(k,2)+k-1 (a lower bound, not the exact worst-case arc minimum), and for r=k it returns 2^k-2. The obstruction is the number of jointly attached terminals, not primitive support arity. This sharp exponent statement is scoped to ordinary directed arc mimics; symbolic or demand-only carriers are not ruled out.

## 4. Exact supplemental replay

Every rooted support (E,p) for k=2..8, |E|>=2, was realized by the binary-tree construction. All terminal traces and every nonempty internal cut checked with integer arithmetic; all internal degree/capacity conditions checked. The program enumerates the port-level pair-arc graph; the series reduction to the GDB label graph is proved above. Rank calculations modulo 1009 cover every (k,r), 2<=r<=k<=8; full column rank mod prime implies rational rank. Additional 120 deterministic small arbitrary nonnegative integer directed modules grouped by 2- or 3-terminal attachment, including disconnected components and terminal-terminal arcs, verify local quotient and global profile equality by full cut enumeration. This latter test is for general directed composition, not an assertion all random graphs are strict Hall residuals. Bounds are mathematical, not extrapolated from the finite checks. No actual timing or peak RSS comparison.

Executable JS (run with Node):
```js
function replay(){
  const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
  const assert=(ok,m)=>{if(!ok)throw Error(m)};
  function profile(k,n,edges){
    const f=[],w=[];
    for(let t=0;t<(1<<k);t++){
      let best=Infinity,meet=0;
      for(let h=0;h<(1<<(n-k));h++){
        const u=t|(h<<k);let cost=0;
        for(const [a,b,c] of edges)if((u>>a&1)&&!(u>>b&1))cost+=c;
        if(cost<best){best=cost;meet=u}else if(cost===best)meet&=u;
      }
      f.push(best);w.push(meet);
    }return {f,w};
  }
  function gadget(k,E,p){
    let n=k;const edges=[];
    const leaves=Array.from({length:k},(_,i)=>i).filter(i=>i!==p&&(E>>i&1));
    function branch(a,L){
      if(L.length===1){edges.push([a,L[0],1]);return}
      const v=n++;edges.push([a,v,1]);const mid=Math.floor(L.length/2);
      branch(v,L.slice(0,mid));branch(v,L.slice(mid));
    }
    branch(p,leaves);return {n,edges};
  }
  const stats={gadgetFamilies:[],totalGadgets:0,terminalTraceChecks:0,strictInteriorChecks:0,degreeChecks:0,compositionModels:0,compositionTraceChecks:0,quotientLocalTraceChecks:0,rank:[],mismatches:0};
  const prime=1009;
  function rank(A){
    A=A.map(row=>row.map(v=>(v+prime)%prime));let r=0;
    const inv=a=>{let x=1,b=a,e=prime-2;while(e){if(e&1)x=x*b%prime;b=b*b%prime;e>>=1}return x};
    for(let j=0;j<A[0].length;j++){
      let i=r;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;
      [A[r],A[i]]=[A[i],A[r]];const z=inv(A[r][j]);
      for(let q=j;q<A[r].length;q++)A[r][q]=A[r][q]*z%prime;
      for(let i=r+1;i<A.length;i++){const z=A[i][j];if(z)for(let q=j;q<A[r].length;q++)A[i][q]=(A[i][q]-z*A[r][q]%prime+prime)%prime}
      r++;
    }return r;
  }
  for(let k=2;k<=8;k++){
    let ng=0,nt=0,ni=0;
    for(let E=1;E<(1<<k);E++)if(pop(E)>=2)for(let p=0;p<k;p++)if(E>>p&1){
      const {n,edges}=gadget(k,E,p),{f}=profile(k,n,edges);
      const out=Array(n).fill(0),ind=Array(n).fill(0);for(const [a,b]of edges){out[a]++;ind[b]++}
      for(let v=k;v<n;v++){assert(out[v]===2&&ind[v]===1,"interior degree");stats.degreeChecks++}
      for(let T=0;T<(1<<k);T++){assert(f[T]===Number(Boolean(T>>p&1))-Number((E&T)===E),"gadget profile");nt++}
      for(let h=1;h<(1<<(n-k));h++){
        const U=h<<k;let c=0,m=0;
        for(let v=k;v<n;v++)if(U>>v&1)c+=out[v];
        for(const [a,b]of edges)if((U>>a&1)&&(U>>b&1))m++;
        assert(c-m>=1,"strict interior");ni++;
      }
      ng++;
    }
    stats.gadgetFamilies.push({k,gadgets:ng,traces:nt,internalCuts:ni});
    stats.totalGadgets+=ng;stats.terminalTraceChecks+=nt;stats.strictInteriorChecks+=ni;
    for(let r=2;r<=k;r++){
      const types=[];for(let E=1;E<(1<<k);E++)if(pop(E)>=2&&pop(E)<=r)types.push([E,E&-E]);
      for(let j=1;j<k;j++)types.push([1|(1<<j),1<<j]);
      const A=Array.from({length:(1<<k)-2},(_,i)=>types.map(([E,p])=>Number(Boolean((i+1)&p))-Number(((i+1)&E)===E)));
      const z=rank(A);assert(z===types.length,"rank");
      stats.rank.push({k,r,columns:types.length,rank:z});
    }
  }
  let seed=20261129;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>12)%n};
  function compress(k,n,edges){
    const {f,w}=profile(k,n,edges);
    if(k===2)return {n:2,edges:[[0,1,f[1]],[1,0,f[2]]].filter(e=>e[2])};
    const ids=[],sig=new Map();let q=0;
    for(let i=0;i<n;i++){const s=w.map(U=>U>>i&1).join("");if(!sig.has(s))sig.set(s,q++);ids[i]=sig.get(s)}
    const map=new Map();for(const [a,b,c] of edges)if(ids[a]!==ids[b]){const key=ids[a]+","+ids[b];map.set(key,(map.get(key)||0)+c)}
    return {n:q,edges:[...map].map(([s,c])=>[...s.split(",").map(Number),c])};
  }
  for(let i=0;i<120;i++){
    const k=4+(i%2),groups=new Map(),raw=[];let n=k;
    for(let j=0;j<3;j++){
      const a=2+rnd(2),S=[];while(S.length<a){const p=rnd(k);if(!S.includes(p))S.push(p)}S.sort((a,b)=>a-b);
      const h=1+rnd(2),key=S.join(","),g=groups.get(key)||{S,n:a,edges:[]};
      const original=S.concat(Array.from({length:h},()=>n++));
      const local=Array.from({length:a},(_,j)=>j).concat(Array.from({length:h},()=>g.n++));
      for(let u=0;u<a+h;u++)for(let v=0;v<a+h;v++)if(u!==v&&rnd(4)===0){
        const c=1+rnd(3);raw.push([original[u],original[v],c]);g.edges.push([local[u],local[v],c]);
      }groups.set(key,g);
    }
    const f=profile(k,n,raw).f,compact=[];let nq=k;
    for(const g of groups.values()){
      const a=g.S.length,q=compress(a,g.n,g.edges),f1=profile(a,g.n,g.edges).f,f2=profile(a,q.n,q.edges).f;
      for(let T=0;T<f1.length;T++){assert(f1[T]===f2[T],"local quotient");stats.quotientLocalTraceChecks++}
      const remap=g.S.concat(Array.from({length:q.n-a},()=>nq++));
      for(const [u,v,c]of q.edges)compact.push([remap[u],remap[v],c]);
    }
    const qf=profile(k,nq,compact).f;
    for(let T=0;T<f.length;T++){assert(f[T]===qf[T],"global composition");stats.compositionTraceChecks++}
    stats.compositionModels++;
  }
  return stats;
}
console.log(JSON.stringify(replay(),null,2));
```

Raw observed output:
```json
{
  "gadgetFamilies": [
    {
      "k": 2,
      "gadgets": 2,
      "traces": 8,
      "internalCuts": 0
    },
    {
      "k": 3,
      "gadgets": 9,
      "traces": 72,
      "internalCuts": 3
    },
    {
      "k": 4,
      "gadgets": 28,
      "traces": 448,
      "internalCuts": 24
    },
    {
      "k": 5,
      "gadgets": 75,
      "traces": 2400,
      "internalCuts": 125
    },
    {
      "k": 6,
      "gadgets": 186,
      "traces": 11904,
      "internalCuts": 540
    },
    {
      "k": 7,
      "gadgets": 441,
      "traces": 56448,
      "internalCuts": 2107
    },
    {
      "k": 8,
      "gadgets": 1016,
      "traces": 260096,
      "internalCuts": 7728
    }
  ],
  "totalGadgets": 1757,
  "terminalTraceChecks": 331376,
  "strictInteriorChecks": 10527,
  "degreeChecks": 3873,
  "compositionModels": 120,
  "compositionTraceChecks": 2880,
  "quotientLocalTraceChecks": 2068,
  "rank": [
    {
      "k": 2,
      "r": 2,
      "columns": 2,
      "rank": 2
    },
    {
      "k": 3,
      "r": 2,
      "columns": 5,
      "rank": 5
    },
    {
      "k": 3,
      "r": 3,
      "columns": 6,
      "rank": 6
    },
    {
      "k": 4,
      "r": 2,
      "columns": 9,
      "rank": 9
    },
    {
      "k": 4,
      "r": 3,
      "columns": 13,
      "rank": 13
    },
    {
      "k": 4,
      "r": 4,
      "columns": 14,
      "rank": 14
    },
    {
      "k": 5,
      "r": 2,
      "columns": 14,
      "rank": 14
    },
    {
      "k": 5,
      "r": 3,
      "columns": 24,
      "rank": 24
    },
    {
      "k": 5,
      "r": 4,
      "columns": 29,
      "rank": 29
    },
    {
      "k": 5,
      "r": 5,
      "columns": 30,
      "rank": 30
    },
    {
      "k": 6,
      "r": 2,
      "columns": 20,
      "rank": 20
    },
    {
      "k": 6,
      "r": 3,
      "columns": 40,
      "rank": 40
    },
    {
      "k": 6,
      "r": 4,
      "columns": 55,
      "rank": 55
    },
    {
      "k": 6,
      "r": 5,
      "columns": 61,
      "rank": 61
    },
    {
      "k": 6,
      "r": 6,
      "columns": 62,
      "rank": 62
    },
    {
      "k": 7,
      "r": 2,
      "columns": 27,
      "rank": 27
    },
    {
      "k": 7,
      "r": 3,
      "columns": 62,
      "rank": 62
    },
    {
      "k": 7,
      "r": 4,
      "columns": 97,
      "rank": 97
    },
    {
      "k": 7,
      "r": 5,
      "columns": 118,
      "rank": 118
    },
    {
      "k": 7,
      "r": 6,
      "columns": 125,
      "rank": 125
    },
    {
      "k": 7,
      "r": 7,
      "columns": 126,
      "rank": 126
    },
    {
      "k": 8,
      "r": 2,
      "columns": 35,
      "rank": 35
    },
    {
      "k": 8,
      "r": 3,
      "columns": 91,
      "rank": 91
    },
    {
      "k": 8,
      "r": 4,
      "columns": 161,
      "rank": 161
    },
    {
      "k": 8,
      "r": 5,
      "columns": 217,
      "rank": 217
    },
    {
      "k": 8,
      "r": 6,
      "columns": 245,
      "rank": 245
    },
    {
      "k": 8,
      "r": 7,
      "columns": 253,
      "rank": 253
    },
    {
      "k": 8,
      "r": 8,
      "columns": 254,
      "rank": 254
    }
  ],
  "mismatches": 0
}
```

## 5. Control and next

Canonical topic read r4-20261129-0826-ec49as-topic-read SUCCEEDED at 9ac29220228b2492d2609fcd19c9efc05403800f, NO_CANONICAL_PUBLICATION_DIRECTORY; native owner projection not evaluated. em_status returned connected authenticated transport, no research execution authority; private lane session unconfirmed. No shared CLAIM, new identity, formal Result, or schedule change. Global entry blobs matched immutable main@1d048d024f26d11540787b0a0944c45a463dc958; P000 global V4 projection matched canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source V5, ACTIVE worldview, joint and heartbeat companions, residual and portable rules read. Activity association and canonical integration pending.

Next: apply attachment-width extraction to the frozen GCZ/GDB separator inputs when their generator is available, measuring actual component width distribution and costs. Investigate whether a small *full graph* treewidth (including terminal incidence) permits a sharper bound; forest-after-terminal-deletion does not settle it. For large attachment groups develop exact adaptive violated-cut separation or certified bounded-error observers with exact feasibility. Keep original labels for witness lifting. GDB fixed-flow executor and GCY prefix/suffix implementation remain pending.