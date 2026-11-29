# EC49GDE — Full-treewidth terminal-cut skeleton and exact min-sum interface

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_SUPPLEMENTAL_REPLAY / NOT_REVIEWED. Independent informed portable auxiliary discrete Hall research. Predecessor: f4ac834ce642d7c2e813d492ebfdd290ec908426:research_notes/portable_direct/EC49GDD_PAIR_SUPPORT_FOREST_AND_ATTACHMENT_WIDTH.md (actual immutable read). No native physical attribution. Original BRC16943 archive bytes remain unverified/unrecovered; frozen 350-model experiments and their inputs not changed or rerun. Inherited historical 25<=M14<=27, next physical structure 2046, neither independently revalidated here.

## 1. The new scope: full graph treewidth
Let G be a finite directed graph, with nonnegative integer capacities, k>=2 distinct terminals S, and a given tree decomposition (T,B) of its underlying undirected graph of width w>=1. All vertices, including terminals, are included. For T0 subset S define F(T0)=min cut capacity over U intersect S=T0. This is the GDC/GDD terminal observation. Parallel arcs are allowed. A tree decomposition covers all vertices and arc endpoints, and the bags containing a vertex form a connected subtree. Contract any tree edge with one bag included in the other, retaining the larger bag and reattaching neighbors; the decomposition axioms survive. Thus assume adjacent bag intersections have at most w vertices (one-bag case also allowed).

Choose one containing bag for each terminal. Mark the q<=k distinct chosen bags. Let H be the minimum subtree spanning marks; for q=1 let H be that bag. Call a bag special if marked or of degree >=3 in H. Put s=number special bags. For q>=2 all leaves of H are marked and at most q-2 branching vertices are unmarked, by sum(deg-2)=-2 in a tree. Thus s<=2q-2; for q=1, s=1.

Delete special bags from the decomposition tree. Each component has one or two special neighbors: branches off H have one, and a maximal open path between successive special bags of H with its hanging subtrees has two. Merge every one-neighbor component into its adjacent special bag piece. Keep the two-neighbor components as path pieces. Directly adjacent special bags require no path piece. Contracting each open path yields a tree on the s special bags; there are at most s-1 path pieces and <=2s-1 total pieces, i.e. <=4k-5 for k>=2. Assign each original arc to exactly one containing bag. A piece contains its bags' vertices and its assigned arcs; no capacity is counted twice.

For each special piece keep its special bag as interface (size <=w+1). For each path piece keep the union of the two edge adhesions (bag intersections across the two edges leaving the piece) as interface (size <=2w). By the running-intersection property any vertex shared between pieces occurs on all bags between those occurrences, so it is contained in both corresponding interfaces. The same argument includes each terminal that appears in a piece other than its chosen marked bag. Hence there is no terminal hidden in a piece, and all omitted interior vertices are private to it. The claim holds also for empty adhesions and disconnected graphs. This directly refines GDD: attached interior components may touch arbitrarily many terminals globally, yet the decomposition exposes smaller interfaces.

## 2. Exact cut factor theorem and algorithm
For each piece C, with interface I_C, define f_C(A)=min capacity of its assigned-arc cut over local vertex sets with trace A on I_C. Let K be the union of all special bags (all path interfaces are contained in K). Then
F(T0)=min_{Y subset K: Y intersect S=T0} sum_C f_C(Y intersect I_C).
Proof: restricting any global cut gives the RHS as a lower bound. Conversely for a chosen Y use minimizing cuts in each piece; they agree on every shared vertex, so glue into one global cut with exactly the sum cost. This is exact for all terminal traces, all future finite gluing operations through S and all capacity/deficit queries determined by these cuts (GDB/GDC), since for each fixed boundary trace the external cut term is unchanged. Store the original graph/labels and local lift witnesses for label recovery or changes to selected labels; this factorization is not a claim about observers of hidden nodes or internal mutations.

