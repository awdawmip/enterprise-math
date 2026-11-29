# R901 - Exact affine STAR conflict graph via 61-level masks; sharp 17-bit aggregate capacity at fourteen steps

Date: 2026-11-30 Asia/Shanghai. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_EXHAUSTIVE_CHECK / NOT_REVIEWED.
Researcher EM-DIRECT-82A007, TASK_RESEARCH, own RA-708BCC309CE076D8BB599B91. Own recovery r3-20261130-r901-own-recovery verified original registration SUCCEEDED and no own runs; execution_authorized=false. R900 owner read SUCCEEDED, RUNNING empty as of 2026-11-29T21:28:09.860572Z. Current original owner read r3-20261130-r901-running-read last WAITING_RESOURCE / SOURCE_LOCK_BUSY. No shared claim, no formal Result or review, independent portable derivation.

## Inputs and scope

Exact predecessor R900@a503fe57d839ccc0a1534b011e66db890e91a31c, blob b5a5e1b4dcb5422ebbe5243e13e6857d4b089fc6, R895 W and R894 simultaneous integer witness construction as quoted and pinned there. Activity main read dd3d1ddfb4c47b1db37084a04c1dd31b065efc63 contained 147 checkpoints with R900 last. Frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389: P000 V5, X6 signed torsor, centered slice and joint observer contract. Global main immutable entry pair 455a0e97a029ef61088c63ed742d6b709f48f6e8 verified unchanged entry blobs, global P000 V4 and ACTIVE worldview read; current continuation, portable, research method, BRC-only and role rules read. This is auxiliary finite-field/integer graph mathematics about spatial endpoint observations, not a native BRC physical evolution, path quotient or time claim. Reuse R900's true affine witness problem; no replacement of the raw STAR observations.

## 1. Actual graph, not the translation-strengthened graph

Let V=F_61^3, T(z)=Wz mod61 with W=((19,20,30,48,10,17),(1,21,9,58,45,43),(1,45,42,40,45,19)), edge coordinates AB,AC,AD,BC,BD,CD. A,B retain labeled min-zero STAR triples; C,D retain sorted signed min-zero triples. Define G_2(M) on V: vertices v,v+r are adjacent if there exist integer endpoints z,z+d with T(z)=v, T(d)=r, at least two equal STARs, and nonzero even ||d||_1<=2M. These pairs have a common exact-M-step anchor by shortest-path midpoint and signed backtracking (R894). Necessity and sufficiency of the norm/parity condition for some common anchor follows because endpoint graph distance is L1 and both path lengths equal M. For d even, a shortest path midpoint is integral; if half its length has wrong parity, move the anchor one unit along that shortest path (when length>0) to get distances half-length +/-1, which are <=M if the parity was wrong. Pad both by opposite signed steps. For M<=14 the R895 code and current computation exclude zero residue with two equal STARs, so no loops. The question is the aggregate output of any anchor-independent recoder F(V); proper coloring of G_2 is necessary for full distance >=3 but not sufficient: the G_3 pair and G_4 single projection constraints remain.

## 2. Exact compression of origin dependence to one level

Let g=(15,34,47), gW=(0,18,46,58,13,48) mod61. The vectors W e_AB and W 1_6 are independent, both killed by g, hence span ker(g). The actual origin witness sets for C,D equality are invariant under translating AB and adding common depth, so membership is a function only of L=g v in F_61. For each nonzero residue r store a 61-bit mask B_M(r); bit L is 1 iff actual G_2 contains (v,v+r) for every (equivalently any) v with g v=L. This is exact, not an upper bound. We establish a direct algorithm:

Define A(d): d0=d1=d2; B(d): d0=d3=d4; C(d): d1+d3+d5=0 mod3; D(d): d2+d4+d5=0 mod3. If fewer than two predicates hold there is no witness. Labeled equalities constrain d only. If a labeled predicate and another predicate hold, every origin v is realizable: for A,B together z is unconstrained; for one sorted STAR with either labeled STAR, choose an integer solution of the sorted equality by a 3-cycle, then vary the three coordinates outside that sorted STAR. The determinants of W restricted to the complementary triples of C and D are 53,29 mod61, nonzero. Thus these directions contribute the full mask.

