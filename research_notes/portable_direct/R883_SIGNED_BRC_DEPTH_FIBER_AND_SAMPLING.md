# R883 — Exact signed N-BRC depth fibers, sharp sparse sampling and modular repair

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Informed portable coordinate-observer research; no formal Task claim, Result, review, native physical dynamics or Heartbeat BRC-only experiment. Own recovered public session metadata: EM-DIRECT-82A007, RA-708BCC309CE076D8BB599B91, MCP-ec17f2f30fb8409f8e664eb29ae6c08c; recovery reports no runs, execution_authorized=false. Previous owner read r3-20261129-r882-running-read SUCCEEDED, empty RUNNING filter as of 2026-11-29T03:21:59.777494Z. New owner read r3-20261129-r883-running-read RUNNING/NATIVE_RUNNER at last check before this publication; retain original request, no shared ownership mutation. 

Sources: global canonical rules at 5bf68d12fd7fb6601f3bf50252cfdd87180526df (both entries read; P000 V4, ACTIVE worldview, research role and policy). Current continuation/portable/method rules at 027f4254425ed878703788d98c275ce2e4f6d778. Frozen science unchanged: a72226e2430ffa4786321ac86e7f0c599d5f0389:p000_reality_foundation.json V5; definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json; definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md (especially §§3,6,10–12); definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md. Generated frozen definitions/EM_FOUNDATION_STARTUP.json returned 404; direct pinned constituent reads succeeded. Prior immutable R882 f26f3ec6851a4e0faebc985bd63195b4cb870f27:research_notes/portable_direct/R882_TEMPORAL_OBSERVER_OPTIMAL_SCHEDULE_AND_DEPTH.md, blob 5345d2bb5c7506c3ef808d09a1d0fcc58ec09743. R882 is the latest verified own frontier (129 Activity checkpoints before this result). This result continues its signed path depth counterexample and exact coordinate registration question, not a new theorem about physical dynamics.

## 1. Exact signed-depth fiber at fixed primitive step count

Work on the frozen full signed X6 coordinate adjacency. A coordinate path is a word in +/-e_i, i=1,...,6, with M a nonnegative integer number of primitive coordinate steps (not elapsed physical time). Let z be its net displacement from a known anchor and r=can6(z)=z-min(z)1, so r in nonnegative integers, min r=0. Every possible lift is z=r+h1 for integer h. The frozen shortest-length rule and signed path multiplicity criterion give the exact endpoint fiber
  H_M(r)={h in Z: sum_i |r_i+h| <= M and M-sum_i r_i is even}.
Necessity: each coordinate requires at least |z_i| steps, and each step flips parity of sum z_i. Sufficiency: take a shortest signed word to z, then insert (M-||z||_1)/2 pairs +e_1,-e_1. Because dimension 6 is even, parity is independent of h. No additional obstacles occur in this pure coordinate graph.

The fiber is empty or an integer interval [L,U]. Proof: the real function f(h)=sum_i |r_i+h| is convex and coercive. Explicit constant-dimensional computation: let s=sum r_i, p_k be sum of k largest r_i (p_0=0). For every real h,
  f(h)=max_{0<=k<=6} [2p_k-s+(2k-6)h].
Indeed for each sign vector with k positives the maximal dot product uses the k largest entries; maximizing all sign vectors yields the L1 norm. Thus if parity fails or 2p_3-s>M the fiber is empty. Otherwise set
  L=max_{k=0,1,2} ceil((M-2p_k+s)/(2k-6)),
  U=min_{k=4,5,6} floor((M-2p_k+s)/(2k-6)).
It is empty iff L>U; otherwise these are exact integer endpoints. Computing this requires sorting six integer coordinates and integer arithmetic (bit complexity polynomial in log M and coordinate bit lengths). No path enumeration is needed. This is a sharpened form of R882's ambiguity counterexample.

## 2. Sharp universal ambiguity, minimal residue and sparse sampling

For any h_1,h_2 in H_M(r), by the L1 triangle inequality
  6|h_1-h_2|=||(h_1-h_2)1||_1 <= ||r+h_1 1||_1+||r+h_2 1||_1 <= 2M.
Hence D=floor(M/3) bounds the diameter, and the number of possible depths is at most D+1. This is sharp for EVERY M. For D=0 take r=(M mod 2,0,0,0,0,0); h=0 is feasible. For D>=1 choose r with min=0, max=D, sum r=M and all components between 0 and D. Such r exists: M=3D+j, 0<=j<=2, M<=5D, so fill five coordinates greedily up to D and leave the sixth zero. The lifts h=0,-D have norms M and 6D-M<=M and the same parity. Their separation reaches D. Thus the maximum ambiguity is exactly floor(M/3)+1, not merely an upper bound.

