# EC49 — Reference-additive-block localization and a precision-free full verifier on joint forests

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External directed-cut legal rooted Hall observer only; no native physical attribution. Exact predecessor: 02586a5bf727757f00eafd3c1b29d86f6b521675:research_notes/portable_direct/EC49_TERMINAL_TORSO_AND_ISOLATED_UPPER_QUERY_BARRIER.md (blob e0f9205e6e91d798f1330c3cddebbaf9c2450530). Reused lower cut-flow theorem: 184aafaf7a5ea604f519364ef9f080970ef34d26:research_notes/portable_direct/EC49_JOINT_TREEWIDTH_CUT_FLOW_PARAMETERIZED_VERIFIER.md (blob 674a298e376740dd9751ed3df0f8741b32a4b13f). Original frozen seed 20261128, 350 models, 1002 query positions and capacity trajectories inherited unchanged; no replay or repin. New discrete supplementary experiment is separate. BRC16943 archive not recovered here; historical 25<=M14<=27 and next structure 2046 unchanged.

Normative reads: account main 396b02ceb5379eeb33c1e3fd5d09e286749d9147 (both entries at immutable ref, P000 V4 startup blob binding checked against original 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, ACTIVE worldview, informed research, math/output, BRC and journal policies); project main ad9f8be1611b85a10cbabf042a6ac088a043433b (P000 V5, foundation startup, joint-observer and residual fidelity, Heartbeat companion, portable and continuation protocols, research method). Authenticated em_status succeeded; own private lane capability remains unconfirmed. Read-only topic r4-20261130-0430Z-ec49as-topic SUCCEEDED at 2026-11-30T04:30:40.662131Z, RS-EC49AS canonical directory absent at exact Source above, not an owner inference. Original inventory r4-20261130-0430Z-leased SUCCEEDED, as_of 2026-11-30T04:31:16.538817Z, INV-07be493475f7be2109394fa5c98a09ce, same pinned Source, 550 tasks (347 NEEDS_DISPATCH,145 COMPLETE,38 BLOCKED,20 DORMANT), LEASED empty, next_cursor null; Source drifted by completion. No live authority inferred, no shared CLAIM, replacement identity or task publication. Activity association and canonical integration remain pending.

## 1. Problem and new localization lemma

H is an explicit nonnegative integer-capacity directed graph of a legal rooted Hall function h on the set P of free terminals, sharing the fixed s=1,t=0 with a nonnegative rational directed candidate C; auxiliary sets are disjoint. Let Phi(U) be the conditional candidate minimum cut with source terminals U, and K(U)=Phi(U)-Phi(empty). h(empty)=0. Full observation for integer r>=0 is K(U)=h(U) if h(U)<=r and K(U)>r otherwise. The previous upper-query hardness concerned isolated max{K(U):h(U)<=j}>j, not complete verification. We now avoid those global isolated objectives.

Lemma (reference-additive localization). Suppose P is partitioned into disjoint blocks P_i and h(U)=sum_i h(U intersect P_i), with all terms nonnegative. For any normalized submodular K (K(empty)=0) the following are equivalent:
  (i) K(U)<=h(U) for every U with h(U)<=r.
  (ii) K(V)<=h(V) for every i and every V subset P_i with h(V)<=r.
Proof. Necessity is immediate. For disjoint sets X,Y, submodularity gives K(X union Y)<=K(X)+K(Y)-K(empty)=K(X)+K(Y). Iterating, K(U)<=sum_i K(U intersect P_i). Nonnegative additivity implies h(U intersect P_i)<=h(U)<=r. If all local checks pass, K(U)<=sum_i h(U intersect P_i)=h(U). Conversely a violation must have a violating block restriction. The result does not claim equality of global and local maxima at a fixed threshold j; the bound changes from j to the actual reference value on each restriction. No sign assumption on K beyond normalization is needed. QED.

For completeness Phi is submodular: select minimizing extension cuts S_X,S_Y in C for X,Y. Directed nonnegative cut cost is submodular, and union/intersection are feasible extensions of X union Y and X intersect Y, respectively. Thus Phi(X)+Phi(Y)>=Phi(X union Y)+Phi(X intersect Y). Subtracting a constant preserves this inequality.

