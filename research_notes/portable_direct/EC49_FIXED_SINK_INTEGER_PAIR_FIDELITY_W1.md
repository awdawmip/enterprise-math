# EC49 — Comparing two integer fixed-sink cut observers is co-W[1]-complete

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. Informed unshared portable TASK research; identity unconfirmed; no CLAIM or formal Result. External directed-cut observer only, not native X6 transfer or BRC execution. This is a new extension of the previous single unit-star reference theorem to two arbitrary integer fixed-sink observers, not a classification of fully variable two-sided port pinning.

## Provenance and control

GK canonical immutable main 8a36679cd1d60ab0a809b47b9bf3fced91ee0ffa: verified entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e, 108cd58e0458070b5f1a8171d2f66c8c3d0aa613; research and project entries, ACTIVE human and machine worldview, P000 V4 projection verified against canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc. EM normative main 2d31e8f1329a28905dfec88197da65012368f65e: continuation protocol blob 2d02155f580b582c0f900ae2be45ed14c22fe41d; portable, method, residual, Source V5 and companion contracts read. Scientific predecessor f40eb519d5c2826746ff949942e54754e69a8f23:research_notes/portable_direct/EC49_CANONICAL_JOINT_IMPORTANT_SEPARATOR_W1.md (blob 3c240bca93ee4c81efa41dca611dfb2e194b79ef); branch tip 77ae1b62a31bbbca9dcb72f7a5453bfc8206848d. Earlier hardness ed7c0534d5d36865a86be30f6263562419a0c675:research_notes/portable_direct/EC49_INTEGER_UNIT_STAR_HARDNESS_AND_TRANSVERSAL_CLASSIFICATION.md. Preserve predecessor's frozen historical seed 20261128, 350 models, 1002 positions/trajectories, BRC 25<=M14<=27, next physical 2046; no native rerun or repin. BRC considered: the new external proof uses exact submodularity and joint separator identity, not physical or native arithmetic.

Exact-topic query r4-20261201-1533-ec49-exact SUCCEEDED at 2026-12-01T07:34:46.054930Z, source 2d31e8f1329a28905dfec88197da65012368f65e, NO_CANONICAL_PUBLICATION_DIRECTORY for RS-EC49AS (directory absence only). LEASED inventory original request observed:
{
  "request_id": "r4-20261201-1533-ec49-leased",
  "status": "SUCCEEDED",
  "error": null,
  "phase": "COMPLETE",
  "receipt": {
    "source_sha": "2d31e8f1329a28905dfec88197da65012368f65e",
    "observed_at": "2026-12-01T07:37:57.613859+00:00",
    "result": {
      "as_of": "2026-12-01T07:36:35.698690+00:00",
      "counts": {
        "BLOCKED": 38,
        "COMPLETE": 145,
        "DORMANT": 20,
        "NEEDS_DISPATCH": 349
      },
      "execution_authorized": false,
      "next_cursor": null,
      "observed_at": "2026-12-01T07:36:35.698690+00:00",
      "schema": "ENTERPRISE_MATH_CONTINUATION_INVENTORY_V1",
      "snapshot_id": "INV-3abe9cd67e36ecaffe397d48104e8d0c",
      "snapshot_policy": "FIXED_SOURCE_EVENTS_TIME_PROJECTION_NEW_REQUEST_WITHOUT_CURSOR_REFRESHES",
      "snapshot_version": "5153d00fc2085b36994934ba01a58e8cd7d552c05e34136ca1af65e6ccb8946e",
      "source_commit": "2d31e8f1329a28905dfec88197da65012368f65e",
      "tasks": [],
      "total": 552
    }
  }
}

No shared state changed or other owner's identity adopted. The following derivation is independent and does not consume a shared task claim.

## 1. Model and result