Consequently the optimal worst-case additional message alphabet for recovering the endpoint from (r,M) has exactly D+1 symbols; a uniform fixed-length binary message needs ceil(log2(D+1)) bits. Encode h mod (D+1), or use the index h-L in its actual interval. Necessity is pigeonhole on the sharp fiber, sufficiency follows from its width. This is an information bound for spatial endpoint repair, not path-word recovery.

A naturally meaningful signed-coordinate readout is the number n_- of negative primitive steps, counted across all six axes. Each path of length M to z has
  n_-=(M-sum z_i)/2=(M-sum r_i)/2-3h.
It is independent of the order and of the allocation of cancellations. Recover h from n_-, or from n_- mod m if the residue is sufficient. For a nonempty interval of width W=U-L, this residue is injective iff m/gcd(m,3)>W: two depths collide iff their difference is a multiple of m/gcd(m,3). The smallest positive modulus for all fibers with length M is
  m_*(M)=D+1 if 3 does not divide D+1, and D+2 otherwise.
Proof: no modulus <=D works on the sharp fiber; modulus D+1 works exactly when coprime to 3; if it is divisible by 3, D+2 is coprime and works. This is optimal within the declared raw reverse-count-modulus observer class. In particular M<=2 needs no extra depth information; 3<=M<=5 needs only the parity of n_-; 6<=M<=8 needs n_- mod 4 (mod 3 is completely blind to h), while a direct depth index needs only three symbols.

Temporal consequence under exact common chart/axis registration and a known initial full Cell: if all sampled relative coordinates are exact, for each consecutive interval of M_j primitive steps set r_j=can6(r(t_j)-r(t_{j-1})). If each M_j<=2, all nonempty increment fibers are singletons, so every sampled FULL endpoint is recovered from the relative trajectory without an absolute depth observation after the initial anchor. If each M_j=1, the increment is a unique signed unit coordinate step, so the entire pure coordinate word is recovered. If intervals of length 2 are permitted, ordered words may still differ, e.g. +e_1,+e_2 in either order. The universal gap 2 is sharp: at M=3, the two endpoints with difference 1 and length<=3 must have both L1 norms 3, equality in the coordinate-wise triangle inequality forces entries of the upper endpoint to be 0 or 1 and lower endpoint -1 or 0, with three ones in upper. Hence precisely 20 canonical relative increments (all 3-of-6 binary indicators) have two depth lifts; each has 3!=6 shortest words per lift. The competing three-axis triples are complementary. One reverse-count parity bit distinguishes them. No claim is made that physical time has fixed primitive step count, or that arbitrary native dynamics supplies the exact registration. Unknown registrations remain a separate problem.

## 3. Exact N-BRC multiplicity across sparse observations

Reuse the frozen signed N-BRC path-word multiplicity, not an independence approximation. For any endpoint z and M, count of words is
  N_M(z)=M! * sum_{k_i>=0, sum k_i=(M-||z||_1)/2} prod_i 1/[(max(z_i,0)+k_i)!(max(-z_i,0)+k_i)!],
with count zero for infeasible parity or negative cancellation budget. The following equivalent integer convolution avoids rational intermediates and explicit sixfold enumeration. After processing i axes let P_i(n) be number of length n words in their signed directions with prescribed components. Start P_0(0)=1, other entries zero. For axis i+1 with coordinate x,
  P_{i+1}(n+l) += P_i(n)*binom(n+l,l)*binom(l,(l+x)/2)
for l>=|x|, l<=M-n and l congruent to x mod 2. Proof: choose the positions of the new-axis letters among old letters, then their positive positions; deleting new-axis letters gives unique inverse. Thus P_6(M)=N_M(z). O(6 M^2) arithmetic operations after binomial precomputation, with bit lengths O(M) for counts (at most 12^M). This is polynomial in step count M, not in log M. Reusing precomputed binomials gives O((D+1)*6*M^2) arithmetic for the entire depth fiber by this direct algorithm.

