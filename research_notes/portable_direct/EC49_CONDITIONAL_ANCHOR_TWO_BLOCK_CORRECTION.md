# EC49 — Correction of conditional anchor localization; exact two-block repair and balanced grouped recursion

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. This is an author correction, not independent review or canonical admission. External directed-cut rooted Hall observer only. Predecessor actual bytes: 4bf0b386cfba6ba18e206bb0aa12f02d73c8df2e:research_notes/portable_direct/EC49_CONDITIONAL_ANCHOR_TERMINAL_SEPARATOR_VERIFIER.md (blob b1f09dd8475286e5145b20b7c8c8bd3502072933). Preserve seed 20261128, 350 frozen models, 1002 positions and original capacity trajectories; no replay or repin. BRC16943 archive not recovered; historical physical bound 25<=M14<=27, next structure 2046 unchanged. Direct exact graph arithmetic is external, not typed native BRC.

Normative snapshots: account main bb91e6b60b194be728e0c2aaea2931d4fde45b9c, immutable entry hashes matched; P000 V4, ACTIVE worldview human and machine fields matched. Project main 99b618bd714280314cf26547d644d5c4b01b50a4, P000 V5, continuation/portable and research method matched; joint preservation and Heartbeat companions read. Prior owner receipt r4-20261130-0527Z-leased SUCCEEDED with historical empty LEASED at 05:28:56 UTC. New topic r4-20261130-0625Z-ec49as-topic SUCCEEDED, no canonical publication directory for RS-EC49AS at 06:27:12 UTC on project main above. New owner r4-20261130-0625Z-leased SUCCEEDED, as-of 06:28:00.731425 UTC, 550 tasks, LEASED empty, counts 347 NEEDS_DISPATCH,145 COMPLETE,38 BLOCKED,20 DORMANT. Status authenticates client only, not own research authority; no shared CLAIM, substitute identity or owner mutation. Activity association and canonical integration pending.

## 1. Exact falsification of the predecessor's single-block lemma

Predecessor section 1 uses K(U)<=K(U cap A)+K(U cup A)-K(A). Submodularity gives the opposite inequality. This is load-bearing, not a typographical issue.

Use terminals p,a,b, fixed sink t, reference arcs p->a, b->p, b->t, each unit. Thus h(U)=p(1-a)+b(1-p)+b, with bits indicated by their terminal names. Reference terminal support is a tree with center p, no hidden reference auxiliaries. Candidate replaces b->p by a rooted two-target hyperarc b->{p,a}, represented by unit arcs b->z, z->p, z->a, z hidden. Keep p->a and b->t. Its exact projection is K(U)=p(1-a)+b+b(1-pa)=h(U)+pb(1-a). Both have zero normalization at empty. This is a legal rooted Hall construction with unit labels (unary b->t is permanent exclusion). For radius r=2, all states have h<=2, and K>=h globally. In p=0 cell choose A=empty; in p=1 cell A={p,a} is the unique reference minimizer. Every state differing from A only in one of the two leaf blocks has K=h in either cell. But U={p,b} has h=2, K=3. Therefore the original conditional-anchor test accepts a false model even after the lower side passes. The predecessor's centroid recursion (root center p, then singleton leaves) also accepts it. Exact h table in bit order p,a,b is [0,1,0,0,2,2,2,1]; K is [0,1,0,0,2,3,2,1]. The one-block conditional-relative-boundary theorem and recursive upper proof must not be reused as stated. The same-direction argument and earlier common-empty-anchor block theorem are not refuted by this counterexample.

## 2. Repair: two-block deviations suffice with the global lower certificate

Let cell fix outside terminals, and active variables partition into disjoint blocks P_i, with submodular reference h=c+sum_i h_i(U_i) and candidate K submodular (normalized projected cuts satisfy this). Assume for every state of the cell with h<=r, K>=h (available from global lower fidelity). Let A minimize h in the cell, m=h(A); if m>r there is nothing to check. The exact upper fidelity on the cell is equivalent to checking K(V)<=h(V) for all low V differing from A in at most TWO blocks. This includes A and all one-block deviations. Necessity trivial.

Proof of sufficiency: take any U with h(U)<=r, l blocks. l<=2 trivial. Write U_i=U cap P_i and A_i similarly. Minimality of A makes every block increment above A nonnegative. Submodularity of h_i and minimality of A_i imply h_i(U_i cap A_i)<=h_i(U_i): the union/intersection sum is <=h_i(U_i)+h_i(A_i), and the union value is >=h_i(A_i). Consequently each state assembled from choices A_i, U_i, U_i cap A_i has h<=h(U)<=r.

Let W=U cap A (outside fixed bits unchanged). For every i let X_i be W with its i-th block replaced by U_i. These sets have pairwise intersection W and union U. Disjoint modifications and additive h give h(U)=sum_i h(X_i)-(l-1)h(W). Submodularity of K gives K(U)<=sum_i K(X_i)-(l-1)K(W). Lower certificate pays K(W)>=h(W).

