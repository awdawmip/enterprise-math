# R889 — Mixed STAR frames: exact collision lattice and sharp modular depth repair

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Own session recovery MCP-ec17f2f30fb8409f8e664eb29ae6c08c, researcher EM-DIRECT-82A007 / TASK_RESEARCH, RA-708BCC309CE076D8BB599B91; original registration SUCCEEDED, no own run, execution_authorized=false. R888 owner query SUCCEEDED; current R889 owner query original request r3-20261129-r889-running-read observed {"status":"WAITING_RESOURCE","phase":"SOURCE_LOCK_BUSY","error":null}. Independent informed research, no claim or shared task mutation.

Sources: global entry pair at 1cfcbd479d06c13ab2406a9a4f2824f73da7401a; global P000 V4 and ACTIVE worldview, research role and Activity/journal rules. Current EM continuation and portable protocols at 64d949539b025751cddbeecee84bb21041e4690d. Frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389: p000_reality_foundation.json (V5), definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md (signed adjacency and 20 coordinate observers), definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md (sections 6,7,11,12), definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Frozen generated EM_FOUNDATION_STARTUP.json returned 404; constituent sources read. Predecessor 48695118bf9fefddcd60538e371cd86e22b80280:research_notes/portable_direct/R888_INDEPENDENT_STAR_FRAME_COLLISIONS_AND_ORIENTATION_REPAIR.md; entire source SHA256 independently checked against Activity. Reuse R883 signed N-BRC reachability and R888 independent STAR local-order model. No typed runtime or native physical absolute/modular observation channel established.

## 1. Exact collision lattice for mixed local frames

Use edge order AB,AC,AD,BC,BD,CD; STAR identity known. A,B observations retain ordered relative triples can3; C,D observations retain unordered sign-preserving relative triples U=can3(sort). The observer is conditional; no assertion that actual carrier transport permits independent S3 or supplies absolute coordinates. Initial full anchor x known, exact M-step endpoints B_M(x)={y: ||y-x||_1<=M, sum(y-x)=M mod 2}, by signed coordinate adjacency (sufficiency by shortest word and padding canceling pairs). Compare two endpoints with the same exact-step parity.

Theorem: the complete set of possible nonzero collision DIFFERENCES over all integer endpoint pairs of equal coordinate-sum parity is
    d=(h,h,h,h,h,q), q-h in 6Z, (h,q)!=(0,0).
This is a realizability statement over pairs, not a claim that every pair with such a difference collides or that every fixed anchor realizes it.

Necessity: A,B ordered agreement forces their visible edge differences constant on each STAR; common AB forces equality, yielding h on the five edges and q on CD. C unordered relative agreement forces its sum difference 2h+q divisible by 3, hence q-h divisible by 3. Equal step parity forces 5h+q even, equivalently q-h even. Thus q-h in 6Z. D supplies another actual observation but no further restriction on the set of globally realizable differences.

Sufficiency by explicit construction. Put k=(q-h)/3, z=(0,2k,2k,k,k,0), y=z+d. A and B agree by common translation h. For C and D the triple of z is (2k,k,0); subtract the common shift h+k from y's triple and obtain (k,0,2k), a permutation of z. This holds for negative k as well. Sum difference 5h+q is even. Thus every declared difference is actually attained. For D0=5|h|+|q|, D0 is even. Choose integer anchor x on a shortest coordinate path from z to y exactly D0/2 steps from each, which is possible by sequential unit moves. Both endpoints are then reachable in M=D0/2 steps. For larger M with same parity pad by canceling pairs; for opposite parity move anchor by one unit (both distances change by +/-1), then pad. Conversely triangle inequality forces M>=D0/2 for a collision. Consequently the uniform collision threshold for any additional observation that restricts only (h,q) is half the minimum nonzero L1 norm of the admissible collision lattice. This is an all-anchor uniform guarantee with a possibly different counterexample anchor for each M.

## 2. Absolute and modular omitted-axis repair