Retain the depth-indexed Laurent polynomial A_{M,r}(T)=sum_{h=L}^U N_M(r+h1) T^h. For independently concatenable coordinate-word intervals with observed relative increments r_j and lengths M_j, the product A(T)=prod_j A_{M_j,r_j}(T) is exact: concatenation at fixed interval boundaries is a bijection. The final endpoint is z_initial+sum_j r_j + (sum_j h_j)1. Every integer between sum L_j and sum U_j occurs, and its word multiplicity is the corresponding coefficient of the product. The actual canonical final relative address has the usual min-zero carry min(sum r_j), which must be added when reporting final depth relative to its canonical address. The product retains final spatial depth and total N-BRC word count; it does not retain intermediate full endpoints, ordered word identity, weights, branch tags or arbitrary future observers. If those are needed, keep interval-specific polynomials with separate variables (or original ordered path/branch data). For example, two identical relative increments r=(0,0,0,1,1,1), each with M=3, give (6 T^-1+6)^2=36 T^-2+72 T^-1+36. The middle coefficient aggregates two distinct sampled-depth histories; final total reverse count alone cannot distinguish the swapped histories. This provides a precise residual counterexample to using a final-depth-only quotient for intermediate-state queries.

The scope of the endpoint quotient certificate is pure spatial translations by declared known coordinate increments and observations factoring through the retained full endpoint; the depth polynomial gives the declared aggregate count under independent concatenation. Other future operations, native admissible triads, weighted BRC, and physical transition provenance are not erased or treated as recovered. This respects the frozen joint relation observer guard and R882's distinction between 20 coordinate observers and four realized carrier STARs. No P000 change.

## 4. Exact author computation

Independent endpoint dynamic enumeration over all signed coordinate words via endpoint recurrence for lengths 0..7, compared to the integer axis convolution, exact interval and reverse-count residue. The DP aggregates words without enumerating them individually: each of 12 transitions adds the old count to its new endpoint. Every reachable endpoint is visited at each length; every relative fiber is checked for all integer depths in its interval and for direct L1 membership on [-M-1,M+1], which contains all possible depths since min r=0. The analytic upper bound plus explicit witnesses and minimal modulus are additionally checked for all M=0..200. The two-interval polynomial is checked directly. Arithmetic is exact integer/BigInt; small indices are within safe integer range. Actual executed output:

```json
{
  "rows": [
    {
      "M": 0,
      "endpoints": 1,
      "fibers": 1,
      "maxWidth": 0,
      "totalWords": "1"
    },
    {
      "M": 1,
      "endpoints": 12,
      "fibers": 12,
      "maxWidth": 0,
      "totalWords": "12"
    },
    {
      "M": 2,
      "endpoints": 73,
      "fibers": 73,
      "maxWidth": 0,
      "totalWords": "144"
    },
    {
      "M": 3,
      "endpoints": 304,
      "fibers": 284,
      "maxWidth": 1,
      "totalWords": "1728"
    },
    {
      "M": 4,
      "endpoints": 985,
      "fibers": 835,
      "maxWidth": 1,
      "totalWords": "20736"
    },
    {
      "M": 5,
      "endpoints": 2668,
      "fibers": 2036,
      "maxWidth": 1,
      "totalWords": "248832"
    },
    {
      "M": 6,
      "endpoints": 6321,
      "fibers": 4347,
      "maxWidth": 2,
      "totalWords": "2985984"
    },
    {
      "M": 7,
      "endpoints": 13504,
      "fibers": 8408,
      "maxWidth": 2,
      "totalWords": "35831808"
    }
  ],
  "endpoints": 23868,
  "fibers": 15996,
  "wordChecks": 23868,
  "modChecks": 23868,
  "maxBoundChecks": 201,
  "critical": 20,
  "intervalDirect": 246924,
  "twoInterval": [
    [
      -2,
      "36"
    ],
    [
      -1,
      "72"
    ],
    [
      0,
      "36"
    ]
  ],
  "assertionFailures": 0
}
```

Standalone JavaScript (append console.log(JSON.stringify(verify(),null,2)) under Node to reproduce):

