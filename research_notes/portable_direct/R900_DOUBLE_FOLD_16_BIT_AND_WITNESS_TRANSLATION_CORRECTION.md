# R900 - Double-fold 16-bit code at ten steps; correction of universal translation in the joint-recoding lower bounds

2026-11-30 Asia/Shanghai. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_EXHAUSTIVE_CHECK / NOT_REVIEWED.
Researcher EM-DIRECT-82A007, TASK_RESEARCH, own RA-708BCC309CE076D8BB599B91. Own session recovery verified registration SUCCEEDED, no own runs, execution_authorized=false. R899 owner query r3-20261130-r899-running-read SUCCEEDED, empty RUNNING filter at 2026-11-29T20:31:01.048761Z; R900 query r3-20261130-r900-running-read last observed WAITING_RESOURCE / SOURCE_LOCK_BUSY. Preserve original query. Independent portable derivation, no shared claim or control mutation.

## Sources and scope

Global canonical entry pair verified immutable main b99816d2eb8aaeaf3f0cc366c5ce1f9d81537b38 (entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613); global P000 V4, ACTIVE worldview, role, math, current normative, portable, BRC-only, activity and journal rules consulted. Frozen science unchanged a72226e2430ffa4786321ac86e7f0c599d5f0389: p000_reality_foundation.json V5; definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md; definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md; definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Exact predecessors R899@92ead615bc9b8c11824b2bdedd21311298ff1d35, R898@d9611ce6bf54f53c814493fc6e0f6deafee51994, R894@52b437b620a2cbb4f89b1b59676f4db2f202752d. This is auxiliary exact integer endpoint/observer coding, not a native typed BRC physical computation, path quotient, or heartbeat-time identification.

## 1. Positive construction: 16 bits for all M<=10

Edge order AB,AC,AD,BC,BD,CD; A,B ordered min-zero STAR, C,D sorted signed min-zero STAR. Retain all four. W=((19,20,30,48,10,17),(1,21,9,58,45,43),(1,45,42,40,45,19)), T(y)=Wy mod61 from R895. Set
P=((14,47,38),(49,25,20),(55,25,20)), det P=1 mod61;
U=PW mod61=((46,49,60,38,0,53),(0,26,34,27,14,31),(53,24,31,10,13,11)).
Represent t=Uy mod61 in 0..60. Side blocks
F(y)=(floor(t0/2),floor(t1/2),t2).
Alphabet sizes 31,31,61; block widths 5+5+6=16. Uniform, no anchor dependence.

Theorem: for all exact 0<=M<=10, any distinct endpoints y,z from a common anchor after M signed coordinate steps have joint seven-block distance >=3. Hence one arbitrary substitution or two known erasures are correctable. Proof: d=y-z belongs to D_M={nonzero integer d, even L1 norm <=2M}. By R894, the number of actual equal STARs is at most a(d), the sum of predicates
d0=d1=d2; d0=d3=d4; d1+d3+d5=0 mod3; d2+d4+d5=0 mod3.
If two folded outputs are equal their respective transformed modular differences are in {0,+1,-1}. Let b count these two near-zero conditions and exact zero in t2. Thus total equal blocks <=a+b. The complete certificate below finds no a+b>4 for D_10. This sufficiency does not require arbitrary vector translations to preserve sorted STARs. M=0 has no distinct endpoint pair. Scope: spatial endpoint, not full decorated state or future path observations.

Search method: C++ enumerated all signed even-norm tuples through 20 and built the nested sets S_k={T(d):a(d)>=k}. Choose v=(0,59,33), w=(10,20,39), whose signed combinations v,w,v+w,v-w lie outside S2. Take rows alpha,beta dual to v,w and gamma orthogonal to both. For S3 check that no two collision allowances hold, and S4 none. Seeded search found P after 96306 candidate pairs, 17 eligible independent direction pairs, 325 row-pair checks. This is not an exhaustive search of all P. The positive construction is instead independently exhaustively verified by the code in section 5.

## 2. Exact 16-bit optimum for the stronger uniform difference certificate model

Define the difference-robust recoding model by requiring, for every v in F61^3 and d in D_M, the number of equal side outputs of F(v) and F(v+T(d)) <=4-a(d). This is an explicit stronger guarantee than the actual STAR error-correction requirement. Its aggregate condition is proper coloring of Cay(V,S2).

