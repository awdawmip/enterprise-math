# R888 — Independent local STAR frames: exact two-step collision classification and orientation repair

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Own recovered session metadata MCP-ec17f2f30fb8409f8e664eb29ae6c08c, researcher EM-DIRECT-82A007, TASK_RESEARCH, Activity RA-708BCC309CE076D8BB599B91. Recovery reports runs=[], uploads=[], execution_authorized=false. R886 original owner read SUCCEEDED; fresh R888 owner read r3-20261129-r888-running-read SUCCEEDED, RUNNING=[], next_cursor=null, as_of 2026-11-29T09:20:37.147564Z, Source 1c93b7b5596fb60817ad975115c4fad809ba39b6. Independent informed coordinate-graph research; no shared task ownership changed.

Sources: global entry pair verified at 4cd47831bcbc0464973388b54b07b4631fdc2e1a, global P000 V4, ACTIVE worldview, informed/TASK role and activity/journal rules. Current EM continuation, portable, research method and activity protocols read. Frozen science pin a72226e2430ffa4786321ac86e7f0c599d5f0389 unchanged: p000_reality_foundation.json (V5), definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md (sections 3,5,9,10), definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md (sections 6,7,11,12), definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Predecessor R887 immutable b1c90e79b1b29300e2ec31c7e8e22dce6af7a2d2:research_notes/portable_direct/R887_K4_PARTIAL_STAR_HYBRID_DEPTH_AND_COHERENT_DISTANCE.md. R887 assumed a single coherent vertex-induced permutation. Here we deliberately weaken this to independent local frames while retaining the four STAR identities. Pinned torsor section 9 freezes S6 axis permutations and the S4 atlas subgroup; centered slice section 7 specifies chart-local carrier generators and exact axial coordinates, but neither of these statements establishes an independently varying S3 or sign action as actual native transport. The two observation models below are conditional observer models; no claim of executed typed BRC or physical dynamics.

## 1. Definitions and collision residue

K4 edges in order AB, AC, AD, BC, BD, CD are six X6 coordinates; S_v denotes the three incident edges at vertex v. For known complete anchor x, exact M-step endpoints are B_M(x)={y: ||y-x||_1<=M, sum(y-x)=M mod 2} (reuse signed N-BRC path reachability). Star identity v is known, but its three edge labels may be independently permuted. Sign is retained in Model U. The observed value is U_v(y)=can3(sort(y|S_v)), where sort is ascending. This is precisely the local relative orbit under S3; no global S4 alignment is assumed.

If two endpoints y,z give equal U_v for all v, each star multiset differs by a local integer translation, hence sum_{e in S_v}(y_e-z_e)=0 mod 3. Set d=y-z. The unsigned incidence equations of K4 over F3 imply
d_AB=d_CD=a, d_AC=d_BD=b, d_AD=d_BC=c (mod 3), a+b+c=0.
Proof: denote edge residues (a,b,c,D,E,F). The four equations are a+b+c=0, a+D+E=0, b+D+F=0, c+E+F=0. Adding and subtracting gives 2(D-c)=2(E-b)=2(F-a)=0; 2 is invertible in F3. Thus the nonzero support of any residue vector contains at least two whole opposite-edge pairs. Since ||d||_1<=2M and sum(d) is even, for M=1 there is no nonzero d: nonzero residue requires at least four units, and a nonzero vector with all residues zero requires at least three units. Consequently **all four independent unordered sign-retaining STARs determine the full labeled endpoint at M=1 for EVERY integer anchor**. M=0 is trivial.

For M=2, all-zero residue with nonzero d would need one +/-3 entry (odd total) or mass at least 6; neither is allowed. A nonzero residue has exactly two opposite-edge pairs with nonzero residues and the third zero. Mass <=4 forces each nonzero entry to equal +1 or -1, with two +1 on one pair P and two -1 on another pair Q. Hence
d = 1_P - 1_Q,
up to sign, where P,Q are distinct perfect matchings of K4. In particular star sums agree exactly, so the local translations are zero.

## 2. Complete two-step collision classification