There are <=(4k-5) 2^(2w) scalar table entries, since w+1<=2w. For a given T0, run min-sum on the skeleton tree of special bags, each state a bit assignment to its whole bag respecting prescribed terminal bits. A special piece contributes f_C of that state. Each tree edge contributes the path piece table on the union of the two adhesion traces (or zero if no path piece), and incompatible shared bag bits are disallowed. Connected bag occurrence ensures these local equalities identify a single bit for every vertex of K. Induction on subtrees gives exact optimum by minimizing over each child state. O(k 2^(2(w+1)) poly(w)) arithmetic operations per query by direct pair-of-states comparisons; stored interface tables use O(k 4^w) scalar entries plus bag/adhesion labels and capacity bits. Local tables can be built via the original piece's width-w decomposition, enforcing fixed interface assignments as unary constraints. For each interface assignment, assign arc cut costs once to a containing bag, then bottom-up minimize over child assignments agreeing on adhesion, using a table indexed by adhesion to avoid pairwise scans. This costs O((m_C+t_C)2^(w+1) poly(w)) arithmetic operations (t_C bags, m_C assigned arcs), so all piece tables together cost O((m+t) 2^(3w+1) poly(w)), assuming a supplied reduced decomposition and edge-to-bag assignment; decomposition finding, reading, bit lengths and constructing assignments are separate costs. The replay below uses independent exhaustive cut enumeration to construct tables, not this faster preprocessing algorithm.

## 3. Ordinary directed network version
Apply GDC's exact minimum-cut source-side signature contraction separately to each piece, with its interface treated as terminals. For a>=2 interface vertices, Q(a)=2^(2^a-2) bounds quotient vertices: all nontrivial traces select their inclusion-minimal minimizing cut; identical membership signatures can be contracted, preserving a minimizing witness for each trace while only restricting the original feasible cuts. Distinct interface vertices have distinct signatures. For a<=1 the cut function is identically zero, and no arcs are needed (retain interface vertices). For a=2 replace by two directed arcs of capacities f({u}),f({v}). Gluing quotients on shared interface vertices preserves the factor formula, including arbitrary future boundary-only gluing. Thus an ordinary directed cut mimic has at most
  (4k-5) Q(2w)(Q(2w)-1)
arcs and <=(4k-5)Q(2w) vertices (loose bound includes retained interface vertices; Q(2w)>=2). For fixed full-treewidth w this is O_w(k), unlike GDD's Theta(k^r) bound when only attachment width r is bounded. It is a size theorem, not a universal timing improvement. Integer capacities remain integer by summing arcs; quotient arc capacity bit length is bounded by that of total original capacity. Table-only representation has far smaller dependence on w than this elementary ordinary-network size bound. One can compute inclusion-minimal local cut sides via tie-breaking on number of source vertices in the decomposition DP (count each vertex once at one designated bag): intersection closure of optimal cuts gives the unique minimum-cardinality optimum. Exact local lift can also be obtained by re-solving the original piece at its trace.

## 4. Width-one direct bound and linear lower bound
For an underlying forest, discard components containing no terminal or one terminal (zero profile, retain the sole terminal as isolated), and iteratively delete nonterminal leaves; assigning a removed leaf the same side as its neighbor costs zero. Suppress any nonterminal degree-two path with endpoints a,b. Its two effective directed capacities are independently the minimum capacities along the path in the corresponding direction (missing orientation=0, sum parallel arcs first). Proof: same-side endpoints can put every path vertex on that side; opposite endpoints must cross at least one directed arc in the requisite direction, and one cut at the minimum edge achieves equality. Hence a reduced tree with t>=2 terminals has at most t-2 nonterminal branch vertices and 2t-3 undirected edges. Across a forest with k>=2, at most 4k-6 directed arcs suffice. This works for the GDD single tree gadget even with unbounded terminal attachment.

Linear lower bound for width one (hence any w>=1): take a fixed undirected tree on k terminals, both orientations of every edge, independent integer capacities. Its 2(k-1) arc cut profiles x_u(1-x_v) are linearly independent: degree-two Boolean coefficients force opposite arc coefficients to sum to zero; degree-one coefficients then give a divergence-free antisymmetric flow on a tree, hence zero by leaf removal. The GDC finite topology dimension/counting argument implies some integer capacity choice requires >=2(k-1) ordinary arcs in any exact mimic, even arbitrary hidden vertices and real capacities: finitely many cut incidence matrices with m<2(k-1) arcs, each of rank <=m, cannot cover the integer grid of independent capacities. The positive integer grid suffices. Realize capacities as multiplicities of two-port Hall labels assigned to the source, terminal capacity=assigned load+1. Every nonempty port set has at least one slack by assignment; no internal ports. Thus the restricted strict Hall model also attains Omega(k). Fixed full treewidth worst-case ordinary mimic size is Theta_w(k). GDD's exponential construction only bounds the forest after removing terminals, not full treewidth. Together these resolve the predecessor's full-treewidth question at fixed w, not the optimal dependence on w.

