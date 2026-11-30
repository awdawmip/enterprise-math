# EC49 — Partial-minimum table equivalence, residual implication certificates, and cell-cover barrier

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External finite cut observer, not a native physical BRC experiment. Predecessor verified at 58ebbc590a3283aaac3ffa366fc5c33cb208770a:research_notes/portable_direct/EC49_TERMINAL_FLOW_ENDPOINT_MINCUT_LATTICE_VERIFIER.md (blob 6318c05c7502c8f953aec886e1e957410ae97ab8). Frozen seed 20261128, 350 models, 1002 positions and capacity trajectories unchanged; no replay. BRC16943 not recovered here, physical 25<=M14<=27 and next structure 2046 remain historical. Account canonical main b30cf020ccec75da060cf4f499927c97a7fa7865 and Source normative main f1d3c64ef2964e7e4c3de209ae306fddfe0cbf33: entry, P000, ACTIVE worldview, applicable continuation/portable and joint preservation read; entry and foundation blob metadata matched immutable snapshots. Current authenticated transport status succeeded (identity_only, no research authority). Owner query r4-20261130-0830Z-leased QUEUED; original receipt read BACKEND_IDENTITY_CHECK_UNAVAILABLE, operation_sent=false. Topic request r4-20261130-0830Z-ec49as-topic also not sent for same error. No new private identity, shared claim or formal Result. Independent portable continuation only.

## 1. Full equivalence using only bounded partial minima

Use the predecessor's exact definitions: integer nonnegative directed reference cut network H, arbitrary nonnegative rational candidate C (real case is an exact oracle statement), k free terminals P, fixed source and sink, arbitrary hidden vertices. Normalize both conditional cut functions h,K by their respective unconstrained minimum. For disjoint A,B subset P, let L(A,B) be terminal states containing A and disjoint from B. Write m_h(A,B)=min_{U in L} h(U), m_K analogously. For integer r>=0 let T_r(x)=x for x<=r, and TOP for x>r, where TOP is a distinct ordered symbol above r (not the numerical cap r). The target is pointwise T_r(h(U))=T_r(K(U)).

Theorem: pointwise target is equivalent to
T_r(m_h(A,B))=T_r(m_K(A,B))
for every disjoint A,B with |A|,|B|<=r+1. In particular no separate fixed-terminal generator mincut queries are necessary. The number of exact mincut calls is at most 2+2 C_{r+1}(k), with C_j(k) as defined in the predecessor. Each query has ordinary polynomial binary complexity for rational capacities. This is XP in r, not a general FPT theorem.

Proof: necessity follows by taking minima of finite families, because T_r is order preserving. For sufficiency first use the predecessor's sparse integral-flow endpoint lemma (section 3, exact source above). If h(U)>r, there is a containing cell with endpoint sizes <=r+1 and m_h>=r+1, so m_K>r and K(U)>r. If h(U)=j<=r, there is a containing cell L with sizes <=j and m_h=j. Its tested m_K=j, giving K(U)>=j. It remains to show K(U)<=j.

Within this cell, the nonempty candidate minimizer family F={V in L:K(V)=j} is closed under union/intersection by submodularity and the cell minimum. Any nonempty finite sublattice F of a Boolean lattice is exactly the assignments satisfying its forced inclusions, forced exclusions and all its valid binary implications p in V => q in V. Proof: let F0=intersection F, F1=union F, and for p in F1 let Fp=intersection of members containing p. An assignment satisfying these forced constraints and implications contains F0 and, for each p in it, contains Fp. Its union of F0 and all such Fp is exactly itself and belongs to F. This also handles empty assignments and all forced variables.

If U were not in F, it would violate a forced inclusion, forced exclusion, or implication. In each case refine L by pinning at most one extra included terminal p and at most one extra excluded terminal q (for an implication pin p in and q out); U remains feasible and no candidate minimizer remains feasible. The refined reference minimum is still j since U attains j and the cell is smaller. The refined candidate minimum is strictly greater than j by finiteness. Both refined endpoint sizes <=j+1<=r+1, contradicting the tested equality even at j=r, because TOP is distinct. Thus K(U)=j. QED.

Corollary: the reference truncated function is recoverable from its bounded table alone: T_r(h(U))=max of T_r(m_h(A,B)) over compatible cells with sizes <=r+1. Each term <=T_r(h(U)), and the flow endpoint lemma gives equality. Arbitrary rational candidates without the integer-reference promise need not satisfy this max reconstruction individually; the theorem instead proves uniqueness at the matching reference table.

## 2. One-flow-per-cell residual implication comparison

