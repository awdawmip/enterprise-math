# General bounded-horizon Hall observer verifier via witnessed implication lattices (EC49 next after GDZ)

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External discrete Hall auxiliary model, not native physical transfer. Predecessor: 390377a8b5e52feaec0375f686cb3029928bbce6:research_notes/portable_direct/EC49GDZ_RATIONAL_WITNESS_AND_SPARSE_PARTITION_VERIFIER.md (blob 563dcf9e92d36db8a36599fe73aee423383599af). Reuse GDZ rational witnesses and GDU integer-edit observer criterion at their stated scope. Frozen seed 20261128, 350 models and 1002 queries and trajectories unchanged; no replay. New supplementary seed 20261130. BRC16943 original archive bytes not newly verified; historical physical frontier 25<=M14<=27 and next structure 2046 remain unchanged.

Behavioral sources: global canonical main 3a05ca0b0dabf78f85e9d86aceedef05f3cf05d9 (entry pair at exact SHA; P000 V4 projection verified against original blob); Enterprise Math current normative/Source 086948d2ced3f3ea99fc3072365d77f280cdde7c; P000 V5, ACTIVE worldview, joint preservation, heartbeat and residual position, portable protocol, research method. Typed branch identities retained until observer-safe certificate; no native BRC execution claimed. Backend status authenticated transport but no research authority. Topic request r4-20261129-2331Z-ec49as-topic SUCCEEDED at 2026-11-29T23:32:10.353778Z, absence of research_task_records/RS-EC49AS only at pinned Source. Owner request r4-20261129-2331Z-leased-view last observed RUNNING, retain original ID for receipt; no private own researcher identity established. Independent portable derivation, no shared CLAIM, no replacement identity. Activity/canonical integration pending.

## 1. Statement

Let P be k terminals. In a legal integer Hall model choose the already established legal root allocation. Then h(U)=sum of nonnegative integer remaining capacities and rooted positive label violations. Represent each residual unit as an indexed label l=(p_l,F_l), p_l in P, F_l subset P union {t0}, where t0 is a permanently excluded symbol. A label is violated iff p_l in U and F_l is not contained in U. Unary slack at p is represented by F={t0}. Multiple labels with identical root and support are distinct units; discard root itself from supports and empty supports. If a positive integer weighted term exceeds r+1, replace its multiplicity by r+1: for the exact low / strict high criterion the result is identical. Thus weights may be binary encoded and expanded only to min(w,r+1). Let L be the number of unit labels after this clipping, I=sum_l |F_l|. Empty label set is allowed. h(empty)=0.

For an arbitrary finite directed candidate graph with nonnegative real capacities and s,t distinct from P, write Phi(U) for the minimum s-t cut with exact terminal set U, lambda=min_U Phi(U), K(U)=Phi(U)-lambda. Let g(X,Y)=min_{U contains X, U disjoint Y} K(U), where X,Y subsets P and X intersection Y empty. Want K(U)=h(U) for h<=r and K(U)>r otherwise; also Phi(empty)=lambda, so this is exactly GDZ's offset convention. No structural assumption about auxiliary nodes or capacity precision.

**Theorem.** The following deterministic verifier is necessary and sufficient, using at most
  2 + sum_{j=1}^{r+1} binom(I,j) + (k+1) sum_{j=0}^{r} binom(I,j)
conditional or partial mincut queries (interpret binom(I,j)=0 for j>I). The additional work for a fixed witness selection is polynomial in k+I and graph size. For fixed r this is polynomial in explicit rooted Hall input and candidate graph size. Unlike GDZ section 2, no bipartition, completeness, disjointness of root supports, matching assumption or restriction to r=1 is needed.

Baseline: compute lambda and check Phi(empty)=lambda.
Lower tests: for every selection of j distinct indexed labels and one witness q_l in F_l per selected label, j=1,...,r+1, force X={p_l}, Y={q_l in P}; omit t0 from forced terminal sinks because it is already excluded. Discard X intersect Y nonempty. Query g(X,Y). For j<=r require g>=j. For j=r+1 require g>r.

Upper tests: for each such witness selection with j=0,...,r (including empty selection), form the implication digraph of ALL unselected labels, p_l -> q for q in F_l (including t0). Let cl be its forward closure. Set C0=cl(X). If C0 intersects Y union {t0}, this witness family is empty and needs no upper tests. Otherwise query K(C0)<=j and K(cl(C0 union {v}))<=j for every v in P for which that closure avoids Y union {t0}. Each closure is a subset of P. Duplicates can be removed. All these are exact fixed-terminal queries.

## 2. Proof