## 5. Relation to literature and evidence
The standard mimicking-network idea and bounded-treewidth results already appear in Khan, Raghavendra, Tetali, Vegh, “On Mimicking Networks Representing Minimum Terminal Cuts” (2012), https://arxiv.org/abs/1207.6371 (abstract checked: undirected graph setting, improved tree/bounded-treewidth constructions). Krauthgamer and Rika, “Mimicking Networks and Succinct Representations of Terminal Cuts” (SODA 2013), https://doi.org/10.1137/1.9781611973105.128, is further general background. No claim that the general bounded-width insight is novel in the literature. Here the explicit directed proof, min-sum interface and Hall load/deficit composition connect GDD's negative result to a positive full-width condition. For native use BRC/X6 correspondence and original archive still needed; this is a combinatorial auxiliary observation theorem. No BRC physical arithmetic substituted.

Supplemental replay: 80 small deterministic graphs for each width 1,2,3, seed 20261129. Each bag introduces one vertex (initial w+1 vertices), shares exactly w with its parent, random directed arcs assigned to containing bags. Random terminals k=2..5, n=8..12. All terminal traces tested against independent exhaustive global cut enumeration, both skeleton DP and ordinary local quotients. All local quotients checked separately. The binary tree gadget and outward star are additional finite sanity checks. Integer capacities, all arithmetic exact within JS safe integer bounds. Counts are operation/size observations, not elapsed time or peak RSS. For random graphs no assertion of native physical correspondence or of all being Hall residuals. The theoretical proof is not extrapolated from this sample.