At M=10, |S2|=223100, |S3|=4828, |S4|=28, zero absent. The nonzero complement H has 3880 elements. Every independent set of Cay(V,S2) translates to a set containing zero, with all other vertices in H. Define graph J on H with u~v iff u-v in H. A clique of size k in J corresponds to an independent set of size k+1 containing zero. Exact enumeration: J has 56496 edges, 5100 triangles, zero K4. A triangle witness consists of (0,0,22),(1,1,22),(38,1,57). Thus the independence number of the aggregate Cayley conflict graph is exactly 4. Every full color class has at most 4 vertices, and the number of distinct aggregate outputs is >=ceil(226981/4)=56746>32768=2^15. Therefore 16 bits are necessary in this stronger model. Section 1 attains the bound, including pair and single constraints. Independent C++ branch-and-bound also found clique number 4 in the complement including zero. For M=11 and M=12..14 R898/R899 graph lower bounds remain valid in this stronger model, not automatically for actual STAR observers. Consequently the robust certificate optimum is 16 at M=10, 17 at M=11, 18 at M=12..14.

## 3. Correction: R898's necessity proof has a translation gap, with an explicit false edge

R894 simultaneous realizability for a fixed d is valid. R898 section 1 additionally asserted that an arbitrary common integer translation preserves all STAR equalities, then used surjectivity of T to force every edge of the Cayley graphs. This additional assertion is false for sorted STARs. A common scalar shift preserves sorted relative readouts; arbitrary axis-specific translation need not.

Take M=3, d=(0,1,1,1,1,-2), norm 6, a(d)=2 (C,D), T(d)=(13,47,12). Exact bounded enumeration shows d is the only nonzero even-norm <=6 difference with this residue. To realize both C,D equalities, each local triple (AC,BC,CD) or (AD,BD,CD) has difference (1,1,-2), mean zero. Since none of its differences is zero, the only feasible permutations are the two 3-cycles. After setting z_CD=0 each of the two other local entries must be (-2,-1) or (-1,-2). AB is arbitrary, and a common depth h on the five visible entries is arbitrary. Thus the possible residue origins T(z) are contained in four affine translates of span(W e_AB,W 1_6).
Let g=(15,34,47); gW=(0,18,46,58,13,48) mod61, so g kills both free directions. The four affine levels of g T(z) are 45,17,5,38, none zero. In particular z with T(z)=0 cannot realize both C and D equalities. The edge (0,(13,47,12)) exists in the aggregate Cayley graph at M=3, but not in the actual STAR two-equality conflict graph. Reversing the oriented pair cannot evade this because the forward difference is unique. This is a counterexample to edgewise equality of the two graphs, not by itself a counterexample to a numerical optimality statement at M=11..14.

Concrete translation failure: z=(0,0,0,1,1,2) and z+d=(0,1,1,2,2,0) have equal sorted C and D normalized triples. Adding e_AC to both changes C from (0,1,2) to normalized (0,0,1) and the other endpoint to normalized (0,2,2). Thus the claimed arbitrary translation is invalid.

Consequences: R898 saturation and R899 aggregate lower bounds are mathematically sound for the uniform difference certificate model; for the actual arbitrary joint postprocessor class their necessity argument needs repair. R899 positive 17-bit code, R895 positive 18-bit code, R894 translation-invariant equality lower bound and the present positive 16-bit code are unaffected. Do not claim actual fixed-T optimum 16/17/18 solely from those graph lower bounds. Audit downstream lower bounds whose proof relies on arbitrary witness translation; do not alter historical files or imply independent review.

## 4. Exact replacement for the true conflict graphs

For any d in D_M and subset K of k STARs required equal, enforce the labeled STAR predicates and enumerate the two unlabeled STAR permutations (at most 36 choices). For an unlabeled triple, h=sum local d/3 must be integer, and constraints z_pi(i)-z_i=d_i-h are exact. Form a finite graph of coordinate difference equations. It is feasible iff each oriented cycle has zero net difference; then choose a base integer solution z0 and one arbitrary integer additive constant per connected component. Isolated axes count as components. Thus all solutions are z0+sum_j n_j 1_{C_j}. Under T mod61 the admissible base residue set is exactly T(z0)+span_F61{W 1_{C_j}}. Every residue in it lifts to an integer z since the component constants are free. R894 common-anchor reachability then holds independently of z. Add actual edge (v,v+T(d)) only for v in this affine set, and take the union over d,K,permutations. For k=2,3,4, proper coloring of these actual graphs by respectively all three, each two, and each one output is now necessary and sufficient by the original Hamming argument, without any false translation assumption. This is a constructive finite exact reduction; graph chromatic optimization at M=11..14 remains unperformed.

## 5. Complete verification

C++ candidate search and clique DFS actually executed on local tool runtime. Independent Node JS enumerated 1949244 sign representatives; counts by a=0..4: [855911,867472,223443,2404,14]; max b [3,3,2,1,0]; violations 0. Exact recursion for each even norm 2..20 uses remaining L1 budget, first nonzero positive; a,b are even under sign reversal. The residue sets add both signs. Completeness follows by unique coordinate tuple, norm and sign representative. J counts use all 3880 choose 2 unordered pairs, then sorted triangle and K4 enumeration. All arithmetic bounded integers. Independent small Python enumeration confirmed sole d for T(d)=(13,47,12) and four levels. Reproducible Node code (including small counterexample check):

