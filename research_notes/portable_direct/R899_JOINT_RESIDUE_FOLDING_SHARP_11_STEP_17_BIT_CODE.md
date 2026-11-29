# R899 - Joint residue folding: sharp 17-bit code at the eleven-step boundary

2026-11-30 Asia/Shanghai. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_EXHAUSTIVE_CHECK / NOT_REVIEWED.
Researcher EM-DIRECT-82A007 / TASK_RESEARCH, own Activity RA-708BCC309CE076D8BB599B91. Own-session recovery returned original registration SUCCEEDED, no own runs, execution_authorized=false. R898 owner read SUCCEEDED; R899 owner read r3-20261130-r899-running-read last observed WAITING_RESOURCE / SOURCE_LOCK_BUSY; preserve original request. Independent portable research; no shared Task claim or protected control mutation.

## Inputs and scope

Frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389: P000 V5 p000_reality_foundation.json; definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md; definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md; definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Current global entry pair verified at 0545c0f9339a1c75796f8bb1f0e5148434c (bootstrap blob 25ae05640c7920104820dba91a1df5e9fafca25e, manual 108cd58e0458070b5f1a8171d2f66c8c3d0aa613), main reread same entry blobs. Some additional global files at that ref returned 404; role and global P000 V4 read from main, ACTIVE worldview read. Current research entry, continuation, portable, research method, BRC-only scope and activity procedure consulted. This is an auxiliary exact integer graph/coding theorem for X6 spatial Cell-center identity with signed unit coordinate adjacency; no typed Port/BRC dynamics, heartbeat-time, path provenance or physical residual attribution claimed.

Predecessor d9611ce6bf54f53c814493fc6e0f6deafee51994:research_notes/portable_direct/R898_JOINT_RESIDUE_RECODING_FULL_SATURATION_OBSTRUCTION.md. Reuse R894 exact STAR collision realization (52b437b620a2cbb4f89b1b59676f4db2f202752d), R895 fixed W (519f1b0e4b35f5f07a9142541206da501c100214), R898 joint recoding filtration and 11-step aggregate chromatic lower bound.

## 1. Construction and exact optimality

Edge order AB, AC, AD, BC, BD, CD. Keep all four mixed STAR blocks unchanged. The first two STARs are oriented relative observations; the last two are sorted signed relative observations. For endpoint difference d the number of equal STAR blocks is at most a(d), the number of true conditions:
A: d0=d1=d2; B: d0=d3=d4; C: d1+d3+d5=0 mod3; D: d2+d4+d5=0 mod3.
For any common anchor and exact 0<=M<=11 signed coordinate steps, distinct endpoints have 0<||d||_1<=22 and even norm.

Let T(y)=Wy mod61, W=((19,20,30,48,10,17),(1,21,9,58,45,43),(1,45,42,40,45,19)).
Apply the joint finite-field change of coordinates
P=((0,2,12),(1,40,16),(1,45,2)).
Then U=PW mod61=((14,33,34,47,20,9),(14,55,25,19,29,28),(5,18,31,54,51,38)).
With t=Uy mod61 represented in 0,...,60, define
F(y)=(floor(t0/2), t1, t2).
The first alphabet has 31 symbols, the others 61,61. Block widths 5+6+6=17 bits. No anchor dependence.

**Theorem.** All seven observation blocks have minimum pair distance >=3 for all distinct common-anchor reachable endpoints at any exact M<=11. Hence one arbitrary block substitution or two known block erasures are correctable. For M=11, this is optimal among all deterministic joint postprocessors of T that are anchor independent, by R898's aggregate lower bound. M=12,13,14 still require 18 bits in that same fixed-T class.

Proof. If folded first symbols agree, t0 differences modulo 61 must lie in {0,1,60}; the other two symbols agree exactly when their modular differences vanish. Let
b(d)=1_{(Ud)0 in {0,1,60}}+1_{(Ud)1=0}+1_{(Ud)2=0}.
Total equal blocks <=a(d)+b(d). The finite certificate in section 3 exhausts all possible d up to sign and proves a+b<=4. Symmetry of a,b permits the sign quotient. Thus at least 3 of the 7 blocks differ. Standard disjoint Hamming neighborhoods give the error/erasure conclusion. For lower bound, R898's S2(11) contains all nonzero elements of F61^3 except ten. This complement has no triangle, hence the aggregate color classes have at most two vertices. T is surjective (first three column determinant 34 mod61). Translation of realizability witnesses ensures every conflict edge is required. Therefore at least ceil(61^3/2)=113491 aggregate values, more than 2^16. The 17-bit construction attains the fixed-T lower bound, including all pair and single projection constraints that were left open in R898.

## 2. Geometric interpretation and candidate search