Otherwise only C,D hold. Center each local difference triple by its integer mean. Set z_CD=0 using common depth. A sorted equality is equivalent to a permutation pi with z_pi(i)-z_i=k_i, where k is the centered triple. Each permutation is feasible iff every cycle has zero sum of k. All solutions of a cycle are one integer solution plus a free constant. For the cycle containing CD, the fixed CD=0 selects the constant. For the other cycle(s), if their gW weight sum is nonzero mod61, the possible local contribution to L is all 61 levels. The two sorted triples share only CD, so their level contributions add independently.

A particularly simple closed form: if at least one centered local coordinate vanishes, choose the corresponding transposition (or identity). If the fixed index is not CD, its free singleton has nonzero gW weight; if it is CD, the other two weights sum to 15 for C or 59 for D, nonzero mod61. Thus the full mask results. Otherwise only the two 3-cycles are feasible. For C let (a,b,c)=(d_AC-h_C,d_BC-h_C,d_CD-h_C); its possible ordered z_AC,z_BC values are (c,-b) or (-a,c). For D analogously (u,v,w) and (w,-v) or (-u,w). Hence the possible levels are the four pairwise sums of {18c-58b,-18a+58c} and {46w-13v,-46u+13w}, reduced mod61. The available AB and common depth shifts then realize all v at each such level. Taking the union over all allowable integer d gives exact masks; the reverse direction has its levels shifted by g r. This proves equivalence of the masks to the true graph, not arbitrary translation of sorted STAR witnesses. The independent checker below implements the full six-permutation cycle solver, not the closed form.

## 3. Exact finite results

An initial C++ implementation enumerated 13,375,684 sign representatives through M=14 with the closed form; independent JavaScript enumerated all 26,751,368 oriented tuples using a different last-coordinate recursion and the full permutation cycle solver. Both produced the same table. Counts of nonzero directions: full / partial / empty. Missing level-directions counts pairs (L,r) for which the graph has no edge.

| M | Full | Partial | Empty | Missing level-directions | Missing degree range |
|---:|---:|---:|---:|---:|---:|
|10|172214|50886|3880|3025422|49004..49947|
|11|202294|24676|10|1255972|20118..20801|
|12|218176|8804|0|398986|6342..6658|
|13|224930|2050|0|78494|1166..1363|
|14|226712|268|0|8024|110..168|

At M=14 the aggregate Cayley graph of R898 is complete, but the actual graph still has 8024 missing level-directions, or 8024*3721/2=14,928,652 unordered missing edges. This establishes a substantial exact difference at the target horizon, not just at M=3. No claim that the actual full three-block encoding can already be compressed.

## 4. Exact independence number at 14, and aggregate bit optimum

The complement is invariant under translation by ker(g), so it suffices to root at one vertex for each of the 61 levels. At level L its neighbor offsets are H_L={r!=0: B_14(r)[L]=0}. Two offsets r,s in H_L form a complement edge iff B_14(s-r)[L+g r]=0. Exhaustively enumerate unordered pairs in H_L and triangles of this induced neighbor graph. Across all 61 roots: 66 triangles containing the root (neighbor edges) and zero K4 containing the root (neighbor triangles). A triangle witness is L=1, r=[11,24,10], s=[42,36,9]. Every vertex at that level has the same witness. Therefore independence number of true G_2(14) is exactly 3. The total number of unordered complement triangles is 66*3721/3=81862. The lower bound for proper aggregate coloring is ceil(226981/3)=75661>2^16. Thus any fixed-W actual three-block joint recoding at 14 steps needs >=17 bits, without the invalid translation assumption. This does not extend to arbitrary new W or anchor-conditioned encoders.