Add a single absolute CD readout. Collision requires q=0, h in 6Z. The shortest nonzero difference has norm 30. Hence uniform injectivity for M<=14, with a collision for each M>=15. Sharp M=15 witness:
    z=(0,-4,-4,-2,-2,0)
    y=(6,2,2,4,4,0)
    x=(3,-1,-1,1,1,0).
Both distances are 15; A,B shift by 6; C,D sorted triples translate by 4; CD=0. No physical time conclusion follows. In contrast, absolute readout on ANY visible edge forces h=0 and q in 6Z, with shortest mass 6; threshold 3, so uniform horizon only 2. Without the absolute readout the threshold is also 3 (h=q=1). This is a strict advantage of targeting the omitted axis. Compare R887, which used a different observation set (two labeled STARs and absolute omitted axis without C,D unordered information), whose threshold was 5.

If only CD mod m is supplied, m positive integer, the exact first collision radius is
    R(m) = (1/2) min(30, min_{1<=j<=6/gcd(m,6)} [m*j+5 dist(m*j,6Z)]).
Indeed q=0 gives 30; otherwise symmetry permits q=m*j>0, best h is its nearest multiple-of-six residue representative. The residue repeats with period 6/gcd(m,6), and larger j only increase q. Uniform recovery holds iff M<R(m), for all integer anchors. No finite modulus can exceed the exact absolute channel's horizon. m=15 is the smallest positive modulus reaching R=15: for m<15, check the explicit formula (table below); for m=15, j=1 gives 15+15=30, j=2 gives 30, and q=0 gives 30. Thus 15 distinct residue symbols (four fixed binary bits suffice) attain the maximal horizon 14. This is minimal among omitted-axis modular channels, not among arbitrary joint encodings.

## 3. Fast exact fiber decoder (no 6^4 frame enumeration)

Ordered A,B reports determine all five visible coordinates as r_i+H, r_AB=0, by alignment on AB. Write omitted coordinate as t+H. For each unordered STAR C or D, let a,b be its two known visible r entries, and let u_0<=u_1<=u_2 be the min-zero report. Enumerate ordered distinct occurrence indices i,j with u_i-u_j=a-b, remaining index l=3-i-j. Each candidate t=a+u_l-u_i is necessary and sufficient for this STAR to match. Deduplicate t and intersect the C and D sets. There are at most two distinct candidates per STAR. Proof: if a=b, the two chosen equal values can occur at only one value in a triple; remaining value is fixed. If a!=b, the only way to have two different pairs of distinct values with the same directed difference is that the three distinct values are in arithmetic progression, and the difference is the common gap (with its sign). Repeated values give the same remaining value and candidate. In the two-candidate case their separation is exactly 3|a-b|, by evaluating the lower and upper adjacent pairs. Thus there are at most two globally glued relative six-coordinate candidates, with all local witness assignments retained as needed. This is sharper than the generic R888 bound for this mixed frame.

For each remaining t, solve the one-dimensional convex inequality sum_i |r_i+H-x_i|+|t+H-x_CD|<=M (sum over five visible axes). Check parity sum_i r_i+t-sum_i x_i=M mod 2 (6H even), then intersect its integer interval with H=observed_CD-t for the exact channel or H=observed_residue-t mod m for the modular channel. Union the resulting endpoints. This is exact at arbitrary M; two interval solves suffice. Sorting the six offsets gives endpoints by piecewise linear arithmetic, or binary search in H in [x_AB-M,x_AB+M]; bit complexity polynomial in input bit lengths, excluding explicit endpoint output. Each interval has width <=floor(M/3) by triangle inequality, so modular fiber has at most 2*(floor(M/(3m))+1) endpoints. That is an upper bound, not claimed sharp. Return compressed intervals/congruences or enumerate actual endpoints as requested; do not erase local frame witnesses, ordered N-BRC words or other decorated state. For the exact CD channel each of two t yields at most one H. If two t survive parity their gap is a multiple of six, as predicted by the lattice theorem.

## 4. Executed exact validation

