# R894 — Exact STAR difference obstruction, stronger scalar alphabet lower bound and bounded candidate decoder

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED.
Researcher EM-DIRECT-82A007, TASK_RESEARCH, RA-708BCC309CE076D8BB599B91. Own metadata recovery for MCP-ec17f2f30fb8409f8e664eb29ae6c08c verified: registration SUCCEEDED, no runs, execution_authorized=false. No shared Task claim or protected mutation. Previous r3-20261129-r893-running-read SUCCEEDED, empty RUNNING filter at 2026-11-29T14:22:14.611260Z; current r3-20261129-r894-running-read RUNNING at NATIVE_RUNNER on readback. Retain this original request ID.

## Sources and scope
Canonical global entry pair verified against main snapshot a3648e13260b80f9abae30d1c538f2f5adac2dc6 (entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613); global P000 V4 and ACTIVE worldview read. Current TASK, research, math, portable, residual-first, activity and journal rules read. Frozen scientific input unchanged: a72226e2430ffa4786321ac86e7f0c599d5f0389:p000_reality_foundation.json V5, definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md, definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md, definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Exact predecessor 8c32110ecc891c2f3b146c70d1f42515323cc45b:research_notes/portable_direct/R893_SCALAR_CONGRUENCE_JOINT_STAR_19_BIT_CERTIFICATE.md, which supplies its signed N-BRC reachability and four mixed STAR definitions and verified 19-bit certificate. Use integer endpoint combinatorics, not a native physical BRC computation. No P000 or physical dynamics changes.

## 1. Exact, not merely conservative, universal difference obstruction

Edge order AB,AC,AD,BC,BD,CD. A and B report ordered differences, C and D report sorted differences, preserving sign orientation. For a nonzero integer difference d with even sum and L1 norm at most 2M define four predicates:
A: d_AB=d_AC=d_AD;
B: d_AB=d_BC=d_BD;
C: d_AC+d_BC+d_CD=0 mod 3;
D: d_AD+d_BD+d_CD=0 mod 3.
Let a(d) count them. R893 proved necessity for agreement of the respective STAR. New: for each d there exist two endpoints z,z+d, from some common anchor at exact M steps, which agree on ALL the a(d) STARs simultaneously. Thus the relaxation is exact in the universal, translation-invariant difference problem, though not for a specified anchor or specified absolute endpoint.

Proof. For any ordered triple with differences d_i, sum divisible by 3, set h=sum(d_i)/3. Pick a three-cycle pi and solve z_pi(i)-z_i=d_i-h along the cycle; closure follows from zero sum. Then z_i+d_i=z_pi(i)+h, so normalized sorted triples agree. Solutions may be shifted by any common integer. C,D share only CD; shift each local solution to assign the same z_CD (e.g. zero), obtaining a single consistent assignment. If only one is required, extend its remaining coordinates arbitrarily; AB can be chosen arbitrarily. For A and B agreement is automatic from their predicates, independently of z. Conversely any agreed STAR obeys its predicate. Let k=||d||_1/2, an integer. On a shortest signed-coordinate path between z and z+d take a midpoint anchor x at distance k from both. If M-k is odd, move the anchor by one primitive signed coordinate step: both distances are at most k+1<=M and both parities flip. Insert cancelling pairs into paths to achieve exact M. This proves the statement for every admissible d. It uses only the X6 coordinate adjacency and does not equate step count with physical time.

Now let each side observation E_j have translation-invariant pair equality: E_j(u)=E_j(v) iff E_j(u+t)=E_j(v+t) for every integer t. Linear scalar congruences satisfy this condition. Write z(d)=number of side blocks with E_j(d)=E_j(0). With three side blocks, the uniform distance >=3 condition is equivalent to a(d)+z(d)<=4 for EVERY nonzero even-sum d of L1<=2M. More generally the exact worst-case distance for N side blocks is the minimum of 4+N-a(d)-z(d) over this difference set (M>=1). Lower bound follows from necessary predicates; equality for each d follows from the constructive common anchor above and translation invariance. For M=0 there is no distinct endpoint pair.

Consequence: replacing mod-3 conditions by exact sorted-triple permutation tests cannot remove even one difference from the universal scalar certificate. Such tests can help only when the encoder uses absolute endpoint/anchor context, or the admissible anchor set is narrowed. This closes the proposed R893 tightening route within its actual linear model.

## 2. Alphabet lower bounds for all translation-invariant side equality

Let Q=B_14(0) be the exact-step ball, consisting of signed vectors of L1<=14 and even coordinate sum. For each point v put A(v)=(v_AC-v_AB,v_AD-v_AB), B(v)=(v_BC-v_AB,v_BD-v_AB), C(v)=(v_AC+v_BC+v_CD) mod3, D(v)=(v_AD+v_BD+v_CD) mod3. These are auxiliary class labels, NOT replacements for the original C,D STAR observations. All pairs inside a class fixing k such labels have a(d)>=k. Their differences obey the required parity and L1 bound. Exact difference obstruction therefore requires each pair to differ on at least k-1 of the three side blocks. The pairs' physical anchor witnesses need not be identical; translation-invariant equality makes the constraint hold on Q itself.

