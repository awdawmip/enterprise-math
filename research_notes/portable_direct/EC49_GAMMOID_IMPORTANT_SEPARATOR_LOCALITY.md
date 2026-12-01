# EC49 — Important-separator interaction locality for integer unit-star fidelity

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External directed-cut observer; no native transfer, no new native BRC run, no change to P000 or frozen science. Predecessor (full immutable read): 4fb290f8b2eebad6286e62e4fcfcd1a63d00f610:research_notes/portable_direct/EC49_GENERAL_UNIT_STAR_GAMMOID_EQUIVALENCE.md. Normative EM main snapshot 6132107bfae5d4011ca68427603e233e899be38e (continuation protocol blob 2d02155f580b582c0f900ae2be45ed14c22fe41d); GK main 6e5c10345b984a27797c50d6a2f05a37391dbb7a. P000, active worldview, joint-relation preservation and portable research read. Historical native frontier 25<=M14<=27; next 2046, not rerun. Researcher identity not confirmed; unshared portable derivation. No canonical task publication for topic RS-EC49AS at fixed Source, exact query r4-20261201-1234-ec49-exact SUCCEEDED. Active-owner inventory r4-20261201-1234-ec49-leased SUCCEEDED, fixed Source same, 552 total, LEASED filter empty as of 2026-12-01T04:35:58.983286Z; no CLAIM or role grant.

## 1. Model and new statement

After the predecessor's zero-language and singleton checks, integer unit-star fidelity reduces exactly to checking girth of a loopless gammoid: fidelity at integer radius r>=1 iff no circuit of size <=r+1. Work on an explicitly given directed unit-arc multigraph D with terminal sources P, sink y (no outgoing arcs), and each external source leaf having only one outgoing unit ingress and no incoming arc. rho(S) is max number of edge-disjoint paths from distinct members of S to y, or equivalently minimum edge-separator size for S->y (cut contains every leaf in S, unselected leaves unrestricted). The one-unit ingresses ensure distinct source usage. Any explicit gammoid is represented by vertex splitting and fresh ingress leaves; the predecessor converts arbitrary integer unit-star candidates after pretests into this form in polynomial input size, with capacity truncation at |P| before parallel unit expansion. All arcs counted as distinct. Loops can be detected separately, and r=0 is covered by zero-language checks.

For each a in P and each r, compute the family I_r(a) of important a-y edge separators of size <=r: inclusion-minimal separators whose reachable source region cannot be strictly enlarged by a separator of at most the same size. Equivalently one may use important vertex separators on the directed line graph with new undeletable source and sink (one vertex per arc; source joins the arcs out of a, arcs into y join the new sink). A separator in the line graph is exactly an edge separator. For minimal separators the reachable arc vertices are precisely the internal arcs of the original reachable vertex region; hence dominance in reachable arc vertices implies dominance in original reachable vertex region and conversely for strict original-region inclusion. The standard directed important-separator enumeration provides <=4^r separators in FPT time. Source: Anand, Lee, Li, Saranurak, All-Subsets Important Separators with Applications to Sample Sets, Balanced Separators and Vertex Sparsifiers in Directed Graphs, ICALP 2025, DOI 10.4230/LIPIcs.ICALP.2025.12, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2025.12 (abstract explicitly states fixed-terminal folklore bound and efficient enumeration); direct edge-cut formulation also in Marx, Important separators and parameterized algorithms, https://www.cs.bme.hu/~dmarx/papers/marx-separator-wg2011.pdf. Only the standard enumeration/dominance theorem is invoked; the following locality result has its own proof.

For an arc e, let A(e) be the set of source leaves which can reach its tail in the ORIGINAL graph (zero-length reach allowed). Define N_r(a) = union_{Y in I_r(a)} union_{e in Y} A(e), minus a. Define undirected J_r on P by ab an edge iff b in N_r(a) AND a in N_r(b). Set f=max_e |A(e)| and delta_r=max degree(J_r). Then

