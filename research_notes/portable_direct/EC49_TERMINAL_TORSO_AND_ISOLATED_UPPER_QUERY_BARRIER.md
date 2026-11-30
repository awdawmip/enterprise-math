# EC49 — Terminal-torso exact verification and hardness of isolated rational upper queries

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External directed-cut / legal rooted Hall model only; no native physical attribution. Immutable predecessor: 58aa7d92fd87e641567e621251a94fa3ae909c32:research_notes/portable_direct/EC49_FRACTIONAL_INTERFACE_DENOMINATOR_INDEPENDENT_VERIFIER.md (blob 35ad874d2f360ed96f40d7a06036f4de0d0ee023). Reuse the lower half cut-flow theorem at 184aafaf7a5ea604f519364ef9f080970ef34d26:research_notes/portable_direct/EC49_JOINT_TREEWIDTH_CUT_FLOW_PARAMETERIZED_VERIFIER.md. Original frozen seed 20261128, 350 models, 1002 query positions and trajectories remain as inherited; not replayed or repinned. Supplementary discrete checks below are separate. BRC16943 physical archive not recovered in this run; historical 25<=M14<=27 and next structure 2046 are unchanged. P000 and native scope are not changed.

Normative sources: account canonical main 3aec15997278232e0b0658fbb8699bfa0a081701 (both entry blobs checked at same immutable ref, P000 V4 projection matches canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; informed research, ACTIVE worldview residual fields, math/output policies, BRC method and journal); project main fd9dbd5443552b1444f0947b5b4e4459f8ca79d1 (P000 V5, foundation package, joint residual and portable/continuation rules, method). No own private lane capability confirmed; do not adopt owner custody profiles. Authenticated status succeeded. Original r4-20261130-0230Z-leased terminal receipt SUCCEEDED, as_of 2026-11-30T02:37:48.647843Z, 1 leased Task RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129, not ours. New topic query r4-20261130-0330Z-ec49as-topic SUCCEEDED, pinned directory absence only, Source fd9dbd5443552b1444f0947b5b4e4459f8ca79d1 observed 03:28:16.309941Z. New filtered inventory r4-20261130-0330Z-leased SUCCEEDED at same Source as_of 03:29:02.277961Z, snapshot INV-6d9123ff63cacc1221776643c68d1c3a, 550 tasks, 347 NEEDS_DISPATCH,145 COMPLETE,38 BLOCKED,20 DORMANT, LEASED empty, next_cursor null; read projection is not execution authority. Independent portable derivation, no shared CLAIM, replacement identity, formal task publication, review or promotion. Activity association and canonical integration pending.

## 1. Problem and observer

H is the explicit nonnegative integer-capacity directed graph representing legal rooted Hall h(U) by conditional minimum cuts, U subset P, h(empty)=0. C is any nonnegative rational directed candidate with shared fixed s,t and shared terminals P, disjoint auxiliaries. Phi(U) is its conditional minimum cut; K(U)=Phi(U)-Phi(empty). Check K(U)=h(U) if h(U)<=r and K(U)>r otherwise, r a nonnegative integer. As in the predecessor, first reject if min_U Phi(U)<Phi(empty); then K>=0. This is an external discrete relationship observer. The question is to remove dependence on the global fractional interface q or numerical common denominator D in a useful structural class, and to test the strategy of solving all upper threshold subproblems separately.

## 2. The terminal-torso theorem

Let T=P union {s,t}. Delete T from the undirected support of C and let A_1,...,A_m be the connected auxiliary components. Let B_i be the set of vertices of T adjacent to A_i (either direction); let b=max_i |B_i|, with b=0 for no components. There is no bound on component size, degree, internal treewidth apart from the joint width below, number of components, total fractional endpoints or capacity precision. Let w be the treewidth of the undirected union of H and C, with a supplied width-w decomposition. Define W=(w+1) max(1,b)-1.

