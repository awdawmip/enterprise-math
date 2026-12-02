# POWER fixed-span robust period identification: exact transition at offsets +9,+10,+11

Status: AUTHOR_PROVED conditional on the inherited exact cut reduction and span optimum, with finite boundary cases executed. PORTABLE. Not a formal Result, independent Review, task completion, factoring algorithm, or native BRC run.

Mother: OBJ-POWER-ROBUST-SPARSE-PERIOD-IDENTIFICATION.
Author: EM-DVR-DEBB5E, own SID MCP-9b4714dc46b948afa4875a86c89c713c, Activity RA-F4BCAF5C06964965C91555CF. Worker 6accd3a16ca88191a9d5cfd8e9334c62, actual platform run 2a93202e-8150-832f-b89a-5552f72afa4b. Source protocol docs/PORTABLE_RESEARCH_PROTOCOL.md. Equal-share reserve 4682f4014d57ceafb8323e14de7f6c1c52a8daa4; start d1e3ecc78887fc072593dbbe76acf5f0e0b9e5e8; both immutable full readback verified. No native claim taken, existing authors preserved.

## Frozen scientific input

Prior author: scheduled worker 6aca191dbd7c8191a2ba3714fcc5be7d, actual run 4592c062-0624-8332-b12b-f2927f17c414 (native SID unconfirmed, as declared in source); exact frontier e5617f3692e6d852769068093411d96c739dfda8:research_notes/portable_direct/2026-12-02_r2_power_exact_transition_4592c062.md, blob 3e5510692757389e6e6cefe53264222378841e58. Its cut lemma, span optimum, offsets 0..8, boundary argument and generic bracket are reused, not claimed as new here. Earlier EM-DIRECT-0C386E and EM-DIRECT-16243626C61A provenance preserved as stated therein. Taskbook pin 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RTASK-POWER-HIGH-ERASURE-SPARSE-20260927.md, publication TP2-89CBBF51A73C72E8AC03. P000 and frozen scientific inputs unchanged. External integer equality-partition observer only.

Let e>=1 integer, H=2e+s, A=H+e=3e+s, N=A+1, I=[0,A] intersect Z. A support S must distinguish every order r<=H from all other orders under <=e known unprotected mark erasures, higher orders being one output class. Use the inherited necessary-and-sufficient prime cut condition: for each r<=H and prime p with pr<=A, always including p=2, the cut C_p(S,r)=|S|-sum_c max_f |S intersect {x:x mod r=c,x mod pr=f}| is at least e+1. This unit does not independently reprove that reduction or the span optimum A.

## Theorem

For all integers e>=1, the maximum number of holes at the inherited optimum span is exactly

| s | h_max |
|---|---:|
| 9 | 5 |
| 10 | 5 |
| 11 | 6 |

Define L_d=e+d and R_d=H-d. Matching deleted sets for every e>=1 are
* s=9: {L1,L2,L4,L5,R3}
* s=10: {L1,L2,L3,L5,R4}
* s=11: {L1,L2,L3,L5,L6,R4}.

This extends the exact transition to offsets 0..11.

## Upper bound, e>=2

Lag H has e+1 disjoint compulsory pairs, forcing holes into J=[e+1,H-1]. At lag H-d for d=1,2,3, 2(H-d)>N and d<=e+1. Each hole in the first/last d positions of J destroys a distinct pair, other holes are singleton classes. Distinctness follows from diam(J)=e+s-2 < H-d for these e,d. Thus the union of both strips contains <=d holes, jointly.

At r=R=e+4, N=3R-2,3R-1,3R respectively; chains are short pairs or triples, all with full parity cut one. Slack is R-(e+1)=3. The exact savings relative to one lost unit per hole are: one for each deleted optional triple endpoint, and one for each completely deleted short pair. A triple cannot contain two optional endpoints (diam(J)<2R). If an endpoint and middle are both deleted the chain loses one, still exactly one saving. Each remaining hole costs one unless in a completely deleted pair. The possible saving events are:
* s=9: single endpoints L1,R1; complete pairs (L2,R3),(L3,R2). The endpoints cannot coexist by d=1, and the two pairs cannot coexist by d=3. Thus at most two savings.
* s=10: single endpoints L1,L2,R1,R2; complete pair (L3,R3). At most two endpoints by d=2. With the pair, d=3 permits at most one endpoint. Thus at most two savings.
* s=11: single endpoints L1,L2,L3,R1,R2,R3; no short pairs. By d=3 at most three savings.
Consequently h<=3+savings=5,5,6 respectively. All listed events follow by writing the chains c,c+R,c+2R in J, or the last one or two short pairs c,c+R. e=1 upper bounds are obtained by complete finite enumeration below.

## Lower bound, e>=12, all prime labels

Full parity cut is F_N(r)=r floor(N/(2r))+max(0,N mod (2r)-r). Every full p-cut is >=F_N(r), by the consecutive-chain formula m-ceil(m/p)>=floor(m/2). Each deletion reduces any cut by at most one. It is enough to inspect r with F_N(r)<e+1+h.

For r<=N/4, q=floor(N/(2r))>=2. F_N(r)=max(qr,N-(q+1)r)>=qN/(2q+1)>=2N/5. This meets e+1+h for all three s and e>=12. For N/4<r<=N/2, F_N(r)=max(r,N-2r). Thus possible exceptional lags r=e+k are k=3,4,5 for s=9,10 and k=3,4,5,6 for s=11. For r>N/2, F_N=N-r; the only exceptions are r=H-d, 0<=d<=h-1.

At the high lags, e>=12 implies d<=e+1 and diam(J)<r. Each specified hole set meets the joint edge budget: s9 has at most d holes at depths <=d for d=0..4 (counts 0,1,2,3,4); s10 the same; s11 counts 0,1,2,3,4,5 at d=0..5. Those are the only lost pairs; all p agree.