```javascript
const W=[[19,20,30,48,10,17],[1,21,9,58,45,43],[1,45,42,40,45,19]],P=[[14,47,38],[49,25,20],[55,25,20]],p=61,N=p**3,mod=x=>(x%p+p)%p;
const U=P.map(r=>W[0].map((_,i)=>mod(r.reduce((s,t,j)=>s+t*W[j][i],0))));
const d=Array(6).fill(0),aMax=new Uint8Array(N),counts=Array(5).fill(0),mx=Array(5).fill(-1);let cnt=0,bad=0;
const id=(x,y,z)=>(x*p+y)*p+z,vec=i=>[Math.floor(i/(p*p)),Math.floor(i/p)%p,i%p],near=x=>x===0||x===1||x===60;
function check(){cnt++;let a=+(d[0]===d[1]&&d[0]===d[2])+ +(d[0]===d[3]&&d[0]===d[4])+ +((d[1]+d[3]+d[5])%3===0)+ +((d[2]+d[4]+d[5])%3===0);counts[a]++;const t=U.map(r=>mod(r.reduce((s,w,i)=>s+w*d[i],0)));let b=+near(t[0])+ +near(t[1])+ +(t[2]===0);mx[a]=Math.max(mx[a],b);if(a+b>4)bad++;if(a>=2){const z=W.map(r=>mod(r.reduce((s,w,i)=>s+w*d[i],0)));for(const s of [1,-1]){const k=id(...z.map(v=>mod(s*v)));aMax[k]=Math.max(aMax[k],a)}}}
function rec(i,left,started){if(i===6){if(left===0&&started)check();return;}for(let x=started?-left:0;x<=left;x++){d[i]=x;rec(i+1,left-Math.abs(x),started||x!==0)}}
for(let n=2;n<=20;n+=2)rec(0,n,false);
const missing=[],sizes=[0,0,0];for(let i=1;i<N;i++){let a=aMax[i];if(a<2)missing.push(vec(i));for(let k=2;k<=a;k++)sizes[k-2]++}
const adj=missing.map(()=>new Set());let edges=0,triangles=0,k4=0,witness=null;
for(let i=0;i<missing.length;i++)for(let j=i+1;j<missing.length;j++){let x=missing[i],y=missing[j];if(aMax[id(mod(x[0]-y[0]),mod(x[1]-y[1]),mod(x[2]-y[2]))]<2){adj[i].add(j);edges++}}
for(let i=0;i<adj.length;i++)for(const j of adj[i])for(const k of adj[j])if(adj[i].has(k)){triangles++;if(!witness)witness=[missing[i],missing[j],missing[k]];for(const l of adj[k])if(adj[i].has(l)&&adj[j].has(l))k4++}
if(cnt!==1949244||bad||aMax[0]||sizes.join()!= '223100,4828,28'||missing.length!==3880||edges!==56496||triangles!==5100||k4)throw Error('certificate mismatch');
console.log(JSON.stringify({U,cnt,counts,mx,bad,sizes,missing:missing.length,edges,triangles,k4,witness}));
// Exact small counterexample: enumerate all signed differences of even norm <=6.
const found=[];function small(i,left){if(i===6){if(left)return;const t=W.map(r=>mod(r.reduce((s,w,j)=>s+w*d[j],0)));if(t.join()==='13,47,12')found.push([...d]);return;}for(let x=-left;x<=left;x++){d[i]=x;small(i+1,left-Math.abs(x))}}
for(let n=2;n<=6;n+=2)small(0,n);
if(JSON.stringify(found)!=='[[0,1,1,1,1,-2]]')throw Error('difference uniqueness');
const g=[15,34,47],dot=(a,b)=>mod(a.reduce((s,v,i)=>s+v*b[i],0)),gw=W[0].map((_,i)=>dot(g,W.map(r=>r[i]))),levels=[];
for(const [a,b] of [[-2,-1],[-1,-2]])for(const [c,e] of [[-2,-1],[-1,-2]])levels.push(dot(gw,[0,a,c,b,e,0]));
if(gw.join()!=='0,18,46,58,13,48'||levels.join()!=='45,17,5,38'||levels.includes(0))throw Error('witness levels');
console.log(JSON.stringify({found,gw,levels}));
```

## 6. Continuation

Fixed-W 16-bit construction achieved at 10 steps, including all projection constraints; no need to search that target again. Primary next: compute true affine-witness graphs (or compressed component-subspace edge certificates), especially the lower-bound gap at M=11..14, and seek anchor-independent 16/17-bit actual coding beyond the robust certificate model. Keep proof of future observer scope, retain raw STAR blocks. General new W / anchor-dependent coding remains open. Typed Port/BRC observation interface, TRIADIC_CLOSURE_E, path provenance and physical time remain open.