Executable JavaScript (Node):
```js
function replay(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let seed=20261129; const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>10)%n};
 const uniq=a=>[...new Set(a)].sort((a,b)=>a-b), mask=a=>a.reduce((s,v)=>s|(1<<v),0);
 const inter=(a,b)=>a.filter(v=>b.includes(v));
 const submasks=m=>{let a=[];for(let s=m;;s=(s-1)&m){a.push(s);if(!s)return a}};
 function profile(V,S,edges){
   const out=new Map(),hidden=mask(V)&~mask(S),hs=submasks(hidden);
   for(const t of submasks(mask(S))){
     let val=Infinity,meet=0;
     for(const h of hs){const u=t|h;let c=0;for(const [a,b,z] of edges)if((u>>a&1)&&!(u>>b&1))c+=z;
       if(c<val){val=c;meet=u}else if(c===val)meet&=u;
     }
     out.set(t,[val,meet]);
   }
   return out;
 }
 function quotient(V,S,E,F){
   if(S.length<2)return [];
   if(S.length===2){let [a,b]=S;return [[a,b,F.get(1<<a)[0]],[b,a,F.get(1<<b)[0]]].filter(x=>x[2]);}
   const keys=new Map(),map=new Map(),ordered=S.concat(V.filter(v=>!S.includes(v)));
   for(const v of ordered){const key=[...F.values()].map(x=>x[1]>>v&1).join("");if(!keys.has(key))keys.set(key,v);map.set(v,keys.get(key));}
   const agg=new Map();
   for(const [a,b,c] of E){let u=map.get(a),v=map.get(b);if(u!==v){let key=u+","+v;agg.set(key,(agg.get(key)||0)+c)}}
   return [...agg].map(([s,c])=>[...s.split(",").map(Number),c]);
 }
 const stats={models:0,terminalTraceChecks:0,factorDpChecks:0,quotientChecks:0,localTraceChecks:0,localPieces:0,originalVertices:0,quotientVertices:0,originalArcs:0,quotientArcs:0,tableEntries:0,maxInterfaceByWidth:{},specialBagBoundChecks:0,adhesionBoundChecks:0,byWidth:{}};
 for(let w=1;w<=3;w++){
   let row={models:0,traces:0,originalVertices:0,quotientVertices:0,originalArcs:0,quotientArcs:0,maxInterface:0};
   for(let it=0;it<80;it++){
     // Full bags: start with w+1 vertices, introduce one fresh vertex per later bag;
     // keep exactly w vertices from parent, hence every tree edge has adhesion w.
     const n=8+rnd(5),B=[Array.from({length:w+1},(_,i)=>i)],adj=[[]],BE=[[]],home=Array(n).fill(0);
     for(let v=w+1;v<n;v++){
       const p=rnd(B.length),a=B[p].slice(),drop=rnd(a.length);a.splice(drop,1);a.push(v);
       const z=B.length;B.push(a);adj.push([p]);adj[p].push(z);BE.push([]);home[v]=z;
     }
     for(let i=0;i<B.length;i++)for(const a of B[i])for(const b of B[i])if(a!==b&&rnd(3)===0)BE[i].push([a,b,1+rnd(7)]);
     const E=BE.flat(),k=2+rnd(Math.min(5,n)-1),S=[];while(S.length<k){const v=rnd(n);if(!S.includes(v))S.push(v)}S.sort((a,b)=>a-b);
     const marked=new Set(S.map(v=>home[v])),alive=new Set(B.map((_,i)=>i));
     let changed=true;while(changed){changed=false;for(const u of [...alive])if(!marked.has(u)&&adj[u].filter(v=>alive.has(v)).length<=1){alive.delete(u);changed=true}}
     const special=[...alive].filter(u=>marked.has(u)||adj[u].filter(v=>alive.has(v)).length>=3),sp=new Set(special);
     assert(special.length<=Math.max(1,2*marked.size-2),"special bound");stats.specialBagBoundChecks++;
     const groups=special.map(u=>({bags:[u],ends:[u],S:B[u].slice()})),idx=new Map(special.map((u,i)=>[u,i]));
     const seen=new Set(special),links=[];
     for(const u of special)for(const v of adj[u])if(sp.has(v)&&u<v)links.push([u,v,null]);
     for(let u=0;u<B.length;u++)if(!seen.has(u)){
       const stack=[u],part=[],boundary=[];seen.add(u);
       while(stack.length){const a=stack.pop();part.push(a);for(const v of adj[a]){
         if(sp.has(v))boundary.push([a,v]);else if(!seen.has(v)){seen.add(v);stack.push(v)}
       }}
       const ends=uniq(boundary.map(x=>x[1]));assert(ends.length===1||ends.length===2,"component attachments");
       if(ends.length===1)groups[idx.get(ends[0])].bags.push(...part);
       else {const I=uniq(boundary.flatMap(([a,b])=>inter(B[a],B[b])));assert(I.length<=2*w,"adhesion bound");stats.adhesionBoundChecks++;
         const g={bags:part,ends,S:I};groups.push(g);links.push([ends[0],ends[1],g]);}
     }
     assert(groups.length<=2*special.length-1,"piece bound");assert(links.length===special.length-1,"skeleton tree");
     let QE=[],QV=S.slice();
     for(const g of groups){
       g.V=uniq(g.bags.flatMap(i=>B[i]));g.E=g.bags.flatMap(i=>BE[i]);g.F=profile(g.V,g.S,g.E);
       for(const v of g.V){const shared=groups.some(h=>h!==g&&h.bags.some(i=>B[i].includes(v)));if(shared||S.includes(v))assert(g.S.includes(v),"lost interface vertex")}
       const q=quotient(g.V,g.S,g.E,g.F),qv=uniq(g.S.concat(q.flatMap(e=>e.slice(0,2)))),qf=profile(qv,g.S,q);
       for(const [t,[c]] of g.F){assert(qf.get(t)[0]===c,"local quotient");stats.localTraceChecks++}
       QE.push(...q);QV.push(...qv);stats.localPieces++;stats.tableEntries+=g.F.size;row.maxInterface=Math.max(row.maxInterface,g.S.length);
     }
     QV=uniq(QV);
     const F=profile(Array.from({length:n},(_,i)=>i),S,E),Q=profile(QV,S,QE);
     const tree=new Map(special.map(u=>[u,[]]));for(const [a,b,g]of links){tree.get(a).push([b,g]);tree.get(b).push([a,g])}
     const sm=mask(S);
     function solve(t){
       function walk(u,p){
         const G=groups[idx.get(u)],bm=mask(B[u]),D=new Map();
         for(const [s,[c]]of G.F)if((s&sm)===(t&bm&sm))D.set(s,c);
         for(const [v,g]of tree.get(u))if(v!==p){
           const R=walk(v,u),overlap=mask(inter(B[u],B[v])),gm=g?mask(g.S):0;
           for(const [s,c]of D){let z=Infinity;for(const [r,d]of R)if((s&overlap)===(r&overlap)){
             const h=g?g.F.get((s|r)&gm)[0]:0;z=Math.min(z,d+h);
           }D.set(s,c+z)}
         }
         return D;
       }
       return Math.min(...walk(special[0],-1).values());
     }
     for(const [t,[c]] of F){assert(Q.get(t)[0]===c,"global quotient");assert(solve(t)===c,"factor DP");stats.terminalTraceChecks++;stats.factorDpChecks++;stats.quotientChecks++;row.traces++}
     stats.models++;row.models++;stats.originalVertices+=n;row.originalVertices+=n;stats.quotientVertices+=QV.length;row.quotientVertices+=QV.length;stats.originalArcs+=E.length;row.originalArcs+=E.length;stats.quotientArcs+=QE.length;row.quotientArcs+=QE.length;
   }stats.byWidth[w]=row;stats.maxInterfaceByWidth[w]=row.maxInterface;
 }
 // Full-tree-width-one, unbounded attachment example: one saturated internal
 // star center with k terminal leaves, unit arcs outward; every cut has a closed-form optimum.
 stats.starChecks=0;
 for(let k=2;k<=10;k++){let V=Array.from({length:k+1},(_,i)=>i),S=V.slice(0,k),E=S.map(v=>[k,v,1]);let F=profile(V,S,E);for(const [t,[c]]of F){assert(c===0,"outward-only star profile");stats.starChecks++}}
 // Nontrivial GDD binary tree with one ingress and k-1 terminal leaves, verify
 // exact high-order interaction on an underlying tree.
 stats.binaryTreeChecks=0;
 for(let k=2;k<=10;k++){let n=k,E=[],S=Array.from({length:k},(_,i)=>i);function branch(p,L){if(L.length===1){E.push([p,L[0],1]);return}let v=n++,m=Math.floor(L.length/2);E.push([p,v,1]);branch(v,L.slice(0,m));branch(v,L.slice(m))}
 branch(0,S.slice(1));for(const [t,[c]]of profile(Array.from({length:n},(_,i)=>i),S,E)){assert(c===Number(Boolean(t&1))-Number(t===mask(S)),"tree joint");stats.binaryTreeChecks++}}
 stats.mismatches=0;return stats;
}
console.log(JSON.stringify(replay(),null,2));
```