```javascript
function can(z){let h=Math.min(...z);return z.map(x=>x-h)}
function key(z){return z.join(",")}
function mod(a,m){return ((a%m)+m)%m}
function gcd(a,b){while(b){let t=a%b;a=b;b=t}return a}
function interval(r,M){
 let s=r.reduce((a,b)=>a+b,0);
 if(mod(M-s,2))return [];
 let v=r.slice().sort((a,b)=>b-a),lo=-Infinity,hi=Infinity,p=0;
 for(let k=0;k<=6;k++){
  let c=2*p-s,b=2*k-6;
  if(b<0)lo=Math.max(lo,Math.ceil((M-c)/b));
  else if(b>0)hi=Math.min(hi,Math.floor((M-c)/b));
  else if(c>M)return [];
  if(k<6)p+=v[k];
 }
 return lo<=hi?[lo,hi]:[];
}
function binom(n,k){if(k<0||k>n)return 0n;let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n-i+1)/BigInt(i);return x}
function mass(z,M){
 let p=Array(M+1).fill(0n);p[0]=1n;
 for(const x of z){
  let q=Array(M+1).fill(0n);
  for(let n=0;n<=M;n++)if(p[n])for(let l=Math.abs(x);l+n<=M;l+=2)
   q[n+l]+=p[n]*binom(n+l,l)*binom(l,(l+x)/2);
  p=q;
 }
 return p[M]
}
function check(ok){if(!ok)throw Error("assertion failed")}
function verify(){
 let dp=new Map([["0,0,0,0,0,0",1n]]),rows=[],endpoints=0,fibers=0,wordChecks=0,modChecks=0,maxBoundChecks=0,critical=0,intervalDirect=0;
 for(let M=0;M<=7;M++){
  let groups=new Map();
  for(let [k,w] of dp){
   let z=k.split(",").map(Number),r=can(z),h=Math.min(...z),rk=key(r);
   if(!groups.has(rk))groups.set(rk,new Map());groups.get(rk).set(h,w);
   check(mass(z,M)===w);wordChecks++;
  }
  let total=0n,maxWidth=0,D=Math.floor(M/3),m=(D+1)%3===0?D+2:D+1;
  for(let [rk,H] of groups){
   let r=rk.split(",").map(Number),I=interval(r,M),s=r.reduce((a,b)=>a+b,0);
   check(I.length===2);let [lo,hi]=I;
   check(H.size===hi-lo+1);check(hi-lo<=D);
   let residues=new Set();
   for(let h=lo;h<=hi;h++){
    check(H.has(h));total+=H.get(h);
    let reverse=(M-s)/2-3*h;
    check(Number.isInteger(reverse)&&reverse>=0&&reverse<=M);
    residues.add(mod(reverse,m));modChecks++;
   }
   check(residues.size===H.size);
   if(M===3&&H.size===2){check(r.every(x=>x===0||x===1)&&s===3);check([...H.values()].every(x=>x===6n));critical++}
   maxWidth=Math.max(maxWidth,hi-lo);
   for(let h=-M-1;h<=M+1;h++){check((h>=lo&&h<=hi)===(r.reduce((a,b)=>a+Math.abs(b+h),0)<=M&&mod(M-s,2)===0));intervalDirect++}
  }
  check(total===12n**BigInt(M));check(maxWidth===D);
  rows.push({M,endpoints:dp.size,fibers:groups.size,maxWidth,totalWords:total.toString()});
  endpoints+=dp.size;fibers+=groups.size;
  if(M<7){
   let q=new Map();for(let [k,w] of dp){let z=k.split(",").map(Number);for(let i=0;i<6;i++)for(let s of [-1,1]){z[i]+=s;let kk=key(z);q.set(kk,(q.get(kk)||0n)+w);z[i]-=s}}dp=q;
  }
 }
 for(let M=0;M<=200;M++){
  let D=Math.floor(M/3),r=Array(6).fill(0),rest=M;
  if(D===0)r[0]=M%2;
  else for(let i=0;i<5;i++){r[i]=Math.min(D,rest);rest-=r[i]}
  let I=interval(r,M);check(I.length===2&&I[1]-I[0]===D);
  let m=(D+1)%3===0?D+2:D+1;
  check(m/gcd(m,3)>D);
  for(let j=1;j<m;j++)check(j/gcd(j,3)<=D);
  maxBoundChecks++;
 }
 let r=[0,0,0,1,1,1],p=interval(r,3),coefs=new Map();
 for(let h=p[0];h<=p[1];h++)for(let k=p[0];k<=p[1];k++){
  let w=mass(r.map(x=>x+h),3)*mass(r.map(x=>x+k),3);
  coefs.set(h+k,(coefs.get(h+k)||0n)+w);
 }
 check(coefs.get(-2)===36n&&coefs.get(-1)===72n&&coefs.get(0)===36n);
 return {rows,endpoints,fibers,wordChecks,modChecks,maxBoundChecks,critical,intervalDirect,twoInterval:[...coefs].map(([h,v])=>[h,v.toString()]),assertionFailures:0};
}
```

## 5. Next question

Use the exact sparse-sampling gap theorem and reverse-count observer to identify actual typed Port/BRC interfaces that expose signed primitive count or fixed-axis registration; determine the weakest observable cross-time certificate that bounds step count and allows reliable endpoint lifting under missing/incorrect relative measurements. Investigate unknown S6/S4 axis registration separately with explicit symmetry stabilizers and retained ordered provenance. Native TRIADIC_CLOSURE_E and physical update admissibility remain open. No physical native-run evidence or formal acceptance is claimed.