For each pair of distinct perfect matchings P,Q and integer c, form the endpoints y,z with common values x on the remaining matching, and
z_e=c on P, c+1 on Q;
y_e=c+1 on P, c on Q.
They are an indistinguishable distinct pair at M=2 iff ||x-y||_1=||x-z||_1=2. These are ALL collisions (unordered endpoint pairs).

Proof of necessity: each star contains one +1 edge and one -1 edge and one unchanged edge. Cancel the common unchanged entry from the equal multisets. The other two values must exchange, i.e. z on the minus edge is exactly one greater than z on the plus edge. The union P union Q is an alternating connected 4-cycle; the equations force all z values on P equal c and on Q equal c+1. The triangle inequality is saturated, since ||y-z||_1=4 and each endpoint lies within 2 of x. Therefore x coincides with both on unchanged edges and lies in the coordinatewise integer segment between y,z on changed edges; both distances equal 2. Conversely these two distance constraints give exact signed two-step reachability and every star exchanges its two changed edge values, preserving U. QED.

This is a constant-size exact collision test for any x. For each of the three pairs P,Q, let l=min_{e in P union Q} x_e; only c=l or l-1 can work. Check the six possible pairs of candidate endpoints by two L1 distances. No exhaustive search over spatial cells is required.

At x=0, exactly two nontrivial fibers occur, each of size 3: positive indicator vectors of the three perfect matchings, and their negatives. All other two-step endpoints have singleton fibers. Analytically, the criterion forces c=0 or -1 and the unchanged matching is zero. Thus x=0 exhibits three distinct spatial endpoints with identical reports, not merely differing labels of a single endpoint.

## 3. Sharp orientation repair

Upgrade ANY ONE of the four STARs from U_v to the labeled relative triple can3(y|S_v) (equivalently the frozen axial carrier readout with known ordered generators). Every collision in section 2 has local difference (+1,-1,0) in some order at EVERY STAR. It is not constant, so the upgraded observer separates it. Therefore all four STARs with just one labeled STAR suffice for M<=2 at every x; zero labeled STARs do not suffice uniformly at M=2 (x=0). The M=1 case needs none. This is one orientation upgrade, not an assertion that a single relative triple alone gives all coordinates. At M>=3 even all four labeled relative STARs fail uniformly: choose y=x+1_P3, z=x-1_{P3^c} for any three-edge set P3; their difference is the full diagonal and both are 3 steps from x. For even M>=4 add the same unit step to both, then pad by canceling pairs; odd M>=3 pad directly. Thus the maximum universal horizon of all-relative STAR observations with one orientation upgrade is exactly two steps.

Alternative Model D: independently allow central sign reversal in each local frame in addition to S3, i.e. retain the orbit of the relative triple under permutations and multiplication by -1. A labeled upgrade now fixes BOTH edge order and sign. At x=0 any two or fewer upgraded stars omit at least one edge ij; endpoints +e_ij and -e_ij at M=1 (or +/-2e_ij at M=2) agree in every unupgraded Model D star and every upgraded star. Conversely any three labeled STARs cover all six edges and share edges, hence their labeled relative triple observations determine full relative coordinates (R887). R883's depth bound gives full endpoint recovery for M<=2. Thus the exact number of upgrades for uniform recovery across anchors in Model D is THREE, for each of M=1,2. This separates the mathematical consequences of independent permutations versus independent sign ambiguity. Actual transport semantics remain to be established.

## 4. General fiber algorithm, arbitrary M