Choose blocks from connected components H_i of the undirected support of H after deleting fixed s,t. Keep only those with at least one free terminal, P_i=H_i intersect P. All H arcs touching s,t become local fixed-endpoint terms, except s->t which has zero cost since h(empty)=0 (the reverse never crosses). No arcs couple different components; their auxiliary assignments minimize independently. Each local component cut is nonnegative and its all-zero terminal projection equals zero, because their sum at empty is zero. Terminal-free components contribute their minimum zero. Hence this partition satisfies the lemma exactly, even for H with auxiliaries, weighted labels, overlap or arbitrarily many blocks.

## 2. Relative boundary theorem

Let A_j be the auxiliary connected components of C after deleting all terminals (P union {s,t}), and B_j their free-terminal neighbor sets. Define
  b_* = max_{i,j} |B_j intersect P_i|,
with max over empty family zero. Let w be the joint undirected treewidth of H and C. On a supplied decomposition of size N, full exact verification is FPT in (r,w,b_*), independent of numerical denominators and total fractional interfaces. One bound, absorbing the polynomial number of block/component pairs and nice-decomposition preprocessing, is
  2^{b_*} poly(L,N)
  + 2^{O((w+1) max(1,b_*))}(r+1)^2 poly(L,N)
  + 2^{O(w+1)}(r+2)^{O(w+1)} poly(L,N),
where L is input binary length. If needed use a standard FPT treewidth decomposition algorithm separately.

Proof of upper half: by Lemma 1 test each P_i alone, fixing every other free terminal to zero. For each A_j and each assignment sigma on B_j intersect P_i, compute exact conditional candidate minimum cut over A_j with these bits, all its other free terminals pinned zero and s,t fixed. This is at most 2^{b_*} rational mincuts per relevant pair, not 2^{|B_j|}. Pinned sets can be contracted for these mincut evaluations; no contraction is needed in the DP decomposition. Subtract the all-zero value of each factor. Factors with no free scope vanish after this subtraction. Candidate arcs directly between terminals become two-bit, unary or constant factors; subtract their baseline too. On the restricted domain, the sum of these signed rational factors is exactly K(V), because independent candidate auxiliary components combine conditional minima and their baseline sums. This is not a global additive claim about K.

For the restricted DP, retain H_i vertices and the free terminals P_i, with s,t treated as fixed unary/constant terms. Starting with a joint decomposition, drop unrelated H vertices and all fixed terminal occurrences, replace every occurrence of a C auxiliary vertex in A_j by B_j intersect P_i, and retain P_i. The resulting bag size is at most (w+1)max(1,b_*). The occurrence union for a connected A_j is a connected subtree, and intersects the original occurrence subtree of each neighbor in B_j intersect P_i by an incident edge covering bag. Thus adding those neighbor occurrences preserves running intersection. All H_i edges and direct candidate two-terminal factors remain covered, and every new candidate factor scope is contained in any bag originally meeting A_j. Unary/fixed factors are local. Empty bags harmless. This is the predecessor terminal-torso proof with relative, not global, boundary.

Use the predecessor upper budget DP on this transformed decomposition: one bit per bag vertex and exact raw integer H_i cut cost d<=r; retain the maximum signed rational sum of introduced candidate factors. Introduce each raw H arc and candidate factor once, drop budgets above r, forget by maximization, join with matching bag bits and sum costs/budgets. Nonnegative H costs justify pruning even though candidate factor differences may be negative. Empty root prefix maxima A_{i,j}=max_{V subset P_i:h(V)<=j} K(V) for j=0,...,r follow from existential H extension: feasibility of some raw cut of cost <=j iff the conditional H minimum is <=j. Checking A_{i,j}<=j for every i,j is equivalent to the local condition by choosing j=h(V) on any violating V (h is integral). A direct join tries (r+1)^2 budget pairs and at most 2^{(w+1)max(1,b_*)} bit assignments. Total copies of the decomposition and input are polynomial, as are the number of relevant (i,j) pairs and factor tables at fixed b_*. The bit lengths of rational cut costs, differences and sums are polynomial in L (common denominator has bit length at most the sum of input denominator lengths and only polynomially many terms are summed). The lemma proves global upper fidelity.