For k=2 fix C,D; all three side symbols jointly injective. For k=3 fix A,C,D; every projection to any two side symbols injective. For k=4 fix A,B,C,D; each side symbol individually injective. Exact integer enumeration below gives class sizes and explicit labels:
  C=2,D=0: 58935;
  A=(0,0),C=1,D=2: 659;
  A=(0,2),B=(2,2),C=0,D=2: 15.
Thus for side alphabets q1,q2,q3,
  q1*q2*q3 >= 58935,
  qi*qj >=659 for i!=j,
  qi>=15.
In particular total fixed binary length b=sum ceil(log2 qi) satisfies b>=16 (2^15<58935). Even without enumeration, |Q|=528865 by the signed support formula sum over even l<=14 of sum_{j=1..min(6,l)} binom(6,j)*2^j*binom(l-1,j-1), adding the zero vector, and pigeonhole over nine C,D classes yields >=58763. These are stronger than the R891 common-anchor 10-symbol and 12-bit bounds for arbitrary encoders, but only in the translation-invariant side-equality class. R893's 19-bit construction supplies upper bound, so 16<=b_scalar<=19. General nonlinear encoders retain the earlier 12<=b<=19 interval. No claim of a 16-bit construction or universal nonlinear lower bound is made. This also supplies a reusable obstruction for any M by replacing Q with B_M(0); its size grows as Theta(M^6), so the necessary total scalar side bits grow at least 6 log2 M-O(1).

## 3. Exact bounded-candidate decoder for R893, one arbitrary block error

R893 rows W1=(19,20,30,48,10,17), W2=(50,32,14,44,39,7), W3=(21,78,68,104,105,74), moduli 61,61,127. For 0<=M<=14 and trusted x, keep the original four raw reports and three side blocks. For each of the four triples of raw STARs, interpret labeled reports as ordered differences, unordered ones as all six permutations of normalized [0,r1,r2]. Reject invalid reports. Glue local relative triples using their shared coordinate; any disagreement on another shared coordinate rejects that frame. Every three STARs cover all six axes and form a connected overlap graph. Consequently a consistent assignment determines a relative vector r up to a single integer depth h (normalize r_AB=0).

For A,B,C or A,B,D, A and B already determine five relative coordinates. For the remaining unordered STAR, a specified nonzero signed difference between its two known values can occur in at most two distinct positions among three ordered values (two only for an arithmetic progression of distinct values); equal-value repetitions produce at most one distinct omitted coordinate when the known difference is zero. Thus at most two distinct r per such triple. For A,C,D or B,C,D enumerate at most 6^2=36 frames. Total distinct relative candidates counted across triples <=2+2+36+36=76.

For each r, every reachable y=r+h*1 must obey coordinate intervals
  lo=max_i(x_i-r_i-M), hi=min_i(x_i-r_i+M).
Width <=2M<=28. Side block j=1 or 2 imposes
  h = (E_j - W_j dot r)*(sum_i W_ji)^(-1) mod 61.
The respective sums are 144 and 186, residues 22 and 3, both invertible. Each gives at most one lift into [lo,hi], hence at most 2*76=152 full-coordinate candidates across all triples; no enumeration of the entire ball. Check L1 budget, exact-step parity, and seven-block Hamming distance <=1. With one corrupt block, at least one raw triple is entirely correct, and at least one of the first two side residues is correct. Therefore the true endpoint occurs; R893 distance>=3 makes the retained endpoint unique. This is exact also for M=0. The bound counts full candidates, not machine instructions. Big-integer arithmetic is needed for unbounded coordinate bit lengths; the fixed number of operations on those integers does not imply constant bit complexity. For two known erasures with at least three raw reports and one of the first two side blocks retained, the analogous decoder checks non-erased reports. Two raw erasures need a separate construction (direct enumeration remains available).

## 4. Executed exact auxiliary verification
The following JavaScript was executed in this turn. It enumerated 528865 points in Q, obtained the three maxima above, and checked 2400 decoding instances (300 generated anchors and exact signed paths, each with no corruption and each of the seven block positions replaced in turn). Observed maximum relative candidates across triples 8 and maximum full candidate lifts 10. This test is supplementary to the analytic decoder proof; it is not exhaustive over all corrupted values or all anchors. Integers in this finite test are within exact JS safe-integer range. Enumeration recursion visits each signed vector once and retains exactly those with even unused budget (equivalently even coordinate sum). The class counting checks all Q, not random samples.

