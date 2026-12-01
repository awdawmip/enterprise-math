# EC49 — Two-sided integer residual fidelity via randomized block-rank coordinates

Status: AUTHOR_PROVED probabilistic observer and randomized reduction / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. Informed unshared TASK research, identity unconfirmed; no CLAIM, formal Result, or independent review. External directed-cut model, not native X6 or typed BRC arithmetic.

## Sources and frozen scope

Global canonical snapshot 32d4682fa74eaffaa9fcd25fcd073bb7aa8e025a, both entry blobs verified (25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613); applicable project/research rules, P000 V4 verified projection, ACTIVE worldview and math policy read. EM current normative main 09cf6534a7747417cf36a2290a60e6414f6c8f9e, continuation blob 2d02155f580b582c0f900ae2be45ed14c22fe41d, portable, method, P000 V5, Heartbeat, joint observer and foundation projection read. Scientific predecessors actually read:
- 49b9a8ad0eab5b4633d37ca590734fdb729137fc:research_notes/portable_direct/EC49_TWO_SIDED_FAULT_REACHABILITY_PROFILES.md (affcc963ea0d7cb9b81aa16499c0017f03cf02c6), especially small two-sided witness and integer capacity capping.
- 77ae1b62a31bbbca9dcb72f7a5453bfc8206848d:research_notes/portable_direct/EC49_FINITE_FIELD_RANK_FINGERPRINTS.md, line-graph inverse-minor approach for fixed sink. Here extend to two variable sides, with no bound on failure profile count and a different bounded-arity rank comparison.
- Relevant literature comparison: Anand, Lee, Li, Saranurak, ICALP 2025, DOI 10.4230/LIPIcs.ICALP.2025.12, HTML https://drops.dagstuhl.de/storage/00lipics/lipics-vol334-icalp2025/html/LIPIcs.ICALP.2025.12/LIPIcs.ICALP.2025.12.html. Their all-subsets important separator enumeration has terminal-size exponents depending on k; it does not directly give the FPT preprocessing needed here. No priority claim against all published results.

Frozen historical seed 20261128, 350 models, 1002 positions/trajectories, BRC 25<=M14<=27, next physical 2046 retained from predecessor; no rerun/repin. Native attribution remains pending. BRC considered as in predecessor; exact external combinatorial/finite-field model uses ordinary arithmetic. Exact-topic read r4-20261201-0926-ec49-exact SUCCEEDED at 2026-12-01T09:27:13.325582Z, Source 09cf6534a7747417cf36a2290a60e6414f6c8f9e, NO_CANONICAL_PUBLICATION_DIRECTORY for RS-EC49AS (pinned directory absence only). Owner inventory original request observation (no authority inferred; no protected mutation):
```json
{
  "request_id": "r4-20261201-0926-leased-ro",
  "status": "SUCCEEDED",
  "error": null,
  "receipt": {
    "source_sha": "09cf6534a7747417cf36a2290a60e6414f6c8f9e",
    "observed_at": "2026-12-01T09:29:14.158590+00:00",
    "result": {
      "as_of": "2026-12-01T09:27:57.143311+00:00",
      "counts": {
        "BLOCKED": 38,
        "COMPLETE": 145,
        "DORMANT": 20,
        "NEEDS_DISPATCH": 349
      },
      "execution_authorized": false,
      "next_cursor": null,
      "observed_at": "2026-12-01T09:27:57.143311+00:00",
      "schema": "ENTERPRISE_MATH_CONTINUATION_INVENTORY_V1",
      "snapshot_id": "INV-192c6cb4d480c747487c56f7ecfc6403",
      "snapshot_policy": "FIXED_SOURCE_EVENTS_TIME_PROJECTION_NEW_REQUEST_WITHOUT_CURSOR_REFRESHES",
      "snapshot_version": "968931d3a035d74ca7c75b0221a318c74bc9668691dd9562926c4d4cc9ff55b5",
      "source_commit": "09cf6534a7747417cf36a2290a60e6414f6c8f9e",
      "tasks": [],
      "total": 552
    }
  }
}
```

## 1. Block-rank representation

Let H,K be finite directed networks on common variable terminal labels, nonnegative integer capacities, disjoint mandatory terminal groups allowed; unpinned terminals free. Query A,B is disjoint. Let r>=0, k=r+1, T_k(x)=min(k,x). Contract each mandatory group separately, cap capacities at k, expand into distinct unit parallel arcs, remove loops and zero arcs. This preserves T_k of every cut and needs O(k L) explicit size for input bit length L. Each graph may have arbitrary cycles. No bound on source-sink fault-profile number.

