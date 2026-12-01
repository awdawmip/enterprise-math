# EC49 — Canonical common cut decomposes into singleton important separators; deterministic W[1] classification of gammoid girth

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. Informed unshared portable TASK research, identity unconfirmed, no CLAIM. External directed-cut observer, not a native X6 transfer or BRC execution. P000 V4 projection verified against canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source V5, heartbeat, joint-relation, residual-fidelity and ACTIVE worldview read. GK main 8f4114bdd4a27b3b5c7799156ea0212201cc2b38: both entry blobs verified at the same immutable snapshot. EM normative main e115f266f83af378edd365ee67bdd023cd6c893c: continuation protocol blob 2d02155f580b582c0f900ae2be45ed14c22fe41d, portable protocol 59e1a8b084513deae698d847566bf0e036a39147. BRC method considered; the proof uses exact directed cut submodularity and joint arc identity, not a positive-mass approximation.

Predecessor immutable 216e3d64e46e83e69cf3f110823bd6e9984a96b5:research_notes/portable_direct/EC49_GAMMOID_SUBCUBIC_SWITCH_AND_SHALLOW_COMPLEXITY.md (blob c2b0bbfeebc943ae9c7ff680d48afc3a5f74d15f). This directly discharges its open shared-budget important-separator question and removes the parameter q (source-reachable arc count). Previous hardness ed7c0534d5d36865a86be30f6263562419a0c675:research_notes/portable_direct/EC49_INTEGER_UNIT_STAR_HARDNESS_AND_TRANSVERSAL_CLASSIFICATION.md. Frozen historical seed 20261128, 350 models, 1002 positions and trajectories retained; BRC 25<=M14<=27, next physical 2046. No rerun or repin. New external graph checks are supplementary only.

Control receipts: r4-20261201-1432-ec49-exact SUCCEEDED at 2026-12-01T06:32:31.566875Z, NO_CANONICAL_PUBLICATION_DIRECTORY for RS-EC49AS at EM main e115f266f83af378edd365ee67bdd023cd6c893c. r4-20261201-1432-ec49-leased SUCCEEDED, as_of 2026-12-01T06:34:53.647873Z, observed terminal 06:36:11.495749Z; inventory INV-86231530e7cb17c6fec32c46f91b2e73, total 552, LEASED filtered tasks empty, Source unchanged at read completion; no authority granted. No other owner adopted, no shared state modified.

## 1. Model and canonical cut theorem

Let D be any finite directed multigraph, y a sink terminal (the proof only needs y not in the source set), and S a nonempty set of vertices disjoint from y. Each arc identity has unit capacity. For U subset V, let d(U)=|delta+(U)|. For a separator X write R_S(X) for the vertices reachable from S in D-X. An important a-y separator is inclusion-minimal and has no a-y separator of at most its cardinality with a strictly larger reachable set. Empty separators are allowed.

Choose a minimum S-y edge separator X maximizing |R_S(X)| among all minimum separators. Write R=R_S(X). Then X=delta+(R): every outgoing arc must be in X, and any extra arc is redundant. For each a in S set R_a=R_{a}(X) and Y_a=delta+(R_a).

THEOREM (simultaneous important restrictions). For every a in S, Y_a is an important a-y separator, Y_a subset X, R_a=R_{a}(Y_a), and union_{a in S} Y_a=X. In particular the shared budget is exact; we do not separately replace each local separator by an arbitrary dominating important separator.

Proof. R_a subset R; if an arc leaves R_a and has its head in R, it is not in X (which only leaves R), contradicting reachability of the head. Thus Y_a subset X. All of R_a is reachable along paths contained in R_a, and deleting its boundary permits reaching nothing else. Hence R_a is exactly the reachable set after deleting Y_a, and Y_a separates a from y. Every arc of X has its tail in R=union R_a and its head outside R, so appears in some Y_a. This gives the union identity.