Observed output (actual execution in this turn):
```json
{
  "models": 240,
  "terminalTraceChecks": 3612,
  "factorDpChecks": 3612,
  "quotientChecks": 3612,
  "localTraceChecks": 8420,
  "localPieces": 973,
  "originalVertices": 2376,
  "quotientVertices": 1643,
  "originalArcs": 3973,
  "quotientArcs": 2855,
  "tableEntries": 8420,
  "maxInterfaceByWidth": {
    "1": 2,
    "2": 4,
    "3": 5
  },
  "specialBagBoundChecks": 240,
  "adhesionBoundChecks": 179,
  "byWidth": {
    "1": {
      "models": 80,
      "traces": 1208,
      "originalVertices": 801,
      "quotientVertices": 427,
      "originalArcs": 470,
      "quotientArcs": 210,
      "maxInterface": 2
    },
    "2": {
      "models": 80,
      "traces": 1204,
      "originalVertices": 789,
      "quotientVertices": 562,
      "originalArcs": 1310,
      "quotientArcs": 926,
      "maxInterface": 4
    },
    "3": {
      "models": 80,
      "traces": 1200,
      "originalVertices": 786,
      "quotientVertices": 654,
      "originalArcs": 2193,
      "quotientArcs": 1719,
      "maxInterface": 5
    }
  },
  "starChecks": 2044,
  "binaryTreeChecks": 2044,
  "mismatches": 0
}
```

## 6. Control / continuation
Native topic receipt r4-20261129-0933-ec49as-topic-read SUCCEEDED at f9793a7974c18b37d84f2250547682d37f4f800e, NO_CANONICAL_PUBLICATION_DIRECTORY, native owner projection not evaluated. Authenticated gateway transport verified, private lane session/Researcher-ID unconfirmed; no claim, identity replacement, formal Result or schedule change. Global entry blobs matched immutable main@61df19f206cd271c31815378406a46dd86b78631. Read global V4, Source V5, worldview, joint/heartbeat/residual companions and portable/current normative protocol. Activity and canonical integration pending. Next: apply this skeleton extractor to actual frozen GCZ/GDB separator generator and measure width/attachment distribution and local table versus residual maxflow end-to-end; bound dependence on w, and explore demand-only local states where interfaces are too wide. Preserve BRC16943 input gap.