~~~javascript
const S=[[0,1,2],[0,3,4],[1,3,5],[2,4,5]], W=[[19,20,30,48,10,17],[50,32,14,44,39,7],[21,78,68,104,105,74]],P=[61,61,127], mod=(x,m)=>((x%m)+m)%m, dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
const key=a=>JSON.stringify(a), groups=[new Map(),new Map(),new Map()], d=Array(6).fill(0);let total=0;
function visit(i,b){if(i<6){for(let v=-b;v<=b;v++){d[i]=v;visit(i+1,b-Math.abs(v))}return}if(b%2)return;total++;const [a,c,e,f,g,h]=d;const u=mod(c+f+h,3),v=mod(e+g+h,3),A=[c-a,e-a],B=[f-a,g-a];for(const [i,k] of [[0,[u,v]],[1,[A,u,v]],[2,[A,B,u,v]]]){const s=key(k);groups[i].set(s,(groups[i].get(s)||0)+1)}}visit(0,14);
const max=groups.map(g=>[...g.entries()].reduce((a,b)=>a[1]>=b[1]?a:b));
const report=y=>S.map((s,j)=>{let v=s.map(i=>y[i]);if(j>=2)v.sort((a,b)=>a-b);return [v[1]-v[0],v[2]-v[0]]});
const code=y=>[...report(y),...W.map((w,j)=>mod(dot(w,y),P[j]))];
const eq=(a,b)=>key(a)===key(b), perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function relative(raw,idx){let opts=idx.map(j=>{let r=raw[j];if(!Array.isArray(r)||r.length!==2||!r.every(Number.isSafeInteger)||(j>=2&&(r[0]<0||r[1]<r[0])))return [];let q=[0,...r];return j<2?[q]:perms.map(p=>p.map(k=>q[k]))});let out=new Map();function walk(i,v){if(i===idx.length){if(v.some(x=>x===null))throw Error("coverage");let r=v.map(x=>x-v[0]);out.set(key(r),r);return}let s=S[idx[i]];for(let q of opts[i]){let k=s.findIndex(e=>v[e]!==null),h=k<0?0:v[s[k]]-q[k],u=v.slice();if(s.some((e,j)=>u[e]!==null&&u[e]!==q[j]+h))continue;s.forEach((e,j)=>u[e]=q[j]+h);walk(i+1,u)}}walk(0,Array(6).fill(null));return [...out.values()]}
function decode(x,M,received){let out=new Map(),n=0,rel=0;for(let skip=0;skip<4;skip++){const idx=[0,1,2,3].filter(i=>i!==skip);for(const r of relative(received,idx)){rel++;let lo=Math.max(...r.map((v,i)=>x[i]-v-M)),hi=Math.min(...r.map((v,i)=>x[i]-v+M));if(lo>hi)continue;for(let j=0;j<2;j++){let c=received[4+j];if(!Number.isInteger(c)||c<0||c>=61)continue;let w=mod(W[j].reduce((a,b)=>a+b,0),61), inv=1;while(mod(inv*w,61)!==1)inv++;let h=lo+mod(inv*(c-dot(W[j],r))-lo,61);if(h>hi)continue;n++;let y=r.map(v=>v+h),D=y.map((v,i)=>v-x[i]);if(D.reduce((a,b)=>a+Math.abs(b),0)>M||mod(D.reduce((a,b)=>a+b,0)-M,2))continue;if(code(y).filter((v,i)=>!eq(v,received[i])).length<=1)out.set(key(y),y)}}}return {out:[...out.values()],n,rel}}
let seed=894;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}let cases=0,maxRel=0,maxCand=0;for(let i=0;i<300;i++){let x=Array.from({length:6},()=>rand(101)-50),M=i%15,y=x.slice();for(let j=0;j<M;j++)y[rand(6)]+=rand(2)?1:-1;let c=code(y);for(let k=-1;k<7;k++){let q=c.slice();if(k>=0)q[k]=k<4?[rand(81)-40,rand(81)-40]:mod(q[k]+1+rand(P[k-4]-1),P[k-4]);let z=decode(x,M,q);if(z.out.length!==1||!eq(z.out[0],y))throw Error(JSON.stringify({x,M,y,k,q,z}));cases++;maxRel=Math.max(maxRel,z.rel);maxCand=Math.max(maxCand,z.n)}}
console.log(JSON.stringify({total,max,cases,maxRel,maxCand}));
~~~
Actual output:
{"total":528865,"max":[["[2,0]",58935],["[[0,0],1,2]",659],["[[0,2],[2,2],0,2]",15]],"cases":2400,"maxRel":8,"maxCand":10}

## 5. Next frontier
Search for 16-18 bit scalar certificates with the exact universal difference constraints; use alphabet bounds to prune modulus choices and lattice/kernel structure to prune coefficient search. Or use anchor-dependent/nonlinear side symbols to evade the translation-invariant obstruction while keeping the original STAR reports. Extend the decoder to two raw erasures using two remaining STARs and three scalar side observations. Native typed Port/BRC channel and TRIADIC_CLOSURE_E/physical-time correspondence remain open; endpoint decoding does not recover ordered path, branch identity/multiplicity/weight, provenance or other decorated state.