To bound K(X_i), take T_i equal to A except block i set to U_i. For every j!=i define T_ij equal to T_i except block j set to U_j cap A_j. All T_ij are at most two-block deviations; all are low. Their pairwise unions equal T_i and their intersection equals X_i. Repeated submodularity gives K(X_i)<=sum_{j!=i}K(T_ij)-(l-2)K(T_i). By local upper tests K(T_ij)<=h(T_ij) and lower K(T_i)>=h(T_i). Additivity of h gives sum_{j!=i}h(T_ij)-(l-2)h(T_i)=h(X_i). Therefore K(X_i)<=h(X_i). Substitute into first inequality to get K(U)<=h(U). QED.

This recovers arbitrary mixed upward/downward joint states without reversing submodularity. The two-block order is sharp in general (section 1). No need to assume h_i monotone or that candidate is additive. Exact lower on the intermediate states is a real hypothesis, not implied by submodularity. Upper-only use without a lower certificate is not asserted.

## 3. Corrected conditional relative boundary complexity

In the predecessor's terminal separator setting, condition on all 2^s assignments, compute minimizing reference anchor, skip if m>r, then restrict to unions of at most two reference blocks, pinning all other terminals at the anchor. The number of such restrictions is O(|P|^2). If the original conditional per-block candidate auxiliary boundary is b_c, the union has boundary <=2 b_c. Apply the same exact component-table and budget DP construction on each restricted union, not a one-block restriction. For each candidate auxiliary component its table has at most 2^(2 b_c) entries; the transformed joint width is <=(w+1)max(1,2 b_c)-1. Check all low states in the union via the integer reference raw-cut budget DP, keeping the original normalization. The reference h remains the projected reference mincut because only actual terminals are pinned, not hidden reference vertices. With the earlier global lower cut-flow verifier (used at its stated scope), the complete rational verifier is FPT(r,w,s,b_c), polynomial in input binary length and with no denominator-size parameter. Thus the complexity class survives, but the predecessor's actual one-block decision procedure does not. The DP proof is inherited only for the correct restricted problem; no general DP runtime experiment here.

## 4. Balanced grouped recursion restores the all-terminal reference XP theorem

Naively recursing on all pairs of components risks n^{O(log n)} branches even for a tree with unbounded degree. Avoid this by grouping small reference components into a bounded number of blocks before applying section 2.

For an active terminal set of size n>=8 in a reference graph of treewidth t with no hidden reference vertices except fixed source/sink, use a supplied decomposition. Work on the induced active graph, dropping fixed vertices (their contributions become unary/constant). A weighted centroid bag of a tree decomposition is a balanced vertex separator: assign each active vertex to one containing bag and use a centroid of the weighted tree; a surviving component lies in one tree side, hence has at most half the vertex weight. Repeat on components larger than n/8 for three rounds, with induced decompositions. At most seven such components per round; at most 21 bags, so |S|<=21(t+1). Every remaining component has at most n/8 vertices. Greedily next-fit pack these components into disjoint groups of size <=n/4 (integer sizes and rational thresholds); each nonfinal group has size >n/8, hence at most eight groups. Their union covers all remaining vertices; each union of at most two groups has <=n/2 active vertices. For n<8 enumerate.

For each of 2^|S| separator assignments, compute a minimizing reference anchor via constrained mincut, skip m>r, check anchor and recursively verify the cell restricted to each singleton or pair of groups with all outside bits pinned to that anchor. (If no groups, only anchor.) The two-block theorem proves the induction, under the globally established lower certificate. At most 36 group children per assignment, depth O(log n). All per-context operations are polynomial exact mincuts and binary comparisons; grouping and separator construction polynomial given the decomposition. Hence upper work conditional on lower is n^{O(t+1)} poly(L), independent of numerical radius and candidate treewidth, denominator and auxiliary boundary. In particular for arbitrary reference trees/forests (unbounded degree allowed), the upper component is polynomial. For fixed t, combine with global lower FPT(r,w) to obtain full FPT(r,w) on this fixed-reference-width all-terminal subclass. For variable t the exponent depends on t; no FPT(t) claim. The grouping repair also works for supplied bounded-size balanced terminal-only separators in models with reference hidden vertices, provided separability holds on the resulting terminal groups.

## 5. Supplementary exact experiment

The following JavaScript was actually executed. It includes the explicit counterexample and 240 independently seeded seven-terminal reference-tree cases (three two-terminal branches, rational candidate capacities, 80 with D=10^35+19). For all radii 0..6 and every terminal assignment, enumerate the two states of the single candidate auxiliary. Check full fidelity, the lower certificate, and conditional one-/two-block tests, selecting the smallest numerical minimizing anchor. This verifies the finite two-block test, not the general grouped recursion or its runtime. No frozen original experiment replayed.