For the lower half use the already proved precision-independent cut-flow verifier on original H,C: first reject if min Phi < Phi(empty), then residual normalize C by a rational maximum flow; for each integer 1<=j<=r compute mu_j=min{K(U):h(U)>=j} and check mu_j>=j, and check mu_(r+1)>r. The integer H flow witness with at most j units is the exact previous theorem and has complexity 2^{O(w+1)}(r+2)^{O(w+1)}poly(L,N); residual arcs do not add underlying adjacency. Combining both halves gives the full observer criterion. QED.

## 3. Graph-theoretic payoff: joint forests and cycle overlap

Let G be the simple undirected support union of H and C after deleting fixed s,t, with C auxiliaries and H auxiliaries distinct. Its cycle rank beta(G)=|E(G)|-|V(G)|+number_of_components(G). Then
  sum_{i,j} max(0, |B_j intersect P_i|-1) <= beta(G).
To prove this, contract each connected H_i and each connected candidate auxiliary component A_j to a distinct vertex, retaining one incidence edge from each distinct p in B_j intersect P_i to A_j; delete other edges (including candidate terminal-terminal edges) and loops. The connected contraction sets are disjoint and each has a spanning tree; contracting those tree edges preserves multigraph cycle rank. Deletion cannot increase it. Every pair of vertices in the resulting multigraph joined by m parallel incidence edges contributes m-1 independent cycles (choose one reference edge and the other edges provide independent cycle vectors; different pairs use disjoint edge coordinates). Thus the displayed lower bound on the original cycle rank holds, even when several ports attach to one auxiliary vertex. If there are terminal-free H components, retaining or deleting them cannot invalidate this bound.

In particular b_*<=beta(G)+1, and if G is a forest b_*<=1. Therefore:
* Full rational observer verification is FPT in (r,w) on joint width w<=1, without any bound on global boundary, fractional endpoints or denominator. More generally if deleting s,t yields a forest, w<=3 (add both fixed vertices to each forest-decomposition bag), so it is FPT in r alone on that class.
* Full verification is FPT in (r,beta(G)): b_*<=beta+1, and a width <=beta+1 decomposition of G follows by deleting beta edges to get a forest and adding one chosen endpoint of each deleted edge to all bags; adding fixed s,t raises the bound to beta+3. This is a sufficient parameter, not needed when relative boundary is independently small.
* This strictly enlarges the previous tractable class. In a star C component with one port from each of arbitrarily many reference components, |B_j| is unbounded but b_*=1. For instance h=0 and the previous positive symmetric PARTITION star: each singleton has positive K, so upper failure follows immediately at h=0, without solving the NP-complete isolated j=1 query. More generally if h=0 identically, normalized submodularity and nonnegativity after baseline check imply full verification is equivalent to all singleton K=0. The earlier hardness and this full algorithm are compatible.

The split is intentionally one-sided. Counterexample to localizing lower separation: h(U)=|U| on two independent terminals (unit arcs to t), C has p->z of capacity one for each p and z->t of capacity one. K(U)=min(|U|,1). Each singleton restriction is exact, but for r=1 the joint state U=P is incorrectly at energy 1 instead of >1. This is already a forest after deleting fixed endpoints. Therefore the joint lower flow test must remain, not just the restricted factor tables or their sum. This is exactly the residual-preservation distinction at the declared observer scope.

## 4. Evidence and scope

Deterministic supplementary JS, seed 20261130, 192 six-port models with three reference blocks of size two. In 96 designed forest-support cases (after removing s,t) H has direct binary/unit residual relations, candidate central star touches only one port per block, and another component touches just one port. The other 96 cases use distinct H auxiliaries (numeric indices reused in separate graph arrays only) and cyclic candidate/reference support families, with local boundary up to two. Candidate modes include exact copies with irrelevant auxiliary arcs, positive fractional overestimates, arbitrary rational terms with nonzero baseline, and perturbations. Common denominators include 10^35+19. Exact BigInt full projections, block restriction factors and upper decisions are crosschecked; this is not a benchmark or implementation of the general tree-decomposition DP. Large 128-terminal PARTITION star checked on all singleton restrictions only; no claim of exhaustive 2^128 enumeration or of solving PARTITION. Generated cases may repeat. Zero-weight arc omission does not change the stated cut semantics. Forest/cyclic counts refer to designed families. Full formal result follows from proof, not extrapolation. This external cut-flow problem does not require a native X6/BRC physical attribution; exact submodular decomposition was used to retain the relevant joint observer.