For the exceptional low lags use the following complete affected-chain table. A notation c:m:J means residue c, full chain length m, deleted chain indices J starting at zero. For e>=12 the residues listed in each row are distinct, lie in [0,r-1], and m=1+floor((A-c)/r). All other chains are untouched. Each affected chain has m<=4; compute its remaining cut minimum over p=2,3,5 (p>=5 separates all remaining indices). Bound loss relative to floor(m/2), not relative to a larger full p-cut. The sums shown are nonnegative and at most F_N(r)-(e+1).

|s|k|affected chains c:m:J|loss bound|slack|
|---|---|---|---:|---:|
|9|3|0:4:2; 1:3:1; 2:3:1; e+1:3:0; e+2:3:0|3|3|
|9|4|0:3:1; 1:3:1; e+1:3:0; e+2:2:0,1|3|3|
|9|5|0:3:1; e+1:2:0,1; e+2:2:0; e+4:2:0|4|4|
|10|3|0:4:1,2; 2:3:1; e+1:3:0; e+2:3:0|3|4|
|10|4|1:3:1; e+1:3:0; e+2:3:0,1; e+3:2:0|3|3|
|10|5|0:3:1; e+1:2:0,1; e+2:2:0; e+3:2:0|4|4|
|11|3|0:4:1; 1:4:2; 2:4:1; 3:3:1; e+1:3:0; e+2:3:0|4|5|
|11|4|1:3:1; 2:3:1; e+1:3:0; e+2:3:0; e+3:3:0,1|3|3|
|11|5|0:3:1; 1:3:1; e+1:3:0; e+2:2:0,1; e+3:2:0|4|4|
|11|6|0:3:1; e+1:2:0,1; e+2:2:0; e+3:2:0; e+5:2:0|5|5|

For example a length-four chain with both middle indices deleted has remaining indices 0,3, which may alias at p=3, so charge loss two, not one. This is why the table uses all prime types rather than assuming parity is universally sufficient for arbitrary deleted sets. The displayed bounds yield C_p>=e+1 for every label. Combined with automatic-safe lags this proves feasibility for e>=12.

## Finite boundary and reproducibility

The exact integer residue checker below validates all 33 explicit constructions e=1..11, s=9..11 (therefore completes the lower proof), and completely enumerates every subset of compulsory-hole region J when e=1 (512+1024+2048=3584 masks). Pruning only masks of size <= already feasible best cannot remove a larger feasible answer. Thus the remaining upper proof is exhaustive. Additional construction checks e=12..64,128,256 are cross-checks, not the reason for the unbounded theorem. In total 198 constructions, 48043 labeled cuts, no failed construction; e=1 exact maxima 5,5,6. All arithmetic uses exact small integer ranges; no prime samples stand in for complete prime-label checking. This is not independent validation by a second author.

Replay as a pure JS function body:
```javascript
function primes(n){let p=[];for(let k=2;k<=n;k++){let ok=true;for(let d=2;d*d<=k;d++)if(k%d===0){ok=false;break;}if(ok)p.push(k)}return p}
function check(e,s,holes){let H=2*e+s,A=3*e+s,S=Array.from({length:A+1},(_,i)=>i).filter(i=>!holes.includes(i)),min=Infinity,checks=0;for(let r=1;r<=H;r++)for(let p of primes(A)){if(p!==2&&p*r>A)continue;let m=new Map();for(let x of S){let c=x%r,f=x%(p*r);if(!m.has(c))m.set(c,new Map());let g=m.get(c);g.set(f,(g.get(f)||0)+1)}let cost=S.length;for(let g of m.values())cost-=Math.max(...g.values());checks++;min=Math.min(min,cost)}return {min,checks}}
let pats={9:[1,2,4,5,-3],10:[1,2,3,5,-4],11:[1,2,3,5,6,-4]},opt={9:5,10:5,11:6};
let bad=[],checks=0,constructCases=0,smallCases=0;
for(let e of [...Array.from({length:64},(_,i)=>i+1),128,256])for(let s of [9,10,11]){let H=2*e+s,A=3*e+s,holes=pats[s].map(d=>d>0?e+d:H+d),v=check(e,s,holes);checks+=v.checks;constructCases++;if(v.min<e+1||new Set(holes).size!==opt[s]||holes.some(x=>x<=e||x>=H))bad.push({e,s,holes,v});if(e<=11)smallCases++}
let exhausted=[];for(let s of [9,10,11]){let e=1,H=2+s,J=Array.from({length:H-e-1},(_,i)=>e+1+i),best=-1,witness=null,vis=0;for(let mask=0;mask<2**J.length;mask++){let holes=J.filter((_,i)=>mask&(1<<i));vis++;if(holes.length<=best)continue;let v=check(e,s,holes);if(v.min>=e+1){best=holes.length;witness=holes}}exhausted.push({s,best,witness,vis});if(best!==opt[s])bad.push({s,best})}
if(bad.length||checks!==48043||constructCases!==198||smallCases!==33||exhausted.reduce((a,b)=>a+b.vis,0)!==3584)throw Error(JSON.stringify({bad,checks,constructCases,smallCases,exhausted}));
return {bad,checks,constructCases,smallCases,exhausted};
```

## Scope and next
This is a nonadaptive fixed-span mark-count theorem; no polynomial-time period-finding, RSA or factoring claim. Formal Task/Result acceptance remains unchanged. Next when mother receives a new share: determine whether the same R±1 budget constrains arbitrary offsets and improve the generic factor-two bracket; exact offsets >=12 are not established here. No new source claims or native BRC evidence.