```javascript
function check(){
  const cut=(E,u)=>E.reduce((v,[i,j,c])=>v+(((u>>i)&1)&&!((u>>j)&1)?c:0n),0n);
  function values(n,H,C,D){const h=[],K=[];for(let u=0;u<(1<<n);u++){h.push(cut(H,u));K.push([cut(C,u),cut(C,u|(1<<(n+1)))].reduce((a,b)=>a<b?a:b))}const base=K[0];return [h,K.map(x=>x-base)]}
  const out={explicit:null,models:0,terminalStates:0,auxAssignments:0,radiusCases:0,lowerPass:0,fullPass:0,cells:0,singleChecks:0,pairChecks:0,oldFalseAccept:0,pairMismatches:0};
  function test(n,H,C,D,blocks,explicit=false){
    const [h,K]=values(n,H,C,D),P=(1<<n)-1;out.models++;out.terminalStates+=P+1;out.auxAssignments+=2*(P+1);
    const result=[];
    for(let j=0;j<=6;j++){let r=BigInt(j),lower=true,full=true,single=true,pair=true;
      for(let u=0;u<=P;u++){if(h[u]<=r?K[u]<h[u]*D:K[u]<=r*D)lower=false;if(h[u]<=r?K[u]!==h[u]*D:K[u]<=r*D)full=false}
      for(let p=0;p<2;p++){out.cells++;let A=p;for(let u=p;u<=P;u+=2)if(h[u]<h[A])A=u;
        if(h[A]>r)continue;
        if(K[A]!==h[A]*D){single=false;pair=false}
        for(let u=p;u<=P;u+=2){if(h[u]>r)continue;const d=blocks.filter(b=>((u^A)&b)!==0).length;
          if(d<=1){out.singleChecks++;if(K[u]>h[u]*D)single=false}
          if(d<=2){out.pairChecks++;if(K[u]>h[u]*D)pair=false}
        }
      }
      out.radiusCases++;if(lower)out.lowerPass++;if(full)out.fullPass++;
      if(lower&&single&&!full)out.oldFalseAccept++;
      if((lower&&pair)!==full){out.pairMismatches++;throw Error("pair mismatch")}
      if(explicit&&j===2)out.explicit={h:h.map(String),K:K.map(String),lower,single,pair,full};
    }
  }
  test(3,[[0,1,1n],[2,0,1n],[2,3,1n]],[[0,1,1n],[2,3,1n],[2,4,1n],[4,0,1n],[4,1,1n]],1n,[2,4],true);
  let seed=20261130;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
  for(let trial=0;trial<240;trial++){const n=7,t=7,z=8,D=trial%3===0?10n**35n+19n:trial%3===1?101n:2n;
    const H=[];for(const [i,j] of [[0,1],[1,2],[0,3],[3,4],[0,5],[5,6]]){H.push([i,j,BigInt(1+rnd(3))],[j,i,BigInt(rnd(3))])}
    for(let i=0;i<n;i++)H.push([i,t,BigInt(rnd(3))]);
    let C=H.map(([i,j,c])=>[i,j,c*D]);const mode=trial%5;
    if(mode===0)for(let i=0;i<n;i++)C.push([z,i,D-1n]);
    if(mode===1)for(let i=0;i<n;i++)C.push([i,z,BigInt(rnd(4))+1n],[z,i,BigInt(rnd(4))+1n]);
    if(mode===2){const e=C[rnd(12)],c=e[2],i=e[0],j=e[1];e[2]=0n;C.push([i,z,c],[z,j,c],[z,(j+2)%n,c])}
    if(mode===3){const e=C[rnd(C.length)];if(e[2]>0n)e[2]-=1n;C.push([rnd(n),rnd(n),1n])}
    if(mode===4){for(let i=0;i<n;i++)C.push([i,z,BigInt(rnd(3))*D+1n],[z,i,BigInt(rnd(3))*D+1n])}
    test(n,H,C,D,[6,24,96]);
  }
  return out;
}
console.log(check());
```

Actual output:
```json
{
  "explicit": {
    "h": [
      "0",
      "1",
      "0",
      "0",
      "2",
      "2",
      "2",
      "1"
    ],
    "K": [
      "0",
      "1",
      "0",
      "0",
      "2",
      "3",
      "2",
      "1"
    ],
    "lower": true,
    "single": true,
    "pair": false,
    "full": false
  },
  "models": 241,
  "terminalStates": 30728,
  "auxAssignments": 61456,
  "radiusCases": 1687,
  "lowerPass": 1575,
  "fullPass": 794,
  "cells": 3374,
  "singleChecks": 12669,
  "pairChecks": 24440,
  "oldFalseAccept": 8,
  "pairMismatches": 0
}
```

## 6. Next frontier

Hidden reference separators remain open: the projected reference h(U) can be strictly below the raw cut cost conditioned on a hidden separator, including at the intermediate W and T_i required in section 2. Do not impose K>=raw conditional cost based on the true lower certificate. Investigate certified optimal hidden assignments on these anchor states, or a slack-paying extension retaining the exact joint residual. Seek FPT rather than XP in variable terminal separator width without dropping necessary two-block contexts. Preserve the explicit counterexample and do not repeat the invalid one-block proof. No native physical increment.