In each graph, for every eligible source label a add k private unit arcs from a new leaf vertex into a; for every eligible sink b add k private unit arcs from b to a new leaf vertex. Include contracted mandatory terminal(s) as fixed labels. Leaves have only the indicated outgoing or incoming arcs respectively. Let I_a be the k ingress arc identities and J_b the k exit identities. I_A and J_B are their disjoint unions. For any disjoint A,B, the maximum number of edge-disjoint paths from the selected ingress leaves to selected exit leaves, with distinct ingress and exit arcs, truncated at k, equals T_k(lambda_D(A,B)). Indeed, integral max-flow/min-cut gives a packing of original paths; at most k of them can be lifted by assigning distinct stubs at their endpoints. Conversely projecting a packed family removes stubs, leaves edge-disjoint original walks (simplify cycles); paths cannot use unselected stub leaves internally. Empty side yields rank zero. Disjointness prevents length-zero original paths between selected endpoints.

Form the directed line graph on N augmented arc identities, with a directed transition i->j when head(i)=tail(j). Edge-disjoint paths become vertex-disjoint line-graph paths, conversely. Give each transition a distinct variable x_ij, Q=I-X. Its determinant has constant term 1. Define the symbolic block coordinate M_ab=(Q^{-1})[I_a,J_b], k by k. Concatenate blocks for a in A,b in B into M[A,B].

For any equal-cardinality row/column arc sets I,J, Jacobi's complementary minor identity gives det((Q^{-1})[I,J]) = +/- det Q[J^c,I^c]/det Q. A nonzero permutation term in the numerator corresponds to disjoint directed paths from I to J and disjoint cycles, with unused vertices on the diagonal (length-zero paths for I intersect J if applicable). Each off-diagonal transition set determines its remaining diagonal entries uniquely; distinct such sets give distinct monomials with coefficient +/-1. Conversely any path packing extends to a term by choosing diagonal entries on unused vertices. Therefore the numerator is nonzero exactly for a feasible linkage, in every characteristic, and has degree at most N. It follows over the rational-function field that rank M[A,B] equals the augmented path-packing number. In particular

    min(k, rank M[A,B]) = T_k(lambda_D(A,B)).

This is an exact symbolic joint coordinate for all queries on the unchanged graph. It is not yet an efficient deterministic numerical representation because of symbolic zero testing.

## 2. Simultaneous finite-field sampling with polynomial-sized domain

Let N0=max(1,N_H,N_K). Choose prime F with 8(N0+2)^3 <= F <= 16(N0+2)^3 (Bertrand; trial search polynomial in explicit graph size). Independently for each graph and sample, choose uniform field values for every transition. Compute Q^{-1}; if singular define all its blocks to be zero. For every sampled matrix, all symbolically zero minors stay zero when Q invertible, and the singular fallback cannot overestimate. Thus every sample gives a lower bound for the truncated cut. For each nonzero symbolic minor of size <=k, probability that the minor is lost (including singular Q) is at most 2N0/F by the elementary polynomial zero bound (Schwartz-Zippel, via induction). Sample s=k+1 times independently. Across the two graphs, there are at most 2(N0+1)^(2k) row/column subset pairs of equal size <=k: encode each subset as a padded ordered list of length k. Union bound gives probability of any such nonzero minor lost in ALL samples at most

    2 (N0+1)^(2k) (2N0/F)^(k+1) < 1/3.

Consequently with joint probability >=2/3, for both graphs and ALL disjoint A,B simultaneously,

    T_k(lambda_D(A,B)) = max_{j=1..s} min(k,rank M_j[A,B]).

For any sample ensemble this is still a lower bound. The uniform probability is over sampling the whole ensemble, not over test queries. Additional independent ensembles amplify the probability by taking the maximum. Preprocessing uses polynomial-size matrices, Gaussian elimination and O(s k^2 |P||Q| log F) stored field bits per network (P,Q include mandatory labels). Construction and storage cost f(k)poly(L). No graph edit or increased observation radius is covered by this coordinate. Raw graph must be retained for revalidation and other observers.

## 3. Randomized FPT many-one reduction to Clique, and verified one-sided oracle procedure

Use the predecessor's small-witness lemma: if fidelity fails, some disjoint variable A,B have at most k labels each (mandatory groups add at most one fixed label per side). For both sides integer-valued, fidelity is equality of T_k. For every possible pair of sizes t,u<=k, choose distinct actual labels in t+u positions, including fixed mandatory labels where appropriate. Empty cases handled directly. Matrix dimensions <=k(k+1) by k(k+1), number of samples s=k+1. For each graph and sample, each entry of the selected matrix is constrained by the precomputed block lookup: (source-position label, sink-position label, field entry) is a ternary relation, indexed by fixed within-block positions and sample number. Its table has polynomial size.