For each STAR independently choose an ordering r_v of its reported sorted min-zero triple (at most 6 distinct orderings). Let a_{v,e} be the assigned residual on incident edge e. The true shared edge value must satisfy a_{u,uv}+h_u=a_{v,uv}+h_v. Fix h_A=0. Edges Av determine h_v=a_{A,Av}-a_{v,Av} for v=B,C,D. Check the remaining three equalities on BC,BD,CD (equivalently three fundamental cycle sums vanish). These are necessary and sufficient for consistent gluing. On success define q_{uv}=a_{u,uv}+h_u. All compatible complete coordinates for this ordering are exactly q+t*1, t integer, and satisfy ||q+t*1-x||_1<=M and the signed-step parity condition. Use R883's convex integer interval computation; parity is independent of t because the dimension is even. Enumerate the union over at most 6^4=1296 ordering choices, deduplicating canonical q (or endpoints). Each successful candidate retains its local frame witness and cycle consistency. For Model D add both sign choices (at most 12^4 assignments) before gluing. This recovers exact endpoint fibers for any horizon, including empty inconsistent reports, and separates coordinate candidates from local-frame realizations. It does not quotient away frame or ordered-path provenance; evaluate N_M(y-x) separately when path multiplicities are requested. Candidate interval construction does not require enumerating the potentially long path words.

## 5. Executed exact check

JavaScript integer arithmetic (all values and counters within exact integer range; no numerical approximation). Exhaustive signed coordinate-step endpoint layers M=0..4 by recurrence. All 729 anchors in {0,1,2}^6 plus three named anchors; every reachable endpoint for M=1,2; compare the entire unordered set of colliding endpoint pairs with theorem section 2 and test all four single-orientation choices. At x=0 check the two nontrivial fibers; for three anchors compare the general glue algorithm against independent endpoint grouping, all report fibers M<=2 and deterministic sampled report fibers at M=3,4. For Model D at x=0 exhaust all 16 subsets of oriented stars for M=1,2. All assertions passed, repeated with the embedded script below. Output:

```json
{
  "anchors": 732,
  "endpoints": 62220,
  "pairChecks": 1464,
  "collisionPairs": 378,
  "ambiguousAnchors": 259,
  "orientedChecks": 5856,
  "originFibers": [
    3,
    3
  ],
  "glueChecks": 331,
  "dihedralMasks": 32
}
```

