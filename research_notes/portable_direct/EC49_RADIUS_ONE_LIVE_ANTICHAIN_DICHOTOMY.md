# EC49 — Radius-one live-antichain lower bound and zero-radius dichotomy

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External finite directed-cut observer; no native physical attribution. Informed portable TASK research, no shared CLAIM. Immutable predecessor 9f5c42d75278c09bed539190307b2de2027c92d9:research_notes/portable_direct/EC49_ACTUAL_CUT_LIVE_ANTICHAIN_LOWER_BOUND.md (read in full), and 1920fbdf43caf0df768ed548eb28bd55acade55a:research_notes/portable_direct/EC49_LIVE_ANTICHAIN_NICE_TREE_VERIFIER.md sections 1–4. Frozen seed 20261128, 350 models, 1002 positions and trajectories unchanged and not replayed. Historical native frontier 25<=M14<=27, next 2046, no new native BRC operation.

Current global main snapshot e36a1f51986069b8695e4a01d24464ece046d888: bootstrap and manual matched exact immutable blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613. Read global P000 V4, ACTIVE worldview, research/role and math/code/journal policies; EM normative main ca95d952c4ac340fe5e75b2d0e6669ddb6827b45: continuation and portable protocol and Source P000 V5 matched immutable blobs. Read joint observer, heartbeat and residual rules. Control: initial identity-only call BACKEND_IDENTITY_CHECK_UNAVAILABLE, operation_sent=false. Original r4-20261130-1831Z-leased SUCCEEDED, 552 total, LEASED filter empty as of 2026-11-30T18:33:21.967653Z; receipt observed 18:34:40.682391Z. Exact topic r4-20261130-1831Z-ec49 SUCCEEDED, NO_CANONICAL_PUBLICATION_DIRECTORY at same source 18:34:41.912084Z. No actual research ID verified; no ownership inferred, no shared mutation, activity and integration pending.

## 1. Result

For every even c=2d>=2, there is an integer reference H and nonnegative rational candidate K with common visible ports, joint treewidth at most c+2, radius r=1, one attained reference key at an inside node, first-pass lower fidelity satisfied and both low class minima exactly correct, but at least 2^M inclusion-minimal nonempty live masks at that node, M=binom(c,d)/2. Explicit input length is singly exponential in c. This settles the predecessor's fixed-positive-radius question, using its exact inside gadgets unchanged and replacing the entire outside compensation. It is a representation lower bound, not a decision-time lower bound; the constructed network can fail upper fidelity. At radius zero, conditional on the low root class minimum matching zero, every key has at most 3^c+1 distinct live masks, where c is its candidate hidden boundary size. Thus the onset of doubly exponential explicit live-mask growth is exactly the first positive integer radius.

## 2. Radius-one construction

Use the predecessor's B of c hidden bits, disjoint pairs (S_i,T_i) of all d-subsets, visible bits p_i and epsilon=1/(2M). Inside cost I(b,p)=sum_i g_i(b,p_i), with g_i=epsilon[1-p_i prod_{j in S_i} b_j]+epsilon[1-(1-p_i)prod_{j notin T_i}(1-b_j)]. The previous exact directed-cut gadgets realize these nonnegative terms. In particular the first term is min_z epsilon[(1-z)+z(1-p_i)+sum_{j in S_i}z(1-b_j)], and the second follows by complementing the bits. Let L(b)=min_p I(b,p). The two active conditions S_i subset b and b subset T_i cannot both hold. Hence L(b)>=M epsilon=1/2, attained at empty and full b. For any middle-layer b, L(b)=1-epsilon. At each pair the two middle-layer labels force opposite p_i; G(p) intersects that layer in exactly one label per pair, and all such restrictions are incomparable.

New outside: for every d-subset A introduce two visible selectors u_A,v_A. Let a=sum_A u_A and bcount=sum_A(1-v_A). Reference raw and normalized cost h=min(a,bcount), realized by a single hidden bit z_H and unit arcs u_A->z_H, z_H->v_A; the reference ignores p. Its baseline is zero, and it is integer. Candidate uses the same star with a separate z_K and each capacity lambda=1/2+epsilon, plus arcs u_A->b_j for j in A and b_j->v_A for j notin A, each capacity W=3. All are nonnegative rational arcs. Candidate raw cost after independent star/gadget minimization, with hidden boundary b, is I(b,p)+lambda*h+W*number_of_violated_pin_arcs. Its baseline is exactly 1/2: I>=1/2 and all outside costs nonnegative; choose all u=0, all v=1, empty b, p all 0. Therefore normalized K is the minimum of this expression minus 1/2.