If the predecessor's lower-side verifier has already succeeded (for example its joint-treewidth cut-flow DP), the upper verifier can work with cells of sizes <=r only. For each such cell with m_h=j<=r, compute m_K and residual reachability after one constrained candidate maxflow. Require m_K=j and require all forced-in/out and binary implications valid in the candidate minimum lattice to be valid in the reference minimum lattice. The latter can be computed by one constrained reference maxflow: for every relevant terminal p, use reachability from super source plus p; if super sink is reachable, p is forced out; if the source alone reaches q, q is forced in; otherwise p=>q precisely when q is reachable from source plus p (unless p is forced out, when implication is vacuous). This description is unchanged by hidden nodes because residual-closed sets project to terminal sets, and their least closures give feasible raw minimum cuts whenever the super sink is avoided. Therefore implication inclusion is exactly inclusion of the projected minimum lattices. Under the lower-side condition the reverse inclusion is automatic for j<=r, since every state not reference-minimal has K>j. Endpoint coverage and lattice inclusion imply upper fidelity. There are at most 2 C_r(k) constrained flow calls in this stage, plus baselines if not cached, and polynomial reachability comparisons; no separate generator fixed-port maxflow calls. A failed implication yields a concrete reference-minimal counterexample from the corresponding least closure, or from the least reference minimum (forced inclusion) / closure of a terminal (forced exclusion). This is an alternative verifier, not a claim that all previous algorithms are uniformly slower. In particular specialized sparse Hall models can use fewer cells.

## 3. Sharp endpoint order and obstruction to literal representative-cell coverage

For r>=0 and k>=r+1, take h(U)=|U| and K(U)=min(|U|,r), using unit arcs from each terminal to fixed t for h; candidate has unit arcs from terminals to hidden z and one arc z->t of capacity r. Both baselines are zero and the joint underlying graph after removing fixed s,t is a forest (star). For every cell, m_h=|A|, m_K=min(|A|,r). Thus every cell with |A|<=r matches exactly, even if |B| is unrestricted, but every U of size r+1 has h=r+1, K=r. All low states are correct. Reversing every arc and swapping fixed source and sink gives h(U)=k-|U| and the symmetric example showing |B|<=r is insufficient even with |A| unrestricted. This proves each endpoint-order bound r+1 is separately necessary for the unrestricted partial-minimum-table criterion. It does not prove a lower bound on every adaptive algorithm or every possible compressed query family.

A separate obstruction applies directly to the predecessor's proposed representative-cell cover. For h(U)=|U|, each cell has exactly one reference minimizer, namely A. Covering every h(U)=r state by cells in which it is a reference minimizer therefore requires at least binom(k,r) distinct cells, even when allowing arbitrary endpoint sizes. This cannot be bounded by f(r) k^c with a universal c: choose fixed r>c and let k grow. It already holds for a unary reference forest. Thus the literal strategy of covering all low states by polynomially many actual minimum cells cannot deliver FPT in r, even at treewidth one. This is a barrier to that representation, not to FPT verification: modular h upper fidelity can be checked by singleton comparisons via submodularity, and lower fidelity via the earlier cut-flow method. A successful FPT scheme must exploit a stronger inference mechanism rather than enumerate a representative cover of all low-state minima.

Next question: use the implication criterion plus reference-separator inference to detect a violated implication without listing endpoint cells. Seek an inference basis smaller than a literal minimum-cell cover. The full FPT(r,w) problem and native physical transfer remain open.

## 4. Actual exact supplementary computation

The following JavaScript executed in this round. It uses BigInt exact raw cut enumeration, not a new maxflow benchmark. It independently compares full-state fidelity with bounded partial-minimum tables on 120 deterministic small directed graph pairs (3..6 terminals, 1..3 hidden vertices, positive baseline edge and six candidate variants). It also checks reconstruction and explicit refined-cell witnesses and both sharp endpoint constructions for r=0..5. These are new supplementary tests; no original frozen experiment rerun. General conclusions follow from the proofs above, not finite extrapolation.