```javascript
function verify(){
const E=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]], S=Array.from({length:4},(_,v)=>E.map((e,i)=>e.includes(v)?i:-1).filter(i=>i>=0)), P=[[0,5],[1,4],[2,3]], zero=Array(6).fill(0);
const k=x=>x.join(","),can=x=>{let m=Math.min(...x);return x.map(v=>v-m)},add=(x,y)=>x.map((v,i)=>v+y[i]),dist=(x,y)=>x.reduce((s,v,i)=>s+Math.abs(v-y[i]),0),pair=(a,b)=>[k(a),k(b)].sort().join("|");
const O=(x,oriented=-1,sign=false)=>S.map((s,v)=>{let a=s.map(i=>x[i]);if(v===oriented)return k(can(a));let r=can(a.sort((a,b)=>a-b));if(sign){let t=can(a.map(v=>-v).sort((a,b)=>a-b));return [k(r),k(t)].sort()[0]}return k(r)}).join("|");
const layers=[[zero]];for(let m=1;m<=4;m++){let d=new Map();for(let z of layers[m-1])for(let i=0;i<6;i++)for(let s of [-1,1]){let y=z.slice();y[i]+=s;d.set(k(y),y)}layers.push([...d.values()])}
const assert=(q,m)=>{if(!q)throw Error(m)};
let counts={anchors:0,endpoints:0,pairChecks:0,collisionPairs:0,ambiguousAnchors:0,orientedChecks:0,originFibers:[],glueChecks:0,dihedralMasks:0};
function buckets(x,m,oriented=-1,sign=false){let d=new Map();for(let u of layers[m]){let y=add(x,u),key=O(y,oriented,sign);if(!d.has(key))d.set(key,[]);d.get(key).push(y)}return d}
function predicted(x){let out=new Set();for(let p=0;p<3;p++)for(let q=p+1;q<3;q++){let ids=P[p].concat(P[q]),lo=Math.min(...ids.map(i=>x[i]));for(let c of [lo-1,lo]){let a=x.slice(),b=x.slice();for(let i of P[p]){a[i]=c;b[i]=c+1}for(let i of P[q]){a[i]=c+1;b[i]=c}if(dist(x,a)===2&&dist(x,b)===2)out.add(pair(a,b))}}return out}
let anchors=[];for(let n=0;n<729;n++){let z=[],a=n;for(let i=0;i<6;i++){z.push(a%3);a=Math.floor(a/3)}anchors.push(z)}
anchors.push([0,0,0,8,12,16],[0,1,4,9,16,25],[-3,-2,0,1,3,4]);
for(let x of anchors){counts.anchors++;for(let m of [1,2]){let d=buckets(x,m);counts.endpoints+=layers[m].length;let actual=new Set();for(let f of d.values())for(let i=0;i<f.length;i++)for(let j=i+1;j<f.length;j++)actual.add(pair(f[i],f[j]));let exp=m===1?new Set():predicted(x);assert(actual.size===exp.size&&[...actual].every(a=>exp.has(a)),"collision classification "+k(x)+" M"+m);counts.pairChecks++;counts.collisionPairs+=actual.size;if(actual.size)counts.ambiguousAnchors++;for(let v=0;v<4;v++){assert(buckets(x,m,v).size===layers[m].length,"orientation");counts.orientedChecks++}if(k(x)===k(zero)&&m===2)counts.originFibers=[...d.values()].filter(f=>f.length>1).map(f=>f.length)}}
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function glue(x,m,report){let rr=report.split("|").map(s=>s.split(",").map(Number)),opts=rr.map(a=>[...new Map(perms.map(p=>{let z=p.map(i=>a[i]);return [k(z),z]})).values()]),out=new Set();for(let a of opts[0])for(let b of opts[1])for(let c of opts[2])for(let d of opts[3]){let r=[a,b,c,d],h=[0,0,0,0];for(let v=1;v<4;v++){let i=E.findIndex(e=>e[0]===0&&e[1]===v);h[v]=r[0][S[0].indexOf(i)]-r[v][S[v].indexOf(i)]}let q=E.map(([u,v],i)=>r[u][S[u].indexOf(i)]+h[u]);if(E.some(([u,v],i)=>q[i]!==r[v][S[v].indexOf(i)]+h[v]))continue;let lo=Math.max(...x.map((v,i)=>v-q[i]-m)),hi=Math.min(...x.map((v,i)=>v-q[i]+m));for(let t=lo;t<=hi;t++){let y=q.map(v=>v+t),l=dist(x,y);if(l<=m&&(m-l)%2===0)out.add(k(y))}}return out}
for(let x of [zero,anchors[100],anchors[730]])for(let m=0;m<=4;m++){let d=buckets(x,m),entries=[...d.entries()];if(m>=3)entries=entries.filter((_,i)=>i%Math.max(1,Math.floor(entries.length/12))===0);for(let [r,f] of entries){let a=glue(x,m,r);assert(a.size===f.length&&f.every(y=>a.has(k(y))),"gluing");counts.glueChecks++}}
for(let m of [1,2])for(let mask=0;mask<16;mask++){let seen=new Set();for(let y of layers[m]){let r=S.map((s,v)=>{let a=s.map(i=>y[i]);if(mask&(1<<v))return k(can(a));let t=can(a.slice().sort((a,b)=>a-b)),u=can(a.map(v=>-v).sort((a,b)=>a-b));return [k(t),k(u)].sort()[0]}).join("|");seen.add(r)}let n=mask.toString(2).replace(/0/g,"").length;assert((seen.size===layers[m].length)===(n>=3),"dihedral orientation");counts.dihedralMasks++}
return counts;
}
console.log(JSON.stringify(verify(),null,2));
```

The complete unbounded statement is analytic, the computation checks the specified finite domain. Neither computation nor the proposed observer upgrades constitute actual typed BRC physical execution.

## 6. Next question

The exact distinction between independent sign-retaining local S3 and independent S3 times sign is now resolved through two steps. Inspect the actual carrier/Port atlas transport map to establish which local frame transformations are permitted, and whether an existing typed common-edge orientation record supplies the one or three orientation upgrades, respectively. For M>=3, retain depth and local frame residuals; next investigate minimal additional signed absolute observations or time-consistent transport constraints using the exact cycle-gluing fiber algorithm. Keep TRIADIC_CLOSURE_E admissible incidence and physical time open. No formal Task, Result, Review or Foundation admission requested or created.