Suppose Y_a has a dominating separator Z, with |Z|<=|Y_a| and R'_a=R_a(Z) strictly containing R_a. Then d(R'_a)<=|Z|. Every arc of Y_a has tail in R_a subset R intersect R'_a and head outside R, so d(R intersect R'_a)>=|Y_a|. Submodularity of the directed outgoing cut function gives

 d(R union R'_a) <= d(R)+d(R'_a)-d(R intersect R'_a) <= |X|.

The union contains S and excludes y. It is a reachable cut side: each vertex of R has a path from S inside R, and every vertex of R'_a has a path from a inside R'_a. Those paths survive deletion of the union boundary. If R'_a were contained in R, any path from a inside R would avoid X and thus lie in R_a, contrary to strict inclusion. Thus the union strictly contains R. Its boundary is a minimum S-y cut (cannot be smaller than |X|), with strictly larger reachable side, contradiction.

Finally if a proper subset of Y_a separates a, restore at least one arc e of Y_a. Its tail is reachable and its head becomes reachable, so that proper subset dominates Y_a. This is impossible by the preceding argument. Hence Y_a is inclusion-minimal and important. QED.

The same proof works for strictly positive arc weights with total weight replacing cardinality. This weighted structural assertion alone does not yield a bounded important-separator count for arbitrary rational weights.

## 2. Exact bounded-union formula and coordinate

For each a precompute I_r(a), all important a-y edge separators of size <=r. Standard directed important-separator theory gives at most 4^r per fixed pair and FPT enumeration. See Anand, Lee, Li, Saranurak, ICALP 2025, https://doi.org/10.4230/LIPIcs.ICALP.2025.12 (vertex version; subdivision converts arc identities to vertices with original vertices undeletable); also Blažej et al., arXiv:2611.19368, introductory standard bound. The edge version also follows directly from the classical branching proof below. Our simultaneous-restriction theorem is proved above; it is not an attribution to those papers.

For any nonempty S,

 min(r+1, lambda_D(S,y))
 = min(r+1, min_{Y_a in I_r(a), a in S} |union_a Y_a|),

with the minimum of an empty candidate product +infinity, and empty S value 0. Forward: if lambda<=r, the canonical cut yields a compatible choice at exact cost. Reverse: the union separates all sources, so no choice costs less than lambda. If lambda>r both sides truncate to r+1. This is an exact truncated rank coordinate preserving the actual joint separator identities; the per-source cardinalities alone do not suffice. It preserves all fixed-source-set observations and subsequent restriction or union of source sets within the declared fixed D,y,r. It does not certify edits to arcs or capacities or observers beyond the truncation.

For completeness, the standard edge enumeration uses the measure 2b-lambda for remaining budget b. Obtain the largest reachable side R of a minimum A-y cut by max flow and residual reachability. Any important A-y cut has reachable side containing R, by cut submodularity applied to R and that side (the intersection contains A, the union is reachable). If lambda=0, only the empty important separator exists; if lambda>b, no candidate. Otherwise pick e=(u,v) leaving R. For an important separator Y containing e, Y-e is important in D-e for the same A, with budget b-1; a domination or redundancy there would extend to one in D. For Y not containing e, v is reachable; Y is important for enlarged source set R union {v}: if dominated there, the larger reachable side contains the original reachable side, and paths from A to every enlarged source survive deletion of its boundary, yielding original domination. Minimality follows from original minimality. The new minimum cut value increases strictly, since a same-size cut reachable from the enlarged sources would be reachable from A (R is reachable, e joins v inside) and strictly extend R. For v=y this branch is impossible. Removing e reduces lambda by at most one. Thus each branch reduces 2b-lambda by at least one, depth <=2r, at most 4^r leaves; verify and deduplicate returned separators. Each node uses polynomial work. For computing R, maximum source side of an ordinary min cut is obtained by excluding vertices that can reach the sink in the residual network; restrict that side to vertices actually reachable from A inside it. It contains every reachable minimum cut side and its boundary remains minimum. This proof is for explicit unit arc identities, including parallel arcs.

## 3. Deterministic FPT reduction to multicolored Clique

Now use the previous unit-star rank model: P consists of source terminals, each with a single unit outgoing ingress and no incoming arcs, sink y has no outgoing arcs. Rank rho(S)=maximum edge-disjoint paths from distinct sources in S to y equals lambda_D(S,y): the unit source ingress means the super-source unit arcs do not alter the minimum original separator value. This is the gammoid rank; a standard vertex-disjoint gammoid can equivalently be realized by unit vertex splitting and private source ingresses, including zero-length terminal paths. The previous theorem gave the converse (line graph with arc identities as vertices). 

For t=1,...,min(p,r+1) the question is whether some t distinct sources have rank<t. Precompute singleton important separators with budget r; use those of size<=t-1. Form t color classes, each consisting of triples (a,Y,ell) where a is a source, Y is in I_{t-1}(a), and ell is an injection from Y to labels 1,...,t-1. Join vertices of different colors iff their source names differ and every shared label refers to the same actual arc. A colorful clique gives a joint choice of separators with union size<=t-1 (the labels define a partial function); the converse uses the canonical common cut and labels its union injectively. No condition on duplicate arc identities with different labels is necessary; such repetition can only reduce the actual union size.

Each color has <=p*4^r*max(1,r^r) vertices. Pairwise graph construction has FPT time f(r) poly(L), with bit cost of arc identity comparison included; graph size polynomial in L with parameter-dependent multiplier. One may use t=min(p,r+1) alone: any smaller dependent set can be padded to this size and remains dependent (matroid hereditary independence). If p=0 answer no failure; t=1 tests loops; no guessing of a large network state, no randomized algebra, no depth or reachable-arc parameter. The colorful clique instance is an ordinary clique instance with no within-color edges and target t.

Consequently Small Gammoid Circuit belongs to W[1] deterministically. Previous even-k incidence Clique reduction yields W[1]-hardness, including the promised lower-layer-faithful subclass (r=binom(k,2)-1). Therefore arbitrary explicit gammoid small-circuit decision is W[1]-complete parameterized by circuit length, and integer unit-star fidelity is co-W[1]-complete parameter r, after the existing polynomial zero-language/singleton tests. High-layer failure under the promise that every set of size<=r is independent is W[1]-complete as a promise decision; the same algorithm does not certify the promise, although the previous reduction supplies it. The prior ETH exclusion f(r)L^{o(sqrt(r))} remains. This is not a classification for arbitrary integer reference networks or arbitrary rational capacity fidelity. No claim of worldwide novelty: Hall-set hardness is also in the 2026 paper The Parameterized Complexity of Maximum Span on Natural Matroid Classes, https://drops.dagstuhl.de/storage/00lipics/lipics-vol386-mfcs2026/html/LIPIcs.MFCS.2026.95/LIPIcs.MFCS.2026.95.html; present proof establishes general directed gammoid membership rather than merely incidence hardness.

## 4. Supplementary exact finite checks

The code below enumerates all reachable cut sides of each tested graph to obtain minimum common cuts and the complete important singleton lists; it independently calculates integer maximum flows. It checks the canonical union, every restriction and its importance, the union identity, and the actual bounded-union decision for every nonempty source subset. 144 combinations exhaust the specified two-source/two-hidden family with 4 optional arc identities (including a parallel arc) and 3 choices per source ingress, plus 240 deterministic random graphs, half allowing cycles (not asserting all contain cycles). All arithmetic is exact integer/BigInt on this finite domain. The test does not execute the production FPT enumerator or construct a multicolored clique graph; its proof is above. Actual output from execution:

```json
{
  "models": 384,
  "cyclic_allowed_models": 120,
  "source_subsets": 3944,
  "canonical_cuts": 3944,
  "independent_flow_checks": 3944,
  "local_cut_checks": 8660,
  "local_important_checks": 8660,
  "local_separator_candidates": 1307,
  "circuit_checks": 568,
  "union_witness_checks": 3944,
  "failures": 0
}
```

Reproduction: Node.js or any modern JS engine, no packages. Evaluate:

```js
console.log((function(){
 let seed=0xec491432, stats={models:0,cyclic_allowed_models:0,source_subsets:0,canonical_cuts:0,independent_flow_checks:0,local_cut_checks:0,local_important_checks:0,local_separator_candidates:0,circuit_checks:0,union_witness_checks:0,failures:0};
 const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n},pop=x=>{let c=0;while(x){x&=x-1n;c++}return c},count=x=>pop(BigInt(x)), check=(x,m)=>{if(!x){stats.failures++;throw Error(m)}};
 function reach(g,S,X){let R=S,old;do{old=R;for(let i=0;i<g.E.length;i++){let[u,v]=g.E[i];if((R&(1<<u))&&!(X&(1n<<BigInt(i))))R|=1<<v}}while(old!==R);return R}
 function cut(g,R){let X=0n;for(let i=0;i<g.E.length;i++){let[u,v]=g.E[i];if((R&(1<<u))&&!(R&(1<<v)))X|=1n<<BigInt(i)}return X}
 function flow(g,S){let s=g.n,A=Array.from({length:s+1},()=>[]);function add(u,v){let i=A[u].length,j=A[v].length;A[u].push([v,j,1]);A[v].push([u,i,0])}for(let[u,v]of g.E)add(u,v);for(let i=0;i<g.p;i++)if(S&(1<<i))add(s,i);let f=0;for(;;){let prev=Array(s+1).fill(null),q=[s];prev[s]=[-1,-1];for(let j=0;j<q.length&&!prev[g.y];j++){let u=q[j];for(let i=0;i<A[u].length;i++){let[v,rev,c]=A[u][i];if(c&&!prev[v]){prev[v]=[u,i];q.push(v)}}}if(!prev[g.y])return f;for(let v=g.y;v!==s;){let[u,i]=prev[v],a=A[u][i];a[2]--;A[v][a[1]][2]++;v=u}f++}}
 function all(g,S){let L=[];for(let R=0;R<(1<<g.n);R++){if((R&S)!==S||(R&(1<<g.y)))continue;let X=cut(g,R);if(reach(g,S,X)===R)L.push({R,X,c:pop(X)})}return L}
 function important(L){return L.filter(a=>!L.some(b=>b.c<=a.c&&b.R!==a.R&&(b.R&a.R)===a.R))}
 function unionWitness(lists,S,budget){let L=lists.filter((_,i)=>S&(1<<i));function go(i,X){if(i===L.length)return true;for(let a of L[i]){let Y=X|a.X;if(pop(Y)<=budget&&go(i+1,Y))return true}return false}return go(0,0n)}
 function run(g){stats.models++;let {p,y}=g,lists=Array.from({length:p},(_,a)=>important(all(g,1<<a))),ranks=[];
  stats.local_separator_candidates+=lists.reduce((s,x)=>s+x.length,0);
  for(let S=1;S<(1<<p);S++){
   let L=all(g,S),min=Math.min(...L.map(a=>a.c)),opts=L.filter(a=>a.c===min),R=opts.reduce((s,x)=>s|x.R,0),X=cut(g,R);
   check(pop(X)===min&&reach(g,S,X)===R,"canonical union");stats.canonical_cuts++;
   let f=flow(g,S);check(f===min,"mincut-flow");stats.independent_flow_checks++;ranks[S]=f;stats.source_subsets++;
   let U=0n;for(let a=0;a<p;a++)if(S&(1<<a)){let R_a=reach(g,1<<a,X),Y=cut(g,R_a);check((Y&X)===Y&&reach(g,1<<a,Y)===R_a,"local restriction");stats.local_cut_checks++;check(lists[a].some(b=>b.R===R_a&&b.X===Y),"not important");stats.local_important_checks++;U|=Y}
   check(U===X,"union identity");
   check(unionWitness(lists,S,count(S)-1)===(f<count(S)),"union witness");stats.union_witness_checks++;
   if(f<count(S)&&Array.from({length:p},(_,i)=>i).filter(i=>S&(1<<i)).every(i=>(ranks[S^(1<<i)]??0)===count(S)-1))stats.circuit_checks++;
  }
 }
 // All 2-source, 2-hidden DAGs in the specified family: 4 potential arc identities and 3 choices per ingress.
 for(let m=0;m<16;m++)for(let a=0;a<3;a++)for(let b=0;b<3;b++){let E=[[0,2+a],[1,2+b]],opts=[[2,3],[2,4],[3,4],[2,4]];for(let i=0;i<4;i++)if(m&(1<<i))E.push(opts[i]);run({p:2,n:5,y:4,E})}
 for(let z=0;z<240;z++){let p=2+rnd(4),h=2+rnd(3),y=p+h,E=[];for(let a=0;a<p;a++)E.push([a,p+rnd(h+1)]);let cyc=z%2===0;if(cyc)stats.cyclic_allowed_models++;for(let u=p;u<y;u++)for(let v=p;v<=y;v++)if(u!==v&&(cyc||u<v)&&rnd(3)===0){E.push([u,v]);if(rnd(7)===0)E.push([u,v])}run({p,n:y+1,y,E})}
 return stats
})());
```

## 5. Continuation

General gammoid membership is closed at author-proof level, independent review and canonical admission remain pending. Next: general integer reference full-fidelity (not just unit-star), in particular whether simultaneous important cuts plus a bounded opposite-side certificate decide equality of truncated terminal cut functions within W[1] or a higher class. Investigate tighter integer ETH exponent. Do not repeat the frozen native experiment or claim physical transfer. Formal Activity association remains pending because no verified own Researcher session binding was recovered; the independent proof and its GitHub readback are separate facts.
