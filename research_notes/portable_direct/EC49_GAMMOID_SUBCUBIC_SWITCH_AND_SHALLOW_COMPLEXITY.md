# EC49 — Degree-reduction switches and shallow bounded-outdegree gammoid complexity

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External unit-arc directed-cut observer; no native transfer or BRC execution. Informed unshared portable TASK research; researcher identity unconfirmed, no CLAIM. Current normative GK main c9cc29c813f9bf3b64265e5c94663787b7338164 and EM main eb4b53ef46561a002dedf4e1500cdcb1763d5e02; protocol blob 2d02155f580b582c0f900ae2be45ed14c22fe41d. Both global entries checked at the immutable snapshot, P000 V4 projection blob checked against canonical V4, Source V5, heartbeat, joint-relation, residual-fidelity and ACTIVE worldview read. BRC policy considered; direct exact graph argument for this external problem. Predecessor: 46929978e8a3ca6ba41e584d38063815dc9d63b3:research_notes/portable_direct/EC49_GAMMOID_IMPORTANT_SEPARATOR_LOCALITY.md (blob 105740019cc9fa40c59edfc665de60e5dec16cb2), and integer incidence hardness ed7c0534d5d36865a86be30f6263562419a0c675:research_notes/portable_direct/EC49_INTEGER_UNIT_STAR_HARDNESS_AND_TRANSVERSAL_CLASSIFICATION.md (blob 2d03742a41d76b0e8f9c4c12f38de42875b5e9c5). Frozen historical seed 20261128, 350 models, 1002 positions and trajectories; BRC 25<=M14<=27, next physical 2046; no rerun or repin. Exact topic request r4-20261201-1329-ec49-exact SUCCEEDED at 2026-12-01T05:30:24.623387Z, NO_CANONICAL_PUBLICATION_DIRECTORY at EM main eb4b53ef46561a002dedf4e1500cdcb1763d5e02. LEASED inventory r4-20261201-1329-ec49-leased was RUNNING at last check before proof; reconcile original read separately. No identity borrowed and no shared state changed.

## 1. Problem

Use the predecessor's unit-arc directed network D, terminal sources P having one outgoing ingress and no incoming arcs, and sink y with no outgoing arcs. rho(S) is the maximum number of edge-disjoint paths from distinct sources in S to y, equivalently minimum S-y edge separator cardinality. This is a gammoid rank function. For a unit-star reference, after zero-language/singleton pretests, fidelity at radius r>=1 iff no dependent set of size <=r+1 (equivalently no circuit of that size). We preserve every rho(S), not merely one cut value. Terminal y is exempt from degree bounds; a literal sink of bounded indegree would bound the entire rank and yield a different problem. Loops can be pretested or handled by singleton witnesses.

## 2. Theorem A: polynomial subcubic degree reduction preserving all ranks

For every explicit unit-arc D, there is a unit-arc simple directed graph D' with the same P,y, each other vertex of indegree<=2, outdegree<=2 and total degree<=3, with rho'(S)=rho(S) for EVERY S subset P. Acyclicity is preserved if D is acyclic. Parallel arcs become distinct via their own ports. Self-loops may be discarded. Size O(|V|+|E|+sum_v indeg(v)*outdeg(v)), polynomial in explicit unit-arc size.

Proof. For each nonterminal vertex v replace it by one input port I_a per incoming unit arc a, one output port O_b per outgoing unit arc b. Reattach each original arc to its respective ports; terminals retain their own endpoints. For each a create a private directed binary splitter rooted at I_a with one leaf per outgoing b. For each b create a private reversed binary merger rooted at O_b with one leaf per incoming a. Connect the splitter leaf labeled (a,b) to the corresponding merger leaf by one unit arc. All trees are disjoint except their declared roots; zero-degree sides have no transitions. A tree with one leaf may have root equal to leaf. A tree of m leaves has 2m-1 vertices, so the stated size bound and degree bounds follow by counting. The original unit arcs remain distinguishable. No gadget can be traversed from an output port back to an input port internally, hence acyclicity is preserved.