Enumerate two distinct claimed truncated ranks d_H,d_K in {0,...,k}. For each d<k, require all samples' selected matrices to have rank <=d, and at least one sample to have rank >=d. For d=k require only one sample rank >=k. The lower assertion is vacuous for d=0. Rank<=d is equivalent to existence of factors U,V of inner dimension d with M=UV (rank zero means zero matrix). Rank>=d is equivalent to a nonsingular d-square subminor; enumerate its row/column positions and sample index, a parameter-only number of choices, and enforce the existence of its inverse by a matrix product equaling identity. Matrix product equalities are split into ternary field multiplication and addition gates with auxiliary variables for partial sums; all domains have size polynomial in L times parameter factor since F is polynomial. Number of variables and constraints depends only on k. Add distinctness and mandatory-label constraints. These conditions exactly test max_j min(k,rank M_j[A,B]) for the sampled coordinate, without assuming that a lower rank observation is automatically accurate.

For each resulting bounded-arity CSP make a colored graph with one color for each constraint and one vertex per satisfying tuple (<= polynomial domain^3), and an edge between different colors iff their partial assignments agree on shared variables. Add unary constraints to ensure every label variable appears. A colorful clique is equivalent to a satisfying global assignment. Disjoint union all cases, padding by universal dummy colors to common size (no cross-component edges), gives an ordinary Clique instance with target size f(k) and total construction f(k)poly(L). Empty cases can be handled with constant graphs. On the simultaneous rank-success event the equivalence to true two-sided fidelity failure is exact. This proves a randomized FPT many-one reduction with two-sided error <=1/3 to Clique. The deterministic W[1] membership without profile bounds remains open; no deterministic W[1]-complete claim follows. The earlier hardness already applies, so this closes a randomized upper-bound gap.

A stronger operational variant has one-sided error: ask a Clique decision oracle for satisfiability and, if yes, retrieve one colorful clique by deleting candidate vertices in batches and using the same oracle (O(f(k)log |V|) calls by bisection within each color, plus component selection). Decode its terminal labels and independently compute the two exact original min-cuts. Return failure only if they actually differ after truncation. On the good ensemble event any decoded witness is valid. On a bad ensemble a spurious witness may be rejected, producing false negatives but never false positives. Thus there is a randomized FPT oracle procedure for failure with no false-positive certificate and success probability >=2/3 on yes-instances, conditional on exact Clique oracle answers. This is not an unconditional FPT algorithm and is not a one-sided many-one reduction.

## 4. Exact supplementary computation