Independent signed-unit endpoint recurrence for M=0..5; all 729 anchors in {-1,0,1}^6 at M=1,2, with seven regularly spaced anchors additionally M=3,4,5; all fibers for exact CD and moduli 1,4,5,15, compare full grouped endpoints against the decoder. Exhaustive integer local triples in [-4,4]^3; witness lattice box [-18,18]^2; independent bounded lattice minimization for moduli 1..60 (bound 30 suffices since (6,0) has mass 30). Exact integer values/counters, no floating approximations in the math. Witness x above checked separately. No typed BRC dynamics executed. Results:
```json
{
  "localTriples": 729,
  "endpointReports": 448320,
  "fiberChecks": 442706,
  "witnessChecks": 228,
  "modulusChecks": 60,
  "optimalModuli": [
    15,
    20,
    21,
    22,
    25,
    26,
    27,
    28,
    29,
    30,
    31,
    32,
    33,
    34,
    35,
    36,
    37,
    38,
    39,
    40,
    41,
    42,
    43,
    44,
    45,
    46,
    47,
    48,
    49,
    50,
    51,
    52,
    53,
    54,
    55,
    56,
    57,
    58,
    59,
    60
  ],
  "table": [
    [
      1,
      3
    ],
    [
      2,
      3
    ],
    [
      3,
      3
    ],
    [
      4,
      6
    ],
    [
      5,
      5
    ],
    [
      6,
      3
    ],
    [
      7,
      6
    ],
    [
      8,
      9
    ],
    [
      9,
      9
    ],
    [
      10,
      10
    ],
    [
      11,
      8
    ],
    [
      12,
      6
    ],
    [
      13,
      9
    ],
    [
      14,
      12
    ],
    [
      15,
      15
    ],
    [
      16,
      13
    ],
    [
      17,
      11
    ],
    [
      18,
      9
    ],
    [
      19,
      12
    ],
    [
      20,
      15
    ],
    [
      21,
      15
    ],
    [
      22,
      15
    ],
    [
      23,
      14
    ],
    [
      24,
      12
    ],
    [
      25,
      15
    ],
    [
      26,
      15
    ],
    [
      27,
      15
    ],
    [
      28,
      15
    ],
    [
      29,
      15
    ],
    [
      30,
      15
    ]
  ]
}
```
Reproducible standalone JavaScript:
```javascript
function verify(){
 const S=[[0,1,2],[0,3,4],[1,3,5],[2,4,5]], zero=Array(6).fill(0), key=x=>x.join(","), mod=(a,m)=>((a%m)+m)%m, norm=x=>x.reduce((s,v)=>s+Math.abs(v),0), dist=(x,y)=>norm(x.map((v,i)=>v-y[i])), can=a=>a.map(v=>v-Math.min(...a)), U=a=>can(a.slice().sort((a,b)=>a-b)), assert=(ok,msg)=>{if(!ok)throw Error(msg)};
 const layers=[[zero]]; for(let m=1;m<=5;m++){let b=new Map();for(let x of layers[m-1])for(let i=0;i<6;i++)for(let s of [-1,1]){let y=x.slice();y[i]+=s;b.set(key(y),y)}layers.push([...b.values()])}
 const report=(y,m)=>[y.slice(0,5).map(v=>v-y[0]),U(S[2].map(i=>y[i])),U(S[3].map(i=>y[i])),m===0?y[5]:mod(y[5],m)];
 function options(a,b,u){let t=new Set();for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j&&u[i]-u[j]===a-b)t.add(a+u[3-i-j]-u[i]);return t}
 function decode(x,M,m,R){let [r,c,d,v]=R,tc=options(r[1],r[3],c),td=options(r[2],r[4],d),out=new Set();assert(tc.size<=2&&td.size<=2,"option count");for(let t of tc)if(td.has(t)){for(let h=x[0]-M;h<=x[0]+M;h++){let y=r.concat(t).map(a=>a+h);if((m===0?y[5]===v:mod(y[5],m)===v)&&dist(x,y)<=M&&mod(y.reduce((s,v,i)=>s+v-x[i],0)-M,2)===0)out.add(key(y))}}return out}
 function radius(m){let best=30;for(let j=1;j<=6;j++){let q=m*j;best=Math.min(best,q+5*Math.min(mod(q,6),6-mod(q,6)))}return best/2}
 let counts={localTriples:0,endpointReports:0,fiberChecks:0,witnessChecks:0,modulusChecks:0,optimalModuli:[],table:[]};
 for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++)for(let c=-4;c<=4;c++){let u=U([a,b,c]),o=options(a,b,u);assert(o.has(c)&&o.size<=2,"triple");if(o.size===2){let v=[...o];assert(Math.abs(v[0]-v[1])===3*Math.abs(a-b)&&a!==b,"spacing")}counts.localTriples++}
 for(let h=-18;h<=18;h++)for(let q=-18;q<=18;q++)if((h||q)&&mod(q-h,6)===0){let k=(q-h)/3,z=[0,2*k,2*k,k,k,0],y=z.map((v,i)=>v+(i===5?q:h)),R=report(y,1),T=report(z,1);assert(JSON.stringify(R)===JSON.stringify(T),"lattice witness");let D=5*Math.abs(h)+Math.abs(q),x=z.slice(),rem=D/2;for(let i=0;i<6;i++){let n=Math.min(rem,Math.abs(y[i]-z[i]));x[i]+=Math.sign(y[i]-z[i])*n;rem-=n}assert(dist(x,y)===D/2&&dist(x,z)===D/2,"midpoint");let xx=x.slice();xx[0]++;assert(dist(xx,y)<=D/2+1&&dist(xx,z)<=D/2+1&&mod(dist(xx,y)-D/2,2)===1&&mod(dist(xx,z)-D/2,2)===1,"parity next");counts.witnessChecks++}
 for(let m=1;m<=60;m++){let brute=Infinity;for(let h=-30;h<=30;h++)for(let q=-30;q<=30;q++)if((h||q)&&mod(q-h,6)===0&&mod(q,m)===0)brute=Math.min(brute,(5*Math.abs(h)+Math.abs(q))/2);assert(brute===radius(m),"radius "+m);counts.modulusChecks++;if(m<=30)counts.table.push([m,radius(m)]);if(radius(m)===15)counts.optimalModuli.push(m)}
 assert(counts.optimalModuli[0]===15,"smallest modulus");
 let anchors=[];for(let a=0;a<729;a++){let n=a,x=[];for(let i=0;i<6;i++){x.push(n%3-1);n=Math.floor(n/3)}anchors.push(x)}
 for(let a=0;a<anchors.length;a++){let x=anchors[a];for(let M of (a%121===0?[1,2,3,4,5]:[1,2]))for(let m of [0,1,4,5,15]){let bins=new Map();for(let u of layers[M]){let y=x.map((v,i)=>v+u[i]),R=report(y,m),k=JSON.stringify(R);if(!bins.has(k))bins.set(k,new Set());bins.get(k).add(key(y));counts.endpointReports++}for(let [k,expected] of bins){let got=decode(x,M,m,JSON.parse(k));assert(got.size===expected.size&&[...got].every(a=>expected.has(a)),"fiber");counts.fiberChecks++}}}
 let z=[0,-4,-4,-2,-2,0],y=[6,2,2,4,4,0],x=[3,-1,-1,1,1,0];assert(dist(x,z)===15&&dist(x,y)===15&&JSON.stringify(report(y,0))===JSON.stringify(report(z,0)),"sharp exact");
 return counts
}
console.log(JSON.stringify(verify(),null,2));
```

## 5. Scope and next frontier

Endpoint observation injectivity only, not ordered path identity, actual time, force/triadic closure or all future decorated-state operators. Keep P000 and frozen source unchanged; preserve all STAR identities and witnesses. Next: determine whether actual carrier/shared-edge transport supplies signed/order tags and an omitted-axis absolute or modular observable; extend to corrupted mixed observations and optimise the cost with orientation tags, parity and modular channels, without assuming independent sign reversal preserves the mod-3 argument.