For an upper bound on aggregate coloring alone, 59 of 61 levels have at least one nonzero missing direction in ker(g); levels 7 and 54 have none. On each of those 59 levels choose such a direction r. Its additive cyclic subgroup has 61 elements and partitions the affine level of 3721 vertices into 61 disjoint cycles, each with consecutive vertices joined by complement edges (the mask is constant at that level). Pair consecutive vertices in each cycle, 30 pairs per cycle, leave the last vertex singleton. Each pair is a valid aggregate color class; assign different colors to all pairs and singletons (also leave both other levels singleton). This yields at most 226981-59*61*30=119011 colors<2^17. Hence the minimum fixed-length *aggregate color ID* bit count for the true G_2(14) is exactly 17, despite the 18-bit strengthened Cayley optimum. This is not an actual 17-bit three-block code: projection constraints for G_3 and G_4 are not satisfied by mere arbitrary assignment of color IDs. For the full fixed-W actual recoder the proved interval is now 17..18. R895 supplies 18-bit upper bound.

The compression represents 226980 nonzero directions times 61 origin levels instead of an explicit 226981-vertex graph adjacency matrix. It retains all origin dependence and reversal. Counts are exact finite combinatorics, not physical dynamics or complexity-runtime benchmarks.

## 5. Reproducible independent verifier and actual output

Run the following JavaScript with Node or another standard integer-safe JS runtime. All numbers in dot products are small exact integers. Two Uint32Array masks cover 61 bits; no floating-point approximation is used in the proof. Every nonzero even-norm tuple is generated exactly once per norm: enumerate first five signed integers with total absolute sum <=norm, then last coordinate is the remaining absolute value with both signs unless zero. All origin levels and all unordered pairs/triangles in the induced neighbor graph are enumerated. The reported values were checked against the C++ sign-representative implementation.