THEOREM A: Every circuit C of rho with |C|<=r+1 induces a connected subgraph of J_r. Furthermore delta_r<=r f 4^r. All circuits of size one are trivially connected.

THEOREM B: Let B_1,...,B_m be the components of J_r. For EVERY S subset P,

 min(r+1,rho(S)) = min(r+1, sum_i rho(S intersect B_i)).

Thus the entire declared truncated rank observer factors across the interaction components. The graph alone is not a rank representation: retain exact component rank oracles and original graph. No assertion of untruncated or arbitrary hidden-state equivalence.

THEOREM C: Unit-star full integer fidelity is FPT(r,f) on the supplied expanded network representation, and the promised high-layer error search is too. More precisely, build J_r in 4^r poly(L) time (including reachability, line graph construction, p source enumerations, and preprocessing of the candidate), then enumerate connected subsets of size <=r+1 and test rank. Time O(4^r poly(L) + p sum_{i=0}^r max(1,delta_r)^(2i) poly(L)), delta_r<=r f 4^r, with L the original encoding length and f evaluated on the polynomial expansion. The proof below does not depend on treewidth, directed cycles, total number of source leaves, or magnitude of binary encoded integer capacities. f is a representation-specific parameter and may be large; no FPT(r) claim.

## 2. Circuit separator geometry

Let C be a circuit of size k>=2, k<=r+1. Then rho(C)=k-1 and all proper subsets are independent. Let X be any minimum C-y edge separator, |X|=k-1. It is inclusion-minimal. For each a in C, let R_a be vertices reachable from a after deleting X, and X_a the outgoing arc boundary of R_a. We have X_a subset X, X_a separates a from y, and X_a is precisely the arcs of X whose tails are reachable from a after deleting X: an arc of X with tail in R_a must have head outside R_a, since a path from a to its tail plus this arc plus an original path from its head to y avoiding X\{e} would otherwise yield a path from a to y avoiding X. More directly, inclusion-minimality supplies a C-y path using e and no other X arc, so head(e) reaches y in D-X; head(e) cannot lie in any R_a. Every e in X has this suffix and is in at least one X_a. For any nonempty proper A subset C, union_{a in A} X_a separates A from y; any path from an a must cross its boundary. Independence implies |union X_a|>=|A|.

Form a bipartite incidence graph between C and X with a adjacent to e iff e in X_a. Its projection onto C, connecting sources with a common boundary arc, is connected: if a nontrivial split A,C\A has no shared boundary arc, the two unions of X_a are disjoint subsets of X. Their sizes are at least |A| and |C\A|, contradicting |X|=k-1. This proves a quantitative Hall-type connectedness condition for actual circuit cut certificates; independent paths or pairwise marginal flows alone would not suffice.

## 3. Pushing to important separators

For each a in C, choose Y_a in I_r(a) with |Y_a|<=|X_a| and R_a contained in the reachable region R'_a of D-Y_a. Existence: starting from X_a, remove redundant arcs and replace by dominating reachable region at no greater size until maximal; standard important separator dominance, or the line-graph theorem above. The region reachable from a after deleting X_a is R_a itself, because all original internal paths in R_a survive and its complete outgoing boundary is removed.

Suppose a,b in C share e=(u,v) in X_a intersect X_b. Both reach u in D-X, hence b reaches u in D. Since u in R'_a, if e in Y_a then b reaches a tail of Y_a. If e not in Y_a then v in R'_a. Inclusion-minimality of X provides an original path from v to y. Every such path must use Y_a because v is reachable from a after deleting Y_a. Follow the path up to its first Y_a arc; b can reach that arc's tail in D by traversing to u, e, then the prefix. Thus b in N_r(a). Symmetry gives a in N_r(b). Each edge of the connected projected circuit incidence graph survives in J_r, proving Theorem A. The degree bound follows by union of <=4^r separators each of size <=r and each tail-reachability set of size <=f. No assumption that an important separator for one source separates all the other sources is used.