If a=0 or bcount=0, h=0 and K>=0. If both are positive and there is a pin-compatible b, every selected u_A forces A subset b and every selected v_T=0 forces b subset T. Since A,T have equal cardinality d, this implies A=T=b. Selectors indexed by distinct sets imply a=bcount=1. In this case h=1 and the zero-violation cost after normalization is at least (1-epsilon)+(1/2+epsilon)-1/2=1, with equality for some p. Any violated pin costs >=3 after normalization since I>=1/2; this also proves all h>=2 states have K>1. Thus global lower fidelity holds for radius 1, including high-class strictness. Root class minimum zero is attained at the baseline; class one minimum attained by matching singleton selectors and p realizing L(A). For each middle label A this choice is a globally tight derivation; hence every middle label is live at the inside node. This uses the exact first-pass minima and all tight transitions. If max-flow residual normalization is used, conserved internal flow changes fixed-boundary local costs by a boundary-dependent affine term only (predecessor proof), so the minimizing p sets and tightness survive.

There is one reference key at the inside bag B (no reference or visible boundary variables; no reference cost inside). For each of 2^M inside patterns p the projected live mask contains precisely one label per middle pair. It is nonempty; any two distinct patterns differ on a pair in both directions, so none dominates another even if additional nonmiddle labels are live. Every attained pattern has been accounted for, so precisely 2^M minimal masks occur at that key. No assumption that every nonmiddle label is live is needed. Root upper fidelity need not pass; indeed a mismatched singleton selector pair (A!=T) has h=1 but K>=3.

Width: inside bags B union {p_i,z} of size c+2 as before. Outside attach B union {z_H,z_K}, then one bag B union {z_H,z_K,u_A} or B union {z_H,z_K,v_A} for each selector. All factor edges covered, running intersections immediate; max size c+3, width c+2. Fixed source and sink excluded as in predecessor. There are O(Mc) arcs and vertices, O(c) bits for vertex indexing, O(c) capacity bit lengths since D=2M; input length O(M c^2). Therefore explicit masks 2^{Theta(2^c/sqrt(c))} despite r=1 and w<=c+2. The construction uses a star instead of the previous quadratic reference compensator; no cardinality curvature payment growing with c.

## 3. Radius-zero upper bound

Assume r=0 and the first-pass low root class minimum equals 0, after the independent candidate baseline normalization. Fix a decomposition node v, attained reference key q (including visible bag labels), and live hidden candidate boundary labels J_v(q). Let X be its fixed inside visible assignment, including visible bag labels, and G_v(X) as defined in the predecessor. A label beta belongs to G_v(X) intersect J_v(q) iff beta is in J_v(q) and there exists a GLOBAL candidate minimum cut with these inside visible bits X and hidden boundary beta. Forward: a live label has a tight outside continuation with some realizing local assignment; substitute the locally tight assignment for X, preserving q, bag labels and costs, to obtain a global zero candidate cut. Backward: a global candidate minimum realizing X,beta cannot have local cost greater than the first-pass optimum L_v(q,beta), because replacing the inside by that optimum (same bag labels) would reduce the global candidate cost below its global baseline, impossible. Thus its label is locally tight; membership in J is separately required. No assumption that this backward global minimum has reference energy zero is needed.

Compute a candidate maximum flow and use its residual reachability: all global minimum source sides are exactly the subsets containing s, excluding t, and closed under positive residual arcs. For an arbitrary subset R of vertices including the selected visible bits and candidate boundary bits, their projection is exactly the assignments respecting all pairwise reachability implications restricted to R, plus forced inclusion from s and forced exclusion toward t. Necessity follows from closure. Sufficiency: take the residual reachability closure of s and all prescribed included vertices; it avoids t and every prescribed excluded vertex by the constraints, giving an extension. This is an explicit proof of projection, not an independent-marginal assumption.