```javascript
function verify() {
  const p=61,N=p**3,W=[[19,20,30,48,10,17],[1,21,9,58,45,43],[1,45,42,40,45,19]],g=[15,34,47],mod=x=>(x%p+p)%p;
  const assert=(v,m)=>{if(!v)throw Error(m)};
  const gw=W[0].map((_,i)=>mod(g.reduce((s,v,j)=>s+v*W[j][i],0)));
  assert(gw.join()==="0,18,46,58,13,48","gW");
  const col=i=>W.map(r=>r[i]),depth=W.map(r=>mod(r.reduce((s,x)=>s+x,0)));
  const cross=(a,b)=>[mod(a[1]*b[2]-a[2]*b[1]),mod(a[2]*b[0]-a[0]*b[2]),mod(a[0]*b[1]-a[1]*b[0])];
  const dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0));
  const det=(i,j,k)=>dot(col(i),cross(col(j),col(k)));
  assert(det(0,2,4)===53&&det(0,1,3)===29&&cross(col(0),depth).some(x=>x)&&dot(g,col(0))===0&&dot(g,depth)===0,"ranks");
  const id=(x,y,z)=>(mod(x)*p+mod(y))*p+mod(z),vec=i=>[Math.floor(i/p/p),Math.floor(i/p)%p,i%p];
  const levels=new Uint8Array(N);for(let i=0;i<N;i++)levels[i]=dot(g,vec(i));
  const lo=new Uint32Array(N),hi=new Uint32Array(N),ALLHI=2**29-1;
  const full=i=>lo[i]===4294967295&&hi[i]===ALLHI;
  const fill=i=>{lo[i]=4294967295;hi[i]=ALLHI};
  const put=(i,l)=>{if(l<32)lo[i]|=1<<l;else hi[i]|=1<<(l-32)};
  const has=(i,l)=>l<32?((lo[i]>>>l)&1)!==0:((hi[i]>>>(l-32))&1)!==0;
  const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
  // Independent cycle solver: CD is local index 2, set its coordinate to zero.
  function local(a,b,c,weights) {
    const h=(a+b+c)/3,k=[a-h,b-h,c-h],ans=[];
    for(const perm of perms){
      const seen=[false,false,false],z=[0,0,0];let valid=true,free=false;
      for(const start of [2,0,1])if(!seen[start]){
        let i=start,s=0,w=0;
        do{seen[i]=true;w+=weights[i];s+=k[i];const j=perm[i];if(j!==start)z[j]=s;i=j}while(i!==start);
        if(s!==0){valid=false;break}
        if(start!==2&&mod(w)!==0)free=true;
      }
      if(valid){if(free)return null;ans.push(dot(z,weights))}
    }
    assert(ans.length>0,"local feasible");return ans;
  }
  const d=[0,0,0,0,0,0];let cnt=0,eligible=0;
  function visit(){
    cnt++;const A=d[0]===d[1]&&d[0]===d[2],B=d[0]===d[3]&&d[0]===d[4],C=(d[1]+d[3]+d[5])%3===0,D=(d[2]+d[4]+d[5])%3===0;
    if(+A+ +B+ +C+ +D<2)return;eligible++;
    const t=W.map(r=>dot(r,d)),r=id(...t);assert(r!==0,"no zero collision residue");
    if(full(r))return;
    if(A||B){fill(r);return}
    assert(C&&D,"CD");
    const c=local(d[1],d[3],d[5],[gw[1],gw[3],0]),e=local(d[2],d[4],d[5],[gw[2],gw[4],0]);
    if(c===null||e===null){fill(r);return}
    for(const x of c)for(const y of e)put(r,mod(x+y));
  }
  // All oriented tuples (not sign representatives), last coordinate fixed by the remaining norm.
  function rec(i,left){if(i===5){d[5]=left;visit();if(left){d[5]=-left;visit()}return}for(let x=-left;x<=left;x++){d[i]=x;rec(i+1,left-Math.abs(x))}}
  const stats=[];
  for(let M=1;M<=14;M++){
    rec(0,2*M);if(M!==3&&M<10)continue;
    let fullN=0,partial=0,empty=0,miss=0;const degree=Array(p).fill(0);
    for(let r=1;r<N;r++){
      if(full(r)){fullN++;continue}
      if(!lo[r]&&!hi[r])empty++;else partial++;
      for(let L=0;L<p;L++)if(!has(r,L)){miss++;degree[L]++}
    }
    stats.push({M,cnt,eligible,full:fullN,partial,empty,miss,degreeMin:Math.min(...degree),degreeMax:Math.max(...degree)});
    if(M===3)assert(!has(id(13,47,12),0),"R900 false edge");
  }
  const expected=[[3,6320,992,962,30,225988,13786978,226010,226018],[10,3898488,451722,172214,50886,3880,3025422,49004,49947],[11,6704016,773630,202294,24676,10,1255972,20118,20801],[12,11024624,1265828,218176,8804,0,398986,6342,6658],[13,17455256,1989592,224930,2050,0,78494,1166,1363],[14,26751368,3044612,226712,268,0,8024,110,168]];
  assert(JSON.stringify(stats.map(s=>Object.values(s)))===JSON.stringify(expected),"C++ crosscheck");
  const dirs=[];for(let r=1;r<N;r++)if(!full(r))dirs.push(r);
  const sub=(a,b)=>{const x=vec(a),y=vec(b);return id(x[0]-y[0],x[1]-y[1],x[2]-y[2])};
  let rootedTriangles=0,rootedK4=0,witness=null;
  const within=[],localTriangles=[];
  for(let L=0;L<p;L++){
    const H=dirs.filter(r=>!has(r,L));within.push(H.filter(r=>levels[r]===0).length);
    let tri=0;const adj=H.map(()=>new Set());
    for(let i=0;i<H.length;i++)for(let j=i+1;j<H.length;j++){
      if(!has(sub(H[j],H[i]),mod(L+levels[H[i]]))){adj[i].add(j);tri++;if(!witness)witness={L,r1:vec(H[i]),r2:vec(H[j])}}
    }
    for(let i=0;i<H.length;i++)for(const j of adj[i])for(const k of adj[j])if(adj[i].has(k))rootedK4++;
    rootedTriangles+=tri;localTriangles.push(tri);
  }
  assert(rootedTriangles===66&&rootedK4===0&&within.filter(x=>x>0).length===59,"clique and layer checks");
  // Verify reverse-edge consistency for every compressed non-full direction.
  for(const r of dirs){const rr=sub(0,r);for(let L=0;L<p;L++)assert(has(r,L)===has(rr,mod(L+levels[r])),"undirected");}
  return {gw,depth,complementDeterminants:[det(0,2,4),det(0,1,3)],stats,rootedTriangles,rootedK4,witness,within,localTriangles,triangles:rootedTriangles*p*p/3,alpha:3,lowerColors:Math.ceil(N/3),layerPairColorUpper:N-59*p*30};
}
console.log(JSON.stringify(verify(),null,2));
```

