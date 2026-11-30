# EC49 — Denominator-independent exact verification with a bounded fractional interface

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External directed cut / rooted Hall model only. This continues the exact frozen predecessor 184aafaf7a5ea604f519364ef9f080970ef34d26:research_notes/portable_direct/EC49_JOINT_TREEWIDTH_CUT_FLOW_PARAMETERIZED_VERIFIER.md (blob 674a298e376740dd9751ed3df0f8741b32a4b13f). Reuse its integer-flow witness and lower-separation theorem; this note addresses the rational upper half without a common-denominator parameter, when the fractional interface is bounded. Original seed 20261128, 350 models, 1002 query positions and trajectories unchanged, not replayed. The separate experiment below is a new supplementary exact check, not an independent review or physical BRC computation. BRC16943 bytes not recovered; historical native frontier 25<=M14<=27, next structure 2046, unchanged.

Normative reads: account main 9501580f1872add7b6ff9a1749e1cca1f7034fbc (both entries verified at same immutable ref, global P000 V4, ACTIVE worldview, task/informed research entries, math/output rules and journal); project main cdbcf67c618f0ce97233476ebdc0f0abad0942a7 (P000 V5, heartbeat, joint relation, residual position, continuation/portable/method). Transport status succeeded, no own private research capability verified. Topic receipt r4-20261130-0230Z-ec49as-topic SUCCEEDED, Source 703e36c1bc7a52a0e4110845d486ad73d3831bb5 as of 2026-11-30T02:31:02.807095Z; publication directory RS-EC49AS absent, not a native owner evaluation. LEASED query r4-20261130-0230Z-leased was WAITING_RESOURCE / EVENT_READ_CONTROL_BUSY at original receipt observation; resume/read that ID only, no replay. Independent portable derivation; no shared CLAIM, replacement identity or formal task creation. Activity and canonical integration separate pending.

## 1. Statement

Let H be the explicit directed integer-capacity representation of a legal rooted weighted Hall function h(U) from the predecessor. Let C be any finite directed nonnegative rational candidate graph sharing terminals P and fixed s,t with H; auxiliaries disjoint. Let Phi(U) be C's conditional cut minimum and K(U)=Phi(U)-Phi(empty). The observer criterion is K(U)=h(U) for h(U)<=r and K(U)>r otherwise, r a nonnegative integer. Coalesce parallel directed arcs and delete loops before defining parameters. Let F be the vertices incident to at least one nonintegral capacity in C, q=|F|, and f the number of nonintegral arcs, so f<=q(q-1) for the coalesced graph. Fixed s,t may be in F. Let w be joint undirected treewidth of H and C (including terminals and fixed endpoints), N size of a supplied nice edge-introducing tree decomposition, L total binary encoding length. All arithmetic below is exact rational arithmetic.

Theorem: full verification is FPT in (r,w,q), independent of the numerical common denominator D. A direct implementation has time
N * 2^{O(w+q+1)} * (r+q^2+2)^{O((w+2)*2^q)} * poly(L)
on the supplied decomposition. The bound includes all lower and upper tests and fractional-interface assignments; standard FPT treewidth preprocessing can be added if a decomposition is not supplied. In particular it holds for a constant number of fractional arcs regardless of denominators, topology or lengths of integral-capacity paths. This is not an unrestricted rational FPT result with q omitted.

## 2. Integer-first normalization preserves the fractional interface

First compute m=min_U Phi(U) by unrestricted mincut and Phi(empty) by fixed-terminal mincut. If they differ, a minimizer U of Phi gives K(U)<0, violating the criterion since h>=0; reject. Assume equality. Decompose each coalesced capacity c_e=floor(c_e)+delta_e with 0<=delta_e<1. Let J be the integer floor network. Compute an integral maximum s-t flow of value m0 in J, and its nonnegative integer residual graph R (coalesce reverse and forward residual arcs). For each cut S with s in S,t outside S, the R-cut value is J-cut value minus m0 by net-flow conservation. Add the original fractional remainders to R on their original directed arcs, to obtain C0=R+delta. For every such cut C0(S)=C(S)-m0, hence every conditional minimum Phi0(U)=Phi(U)-m0 and
K(U)=Phi0(U)-b0, b0=m-m0.
Since C>=J, b0>=0. Taking an optimal J-cut, the extra fractional cost is at most sum_e delta_e<=f, so b0<=f (strict if f>0).
Crucially, this normalization introduces no new fractional endpoint: all newly created residual arcs are integer, and all fractional remainders stay on their original endpoints. Underlying undirected edges are unchanged or reversed. In contrast, normalizing by a rational maxflow may spread fractional residual capacities along arbitrarily long originally integral paths. The small fractional baseline b0, rather than the possibly huge m, controls the required flow levels.