Let H,K be finite directed networks with the same labels P of selectable source terminals and a fixed sink y in each graph (the vertices and arc identities need not agree across graphs). Unselected source vertices are FREE, not pinned to the sink. Define f_D(S)=min{capacity(delta+(U)): S subset U, y notin U}, with f_D(empty)=0; fixed sink sets can be contracted. Nonnegative capacities, zero arcs removable. For integer r>=0, fidelity means for every S subset P: if h(S)<=r then k(S)=h(S); if h(S)>r then k(S)>r. Here h=f_H, k=f_K. For integer capacities this is equality of min(r+1,h) and min(r+1,k). The theorem is that failure of this observer equivalence for arbitrary two integer networks is W[1]-complete with parameter r; equivalence is co-W[1]-complete. In particular comparison of any two explicit gammoid ranks at cutoff r+1 has the same classification. Distinct port labels map to distinct source vertices, and no unit inlet restriction is needed for the integer cut theorem.

## 2. Bounded witnesses, even for a rational candidate

The fixed-sink cut function is normalized, monotone and submodular: take optimal cut sides for A and B, apply cut submodularity to their union/intersection, and use feasibility for A union B and A intersection B. For a normalized integer monotone submodular h, if h(S)>=j then some T subset S with |T|<=j has h(T)>=j. Starting from empty, until the threshold is reached there must be an element with positive marginal gain; otherwise submodularity and monotonicity imply h(S)=h(T). Each gain is an integer >=1. If h(S)=j this construction attains exactly j.

Lemma. For integer h and arbitrary real nonnegative normalized monotone submodular k, any fidelity failure has a witness of size at most r+1. Proof:
(a) h(S)>r and k(S)<=r: choose T of size <=r+1 with h(T)>=r+1; k(T)<=k(S).
(b) h(S)=j<=r and k(S)<j: choose T of size <=j with h(T)=j, and k(T)<=k(S).
(c) h(S)=j<=r and k(S)>j: choose the same h-basis T. If k(T) differs from j, it already witnesses failure. Otherwise at least one e in S minus T has positive k marginal at T by submodularity (else k(S)=k(T)); T+e has h=j by monotonicity, and k>j. Size <=j+1. This also covers j=0. QED.
For rational k and integer h this gives a finite witness length independent of denominator, but does not by itself prove W[1] membership: evaluating guessed source sets by exact min-cut gives W[P] membership, since O((r+1) log(p+2)) nondeterministic bits followed by polynomial work suffice.

Integrality on the reference side matters. If both functions may be rational, take p=N+1 ports, h(S)=|S|/N, k(S)=min(|S|/N,1), r=2, N>=2. Both are realized by fixed-sink cut networks (independent arcs vs a shared capacity-1 bottleneck). They agree on all sets of size <=N and differ at p. There is no bound depending only on r for two arbitrary rational functions.

## 3. Complete separator equality-pattern coordinate