```javascript
function experiment(){
  const out={models:0,forestModels:0,cyclicModels:0,hugeDenominatorModels:0,terminalStates:0,hallAuxCuts:0,candidateAuxCuts:0,blockRestrictions:0,blockSubadditivity:0,localizedFactorEntries:0,localizedFactorCuts:0,localizedFactorChecks:0,upperDecisions:0,fullDecisions:0,lowerPass:0,fullPass:0,forestFullPass:0,upperFailures:0,forestUpperFailures:0,largeStarSingletonChecks:0,errors:0};
  const check=(v,m)=>{if(!v){out.errors++;throw Error(m)}};
  let seed=20261130;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
  const fixed=1<<6, P=[0,1,2,3,4,5], masks=[3,12,48];
  const cut=(edges,mask)=>edges.reduce((s,[u,v,c])=>s+((mask>>u&1)&&!(mask>>v&1)?c:0n),0n);
  const best=(edges,u,aux)=>{let min=null;for(let z=0;z<2**aux.length;z++){let mask=u|fixed;aux.forEach((v,j)=>{if(z>>j&1)mask|=1<<v});let a=cut(edges,mask);if(min===null||a<min)min=a}return min};
  for(let trial=0;trial<192;trial++){
    const forest=trial<96, mode=trial%4, D=trial%3===0?10n**35n+19n:trial%3===1?101n:2n;
    if(forest)out.forestModels++;else out.cyclicModels++;if(D>10n**30n)out.hugeDenominatorModels++;
    const H=[],direct=[],Cgroups=[],haux=[],refDirect=[];
    const add=(E,u,v,c)=>{if(c>0n)E.push([u,v,c])};
    const w=()=>BigInt(rnd(4))*D+BigInt(rnd(2))*(D-1n);
    for(let j=0;j<3;j++){
      const p=2*j,q=p+1,a=BigInt(1+rnd(3)),b=BigInt(rnd(3)),c=BigInt(rnd(3));
      if(forest)add(H,p,q,a);else{let z=8+j;haux.push(z);add(H,p,z,a);add(H,z,q,a)}
      add(H,p,7,b);add(H,q,7,c);
      add(refDirect,p,q,a*D);add(refDirect,p,7,b*D);add(refDirect,q,7,c*D);
    }
    if(mode!==2)direct.push(...refDirect.map(e=>e.slice()));
    else for(let p of P){add(direct,p,7,w());add(direct,6,p,w());if(p%2===0)add(direct,p,p+1,w())}
    if(mode===3){if(trial%8===3)add(direct,0,7,1n);else{const e=direct[0];e[2]-=1n}}
    add(direct,6,7,w());
    const makeGroup=(aux,ports)=>{
      const E=[];
      if(aux.length===2){add(E,aux[0],aux[1],D);add(E,aux[1],aux[0],D)}
      for(let i=0;i<ports.length;i++){
        let p=ports[i],z=aux[i%aux.length];
        if(mode===0||mode===3){add(E,z,p,D-1n)}
        else if(mode===1){add(E,z,p,1n);add(E,p,z,1n)}
        else {add(E,z,p,w());add(E,p,z,w())}
      }
      if(mode===2){add(E,6,aux[0],w());add(E,aux[0],7,w())}
      Cgroups.push({E,aux,ports});
    };
    if(forest){makeGroup([8],[0,2,4]);makeGroup([9],[5])}
    else {makeGroup([8,9],[0,1,2,4]);makeGroup([10],[1,3,5])}
    const C=direct.concat(...Cgroups.map(x=>x.E)),caux=Cgroups.flatMap(x=>x.aux);
    const h=[],phi=[];for(let u=0;u<64;u++){
      h[u]=best(H,u,haux);phi[u]=best(C,u,caux);
      out.terminalStates++;out.hallAuxCuts+=2**haux.length;out.candidateAuxCuts+=2**caux.length;
    }
    const K=phi.map(x=>x-phi[0]);check(h[0]===0n,"reference baseline");
    const tables=masks.map(m=>Cgroups.map(g=>{
      const ports=g.ports.filter(p=>m>>p&1),values=new Map();
      for(let bits=0;bits<2**ports.length;bits++){let u=0;ports.forEach((p,j)=>{if(bits>>j&1)u|=1<<p});values.set(u,best(g.E,u,g.aux));out.localizedFactorEntries++;out.localizedFactorCuts+=2**g.aux.length}
      return {mask:ports.reduce((a,p)=>a|(1<<p),0),values};
    }));
    for(let u=0;u<64;u++){
      let hsum=0n,ksum=0n;
      for(let j=0;j<3;j++){
        let v=u&masks[j];hsum+=h[v];ksum+=K[v];out.blockRestrictions++;
        let f=cut(direct,v|fixed)-cut(direct,fixed);
        for(let g of tables[j])f+=g.values.get(v&g.mask)-g.values.get(0);
        check(f===K[v],"localized factor identity");out.localizedFactorChecks++;
      }
      check(hsum===h[u],"reference additivity");check(K[u]<=ksum,"normalized subadditivity");out.blockSubadditivity++;
    }
    for(let r=0;r<=3;r++){
      let upper=true,local=true,lower=true,full=true;
      for(let u=0;u<64;u++){
        if(h[u]<=BigInt(r)&&K[u]>h[u]*D)upper=false;
        if(h[u]<=BigInt(r)?K[u]<h[u]*D:K[u]<=BigInt(r)*D)lower=false;
        if(h[u]<=BigInt(r)?K[u]!==h[u]*D:K[u]<=BigInt(r)*D)full=false;
      }
      for(let m of masks)for(let u=0;u<64;u++)if((u&m)===u&&h[u]<=BigInt(r)&&K[u]>h[u]*D)local=false;
      check(upper===local,"localized upper decision");
      check((local&&lower)===full,"complete criterion");
      out.upperDecisions++;out.fullDecisions++;if(lower)out.lowerPass++;if(full){out.fullPass++;if(forest)out.forestFullPass++}if(!upper){out.upperFailures++;if(forest)out.forestUpperFailures++}
    }
    out.models++;
  }
  const n=128,weights=Array.from({length:n},(_,i)=>BigInt(i+1)),T=weights.reduce((a,b)=>a+b,0n);
  for(let a of weights){check(2n*(a<T-a?a:T-a)>0n,"large star singleton violation");out.largeStarSingletonChecks++}
  return out;
}
console.log(JSON.stringify(experiment(),null,2));
```