```javascript
function experiment(){
 const out={models:0,largeDenominatorModels:0,rawCuts:0,states:0,cells:0,horizons:0,faithful:0,referenceRecoveryChecks:0,refinementWitnessChecks:0,sharpExamples:0,sharpCellChecks:0,disagreements:0};
 let seed=20261130;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
 const pop=x=>{let s=0;while(x){x&=x-1;s++}return s};
 const min=a=>a.reduce((x,y)=>x<y?x:y);
 function values(k,m,E){let n=k+m+2,V=[];for(let u=0;u<(1<<k);u++){let best=null;for(let a=0;a<(1<<m);a++){let mask=u|(a<<k)|(1<<(n-2)),c=0n;for(let [v,w,q] of E)if((mask&(1<<v))&&!(mask&(1<<w)))c+=q;out.rawCuts++;if(best===null||c<best)best=c}V.push(best)}let b=min(V);return V.map(v=>v-b)}
 function test(k,H,K,D,maxR,sharp=false){
  let P=(1<<k)-1,N=P+1,cells=[],map=new Map();
  for(let A=0;A<=P;A++)for(let B=0;B<=P;B++)if(!(A&B)){
   let U=[];for(let u=0;u<=P;u++)if((u&A)===A&&!(u&B))U.push(u);
   let hm=min(U.map(u=>H[u])),km=min(U.map(u=>K[u])),c={A,B,a:pop(A),b:pop(B),U,hm,km};cells.push(c);map.set(A*N+B,c);
  }
  if(!sharp){out.cells+=cells.length;out.states+=N;}
  for(let r=0;r<=maxR;r++){
   const R=BigInt(r),S=R*D;
   const match=c=>c.hm<=R?c.km===c.hm*D:c.km>S;
   const bounded=c=>c.a<=r+1&&c.b<=r+1;
   let full=H.every((v,u)=>v<=R?K[u]===v*D:K[u]>S);
   let table=cells.filter(bounded).every(match);
   if(table!==full){out.disagreements++;throw Error("table equivalence")}
   if(!sharp){out.horizons++;if(full)out.faithful++}
   let rec=Array(N).fill(0n);
   for(let c of cells.filter(bounded)){let v=c.hm>R?R+1n:c.hm;for(let u of c.U)if(v>rec[u])rec[u]=v}
   for(let u=0;u<N;u++){if(rec[u] !== (H[u]>R?R+1n:H[u]))throw Error("reference reconstruction");if(!sharp)out.referenceRecoveryChecks++}
   for(let c of cells)if(c.a<=r&&c.b<=r&&c.hm<=R&&c.km===c.hm*D){
    for(let u of c.U)if(H[u]===c.hm&&K[u]>c.km){
     let found=false;
     const ins=[0],outs=[0];for(let i=0;i<k;i++){let x=1<<i;if(u&x)ins.push(x);else outs.push(x)}
     for(let p of ins)for(let q of outs){let z=map.get((c.A|p)*N+(c.B|q));if(z.hm===c.hm&&z.km>c.km)found=true}
     if(!found)throw Error("missing refinement");if(!sharp)out.refinementWitnessChecks++;
    }
   }
  }
  return cells;
 }
 for(let t=0;t<120;t++){
  let k=3+t%4,m=1+Math.floor(t/4)%3,n=k+m+2,D=t%3===0?10n**35n+19n:t%3===1?7n:2n,E=[];
  for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j&&rnd(4)===0)E.push([i,j,BigInt(1+rnd(4))]);E.push([n-2,n-1,1n+BigInt(rnd(6))]);
  let C=E.map(([i,j,c])=>[i,j,c*D]);
  switch(t%6){case 1:C[rnd(C.length)][2]+=1n;break;case 2:C[rnd(C.length)][2]=0n;break;case 3:for(let j=0;j<3;j++)C.push([rnd(n),rnd(n),1n+BigInt(rnd(5))]);break;case 4:for(let e of C)e[2]*=2n;break;case 5:C.push([rnd(k),rnd(k),D]);break}
  test(k,values(k,m,E),values(k,m,C),D,3);out.models++;if(D>100n)out.largeDenominatorModels++;
 }
 // Both endpoint bounds are individually necessary. These are exact cut functions of unary arcs and a one-hub truncation.
 for(let r=0;r<=5;r++)for(let rev=0;rev<2;rev++){
  let k=r+2,P=(1<<k)-1,H=[],K=[];
  for(let u=0;u<=P;u++){let j=pop(rev?P^u:u);H.push(BigInt(j));K.push(BigInt(Math.min(j,r)))}
  let cells=test(k,H,K,1n,r,true);
  for(let c of cells){if((rev?c.b:c.a)<=r){if(c.hm!==c.km)throw Error("sharp cell failed");out.sharpCellChecks++}}
  if(H.every((v,u)=>v<=BigInt(r)?K[u]===v:K[u]>BigInt(r)))throw Error("sharp witness missing");out.sharpExamples++;
 }
 return out;
}
console.log(experiment());
```

Actual output:
```json
{
  "models": 120,
  "largeDenominatorModels": 40,
  "rawCuts": 33600,
  "states": 3600,
  "cells": 32400,
  "horizons": 480,
  "faithful": 336,
  "referenceRecoveryChecks": 14400,
  "refinementWitnessChecks": 550,
  "sharpExamples": 12,
  "sharpCellChecks": 6432,
  "disagreements": 0
}
```