Each edge-disjoint path family in D pairs the incoming and outgoing arc at every intermediate visit. At most one path uses any fixed incoming arc and any fixed outgoing arc. Route the pairs through their private splitter and merger and the unique connecting arc. Thus there is no extra conflict in D', even when several paths use one original vertex. Conversely contract each gadget traversal to an original vertex visit. The resulting directed walks use disjoint original arc identities. Delete any cycles within each walk to obtain edge-disjoint source-sink paths. This proves both inequalities for every S, including the empty set. The argument also works for arbitrary fixed terminal sides with terminal super-source/super-sink arcs, provided all terminal vertices remain distinct and are exempt from the degree bound. Integer capacities may first be truncated at p=|P| and expanded to unit parallel arcs in the rank setting, preserving rank because at most p paths matter. This is a representation transform, not a hidden-state deletion certificate.

Corollary: the unrestricted unit-star integer fidelity and its all-low-layers-faithful high-layer failure promise reduce to the corresponding subcubic-hidden-network problems. In particular bounded indegree/outdegree or bounded total hidden degree alone does not yield FPT(r), unless FPT=W[1]. The predecessor's W[1]-hardness and ETH lower bound f(r)L^{o(sqrt(r))} survive, since the expansion is polynomial. This complements (does not contradict) the predecessor's FPT(r,f) using reachability frequency.

## 3. Theorem B: exact W[1] membership for bounded source-reachable arc count

Let q=max_{a in P} |E_a|, where E_a is the set of original arc identities whose tails are reachable from a (without deleting arcs). Failure (small circuit) belongs to W[1] parameterized by (r,q). The same membership holds on the promised class q<=g(r) for any fixed computable bound g, parameter r alone. This is a finite explicit reduction, not an assumption that a union of important separators suffices.

For a given t from 2 through min(p,r+1), enumerate for each source a every subset Y of E_a of size at most t-1 that separates a from y, by an exact reachability test. Empty separator allowed (loop case may instead be detected first). The enumeration costs <=2^q poly(L). A set S of t sources is dependent iff one can choose such a Y_a for each a in S with |union_a Y_a|<=t-1. Forward: a common minimum S-y cut X of size <=t-1 exists; X intersect E_a still separates a because each a-y path uses only E_a. Reverse: the union is a common separator. No claim that separately chosen important separators retain the common budget.

To implement the bounded union condition, assign each Y injectively to labels {1,...,t-1}. Construct t color classes, each consisting of copies of all triples (a,Y,injective label assignment). Join different colors iff a differs and every shared label names the same actual arc. No same-color edge. A multicolored clique gives distinct sources and a well-defined partial function from labels to arc identities, so the union has size <=t-1. Conversely a common cut can be labeled injectively once and its restrictions produce the clique. Distinct labels need not be constrained to different arcs across different sources: this only lowers the union count. Candidate generation costs <=p*2^q*(r+1)^r times a polynomial; pairwise adjacency has polynomial bit cost. To combine t choices into one ordinary clique instance, pad each t-partite component with r+1-t private universal mutually adjacent vertices and keep components disjoint, target size r+1. Handle loops and r=0 directly. This is an FPT reduction to Clique. For the promised high-layer failure problem, use t=r+1 only, since lower layers have no circuits. When every source reaches a DAG of outdegree<=Delta and longest source path<=ell, q<=sum_{i=1}^ell Delta^i (arc identities counted; Delta>=1), so membership also holds for parameters (r,Delta,ell). This result does not imply W[1] membership of arbitrary gammoid girth.

## 4. Theorem C: co-W[1]-complete even for outdegree two, logarithmic depth and O(sqrt(r)) reachable arcs

Use the previous integer common-resource reduction from even k>=4 Clique. M=k(k-1)/2, r=M-1, d=(k-2)/2, common resource z also capacity d. Each graph edge e={u,v} is a source port with three resources u,v,z. Expand each resource into d distinct unit slots; each slot has one unit arc to y. Give each source a private unit ingress and a balanced binary splitter whose m=3d leaves connect individually to its eligible slots. Every edge is unit; all arcs point forward. Each source can send one unit to exactly one eligible slot, so maximum edge-disjoint path count is exactly the original capacitated incidence matching rank (equivalently min_{T subset S} |S minus T|+d(|N_G(T)|+1) for nonempty T, with T empty cost |S|). This equality follows by the matching-to-path and path-to-matching maps, not by approximating capacities.