## 3. Exact profile on the fractional interface

For a fixed terminal projection U, enumerate assignments sigma:F->{0,1} consistent with U and fixed s,t. Define delta(sigma)=sum_{e=(u,v)} delta_e * 1_{sigma(u)=1,sigma(v)=0}. Define R_sigma(U) as the integer minimum cut of R with all terminals and F pinned to their specified sides. Then exactly
K(U)=min_{sigma consistent} [R_sigma(U)+delta(sigma)]-b0.
All auxiliary states are covered by the assignments. Conversely, each conditional integer minimum extends its assigned interface and attains the corresponding fractional cost.

For integer j>=0, set T_sigma=j+b0-delta(sigma). If T_sigma<0, the condition R_sigma(U)>T_sigma is automatic. Otherwise put b_sigma=floor(T_sigma)+1. Since R_sigma(U) is integral,
K(U)>j iff every consistent nonautomatic sigma satisfies R_sigma(U)>=b_sigma.
Moreover 1<=b_sigma<=j+f+1. This converts arbitrarily fine strict inequalities into a bounded list of bounded integer flow witnesses, with exact threshold decisions performed once from the rational interface costs. There is no rounding of the candidate or alteration of the observer. Equality at the threshold is handled by the +1 after the floor. Cases f=0,q=0 give the predecessor integral witness (b0=0).

## 4. Simultaneous integer witnesses over the same terminal projection

For each j in 0..r and each assignment alpha on F intersect P, force those terminal bits in the H objective. Enumerate the interface assignments sigma extending alpha and the fixed s,t, at most 2^q; discard automatic ones. For each remaining sigma use an independent integer flow in R of supply b_sigma from the pinned source-side vertices (s, U and sigma's inside F) to the pinned sink-side vertices (t, P minus U and sigma's outside F). All other R auxiliaries must have zero divergence. The predecessor's contracted-terminal integral maxflow lemma applies also to these pinned auxiliary vertices: a cut lower bound iff such a flow exists; choose b_sigma simple unit paths, giving incoming and outgoing totals each <=b_sigma at every vertex. There is no shared capacity consumption across copies: they certify distinct conditional minima, not concurrent traffic. All share exactly the same U, which is essential.

Run the predecessor's nice-decomposition cut-flow DP with H as objective, adding a divergence coordinate d_v^(sigma) in [-b_sigma,b_sigma] for each witness copy at each R vertex in the bag, and a forgotten supply total z_sigma in [0,b_sigma]. Keep the single set of cut bits for H vertices/shared terminals. At introduce vertex initialize balances zero and enforce alpha. At introduce H arc add its exact cost if it crosses. At introduce R arc independently choose each copy's integral flow in [0,min(capacity,b_sigma)], update its two balances, and reject out-of-range coordinates. At forget R vertex enforce divergence sign from the common terminal bit or fixed sigma membership, or zero if unpinned auxiliary; add source-side divergence to z_sigma. At join agree on cut bits, add balances, supply totals and objective costs, enforce bounds. At empty root require all z_sigma=b_sigma. If there are no witness copies the condition is vacuous. Each objective arc is introduced once; no virtual terminal edges or cross-copy edges are inserted in the decomposition.

Soundness: an accepted state gives a common U and all integer flows, so K(U)>j by the profile theorem; objective cost>=h(U). Completeness: for any such U choose an optimal H cut and independently choose simple unit-path witnesses for each sigma; every partial balance and supply coordinate respects its bound, so the state restrictions survive every transition. Minimizing over alpha gives nu_j=min{h(U):K(U)>j}, with empty minimum infinity. The upper condition is nu_j>j for every 0<=j<=r.

The number of states is at most 2^(w+1)*[(2B+1)^(w+1)*(B+1)]^M with B=r+f+1, M<=2^q. Joins square the state count and arc introduction has at most (B+1)^M flow choices. Multiply by the number <=2^q of alpha choices and r+1 tests; absorb r+1 into the parameter factor. This yields the theorem's stated bound since f<=q(q-1). The original lower-half tests mu_j can reuse the predecessor algorithm with normalized rational C as objective and integer H as witness; alternatively use C0 as objective and subtract b0. The lower half is already FPT in (r,w) independent of q and denominator. Computing floors, sums, m, m0 and the thresholds and comparing objective costs takes polynomial bit complexity in L; rational common-denominator bit length at most the sum of the input denominator bit lengths. Coalescing and building residual graphs preserve w. Thus the bound includes the representation and exact arithmetic overhead, not just state counting.