For integer networks cap every positive arc capacity at r+1, then replace each arc of resulting capacity c with c distinct unit parallel arcs. For any cut, truncation at r+1 is unchanged by capping; hence all truncated mincuts are unchanged. The expanded explicit graph size is O((r+1)L), where L is input bit length. Parallel copies retain distinct arc identity. Use the proved canonical joint important separator theorem of f40eb519... and the classical bound <=4^r for important edge separators of size <=r for a fixed source/sink pair (see Anand et al., ICALP 2025, https://doi.org/10.4230/LIPIcs.ICALP.2025.12; also Blažej et al., https://arxiv.org/abs/2611.19368; the previous note includes the edge enumeration proof). For each source a and each network D precompute the ordered list I_r^D(a), each member a list of at most r actual arc identities, in a deterministic order. There may be zero separators in the list, or one empty separator. The previous theorem implies
  trunc_D(S)=min(r+1, min_{Y_a in I_r^D(a), a in S} |union Y_a|).
Empty product over a nonempty S with some missing list is infeasible; its value is infinity before truncation. Empty S has value zero.

A row of a source is the complete ordered family of separators (list lengths plus occurrence slots for arc IDs), at most r*4^r occurrences. For t selected sources in each network, the complete equality relation on at most t*r*4^r slots determines every union cardinality, and hence the exact truncated value. No actual arc labels are needed once the equality relation is known; labels in H and K are typed disjoint. Keep zero-length separators and empty lists distinct. The coordinate is valid for this fixed graph and sink, source restriction/union and cutoff; not a claim about arbitrary graph edits, sink changes, or native physical transfer.

## 4. Deterministic FPT reduction to Clique: evaluate BOTH values, including lower bounds

For each t=1,...,min(p,r+1), enumerate all abstract row lengths (for both networks and t positions) and all equivalence relations on the resulting slots, separately for each network. This is a finite computable f(r), with Bell-number bound on at most 2(r+1)r4^r occurrences and at most 2(r+1)4^r separators. For each pattern compute the two truncated values by enumerating all choices of one separator per selected source (at most (4^r)^t per network) and counting distinct equivalence classes in each union. Retain exactly the patterns whose values differ.

For each retained pattern create a t-colored graph. A vertex of color i is a port a whose actual two rows have the specified lengths and exactly the within-row equality/non-equality pattern. Between colors i,j, join a,b iff a!=b and for every pair of slots across those two rows in the same network, their actual arc identities are equal iff the pattern declares equality. Enforce both equalities and inequalities, not merely consistency of shared labels. Every colorful clique realizes the complete equality relation: all within-row and cross-row slot pairs have been checked, so every union size and both computed truncated values are exactly correct. Conversely a witness yields a retained pattern and clique via its actual rows. This verifies the high as well as the low value without assuming that a single existential cut certificate proves a lower bound. Every graph has <=tp vertices, pair construction O(t^2 p^2 f(r) poly(L)); row preprocessing uses FPT enumeration p times per network and all bit costs of identities are polynomial in L and r. Enumerate patterns in parameter time. To output a SINGLE ordinary Clique instance, let m=min(p,r+1), pad each component with m-t mutually adjacent universal dummy vertices, no edges between components. Then a clique of size m exists iff a component has a t-clique (its t-colored original subgraph admits at most t). Handle p=0 by constant no-instance; r=0 allowed, empty separator lists handled. Empty source never differs under normalization. Hence W[1] membership is deterministic. No oracle access to the original graph is needed after row preprocessing.

Hardness: the previous even-k Clique construction has integer unit-star h(S)=|S|, incidence k(S), both realizable as fixed-sink cut functions with free unselected sources; it preserves all levels <=r=binom(k,2)-1 and fails precisely when the original graph contains a k-clique. Thus W[1]-hardness even on that subclass and co-W[1]-completeness of equivalence. It also implies the previous ETH exclusion f(r)L^{o(sqrt(r))}; no stronger integer exponent is claimed. The promised high-layer failure problem is W[1]-complete (on promise, same reduction and membership for mismatch). This is a project derivation; worldwide novelty not assessed.

## 5. Exact obstruction to the naive two-sided extension

With unit arcs a1->u, a2->u, u->v, v->b1, v->b2, take variable source set A={a1,a2}, variable sink set B={b1,b2}. The unique joint minimum separator is the central arc u->v, of size one. For each individual pair ai,bj the path is unique. The only important forward size-one separator is its last arc v->bj; the only important reverse size-one separator is its first arc ai->u (reversing arc directions for the reverse observer). The central edge is in none of these eight directional pair lists. Thus no union of pairwise important separators of total cardinality one separates all of A from all of B, even when both orientations are available. This precisely rules out the naive replacement of variable two-sided cuts by the pairwise important lists; it does not refute other approaches. Open: arbitrary two-sided integer reference/candidate projected-cut fidelity with variable forced sink sets; need a jointly budget-preserving coordinate beyond individual-pair lists. The prior fixed-sink theorem and the new result do not assume that all nonselected ports are fixed to sink.

## 6. Supplementary computation

180 deterministic graph pairs with 2..5 selectable ports, 1..3 hidden vertices, arbitrary directed arcs (including cycles and parallel arcs), positive integer capacities 1..5. Some pairs identical, some have perturbed capacities, some independent. All source subsets, r=0..4. Independent exact integer augmenting-path max flow cross-checks brute cut enumeration. For each network and radius, exhaustive reachable cut sides generate important lists; arc copy identity patterns are formed, their union values evaluated, and compared against original and capped cut values. Also check the bounded-witness lemma for integer and denominator-7 rational candidate variants (scale exactly by integers). This does not run the huge abstract pattern enumeration or build every Clique graph; their correctness is given by the proof. No floating-point approximation in finite arithmetic (all integers in exact JS safe range). Actual output:
```json
{
  "pairs": 180,
  "graph_cut_flow_checks": 9048,
  "integer_observers": 900,
  "rational_observers": 900,
  "integer_pattern_checks": 30160,
  "integer_witness_checks": 900,
  "rational_witness_checks": 900,
  "integer_failures_found": 319,
  "rational_failures_found": 474,
  "integer_failure_with_small_witness": 319,
  "rational_failure_with_small_witness": 474,
  "integer_equal_cases": 581,
  "rational_equal_cases": 426,
  "cap_checks": 30160,
  "assertion_failures": 0
}
```
Reproduction: Node.js, no packages:
```js
function checkEC49(){
 let seed=0xec491533;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const stats={pairs:0,graph_cut_flow_checks:0,integer_observers:0,rational_observers:0,integer_pattern_checks:0,integer_witness_checks:0,rational_witness_checks:0,integer_failures_found:0,rational_failures_found:0,integer_failure_with_small_witness:0,rational_failure_with_small_witness:0,integer_equal_cases:0,rational_equal_cases:0,cap_checks:0,assertion_failures:0};
 const ok=(x,m)=>{if(!x){stats.assertion_failures++;throw Error(m)}};
 const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
 function graph(p,h){let y=p+h,n=y+1,E=[];for(let u=0;u<y;u++)for(let v=0;v<n;v++)if(u!==v&&rnd(5)===0){E.push([u,v,1+rnd(5)]);if(rnd(9)===0)E.push([u,v,1+rnd(5)])}return{p,y,n,E}}
 function cut(g,R){let w=0;for(let [u,v,c] of g.E)if((R&(1<<u))&&!(R&(1<<v)))w+=c;return w}
 function raw(g,S){let v=Infinity;for(let R=0;R<(1<<g.y);R++)if((R&S)===S)v=Math.min(v,cut(g,R));return v}
 function flow(g,S){let n=g.n,s=n,A=Array.from({length:n+1},()=>Array(n+1).fill(0)),C=g.E.reduce((z,e)=>z+e[2],1);for(let[u,v,c]of g.E)A[u][v]+=c;for(let i=0;i<g.p;i++)if(S&(1<<i))A[s][i]=C;let f=0;while(true){let P=Array(n+1).fill(-1),q=[s];P[s]=s;for(let j=0;j<q.length&&P[g.y]<0;j++)for(let v=0;v<=n;v++)if(P[v]<0&&A[q[j]][v]>0){P[v]=q[j];q.push(v)}if(P[g.y]<0)return f;let d=C;for(let v=g.y;v!==s;v=P[v])d=Math.min(d,A[P[v]][v]);for(let v=g.y;v!==s;v=P[v]){A[P[v]][v]-=d;A[v][P[v]]+=d}f+=d}}
 function vals(g){let a=[];for(let S=0;S<(1<<g.p);S++){a[S]=raw(g,S);ok(a[S]===flow(g,S),"raw/flow");stats.graph_cut_flow_checks++}return a}
 function reachable(g,a,R){let Q=1<<a,old;do{old=Q;for(let[u,v]of g.E)if((Q&(1<<u))&&(R&(1<<v)))Q|=1<<v}while(Q!==old);return Q}
 function lists(g,r){let E=g.E.map(([u,v,c])=>[u,v,Math.min(c,r+1)]),G={...g,E},offset=[],j=0;for(let [u,v,c]of E){offset.push(j);j+=c}let L=[];for(let a=0;a<g.p;a++){let A=[];for(let R=0;R<(1<<g.y);R++)if((R&(1<<a))&&reachable(G,a,R)===R&&cut(G,R)<=r){let ids=[];for(let i=0;i<E.length;i++){let[u,v,c]=E[i];if((R&(1<<u))&&!(R&(1<<v)))for(let k=0;k<c;k++)ids.push(offset[i]+k)}A.push({R,ids})}L[a]=A.filter(x=>!A.some(z=>z.ids.length<=x.ids.length&&z.R!==x.R&&(z.R&x.R)===x.R)).map(x=>x.ids);ok(L[a].length<=4**r,"important bound")}return{L,G}}
 function pattern(L,S){let maps=new Map(),next=0,rows=[];for(let a=0;a<L.length;a++)if(S&(1<<a)){let row=[];for(let B of L[a]){let u=[];for(let e of B){if(!maps.has(e))maps.set(e,next++);u.push(maps.get(e))}row.push(u)}rows.push(row)}return rows}
 function readPattern(rows,r){let best=r+1;function rec(i,U){if(U.size>=best)return;if(i===rows.length){best=U.size;return}for(let Y of rows[i]){let V=new Set(U);for(let e of Y)V.add(e);rec(i+1,V)}}rec(0,new Set());return best}
 function checkWitness(a,b,p,r,D){let fails=[];for(let S=0;S<(1<<p);S++){let h=a[S],k=b[S],bad=h<=r?k!==D*h:k<=D*r;if(bad)fails.push(S)}let short=fails.some(S=>pop(S)<=r+1);ok(!fails.length||short,"short witness");return{bad:!!fails.length,short}}
 for(let z=0;z<180;z++){let p=2+rnd(4),h=1+rnd(3),a=graph(p,h),b=z%3===0?{...a,E:a.E.map(e=>e.slice())}:z%3===1?{...a,E:a.E.map(([u,v,c])=>[u,v,Math.max(1,c+(rnd(3)-1))])}:graph(p,h);
   let A=vals(a),B=vals(b),rat={...b,E:b.E.map(([u,v,c])=>[u,v,c*(z%4===0?7:1)])},C=vals(rat);stats.pairs++;
   for(let r=0;r<=4;r++){let X=lists(a,r),Y=lists(b,r);
     for(let S=0;S<(1<<p);S++){let u=Math.min(r+1,A[S]),v=Math.min(r+1,B[S]);ok(Math.min(r+1,raw(X.G,S))===u&&Math.min(r+1,raw(Y.G,S))===v,"cap");stats.cap_checks+=2;
       let xp=pattern(X.L,S),yp=pattern(Y.L,S);ok(readPattern(xp,r)===u&&readPattern(yp,r)===v,"pattern read");stats.integer_pattern_checks+=2}
     let d=checkWitness(A,B,p,r,1);stats.integer_observers++;stats.integer_witness_checks++;if(d.bad){stats.integer_failures_found++;if(d.short)stats.integer_failure_with_small_witness++}else stats.integer_equal_cases++;
     let e=checkWitness(A,C,p,r,7);stats.rational_observers++;stats.rational_witness_checks++;if(e.bad){stats.rational_failures_found++;if(e.short)stats.rational_failure_with_small_witness++}else stats.rational_equal_cases++;
   }
 }
 return stats
}
console.log(checkEC49());
```

Next: use the new complete equality-pattern technique to look for a bounded coordinate when BOTH terminal sides are variable. First investigate fixed bounded sink universes (parameterized number of sink terminals) and the precise obstruction above; general case remains open. No native BRC result or formal task acceptance changed.