Every vertex has outdegree<=2, including y (outdegree 0). Longest source-sink path <=ceil(log2(3d))+3. Each source can reach only its ingress, its 2m-2 private tree arcs, its m leaf-to-slot arcs and its m slot-to-y arcs, hence q<=4m-1=12d-1<=12 sqrt(r+1). No other source becomes reachable. This is a polynomial-size construction; if both indegree and outdegree are desired bounded, replace each slot's incoming connectors by a private reversed binary merge tree, with all paths still competing for the single slot-to-y arc. This second variant preserves the rank and gives total degree<=3 away from y, but its depth and q can grow with input size, so we do not assert the simultaneous shallow q bound for that variant.

Previous density argument: for nonempty T of t<=M edge ports, v=|N_G(T)|, cost d(v+1). If v<k then t<=v(v-1)/2<=dv<d(v+1); if v=k then cost M-1 and t>cost iff t=M, forcing k-Clique; if v>k then cost>=M. Thus all low layers |S|<=r are exactly faithful, and a high-layer error occurs iff the input has a k-Clique. For larger S in a no-instance, use rank monotonicity and any M-subset. Even k restriction is achieved by adding a universal vertex for odd k. This yields W[1]-hardness of failure even under the stated shallow and q bounds. By Theorem B, on the outdegree-two shallow class with q<=12 sqrt(r+1), failure is W[1]-complete, fidelity co-W[1]-complete; the promised high-layer search is W[1]-complete as a promise decision. The complexity classifications concern these explicit restricted classes, not every arbitrary gammoid. ETH still excludes f(r)L^{o(sqrt(r))} (r=Theta(k^2)), using the standard Clique bound (Chen, Huang, Kanj, Xia, JCSS 2006, DOI 10.1016/j.jcss.2006.04.007; Marx, Can You Beat Treewidth?, Theory of Computing 2010, https://toc.cs.uchicago.edu/articles/v006a005/). For multicolored Clique W[1] completeness see e.g. https://link.springer.com/article/10.1007/s00224-022-10073-0, Theorem 1. The new reductions above are proved here, not asserted from those references.

## 5. Scope, finite validation, and continuation

Exact unit-arc augmenting paths were used for all checks. 120 seeded directed small multigraphs (possibly cyclic and with loops in the matroid sense) compare all source subsets between original and switch-expanded graph. Independently enumerate local reachable-arc separators and check bounded union witnesses against original ranks. Slot variants are tested on every graph on 1..4 vertices, 12 seeded graphs on 5 vertices, and complete and one-edge-deleted six-vertex graphs at k=6 (98 selected masks each, not exhaustive for six vertices). For the slot tests, compute the incidence formula independently by enumerating all subsets of each tested S and compare both split and split/merge maximum flows. Degree and q bounds are checked. This is finite supplementary evidence, not a production algorithm benchmark or an independent scientific review. The code below reproduces the output exactly; no packages.

Actual output:
```json
{
  "random_models": 120,
  "random_port_states": 1960,
  "switch_rank_checks": 1960,
  "local_separator_lists": 442,
  "local_separator_candidates": 953,
  "union_certificate_checks": 1840,
  "clique_models": 89,
  "clique_states": 2304,
  "split_rank_checks": 2304,
  "merge_rank_checks": 2304,
  "degree_checks": 8642,
  "max_reachable_arcs": 23,
  "failures": 0
}
```

```js
function(){
  let seed=0xec491329, stats={random_models:0,random_port_states:0,switch_rank_checks:0,local_separator_lists:0,local_separator_candidates:0,union_certificate_checks:0,clique_models:0,clique_states:0,split_rank_checks:0,merge_rank_checks:0,degree_checks:0,max_reachable_arcs:0,failures:0};
  const check=(ok,msg)=>{if(!ok){stats.failures++;throw Error(msg)}};
  const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
  const pop=x=>{let s=0;for(;x;x&=x-1)s++;return s};
  const graph=n=>({n,E:[],node(){return this.n++},arc(a,b){this.E.push([a,b])}});
  function flow(g,p,y,S){
    let n=g.n+1,s=n-1,A=Array.from({length:n},()=>[]);function add(u,v){let i=A[u].length,j=A[v].length;A[u].push([v,j,1]);A[v].push([u,i,0])}
    for(let [u,v] of g.E)if(u!==v)add(u,v);for(let i=0;i<p;i++)if(S&(1<<i))add(s,i);
    let f=0;for(;;){let prev=Array(n).fill(null),q=[s];prev[s]=[-1,-1];for(let j=0;j<q.length&&!prev[y];j++){let u=q[j];for(let i=0;i<A[u].length;i++){let [v,rev,c]=A[u][i];if(c&&!prev[v]){prev[v]=[u,i];q.push(v)}}}if(!prev[y])return f;for(let v=y;v!==s;){let[u,i]=prev[v],a=A[u][i];a[2]--;A[v][a[1]][2]++;v=u}f++}
  }
  function tree(g,root,m,reverse=false){
    if(!m)return[];if(m===1)return[root];let l=g.node(),r=g.node();if(reverse){g.arc(l,root);g.arc(r,root)}else{g.arc(root,l);g.arc(root,r)}
    let a=Math.floor(m/2);return tree(g,l,a,reverse).concat(tree(g,r,m-a,reverse))
  }
  function switchExpand(g,p,y){
    let h=graph(p+1),Y=p;let ins=Array.from({length:g.n},()=>[]),outs=Array.from({length:g.n},()=>[]);
    for(let i=0;i<g.E.length;i++){let[u,v]=g.E[i];if(u!==v){ins[v].push(i);outs[u].push(i)}}
    let a=[],b=[];
    for(let v=0;v<g.n;v++){for(let i of ins[v])b[i]=v===y?Y:v<p?v:h.node();for(let j of outs[v])a[j]=v===y?Y:v<p?v:h.node()}
    for(let i=0;i<g.E.length;i++)if(a[i]!==undefined)h.arc(a[i],b[i]);
    for(let v=p;v<g.n;v++)if(v!==y){let I=ins[v],O=outs[v],L=I.map(i=>tree(h,b[i],O.length)),R=O.map(j=>tree(h,a[j],I.length,true));for(let i=0;i<I.length;i++)for(let j=0;j<O.length;j++)h.arc(L[i][j],R[j][i])}
    return[h,Y]
  }
  function degrees(g,y,both){let i=Array(g.n).fill(0),o=i.slice();for(let[u,v]of g.E){o[u]++;i[v]++}for(let v=0;v<g.n;v++)if(v!==y){check(o[v]<=2,"outdegree");if(both)check(i[v]<=2&&i[v]+o[v]<=3,"total degree");stats.degree_checks++}}
  function reachable(g,a,removed=0n){let seen=new Set([a]),E=[];for(let q=[a],i=0;i<q.length;i++){let u=q[i];for(let j=0;j<g.E.length;j++){let[v,w]=g.E[j];if(v===u&&!(removed&(1n<<BigInt(j)))){E.push(j);if(!seen.has(w)){seen.add(w);q.push(w)}}}}return[seen,E]}
  function local(g,a,y,r){
    let E=reachable(g,a)[1],list=[];function rec(at,M,c){if(!reachable(g,a,M)[0].has(y)){list.push(M);return}if(c===r)return;for(let j=at;j<E.length;j++)rec(j+1,M|(1n<<BigInt(E[j])),c+1)}
    rec(0,0n,0);stats.local_separator_lists++;stats.local_separator_candidates+=list.length;return list
  }
  const bpop=x=>{let s=0;while(x){x&=x-1n;s++}return s};
  function unionWitness(lists,S,cap){let a=[];for(let i=0;i<lists.length;i++)if(S&(1<<i))a.push(lists[i]);function rec(i,M){if(i===a.length)return true;for(let Y of a[i]){let U=M|Y;if(bpop(U)<=cap&&rec(i+1,U))return true}return false}return rec(0,0n)}
  for(let z=0;z<120;z++){
    let p=2+rnd(4),h=2+rnd(3),y=p+h,g=graph(y+1);
    for(let i=0;i<p;i++)g.arc(i,p+rnd(h));
    for(let u=p;u<y;u++){for(let v=p;v<=y;v++)if(u!==v&&rnd(4)===0)g.arc(u,v);if(rnd(4)===0)g.arc(u,y)}
    let [G,Y]=switchExpand(g,p,y);degrees(G,Y,true);stats.random_models++;
    let lists=Array.from({length:p},(_,a)=>local(g,a,y,p-1));
    for(let S=0;S<(1<<p);S++){let f=flow(g,p,y,S);check(f===flow(G,p,Y,S),"switch rank");stats.random_port_states++;stats.switch_rank_checks++;if(S){check(unionWitness(lists,S,pop(S)-1)===(f<pop(S)),"separator union");stats.union_certificate_checks++}}
  }
  function slotGraph(n,edges,k,merge){
    let p=edges.length,d=(k-2)/2,g=graph(p+1),y=p;
    let slots=Array.from({length:n+1},()=>Array.from({length:d},()=>g.node())),links=new Map();
    for(let i=0;i<p;i++){let [u,v]=edges[i],root=g.node();g.arc(i,root);let m=slots[u].concat(slots[v],slots[n]),leaves=tree(g,root,m.length);for(let j=0;j<m.length;j++){if(!links.has(m[j]))links.set(m[j],[]);links.get(m[j]).push(leaves[j])}}
    for(let a of slots.flat()){let ls=links.get(a)||[];if(merge){let rs=tree(g,a,ls.length,true);for(let j=0;j<ls.length;j++)g.arc(ls[j],rs[j])}else for(let v of ls)g.arc(v,a);g.arc(a,y)}
    return[g,y]
  }
  function cliqueCheck(n,E,k,all){
    let p=E.length,d=(k-2)/2,r=k*(k-1)/2-1,[G,y]=slotGraph(n,E,k,false),[H,Y]=slotGraph(n,E,k,true);
    degrees(G,y,false);degrees(H,Y,true);stats.clique_models++;
    for(let a=0;a<p;a++){let q=reachable(G,a)[1].length;check(q<=12*d-1,"reachable bound");stats.max_reachable_arcs=Math.max(stats.max_reachable_arcs,q)}
    let SS=all?Array.from({length:1<<p},(_,i)=>i):[0,(1<<p)-1,...Array.from({length:96},()=>rnd(1<<p))];
    let memo=new Map([[0,0]]);
    function expected(S){if(memo.has(S))return memo.get(S);let best=pop(S);for(let T=S;T;T=(T-1)&S){let V=0;for(let i=0;i<p;i++)if(T&(1<<i)){let[u,v]=E[i];V|=(1<<u)|(1<<v)}best=Math.min(best,pop(S)-pop(T)+d*(pop(V)+1))}memo.set(S,best);return best}
    for(let S of SS){let f=flow(G,p,y,S),h=flow(H,p,Y,S),e=expected(S);check(f===e&&h===e,"slot rank");if(pop(S)<=r)check(e===pop(S),"low layer");stats.clique_states++;stats.split_rank_checks++;stats.merge_rank_checks++}
  }
  for(let n=1;n<=4;n++){let E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);for(let m=0;m<(1<<E.length);m++)cliqueCheck(n,E.filter((_,i)=>m&(1<<i)),4,true)}
  for(let z=0;z<12;z++){let E=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)if(rnd(2))E.push([i,j]);cliqueCheck(5,E,4,true)}
  let E=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)E.push([i,j]);cliqueCheck(6,E,6,false);cliqueCheck(6,E.slice(1),6,false);
  return stats
}
console.log(JSON.stringify(harness(),null,2));
```

Next: seek W[1] membership for arbitrary gammoid by a compact family of *simultaneously compatible* local separator certificates; important-separator domination alone does not preserve the union budget. Alternatively identify a bounded structural parameter controlling actual local cut exposure rather than ambient degrees. Integer linear-radius ETH bound remains open. Keep original graph and port provenance for hidden-state updates; the new degree reduction preserves all terminal cut/rank observations and functions derived solely from them, not individual hidden arc access.