Actual output:
```json
{
  "models": 192,
  "forestModels": 96,
  "cyclicModels": 96,
  "hugeDenominatorModels": 64,
  "terminalStates": 12288,
  "hallAuxCuts": 55296,
  "candidateAuxCuts": 73728,
  "blockRestrictions": 36864,
  "blockSubadditivity": 12288,
  "localizedFactorEntries": 2304,
  "localizedFactorCuts": 6144,
  "localizedFactorChecks": 36864,
  "upperDecisions": 768,
  "fullDecisions": 768,
  "lowerPass": 569,
  "fullPass": 341,
  "forestFullPass": 173,
  "upperFailures": 381,
  "forestUpperFailures": 183,
  "largeStarSingletonChecks": 128,
  "errors": 0
}
```

## 5. Remaining question

Full rational FPT(r,w) on arbitrary bounded joint treewidth is still open in this research line. The current bound leaves cases of a large candidate boundary inside one connected reference component, even if w=2. The next discriminating problem is whether one can localize via a reference separator of one or a few vertices, conditioned on its bits, without losing the subadditivity argument (the all-zero anchor and nonnegative budget split are load-bearing here). A mixed anchor can produce superadditive deviation effects; do not assume conditional normalization yields nonnegative independent residuals. Seek an exact conditioned-block inequality or a counterexample and retain joint lower checks. No canonical promotion or independent review asserted.