Theorem: full exact observer verification is FPT in (r,w,b), with no numerical-denominator or global-q parameter. For a supplied decomposition, a bound is
  (2^b poly(L) + N' 2^{O(W+1)} (r+1)^2 poly(L))
  + N 2^{O(w+1)} (r+2)^{O(w+1)} poly(L),
where L is input binary size, N the supplied decomposition size and N' the size of a nice version of the transformed decomposition with arc/factor introduction nodes (polynomial in L,N and W). In particular the upper half can be checked simultaneously for every j=0,...,r with a single budget DP. The lower half is exactly the already-proved cut-flow theorem. A stronger parameter formulation for the upper half alone is the treewidth of the torso defined below; the original w,b merely upper bound it.

Proof. Partition the candidate arcs into terminal-terminal arcs E_T and the disjoint groups E_i having at least one endpoint in A_i. No arc has endpoints in two distinct A_i. For each binary assignment sigma on B_i consistent with fixed s,t, let g_i(sigma) be the conditional minimum cut of E_i, minimizing over all bits of A_i. Compute the table by at most 2^b exact rational mincuts per component, contracting the pinned sets (or pin with larger-than-total capacity); if one pinned side is empty choose all free vertices on the other side as appropriate, with the ordinary minimum convention. Components with no boundary contribute a constant zero. Nonnegative capacities and finite graphs guarantee finite attained minima. Each terminal-terminal arc contributes its usual two-bit cut factor. Thus for every terminal assignment u,
  Phi(u)=sum_{e in E_T} c_e 1_{u_tail=1,u_head=0} + sum_i g_i(u restricted B_i).
This equality is exact because conditional minimizers of disjoint auxiliary components combine without coupling; each boundary assignment is retained, not merely its cardinality or marginal. Baseline Phi(empty) is calculated from the same tables, with s=1,t=0.

Form graph J with H's vertices/edges, all terminal-terminal candidate edges, and a clique on each B_i. Transform each bag X of the original joint decomposition into
  X'=(X minus candidate auxiliaries) union union_{i:X intersects A_i} B_i .
Size <= (w+1)max(1,b). Every H vertex/edge and terminal-terminal candidate edge remains covered. Each B_i is contained in any transformed bag meeting A_i. Running intersection: the union of original occurrence subtrees of the vertices in connected A_i is a connected subtree S_i, since each edge has a covering bag. For each p in B_i, S_i intersects the original occurrence subtree of p (some incident edge has a covering bag). Therefore adding p to all S_i for its neighboring components preserves connectedness. H-only auxiliaries are unchanged. The transformed bags form a valid tree decomposition of J of width <= W; this also directly proves each factor scope has a covering bag, avoiding any unstated clique-Helly requirement. The same argument works for b=0. A different supplied decomposition of J can be used directly.

For the upper half define A_j=max{K(U):h(U)<=j}, with maximum over empty set minus infinity. The upper criterion is A_j<=j for every integer 0<=j<=r. Indeed any low-state overestimate is witnessed at j=h(U); conversely any A_j>j gives an overestimate at h(U)<=j. Maximize Phi(U) over all H cut assignments (including H auxiliaries) with raw H cut cost <=j. This is exactly equivalent to h(U)<=j because h is the attained conditional minimum: for every feasible U use an optimal H cut, and any feasible H cut certifies h(U)<=j. This is the key reason the upper-side objective is maximized while the H budget is existential, rather than requiring a rational maxflow witness in C.

On a nice decomposition of J use one bit per bag vertex (s,t fixed) and a budget d in {0,...,r}; each table entry stores the maximum exact rational sum of candidate factors introduced below the bag, among all compatible partial assignments with H arc cost exactly d. Unreachable entries have value minus infinity. Introduce a vertex by choosing its bit, forget by maximizing over the forgotten bit; introduce each H arc exactly once, adding its integral crossing cost to d and dropping d>r; introduce each candidate factor exactly once at a bag covering its scope, adding its tabulated rational value; join children with identical bag bits and add budgets and objective scores, maximize. Every H arc and candidate factor is assigned once, so no bag overlap double counts any contribution. Empty root gives exact max Phi at each raw H budget. Prefix maxima through j and subtraction of Phi(empty) give A_j for all j. The induction invariant follows from factor locality and running intersection: common assignments agree exactly on the bag, and the forgotten vertices of different children are disjoint. Nonnegative H arc costs make early budget pruning lossless. Every feasible global assignment induces a retained partial state, and conversely compatible states glue to a global assignment. State count 2^(W+1)(r+1); direct joins try (r+1)^2 budget pairs per bag assignment. Integer costs and rational sums/comparisons have polynomial bit complexity (a common denominator bit length at most the sum of input denominator bit lengths; each component optimum is an actual input cut sum). No rounding or rational flow discretization is used. The established lower-side integer H flow witness tests on the original decomposition complete verification. QED.

This is incomparable with the previous global-q theorem. For example take k consecutive ports and replace each integral unit arc p_i->p_{i+1} by two disjoint length-two paths of capacity 1/2 on every arc. The projected cut function is exactly the original unit-arc cut function for every terminal assignment; independent path minima add. Every candidate auxiliary component touches two ports, joint width bounded (bags with two consecutive ports and one auxiliary), while fractional endpoint count grows linearly. Thus the new algorithm covers arbitrarily many fractional endpoints even at fixed r,w,b=2. This example is illustrative, not a claim that the previous integral representation was unavailable.

## 3. Hardness of isolated upper-threshold optimization: a barrier to the prior algorithmic route

Proposition: for nonnegative rational C and legal H, deciding whether nu_1=min{h(U):K(U)>1} <= 1 (equivalently A_1>1) is NP-complete, even r=1, joint undirected treewidth at most 1, h identically 0, one candidate auxiliary, no nonzero baseline, and lower-side fidelity valid. This is a single upper threshold query, NOT full observer verification.

Reduction from the standard binary-encoded PARTITION decision problem. Let positive integers a_1,...,a_n, n>=2, have sum T>=2. H has no arcs, so h=0. C has one auxiliary z and, for every terminal p_i, the two opposite directed arcs p_i->z and z->p_i each of capacity 2 a_i/(T-1). Fixed s,t are isolated. The underlying undirected support is a star plus isolated vertices, treewidth 1. If x=sum_{p_i in U} a_i, choosing z outside gives cost 2x/(T-1), choosing z inside gives 2(T-x)/(T-1). Hence
  K(U)=Phi(U)=2 min(x,T-x)/(T-1).
The strict inequality K(U)>1 holds iff min(x,T-x)>(T-1)/2, equivalently 2x=T by integrality (if T odd neither is possible). The binary encoding length of all capacities is polynomial in the input; the partition answer is yes iff the query answer is yes. Membership in NP follows from a terminal subset certificate and exact rational conditional mincut. Lower verification is always satisfied because h=0 and K>=0. There is no physical or numerical approximation in the reduction. Since PARTITION is weakly NP-complete, no strong-NP-hardness claim is made.

Consequence: under P!=NP one cannot replace the earlier rational upper-query DP by an FPT(r,w) exact optimizer for every isolated nu_j or A_j. Merely bounding the number of fractional endpoints per bag does not remove this obstruction: the star has width one. Importantly the full observer verification in this reduction is trivially false for every instance (every proper nonempty U has K(U)>0=h(U)); the j=0 upper test detects it. This does not establish hardness of complete verification at fixed r,w, and the prior fixed-r witness-lattice polynomial verifier remains consistent. It also does not rule out a full algorithm that avoids unnecessary isolated threshold optimization, e.g. by exploiting successful preceding tests or the witness lattice. The next concrete problem is to obtain a precision-free FPT(r,w) joint verifier by using the constraints of earlier upper/lower equality tests instead of optimizing arbitrary individual nu_j. Alternatively seek parameterized hardness with r variable for FULL verification, not the isolated query. The terminal-torso theorem provides a valid complementary tractable class when large fractional interfaces are spatially factored. Direct component factorization is used because it exactly preserves the required min-cut observer; no positive-branch BRC projection or native coordinate transfer is asserted.

## 4. Exact supplementary experiment

Standalone JS with BigInt arithmetic. Partition enumeration covers all ordered sequences of lengths 2 through 6 with entries in {1,2,3,4}; all terminal subsets and both auxiliary assignments (two costs evaluated by the formula). The second experiment is 96 deterministic generated 4-terminal chain models, each with three disjoint two-auxiliary candidate components, direct terminal arcs, fixed s/t and two weighted rooted Hall labels. The local factorization is checked independently against exhaustive full auxiliary cuts. A path budget DP retains two previous terminal bits for Hall scopes of size at most three and checks every j=0,1,2,3 against full cut enumeration; lower side is evaluated by enumeration here to compare the combined criterion. This is a check of the factorization and upper DP invariant on the declared path family, not an execution of the general tree decomposition algorithm or native BRC. Generated cases may repeat. Huge denominators use 10^35+19; no floating arithmetic in rational costs. The partition loop uses bounded exact small integers. The finite computations support but do not replace the proofs.

```javascript
function experiment(){
  const out={partitionSequences:0,partitionTerminalCuts:0,partitionAuxCuts:0,partitionYes:0,partitionFullObserverFailures:0,torsoModels:0,hugeDenominatorModels:0,componentTableEntries:0,componentLocalCuts:0,terminalProjections:0,candidateFullCuts:0,hallFullCuts:0,upperThresholdQueries:0,upperDPTransitions:0,fullObserverDecisions:0,errors:0};
  const check=(x,m)=>{if(!x){out.errors++;throw Error(m)}};
  for(let n=2;n<=6;n++)for(let id=0;id<4**n;id++){
    let a=[],v=id;for(let i=0;i<n;i++){a.push(1+v%4);v=Math.floor(v/4)}
    let T=a.reduce((x,y)=>x+y,0),D=T-1,has=false,query=false,fullFail=false;
    for(let u=0;u<2**n;u++){
      let x=0;for(let i=0;i<n;i++)if(u>>i&1)x+=a[i];
      const k=Math.min(2*x,2*(T-x));out.partitionTerminalCuts++;out.partitionAuxCuts+=2;
      const balance=2*x===T;const violation=k>D;check(balance===violation,"partition threshold");
      has||=balance;query||=violation;fullFail||=k>0;
    }
    check(has===query&&fullFail,"partition decision");out.partitionSequences++;if(has)out.partitionYes++;if(fullFail)out.partitionFullObserverFailures++;
  }
  let seed=20261130;const rnd=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);
  const cut=(E,mask)=>E.reduce((a,[u,v,c])=>a+((mask>>u&1)&&!(mask>>v&1)?c:0n),0n);
  const min=(a,b)=>a===null||b<a?b:a;
  const max=(a,b)=>a===null||b>a?b:a;
  const fixed=1; // s=0 is inside; t=1 is outside
  const P=[2,3,4,5],portMask=u=>fixed|(u<<2);
  for(let trial=0;trial<96;trial++){
    const D=trial%3===0?10n**35n+19n:trial%3===1?101n:2n; if(D>10n**30n)out.hugeDenominatorModels++;
    let C=[],H=[],Kfac=[],Hfac=[];
    const add=(E,u,v,c)=>{if(c>0n)E.push([u,v,c])};
    const cweight=()=>BigInt(rnd(3))*D+BigInt(rnd(2))*(D-1n);
    for(let i=0;i<3;i++){
      let a=6+2*i,b=a+1,p=P[i],q=P[i+1],E=[];
      for(const [u,v] of [[p,a],[a,p],[a,b],[b,a],[b,q],[q,b],[a,1],[b,1],[0,a]])add(E,u,v,cweight());
      C.push(...E);
      const values=[];for(let u=0;u<4;u++){
        const m=fixed|((u&1)<<p)|(((u>>1)&1)<<q);let best=null;
        for(let z=0;z<4;z++){best=min(best,cut(E,m|((z&1)<<a)|(((z>>1)&1)<<b)));out.componentLocalCuts++}
        values.push(best);out.componentTableEntries++;
      }
      Kfac.push({vars:[i,i+1],values});
      const c=cweight();add(C,q,p,c);Kfac.push({vars:[i,i+1],values:[0n,0n,c,0n]});
    }
    const constCost=cweight();add(C,0,1,constCost);Kfac.push({vars:[],values:[constCost]});
    for(let i=0;i<4;i++){
      const w=BigInt(rnd(3));add(H,P[i],1,w);Hfac.push({vars:[i],values:[0n,w]});
    }
    for(let i=0;i<2;i++){
      const z=6+i,w=BigInt(1+rnd(2));add(H,P[i],z,w);add(H,z,P[i+1],w);add(H,z,P[i+2],w);
      Hfac.push({vars:[i,i+1,i+2],values:Array.from({length:8},(_,u)=>(u&1)&&((u&6)!==6)?w:0n)});
    }
    const evalFac=(F,u)=>F.reduce((a,f)=>a+f.values[f.vars.reduce((v,i,j)=>v|(((u>>i)&1)<<j),0)],0n);
    const Cfull=[],Hfull=[];
    for(let u=0;u<16;u++){
      let c=null,h=null;for(let z=0;z<64;z++){c=min(c,cut(C,portMask(u)|(z<<6)));out.candidateFullCuts++}
      for(let z=0;z<4;z++){h=min(h,cut(H,portMask(u)|(z<<6)));out.hallFullCuts++}
      check(c===evalFac(Kfac,u),"candidate component factor");check(h===evalFac(Hfac,u),"Hall factor");
      Cfull.push(c);Hfull.push(h);out.terminalProjections++;
    }
    const baseline=Cfull[0],r=3;
    // Path DP: retain the previous two terminal bits and exact Hall budget.
    let dp=new Map([["0,0",{bits:0,h:0,c:constCost}]]);
    for(let i=0;i<4;i++){
      let next=new Map();
      for(const x of dp.values())for(let b=0;b<2;b++){
        const mask=(x.bits<<1)|b; // bit zero is newest
        const at=f=>f.values[f.vars.reduce((v,k,j)=>v|(((mask>>(i-k))&1)<<j),0)];
        let h=x.h,c=x.c;
        for(const f of Hfac)if(f.vars[f.vars.length-1]===i)h+=Number(at(f));
        for(const f of Kfac)if(f.vars.length&&f.vars[f.vars.length-1]===i)c+=at(f);
        out.upperDPTransitions++;
        if(h>r)continue;
        const bits=mask&3,key=bits+","+h,old=next.get(key);
        if(!old||c>old.c)next.set(key,{bits,h,c});
      }
      dp=next;
    }
    let upperOK=true,lowerOK=true,bruteOK=true;
    for(let j=0;j<=r;j++){
      let a=null,b=null;
      for(const x of dp.values())if(x.h<=j)a=max(a,x.c-baseline);
      for(let u=0;u<16;u++)if(Hfull[u]<=BigInt(j))b=max(b,Cfull[u]-baseline);
      check(a===b,"upper budget DP");out.upperThresholdQueries++;upperOK&&=a===null||a<=BigInt(j)*D;
    }
    for(let u=0;u<16;u++){
      const h=Hfull[u],k=Cfull[u]-baseline;
      lowerOK&&=h<=BigInt(r)?k>=h*D:k>BigInt(r)*D;
      bruteOK&&=h<=BigInt(r)?k===h*D:k>BigInt(r)*D;
    }
    check((lowerOK&&upperOK)===bruteOK,"full criterion");out.fullObserverDecisions++;out.torsoModels++;
  }
  return out;
}
console.log(JSON.stringify(experiment(),null,2));
```

Actual output:
```json
{
  "partitionSequences": 5456,
  "partitionTerminalCuts": 299584,
  "partitionAuxCuts": 599168,
  "partitionYes": 2571,
  "partitionFullObserverFailures": 5456,
  "torsoModels": 96,
  "hugeDenominatorModels": 32,
  "componentTableEntries": 1152,
  "componentLocalCuts": 4608,
  "terminalProjections": 1536,
  "candidateFullCuts": 98304,
  "hallFullCuts": 6144,
  "upperThresholdQueries": 384,
  "upperDPTransitions": 2398,
  "fullObserverDecisions": 96,
  "errors": 0
}
```