Fixing X therefore either contradicts an implication or gives a fixed implication system on the c hidden boundary bits, together with some additional forced zero or one values on individual bits. Intersect its solutions with the fixed J_v(q); it is one of at most 3^c possible forced-value descriptions (each bit free, 0 or 1), plus the empty mask for contradictions. The fixed implication system and J may be arbitrary but do not vary with X at this key. Thus the entire distinct live-mask family, not just its minimal antichain, has <=3^c+1 elements per q. This also gives a singly exponential bound on the explicit second pass at radius zero (the standard first-pass reference table can still be large, although a direct algorithm avoids it: equality of two projected zero-cut languages is equality of their forced bits and reachable implications on P, computed by residual reachability after two max flows, since both languages nonempty). The bound does not extend to positive radii, as section 2 proves. Example H=0 and independent equality arcs p_j<->b_j with unit capacities realizes 2^c singleton masks at r=0 (previous example). Thus exponential dependence is natural at radius zero, but not double exponential in hidden boundary size per key.

## 4. Exact finite supplement

Scaled integers D=2M, epsilon numerator 1, lambda numerator M+1, pin capacity 3D. JS integer operations are exact within safe integer range for these small cases; BigInt masks for p and relation sets. Fully enumerate p and all selector assignments for c=2,4; c=6 enumerate every p for matched singleton selectors, nine selected p for all unmatched singleton pairs and eight other selector patterns; c=8 six selected p, all matched pairs, cyclic mismatches and eight other patterns. Each checked full candidate boundary minimum is exact enumeration of b, with gadget and star minima analytically factored. Local masks checked for all p when c<=6; c=8 sampled. This is not a rerun of the generic tree executor and not an exhaustive c=8 antichain. The liveness and size for all c are proved above. No original frozen run replay.

Actual results (corrected selector-loop coverage):
```json
[
  {
    "c": 2,
    "M": 1,
    "D": 2,
    "patterns": 2,
    "distinct_masks": 2,
    "local": 8,
    "midchecks": 4,
    "selectorCases": 16,
    "lifts": 128,
    "lowerChecks": 30,
    "highChecks": 2,
    "upperErrors": 18,
    "liveChecks": 2,
    "exhaustive_selectors_and_p": true
  },
  {
    "c": 4,
    "M": 3,
    "D": 6,
    "patterns": 8,
    "distinct_masks": 8,
    "local": 128,
    "midchecks": 48,
    "selectorCases": 4096,
    "lifts": 524288,
    "lowerChecks": 6776,
    "highChecks": 25992,
    "upperErrors": 6624,
    "liveChecks": 24,
    "exhaustive_selectors_and_p": true
  },
  {
    "c": 6,
    "M": 10,
    "D": 20,
    "patterns": 1024,
    "distinct_masks": 1024,
    "local": 65536,
    "midchecks": 20480,
    "selectorCases": 408,
    "lifts": 1534208,
    "lowerChecks": 23963,
    "highChecks": 9,
    "upperErrors": 13717,
    "liveChecks": 10240,
    "exhaustive_selectors_and_p": false
  },
  {
    "c": 8,
    "M": 35,
    "D": 70,
    "patterns": 6,
    "distinct_masks": 6,
    "local": 1536,
    "midchecks": 420,
    "selectorCases": 148,
    "lifts": 227328,
    "lowerChecks": 882,
    "highChecks": 6,
    "upperErrors": 666,
    "liveChecks": 210,
    "exhaustive_selectors_and_p": false
  }
]
```