## 4. Truncated rank factorization and algorithm

A matroid set of cardinality <=r+1 is independent iff all its intersections with B_i are independent: any dependent set contains a circuit of size <=r+1, which by A lies in one component. For arbitrary S choose maximal independent subsets of S intersect B_i, of sizes rho_i. If sum rho_i<=r+1, their union is independent by the preceding equivalence. If sum rho_i>r+1, select subpieces with total size r+1 and use the same argument. Conversely rank subadditivity bounds rho(S)<=sum rho_i. This proves Theorem B, including equality at the boundary and above it.

For C, enumerate all connected vertex subsets of J_r of sizes 1,...,min(p,r+1). For each root and size i, every such subset admits a rooted spanning tree with a traversal walk of length 2(i-1); enumerate such walks using actual adjacency (deduplicate optional), take visited sets of the desired size, compute rho by exact maxflow, and detect rank < size. Singletons checked separately; for delta=0 no longer walk is needed. Every circuit of required size occurs, and a dependent set implies a circuit. For the promised high-layer error use the same test, since all circuits then have size >=r+1. Complexity accounts for graph construction, 4^r enumeration, reachability, input bit complexity and rank verification; the traversal may enumerate duplicates but the stated bound includes them. The earlier overlap FPT(r,f) for integer incidence networks follows as a special case when the reachability frequency is bounded on the ingress/resource arc expansion (frequency of a resource equals number of sources reaching it). New scope covers arbitrary directed hidden topology and cycles. This is an algorithmic projection retaining the required observer, not deletion of hidden arcs for future operations that alter the rank function.

## 5. Finite reproducibility

The harness below independently enumerates all directed cut sides and runs augmenting-path integer maxflow for every port subset. Important separators are exhaustively generated via reachable minimal cuts, not via a production FPT enumeration routine. A cut side is reachable from a iff induced reachability fills it; its boundary is inclusion-minimal iff every boundary head reaches y in the complement (necessity from an essential-edge path and sufficiency by the inside/outside concatenation). Dominance is checked by comparing reachable regions. Tests: all 432 specified small graph constructions, plus 180 deterministic random directed multigraphs (including cycles and parallel arcs), p=3..6 and h=2..4, r=1..min(4,p-1). Every port subset is checked. For each radius, test circuit connectedness, shared boundary mutual adjacency on one minimum cut per circuit, degree bound, connected-search equivalence, and truncated rank component identity for all subsets. No production benchmark, no proof of general gammoid W[1] membership, no new native calculation. Source code is self-contained JavaScript, no external packages.

Actual output of executing harness:
```json
{
  "models": 612,
  "cyclic_models": 184,
  "port_states": 9320,
  "raw_cuts": 66304,
  "flow_checks": 9320,
  "radius_checks": 1460,
  "important_separators": 6010,
  "dominance_checks": 8596,
  "circuits": 1068,
  "circuit_radius_checks": 2871,
  "shared_boundary_checks": 3949,
  "truncated_rank_checks": 29040,
  "connected_search_checks": 1460,
  "nontrivial_component_splits": 1329,
  "frequency_bound_checks": 5502,
  "failures": 0,
  "max_frequency": 6,
  "max_mutual_degree": 5
}
```