Necessity: any compatible U for a lower test violates at least the j distinct selected labels, hence h(U)>=j (counting multiplicity). By faithfulness, all K(U)>=j when j<=r and all K(U)>r when j=r+1. Finite minima retain the strict inequality. The baseline follows since h(empty)=0 and K is nonnegative. Every upper-test closure forces exactly the selected labels to be violated (chosen p in, chosen q out) and all other labels to be unviolated (closed under their implications); thus h=j and K=j by faithfulness.

Sufficiency: the lower tests imply for every U with h(U)>=j that K(U)>=j for j<=r, by choosing j actually violated labels and one omitted support element per label. For h>r choose r+1 such labels and get K(U)>r. K>=0 follows by definition. For h(U)=j<=r choose exactly its violated labels and one witness per label. The family of sets compatible with this selection and closed under the unselected implications is a lattice under union and intersection: all contain X, avoid Y and t0, and satisfy each implication. Every family member has h=j, hence K>=j by the already established lower tests (or nonnegativity if j=0). Its least element C0 is feasible because U is in the family. Every member U is the union of C0 and cl(C0 union {v}) over v in U: each such closure lies in U and contains v; if U empty use C0. Each generator has K<=j by upper tests. The projected graph cut K is submodular: take minimizing extensions of terminal sets A,B, use full cut submodularity and minimize their union/intersection, then subtract lambda. For two members V,W of the family with K<=j, submodularity gives K(V union W)<=K(V)+K(W)-K(V intersection W)<=j since their intersection is also in the family and K>=j there. Induction over the generators proves K(U)<=j, and the matching lower inequality establishes equality. This uses the entire witness lattice, not independent marginal additivity. All cases covered. QED.

The count follows because each selection is a size-j subset of the I incidence witnesses with distinct label indices (at most binom(I,j)); each needs at most one partial minimum and k+1 fixed minima. The closure computation can use reachability in the unselected implications. All candidate mincuts are ordinary s-t mincuts after terminal contractions; no auxiliary assignments need enumeration in the production verifier. For r=0 the upper family is just the zero-implication lattice; for r=1 arbitrary overlapping supports and saturated/unary terms are included. GDZ's O(k^3) special complete partition verifier remains preferable for that model; this generic bound does not claim to improve that specialized query count.

A stronger clipped-energy variant uses g>=r+1 in the high tests instead of g>r. Same proof gives min(r+1,K)=min(r+1,h). This keeps real observer-equivalence and clipped-energy equivalence distinct.

## 3. Complexity consequence and next route

Combine this theorem with GDZ Theorem A (same-topology rational witness, O(E log(E+2)+log(r+1)) bits per capacity). For every FIXED nonnegative integer r, the existence decision for a graph with at most E arcs preserving the full radius-r integer-edit observer of any explicitly supplied legal rooted Hall model with nonnegative integer weights lies in NP. A certificate is its topology and rational capacities; remove isolated auxiliaries so at most k+2+2E vertices. Verify the baseline, lower and upper mincuts exactly after scaling by the common denominator. For binary E, cap E at the explicit independent-support graph size: one aux per weighted label, finite root-to-aux weight and aux-to-support arcs with capacity at least that weight (unary directly to sink), so larger budgets trivially YES. Weight clipping preserves the desired criterion and avoids expansion in bit magnitude. The input must include the legal root allocation or an independently verified legal allocation; a legal allocation can also be computed by integral bipartite flow in the unweighted labelled Hall setting. This result is fixed-r membership, not polynomial-time synthesis, and the verifier grows combinatorially with variable r. No NP-hardness claim.

Optional fixed-topology LP: select one minimizing full extension witness for each upper test and baseline; lower tests are enforced with independent flow variables (not simultaneous commodities), with a shared positive margin on high tests. A finite union of polynomial-size LPs for fixed r now covers the entire rooted Hall class, not just complete partitions. Next: use witness lattices to replace the exponential family of active cut rows in GDZ's rational-witness proof by rank-controlled generators; investigate whether rational margin can be made inverse polynomial on all feasible topologies, or find an explicit topology whose best margin decays faster. The arbitrary-real quadratic edge lower bound remains open.

## 4. Executed supplementary exact experiment

The following JS enumerates 100 deterministic generated rooted models (k=3..5, L=1..5), with arbitrary directed overlaps, multiple labels and unary support t0. Six candidate graphs per model: exact direct representation with a nonzero baseline, one capacity mutation, two variants of added arcs, doubled capacities, and a random graph. All candidate capacities are half-unit numerators; exact integer sums. Every terminal and auxiliary assignment is enumerated to obtain a reference table, then compare the generic verifier against the full criterion for r=0,1,2,3. Partial mincuts are computed from the table for this test, not an independent flow solver or runtime benchmark. No frozen generator replay. Code and actual output follow.