Reproducible Node.js code:
```javascript
function test(c){
 const n=1<<c, full=n-1, d=c/2, pc=x=>{let z=0;for(;x;x&=x-1)z++;return z};
 const mid=Array.from({length:n},(_,i)=>i).filter(x=>pc(x)===d), s=mid.length,M=s/2,D=2*M,W=3*D;
 const pairs=Array.from({length:M},(_,i)=>[mid[2*i],mid[2*i+1]]);
 const ck=(v,m)=>{if(!v)throw Error(m)};
 const I=(b,p)=>pairs.reduce((sum,[S,T],i)=>sum+Math.min(1,1-Number((p>>BigInt(i))&1n)+pc(S&~b))+Math.min(1,Number((p>>BigInt(i))&1n)+pc(b&~T)),0);
 const L=Array.from({length:n},(_,b)=>pairs.reduce((sum,[S,T])=>sum+2-Number((b&S)===S)-Number((b&~T)===0),0));
 ck(Math.min(...L)===M,"baseline");
 const patterns=M<=10?Array.from({length:2**M},(_,i)=>BigInt(i)):[0n,(1n<<BigInt(M))-1n,0x555555555n,0x2aaaaaaaan,1n,1n<<BigInt(M-1)].map(x=>x&((1n<<BigInt(M))-1n));
 const tables=patterns.map(p=>Array.from({length:n},(_,b)=>I(b,p)));
 const masks=new Set();let local=0,midchecks=0,lifts=0,selectorCases=0,lowerChecks=0,upperErrors=0,liveChecks=0,highChecks=0;
 for(let k=0;k<patterns.length;k++){
   const p=patterns[k], a=tables[k];let mask=0n;
   for(let b=0;b<n;b++){ck(a[b]>=L[b],"local optimum");local++;if(a[b]===L[b])mask|=1n<<BigInt(b)}
   for(let i=0;i<M;i++){let [S,T]=pairs[i],bit=(p>>BigInt(i))&1n;ck(((mask>>BigInt(S))&1n)===bit && ((mask>>BigInt(T))&1n)===1n-bit,"middle choice");midchecks+=2}
   masks.add(mask.toString());
 }
 ck(masks.size===patterns.length,"distinct masks");
 const evaluate=(us,vs,indices)=>{
   const a=us.length,b=vs.length,h=Math.min(a,b);
   const pins=Array.from({length:n},(_,x)=>W*(us.reduce((t,i)=>t+pc(mid[i]&~x),0)+vs.reduce((t,i)=>t+pc(x&~mid[i]),0)));
   const base=(M+1)*h-M;
   for(const k of indices){let cost=Infinity;for(let x=0;x<n;x++){cost=Math.min(cost,tables[k][x]+pins[x]+base);lifts++}
      if(h<=1){ck(cost>=D*h,"lower");lowerChecks++;if(cost>D*h)upperErrors++}
      else {ck(cost>D,"high");highChecks++}
      if(a===1&&b===1&&us[0]===vs[0]){const x=mid[us[0]];ck(cost===D+tables[k][x]-L[x],"matching pin");if(tables[k][x]===L[x]){ck(cost===D,"live");liveChecks++}}
   }selectorCases++;
 };
 const all=patterns.map((_,i)=>i), selected=all.filter(i=>i<8||i===all.length-1);
 if(c<=4){const subsets=Array.from({length:2**s},(_,m)=>Array.from({length:s},(_,i)=>i).filter(i=>m&(1<<i)));for(const u of subsets)for(const v of subsets)evaluate(u,v,all)}
 else{
   for(let i=0;i<s;i++)evaluate([i],[i],all);
   if(c===6){for(let i=0;i<s;i++)for(let j=0;j<s;j++)if(i!==j)evaluate([i],[j],selected);}
   else {for(let i=0;i<s;i++)evaluate([i],[(i+1)%s],selected);}
   for(const [u,v] of [[[],[]],[[0],[]],[[],[0]],[[0,1],[0]],[[0],[0,1]],[[0,1],[0,1]],[Array.from({length:s},(_,i)=>i),[]],[[],Array.from({length:s},(_,i)=>i)]])evaluate(u,v,selected);
 }
 for(const x of mid){ck(L[x]===2*M-1,"middle level");ck(tables.some(a=>a[x]===L[x]),"live witness sampled")}
 ck(selectorCases===(c<=4?2**(2*s):c===6?s*s+8:2*s+8),"selector coverage");
 return {c,M,D,patterns:patterns.length,distinct_masks:masks.size,local,midchecks,selectorCases,lifts,lowerChecks,highChecks,upperErrors,liveChecks,exhaustive_selectors_and_p:c<=4};
}
console.log(JSON.stringify([2,4,6,8].map(test),null,2));
```

Coverage correction: the initial execution at commit 77d2c21a5e936616d9a5a15804a3b92a53cef9e0 had a dangling else in the selector sampling loop, causing repeated cyclic mismatches for c=6 and omitting them at c=8. The corrected code above was rerun with explicit braces and exact selector-count assertions. All checks passed. The analytical theorem and local mask counts are unchanged.

Next: because positive-radius explicit antichain growth is now unavoidable even at radius 1, investigate symbolic masks using the fixed reference cell language and compositional quantified implication representations; distinguish state-space lower bounds from decision-time lower bounds. A concrete question: can all low-root tight continuations for r=1 be covered by polynomially many implication systems from single positive reference residual arcs, allowing a verifier with singly exponential width dependence, without explicit masks? Do not interpret external directed-cut evidence as a native physical theorem.