Actual returned evidence:
```json
{
  "gw": [
    0,
    18,
    46,
    58,
    13,
    48
  ],
  "depth": [
    22,
    55,
    9
  ],
  "complementDeterminants": [
    53,
    29
  ],
  "stats": [
    {
      "M": 3,
      "cnt": 6320,
      "eligible": 992,
      "full": 962,
      "partial": 30,
      "empty": 225988,
      "miss": 13786978,
      "degreeMin": 226010,
      "degreeMax": 226018
    },
    {
      "M": 10,
      "cnt": 3898488,
      "eligible": 451722,
      "full": 172214,
      "partial": 50886,
      "empty": 3880,
      "miss": 3025422,
      "degreeMin": 49004,
      "degreeMax": 49947
    },
    {
      "M": 11,
      "cnt": 6704016,
      "eligible": 773630,
      "full": 202294,
      "partial": 24676,
      "empty": 10,
      "miss": 1255972,
      "degreeMin": 20118,
      "degreeMax": 20801
    },
    {
      "M": 12,
      "cnt": 11024624,
      "eligible": 1265828,
      "full": 218176,
      "partial": 8804,
      "empty": 0,
      "miss": 398986,
      "degreeMin": 6342,
      "degreeMax": 6658
    },
    {
      "M": 13,
      "cnt": 17455256,
      "eligible": 1989592,
      "full": 224930,
      "partial": 2050,
      "empty": 0,
      "miss": 78494,
      "degreeMin": 1166,
      "degreeMax": 1363
    },
    {
      "M": 14,
      "cnt": 26751368,
      "eligible": 3044612,
      "full": 226712,
      "partial": 268,
      "empty": 0,
      "miss": 8024,
      "degreeMin": 110,
      "degreeMax": 168
    }
  ],
  "rootedTriangles": 66,
  "rootedK4": 0,
  "witness": {
    "L": 1,
    "r1": [
      11,
      24,
      10
    ],
    "r2": [
      42,
      36,
      9
    ]
  },
  "within": [
    16,
    4,
    6,
    8,
    2,
    12,
    2,
    0,
    18,
    8,
    12,
    12,
    4,
    14,
    2,
    12,
    16,
    4,
    14,
    14,
    4,
    2,
    6,
    14,
    12,
    18,
    2,
    14,
    12,
    12,
    6,
    6,
    12,
    12,
    14,
    2,
    18,
    12,
    14,
    6,
    2,
    4,
    14,
    14,
    4,
    16,
    12,
    2,
    14,
    4,
    12,
    12,
    8,
    18,
    0,
    2,
    12,
    2,
    8,
    6,
    4
  ],
  "localTriangles": [
    0,
    3,
    0,
    0,
    3,
    2,
    2,
    1,
    0,
    1,
    0,
    1,
    1,
    0,
    4,
    1,
    0,
    0,
    1,
    3,
    1,
    3,
    0,
    1,
    3,
    0,
    0,
    0,
    1,
    1,
    0,
    0,
    1,
    1,
    0,
    0,
    0,
    3,
    1,
    0,
    3,
    1,
    3,
    1,
    0,
    0,
    1,
    4,
    0,
    1,
    1,
    0,
    1,
    0,
    1,
    2,
    2,
    3,
    0,
    0,
    3
  ],
  "triangles": 81862,
  "alpha": 3,
  "lowerColors": 75661,
  "layerPairColorUpper": 119011
}
```

## 6. Continuation

Compute exact compressed G_3 and G_4 masks using the same level witness argument: for a required triple with A,B and one sorted STAR the mask is full; for a required triple with C,D and one labeled STAR and for all four STARs use the exact C,D mask. Search for a 5+6+6 actual encoding with origin-level dependent folding and compatible pair/single projections, using the 17-bit aggregate construction as a diagnostic not as a completed code. For full fixed-W 14-step coding 17 vs18 remains open; general new W and anchor-conditioned coding remain open. Retain typed Port/BRC observer interface, TRIADIC_CLOSURE_E, path provenance and physical time as unresolved. Preserve R900 correction and all original source bytes.