84 deterministic generated small unit-capacity directed multigraphs, 4 or 5 vertices, all vertices eligible for both roles; all disjoint A,B, including empty sides; k=1,2,3. Graph generator permits cycles in 56 cases, parallel arcs when generated. Compare exhaustive cut values against an independent augmenting-path flow implementation. Compare all sampled rank lower bounds and ensemble ranks at field 1009. Fixed field and pseudorandom generator are for exact finite reproducibility, not a test of the uniform probability bound. Explicit forced zero-weight loss and singular-matrix case. Twice executed with identical output:
```json
{
  "graphs": 84,
  "cyclic_graphs": 56,
  "parallel_graphs": 34,
  "radii": 252,
  "query_checks": 40824,
  "cut_flow_checks": 13608,
  "sample_rank_checks": 122472,
  "singular_samples": 0,
  "individual_losses": 35,
  "ensemble_losses": 0,
  "overestimates": 0,
  "forced_losses": 1
}
```
No full CSP construction or Clique solver was executed. The theoretical reduction is by proof. No native BRC run. Reproduction, Node.js without packages:
```js
function experiment(){
 let seed=0xec490926,F=1009, stats={graphs:0,cyclic_graphs:0,parallel_graphs:0,radii:0,query_checks:0,cut_flow_checks:0,sample_rank_checks:0,singular_samples:0,individual_losses:0,ensemble_losses:0,overestimates:0,forced_losses:0};
 const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n},mod=x=>((x%F)+F)%F;
 function pow(x,e){let y=1;while(e){if(e&1)y=mod(y*x);x=mod(x*x);e>>=1}return y}
 function elim(M,c,all=false){M=M.map(a=>a.slice());let t=0;for(let j=0;j<c&&t<M.length;j++){let i=t;while(i<M.length&&!M[i][j])i++;if(i===M.length)continue;[M[i],M[t]]=[M[t],M[i]];let z=pow(M[t][j],F-2);for(let b=j;b<M[t].length;b++)M[t][b]=mod(M[t][b]*z);for(let a=all?0:t+1;a<M.length;a++)if(a!==t&&M[a][j]){let z=M[a][j];for(let b=j;b<M[a].length;b++)M[a][b]=mod(M[a][b]-z*M[t][b])}t++}return[t,M]}
 function inverse(M){let n=M.length,[t,U]=elim(M.map((a,i)=>a.concat(Array.from({length:n},(_,j)=>+(i===j)))),n,true);return t===n?U.map(a=>a.slice(n)):null}
 function cut(n,E,A,B){let best=E.length;for(let x=0;x<1<<n;x++)if((x&A)===A&&!(x&B)){let c=0;for(let[u,v]of E)if((x>>u&1)&&!(x>>v&1))c++;best=Math.min(best,c)}return best}
 function flow(n,E,A,B){let s=n,t=n+1,C=Array.from({length:n+2},()=>Array(n+2).fill(0));for(let[u,v]of E)C[u][v]++;for(let i=0;i<n;i++){if(A>>i&1)C[s][i]=E.length+1;if(B>>i&1)C[i][t]=E.length+1}let f=0;for(;;){let p=Array(n+2).fill(-1),q=[s];p[s]=s;for(let j=0;j<q.length&&p[t]<0;j++){let u=q[j];for(let v=0;v<n+2;v++)if(C[u][v]&&p[v]<0){p[v]=u;q.push(v)}}if(p[t]<0)return f;let z=E.length+1;for(let v=t;v!==s;v=p[v])z=Math.min(z,C[p[v]][v]);for(let v=t;v!==s;v=p[v]){C[p[v]][v]-=z;C[v][p[v]]+=z}f+=z}}
 function make(n,E,k,zero=false){let G=E.slice(),I=[],J=[];for(let a=0;a<n;a++){I[a]=[];J[a]=[];for(let i=0;i<k;i++){I[a].push(G.length);G.push([n+2*a,a]);J[a].push(G.length);G.push([a,n+2*a+1])}}let N=G.length,Q=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?1:G[i][1]===G[j][0]?mod(-(zero?0:rnd(F))):0));let V=inverse(Q);return {V,I,J}}
 function rank(o,A,B,n){if(!o.V)return 0;let R=[],C=[];for(let i=0;i<n;i++){if(A>>i&1)R.push(...o.I[i]);if(B>>i&1)C.push(...o.J[i])}return elim(R.map(i=>C.map(j=>o.V[i][j])),C.length)[0]}
 function verify(ok,msg){if(!ok)throw Error(msg)}
 for(let z=0;z<84;z++){let n=4+z%2,E=[],cyc=z%3!==0,parallel=false;
  for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&(cyc||u<v)&&rnd(4)===0){E.push([u,v]);if(rnd(7)===0){E.push([u,v]);parallel=true}}
  stats.graphs++;if(cyc)stats.cyclic_graphs++;if(parallel)stats.parallel_graphs++;
  let queries=[];for(let A=0;A<1<<n;A++)for(let B=0;B<1<<n;B++)if(!(A&B)){let x=cut(n,E,A,B);verify(x===flow(n,E,A,B),"cut-flow");stats.cut_flow_checks++;queries.push([A,B,x])}
  for(let k=1;k<=3;k++){stats.radii++;let samples=Array.from({length:k+1},()=>make(n,E,k));for(let s of samples)if(!s.V)stats.singular_samples++;
   for(let[A,B,x]of queries){let want=Math.min(k,x),best=0;stats.query_checks++;for(let s of samples){let got=Math.min(k,rank(s,A,B,n));stats.sample_rank_checks++;if(got>want){stats.overestimates++;verify(false,"rank overestimate")}if(got<want)stats.individual_losses++;best=Math.max(best,got)}if(best!==want)stats.ensemble_losses++}
  }
 }
 let forced=make(2,[[0,1]],1,true);verify(rank(forced,1,2,2)===0&&cut(2,[[0,1]],1,2)===1,"forced loss");stats.forced_losses++;
 verify(inverse([[1,F-1],[F-1,1]])===null,"forced singular");
 return stats;
}
console.log(experiment());
```

## 5. Next scientific dependency

Deterministically construct a polynomial-size field/domain family hitting at least one maximal linkage minor for each small pair, or find an alternative deterministic bounded-arity representation without q. A brute enumeration of all terminal subsets or symbolic polynomials is not FPT preprocessing. The integer linear ETH exponent lower bound remains open. Preserve the earlier bounded-profile deterministic result; this new probabilistic coordinate extends its scope, not its certainty. Independent review and Activity association/canonical integration remain pending.