## 5. Exact supplementary check

The following standalone JS program (Node or compatible JS runtime, BigInt) was executed in the research session. It compares the profile and threshold criterion with full exact cut enumeration, using independent integer Edmonds-Karp maxflows for every pinned interface assignment. Random and structured inputs use fixed seed 20261130. Capacities are scaled by D; D is as large as 10^35+19. It checks integer-first residual identities on every admissible full cut, mincut/flow agreement, exact strict threshold tests and observer classification across r=0,1,2,3. Structured instances include legitimate fractional perturbations, overestimation, positive fixed baseline and integer flow. This is a finite check of the reduction, not an executed benchmark of the asymptotic simultaneous-flow tree-decomposition DP. The latter is proved above by its transition invariant.

```javascript
function experiment() {
  let seed=20261130;
  function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
  const n=7, P=[2,3,4], s=0,t=1;
  const zero=()=>Array.from({length:n},()=>Array(n).fill(0n));
  function flow(C,A,B) {
    const N=n+2, S=n,T=n+1, R=Array.from({length:N},()=>Array(N).fill(0n));
    let sum=1n;
    for(let u=0;u<n;u++)for(let v=0;v<n;v++){R[u][v]=C[u][v];sum+=C[u][v]}
    for(const u of A)R[S][u]=sum;
    for(const u of B)R[u][T]=sum;
    let val=0n;
    while(true){
      const prev=Array(N).fill(-1),queue=[S];prev[S]=S;
      for(let i=0;i<queue.length&&prev[T]<0;i++)for(let v=0;v<N;v++)if(prev[v]<0&&R[queue[i]][v]>0n){prev[v]=queue[i];queue.push(v)}
      if(prev[T]<0)break;
      let d=sum;for(let v=T;v!==S;v=prev[v])if(R[prev[v]][v]<d)d=R[prev[v]][v];
      for(let v=T;v!==S;v=prev[v]){let u=prev[v];R[u][v]-=d;R[v][u]+=d}val+=d;
    }
    return [val,R.slice(0,n).map(x=>x.slice(0,n))];
  }
  function cut(C,z){let v=0n;for(let i=0;i<n;i++)if(z>>i&1)for(let j=0;j<n;j++)if(!(z>>j&1))v+=C[i][j];return v}
  function brute(C,A,B){let a=A.reduce((m,u)=>m|(1<<u),0),b=B.reduce((m,u)=>m|(1<<u),0),best=null;for(let z=0;z<(1<<n);z++)if((z&a)===a&&!(z&b)){let v=cut(C,z);if(best===null||v<best)best=v}return best}
  function assert(x){if(!x)throw Error("assertion failure")}
  let out={randomNetworks:0,structuredNetworks:0,normalizationRejected:0,normalizationPassed:0,positiveBaseline:0,nonzeroFloorFlow:0,hugeDenominatorNetworks:0,cutIdentityChecks:0,terminalStates:0,conditionedIntegerFlowChecks:0,strictThresholdChecks:0,automaticThresholds:0,observerDecisions:0,faithful:0,errors:0,maxFractionalEndpoints:0};
  for(let c=0;c<300;c++){
    const D=c%3===0?10n**35n+19n:c%3===1?101n:2n;
    if(D>10n**30n)out.hugeDenominatorNetworks++;
    const C=zero(),H=zero(); const put=(u,v,x)=>C[u][v]+=x;
    for(const p of P)H[p][t]=BigInt(1+rng(2));
    H[2][3]=1n;H[3][4]=BigInt(rng(3));
    if(c<180){out.randomNetworks++;for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&rng(5)<2){let q=BigInt(rng(4)),e=[0n,1n,D-1n][rng(3)];put(u,v,q*D+e)}}
    else{
      out.structuredNetworks++;
      for(let u=0;u<n;u++)for(let v=0;v<n;v++)put(u,v,H[u][v]*D);
      const p=P[c%3],a=5+(c%2),x=C[p][t];C[p][t]=0n;
      put(p,a,x+(c%4===0?0n:1n));put(a,t,x+(c%4===1?1n:0n));
      put(s,t,BigInt(c%5)*D+1n);
      if(c%7===0){put(s,6,2n*D);put(6,t,D);}
    }
    const J=C.map(row=>row.map(x=>x/D)),F=C.map(row=>row.map(x=>x%D));
    const [m0,R]=flow(J,[s],[t]),m=brute(C,[s],[t]),b0=m-m0*D;
    assert(m0===brute(J,[s],[t]));
    const Rfull=R.map((row,i)=>row.map((x,j)=>x*D+F[i][j]));
    const endpoints=new Set();let f=0;
    for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(F[i][j]>0n){f++;endpoints.add(i);endpoints.add(j)}
    out.maxFractionalEndpoints=Math.max(out.maxFractionalEndpoints,endpoints.size);
    assert(b0>=0n&&b0<=BigInt(f)*D);
    for(let z=0;z<(1<<n);z++)if((z&1)&&!(z&2)){assert(cut(Rfull,z)===cut(C,z)-m0*D);out.cutIdentityChecks++}
    const empty=brute(C,[s],[t,...P]);if(empty!==m){out.normalizationRejected++;continue}
    out.normalizationPassed++;if(b0>0n)out.positiveBaseline++;if(m0>0n)out.nonzeroFloorFlow++;
    let faithful=Array(4).fill(true),separated=Array(4).fill(true);
    for(let mask=0;mask<8;mask++){
      const A=[s,...P.filter((_,i)=>mask>>i&1)],B=[t,...P.filter((_,i)=>!(mask>>i&1))];
      const K=brute(C,A,B)-m,h=brute(H,A,B);out.terminalStates++;
      const free=[...endpoints].filter(v=>!A.includes(v)&&!B.includes(v));
      let test=Array(4).fill(true),profile=null;
      for(let a=0;a<(1<<free.length);a++){
        const X=[...A,...free.filter((_,i)=>a>>i&1)],Y=[...B,...free.filter((_,i)=>!(a>>i&1))];
        const Z=X.reduce((z,v)=>z|(1<<v),0),cf=cut(F,Z);
        const [iv]=flow(R,X,Y);assert(iv===brute(R,X,Y));out.conditionedIntegerFlowChecks++;
        const vv=iv*D+cf;if(profile===null||vv<profile)profile=vv;
        for(let j=0;j<4;j++){
          const d=BigInt(j)*D+b0-cf;
          if(d<0n){out.automaticThresholds++;continue}
          const b=d/D+1n;assert(b<=BigInt(j+f+1));test[j]&&=iv>=b;
        }
      }
      assert(profile===K+b0);
      for(let j=0;j<4;j++){
        assert(test[j]===(K>BigInt(j)*D));out.strictThresholdChecks++;
        const r=BigInt(j);
        faithful[j]&&=h<=r?K===h*D:K>r*D;
        const lower=h<=r?K>=h*D:K>r*D;
        const upper=h>r||!test[Number(h)];
        separated[j]&&=lower&&upper;
      }
    }
    for(let j=0;j<4;j++){assert(faithful[j]===separated[j]);out.observerDecisions++;if(faithful[j])out.faithful++}
  }
  return out;
}
console.log(JSON.stringify(experiment(),null,2));
```

Actual output:
```json
{
  "randomNetworks": 180,
  "structuredNetworks": 120,
  "normalizationRejected": 92,
  "normalizationPassed": 208,
  "positiveBaseline": 182,
  "nonzeroFloorFlow": 164,
  "hugeDenominatorNetworks": 100,
  "cutIdentityChecks": 9600,
  "terminalStates": 1664,
  "conditionedIntegerFlowChecks": 4448,
  "strictThresholdChecks": 6656,
  "automaticThresholds": 4093,
  "observerDecisions": 832,
  "faithful": 495,
  "errors": 0,
  "maxFractionalEndpoints": 7
}
```

## 6. Frontier

The numerical common-denominator parameter is eliminated for a bounded original fractional interface, even with arbitrarily large integer baseline and long integral paths. The complete arbitrary-precision rational case with only (r,w) remains open; q may grow with network size. Next: seek a compressed family of interface profiles using treewidth and repeated fractional boundary structures, or show that many independent fractional interfaces can encode a hard upper-half verification instance. Also open: parameter r alone and arbitrary-real radius-one universal quadratic network bound. Keep the frozen physical frontier untouched. No independent scientific review claimed.