Executable code (Node or JS runtime):
```js
const harness = function () {
  let seed=0x49a5c31, stats={models:0,cyclic_models:0,port_states:0,raw_cuts:0,flow_checks:0,radius_checks:0,important_separators:0,dominance_checks:0,circuits:0,circuit_radius_checks:0,shared_boundary_checks:0,truncated_rank_checks:0,connected_search_checks:0,nontrivial_component_splits:0,frequency_bound_checks:0,failures:0,max_frequency:0,max_mutual_degree:0};
  const assert=(v,msg)=>{if(!v){stats.failures++;throw Error(msg)}};
  const rand=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n};
  const pop=x=>{let z=0;while(x){x&=x-1;z++}return z};
  function check(p,h,edges,cyclic){
    stats.models++;if(cyclic)stats.cyclic_models++;
    const y=p+h,n=y+1,all=(1<<n)-1,pm=(1<<p)-1;
    const reach=(start,allowed,reverse=false)=>{let a=start&allowed;for(;;){let b=a;for(let [u,v] of edges){if(reverse)[u,v]=[v,u];if((a&(1<<u))&&(allowed&(1<<v)))b|=1<<v}if(b===a)return a;a=b}};
    const terminalReach=Array.from({length:p},(_,i)=>reach(1<<i,all));
    const tails=edges.map(([u])=>terminalReach.reduce((a,b,i)=>a|((b&(1<<u))?(1<<i):0),0));
    const f=Math.max(0,...tails.map(pop));stats.max_frequency=Math.max(stats.max_frequency,f);
    const rank=Array(pm+1).fill(Infinity), minside=Array(pm+1).fill(0), cuts=[];
    for(let x=0;x<(1<<y);x++){
      let boundary=[];for(let j=0;j<edges.length;j++){let [u,v]=edges[j];if((x&(1<<u))&&!(x&(1<<v)))boundary.push(j)}
      const cost=boundary.length;stats.raw_cuts++;
      let rest=x&pm;for(let s=rest;;s=(s-1)&rest){if(cost<rank[s]){rank[s]=cost;minside[s]=x}if(s===0)break}
      const outside=reach(1<<y,all^x,true);
      if(boundary.every(j=>outside&(1<<edges[j][1])))cuts.push({x,boundary,cost});
    }
    function flow(s){
      let cap=Array.from({length:n+1},()=>Array(n+1).fill(0));for(let [u,v]of edges)cap[u][v]++;
      for(let i=0;i<p;i++)if(s&(1<<i))cap[n][i]=1;let value=0;
      for(;;){let pred=Array(n+1).fill(-1),q=[n];pred[n]=n;for(let i=0;i<q.length&&pred[y]<0;i++)for(let v=0;v<=n;v++)if(pred[v]<0&&cap[q[i]][v]>0){pred[v]=q[i];q.push(v)}
        if(pred[y]<0)return value;for(let v=y;v!==n;v=pred[v]){cap[pred[v]][v]--;cap[v][pred[v]]++}value++}
    }
    const circuits=[];
    for(let s=0;s<=pm;s++){stats.port_states++;stats.flow_checks++;assert(rank[s]===flow(s),"flow mismatch");if(rank[s]<pop(s)&&s&&Array.from({length:p},(_,i)=>i).every(i=>!(s&(1<<i))||rank[s^(1<<i)]===pop(s)-1)){circuits.push(s);stats.circuits++;assert(rank[s]===pop(s)-1,"circuit rank")}}
    const local=Array.from({length:p},(_,i)=>cuts.filter(c=>(c.x&(1<<i))&&reach(1<<i,c.x)===c.x));
    const important=local.map(a=>a.filter(c=>!a.some(d=>d.x!==c.x&&(d.x&c.x)===c.x&&d.cost<=c.cost)));
    for(let r=1;r<=Math.min(4,p-1);r++){
      stats.radius_checks++;
      const out=important.map((list,i)=>{let v=0;let m=0;for(let c of list)if(c.cost<=r){m++;for(let j of c.boundary)v|=tails[j]}stats.important_separators+=m;assert(m<=4**r,"important count");for(let c of local[i])if(c.cost<=r){stats.dominance_checks++;assert(list.some(d=>d.cost<=c.cost&&(d.x&c.x)===c.x),"dominance")}return v&~(1<<i)});
      const adj=out.map((x,i)=>{let a=0;for(let j=0;j<p;j++)if((x&(1<<j))&&(out[j]&(1<<i)))a|=1<<j;const d=pop(a);stats.max_mutual_degree=Math.max(stats.max_mutual_degree,d);stats.frequency_bound_checks++;assert(d<=f*r*4**r,"degree bound");return a});
      function flood(s,allowed){let a=s;for(;;){let b=a;for(let i=0;i<p;i++)if(a&(1<<i))b|=adj[i]&allowed;if(b===a)return a;a=b}}
      const comp=[];let left=pm;while(left){let a=flood(left&-left,left);comp.push(a);left^=a}if(comp.length>1)stats.nontrivial_component_splits++;
      for(let s of circuits)if(pop(s)<=r+1){stats.circuit_radius_checks++;assert(flood(s&-s,s)===s,"disconnected circuit");const X=minside[s],boundary=edges.map(([u,v],j)=>((X&(1<<u))&&!(X&(1<<v)))?j:-1).filter(j=>j>=0);
        const rs=Array.from({length:p},(_,i)=>(s&(1<<i))?reach(1<<i,X):0);
        for(let j of boundary){let a=rs.reduce((a,v,i)=>a|((v&(1<<edges[j][0]))?1<<i:0),0);for(let i=0;i<p;i++)if(a&(1<<i)){stats.shared_boundary_checks++;assert((a&~(1<<i)&~adj[i])===0,"shared separator not mutual")}}
      }
      let bad=false;for(let s=1;s<=pm;s++){const t=pop(s);if(t<=r+1&&flood(s&-s,s)===s&&rank[s]<t)bad=true;}
      stats.connected_search_checks++;assert(bad===circuits.some(s=>pop(s)<=r+1),"search mismatch");
      for(let s=0;s<=pm;s++){let sum=comp.reduce((a,c)=>a+rank[s&c],0);stats.truncated_rank_checks++;assert(Math.min(rank[s],r+1)===Math.min(sum,r+1),"truncated rank")}
    }
  }
  // All 3^3 choices of one arc per leaf into two hidden vertices or sink,
  // all 2^4 subsets of the two directed hidden arcs and two sink arcs.
  for(let a=0;a<27;a++)for(let m=0;m<16;m++){let q=a,e=[];for(let i=0;i<3;i++){e.push([i,3+q%3]);q=Math.floor(q/3)}let opts=[[3,4],[4,3],[3,5],[4,5]];for(let j=0;j<4;j++)if(m&(1<<j))e.push(opts[j]);check(3,2,e,(m&3)===3)}
  // 180 reproducible random networks with 3..6 leaves, 2..4 hidden vertices.
  // Parallel arcs and cyclic hidden subgraphs are allowed.
  for(let z=0;z<180;z++){let p=3+rand(4),h=2+rand(3),y=p+h,e=[];for(let i=0;i<p;i++)e.push([i,p+rand(h+1)]);for(let i=p;i<y;i++)for(let j=p;j<=y;j++)if(i!==j&&rand(5)<2){e.push([i,j]);if(rand(5)===0)e.push([i,j])}
    let cyclic=false;for(let i=p;i<y;i++){let q=e.filter(a=>a[0]===i).map(a=>a[1]),seen=new Set(q);for(let j=0;j<q.length;j++)for(let [a,b] of e)if(a===q[j]&&!seen.has(b)){seen.add(b);q.push(b)}if(seen.has(i))cyclic=true}check(p,h,e,cyclic)}
  return stats;
};
console.log(JSON.stringify(harness(),null,2));
```

## 6. Continuation

(a) sharpen reachability-frequency to a more intrinsic parameter using only actual important separator exposure; J_r already supports the exact delta_r variant and truncated component factorization. (b) Explore whether low-frequency separator arcs can be found by bounded branching with no global f assumption, or whether integer unit-star girth remains W[1]-hard on bounded out-degree/cycle-width families. (c) General gammoid W[1] membership and integer linear-radius ETH lower bound remain open in this line. General non-star reference and rational candidate weights remain outside this theorem. No claim of independent review, native BRC execution, formal Activity association or canonical integration. Preserve the predecessor and frozen scientific pins.