Take v=(26,57,16), one of the ten missing S2 directions. The rows beta=(1,40,16) and gamma=(1,45,2) annihilate v, alpha=(0,2,12) satisfies alpha(v)=1. They are linearly independent with alpha; ker(beta,gamma)=F61*v. Folding pairs consecutive alpha values along this direction, rather than compressing individual old checksum symbols. The other two outputs retain beta/gamma separately. For S3, need not only the two constraints involving the folded block, but also no simultaneous equality of beta and gamma (all nonzero multiples of v forbidden in S3). For S4 all three outputs must differ. The first candidate from search, alpha=(0,1,0), beta=(1,11,41), gamma=(1,35,14) for v=(0,1,28), was not certified by those full conditions; it was discarded. The final certificate verifies all constraints directly, not merely aggregate injectivity. The missing direction defines an auxiliary finite-field compression coordinate, not a new primitive spatial axis.

## 3. Exact reproducible verification

Two implementations used: C++ enumerating all signed tuples of norm at most 22, even norm and nonzero (6,704,016), constructed S2/S3/S4 sizes 226970/6982/32 and found the transformation; independent JavaScript enumerating exact even norm and first nonzero positive (3,352,008) verified the displayed transformed code. All arithmetic exact bounded integers. Complete enumeration because every eligible nonzero tuple has one unique positive-first representative and either norm 2,4,...,22; recursion enumerates all signed entries within remaining budget, enforcing exact remainder zero. In the JS run, by a=0,1,2,3,4 the counts were 1475999,1489194,383311,3488,16, with maximum b respectively 3,3,2,1,0. Histogram of a+b for 0,1,2,3,4: 1357869,1485271,471813,36047,1008; zero violations. All three S sets excluded zero and matched R898. The ten missing residues are the signed versions of (0,1,28),(1,6,23),(15,40,48),(26,57,16),(27,0,40); the complement triangle check is also included below. The first-fold allowance {0,+/-1} is a conservative superset of actual equalities; the proof holds for all absolute integer endpoints, not just a fixed anchor.

Executable JS (Node or compatible JS runtime):

```javascript
const W=[[19,20,30,48,10,17],[1,21,9,58,45,43],[1,45,42,40,45,19]],P=[[0,2,12],[1,40,16],[1,45,2]],mod=x=>(x%61+61)%61;
const U=P.map(r=>W[0].map((_,i)=>mod(r.reduce((s,t,j)=>s+t*W[j][i],0))));
const d=Array(6).fill(0),counts=[0,0,0,0,0],mx=[-1,-1,-1,-1,-1],sets=[new Set(),new Set(),new Set()],hist=Array(8).fill(0);let cnt=0,bad=0;
function evald(){
 cnt++;
 let a=+(d[0]===d[1]&&d[0]===d[2])+ +(d[0]===d[3]&&d[0]===d[4])+ +((d[1]+d[3]+d[5])%3===0)+ +((d[2]+d[4]+d[5])%3===0);
 counts[a]++;
 let z=U.map(r=>mod(r.reduce((s,t,i)=>s+t*d[i],0)));
 let m=+(z[0]===0||z[0]===1||z[0]===60)+ +(z[1]===0)+ +(z[2]===0);
 mx[a]=Math.max(mx[a],m);hist[a+m]++;if(a+m>4)bad++;
 if(a>=2){
 let x=W.map(r=>mod(r.reduce((s,t,i)=>s+t*d[i],0)));
 for(let k=2;k<=a;k++){
 sets[k-2].add((x[0]*61+x[1])*61+x[2]);
 sets[k-2].add((mod(-x[0])*61+mod(-x[1]))*61+mod(-x[2]));
 }}
}
function rec(i,left,started){
 if(i===6){if(left===0&&started)evald();return;}
 for(let x=started?-left:0;x<=left;x++){d[i]=x;rec(i+1,left-Math.abs(x),started||x!==0)}
}
for(let n=2;n<=22;n+=2)rec(0,n,false);
const missing=[];
for(let i=1;i<61**3;i++)if(!sets[0].has(i))missing.push([Math.floor(i/3721),Math.floor(i/61)%61,i%61]);
let triangles=0;
for(const x of missing)for(const y of missing){const z=x.map((t,i)=>mod(t+y[i]));if(missing.some(v=>v.every((t,i)=>t===z[i])))triangles++;}
if(cnt!==3352008||bad!==0||sets[0].size!==226970||sets[1].size!==6982||sets[2].size!==32||missing.length!==10||triangles!==0||sets.some(s=>s.has(0)))throw Error("certificate mismatch");
console.log(JSON.stringify({U,cnt,counts,mx,hist,bad,missing,triangles,sizes:sets.map(s=>s.size)}));
```

## 4. Continuation

R898's eleven-step open joint projection question is resolved: fixed-W arbitrary joint recoding optimum exactly 17 bits at M=11, and 18 at M=12..14. This does not solve 14-step 17-bit code for a new W or an anchor-dependent encoding. For M=8..10 determine whether 16-bit true joint code can exploit the larger complement; alternatively change W and optimize shortest collision norm, or use anchor-dependent local graphs. Preserve all four STARs and joint relation evidence. No native typed Port/BRC observation interface, TRIADIC_CLOSURE_E, path provenance or physical-time mapping established.