```javascript
function experiment(){
 let seed=20261130;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
 const C={models:0,networks:0,terminalCuts:0,auxAssignments:0,horizons:0,lowerQueries:0,upperQueries:0,feasibleWitnessFamilies:0,closureChecks:0,fullStateChecks:0,faithful:0,disagreements:0,byRadius:[0,0,0,0],byRadiusFaithful:[0,0,0,0]};
 for(let m=0;m<100;m++){
 const k=3+rnd(3),L=1+rnd(5),P=(1<<k)-1,S=k+L,T=S+1,labels=[];
 for(let i=0;i<L;i++){let p=rnd(k),Q=[];for(let q=0;q<=k;q++)if(q!==p&&rnd(3)===0)Q.push(q);if(!Q.length)Q.push(k);labels.push([p,Q]);}
 C.models++;
 const h=Array.from({length:P+1},(_,u)=>labels.filter(([p,Q])=>(u>>p&1)&&Q.some(q=>!(u>>q&1))).length);
 const base=[[S,T,3]];for(let i=0;i<L;i++){let [p,Q]=labels[i];base.push([p,k+i,2]);for(const q of Q)base.push([k+i,q===k?T:q,2*L+5]);}
 for(let v=0;v<6;v++){
 let arcs=base.map(x=>x.slice());
 if(v===1){let i=rnd(arcs.length);arcs[i][2]=rnd(2*L+6)}
 if(v===2||v===3){for(let t=0;t<v-1;t++){let i=rnd(T+1),j=rnd(T+1);if(i!==j)arcs.push([i,j,rnd(7)])}}
 if(v===4){arcs=arcs.map(([i,j,w])=>[i,j,2*w])}
 if(v===5){arcs=[[S,T,rnd(5)]];for(let t=0;t<10;t++){let i=rnd(T+1),j=rnd(T+1);if(i!==j)arcs.push([i,j,rnd(7)])}}
 let vals=[];for(let u=0;u<=P;u++){let best=Infinity;for(let z=0;z<1<<L;z++){let mask=u|(z<<k)|(1<<S),c=0;for(const [i,j,w] of arcs)if((mask>>i&1)&&!(mask>>j&1))c+=w;best=Math.min(best,c);C.auxAssignments++}vals.push(best);C.terminalCuts++}
 let lambda=Math.min(...vals);C.networks++;
 for(let r=0;r<=3;r++){
 C.horizons++;C.byRadius[r]++;let full=true;for(let u=0;u<=P;u++){let val=vals[u]-vals[0];if(h[u]<=r?val!==2*h[u]:val<=2*r)full=false;C.fullStateChecks++}
 let ok=vals[0]===lambda;
 function visit(start,j,selected,X,Y){
 if(X&Y)return;
 if(j>0){let val=Infinity;for(let u=0;u<=P;u++)if((u&X)===X&&!(u&Y))val=Math.min(val,vals[u]-lambda);C.lowerQueries++;if(j<=r?val<2*j:val<=2*r)ok=false;}
 if(j<=r){
 function close(u){let last=-1;while(u!==last){last=u;for(let l=0;l<L;l++)if(!(selected>>l&1)){let [p,Q]=labels[l];if(u>>p&1)for(const q of Q)u|=1<<q;}}return u;}
 const min=close(X);if(!(min&(Y|(1<<k)))){C.feasibleWitnessFamilies++;let gens=new Set([min]);for(let p=0;p<k;p++){let u=close(min|(1<<p));if(!(u&(Y|(1<<k))))gens.add(u);}
 for(const u of gens){if(h[u]!==j)throw Error("invalid generator");C.closureChecks++;C.upperQueries++;if(vals[u]-lambda>2*j)ok=false;}}
 }
 if(j===r+1)return;
 for(let l=start;l<L;l++){let [p,Q]=labels[l];for(const q of Q)visit(l+1,j+1,selected|(1<<l),X|(1<<p),Y|(1<<q));}
 }
 visit(0,0,0,0,0);if(full!==ok){C.disagreements++;throw Error(JSON.stringify({m,v,r,labels,arcs,vals,h,full,ok}))}if(full){C.faithful++;C.byRadiusFaithful[r]++}
 }
 }
 }
 return C;
}
console.log(JSON.stringify(experiment()));
```

Actual output: {"models":100,"networks":600,"terminalCuts":10512,"auxAssignments":119424,"horizons":2400,"lowerQueries":30450,"upperQueries":26844,"feasibleWitnessFamilies":12186,"closureChecks":26844,"fullStateChecks":42048,"faithful":1211,"disagreements":0,"byRadius":[600,600,600,600],"byRadiusFaithful":[431,285,252,243]}

End of scientific note.
