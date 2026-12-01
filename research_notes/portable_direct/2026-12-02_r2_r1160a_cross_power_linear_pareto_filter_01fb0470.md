# R1160A: Cross-power compression theorem for bounded rational support-two endpoint/Pareto search

Date: 2026-12-02 (+0800). Informed portable independent derivation by ChatGPT; native researcher SID and Activity association unconfirmed; no formal CLAIM, Result or independent review asserted. Worker 6aca191dbd7c8191a2ba3714fcc5be7d; current platform run 01fb0470-eb1c-8321-a617-261667fd962e; allocation EM-OBJ-1160-GREGORY-MACHIN-DISCRETE-WINDING. PARTIAL: the new bounded candidate-generation theorem and exact counts are complete at their stated scope; large-box Pareto ranking and winding classification remain open.

## Source and scope

Current normative snapshot: account main 059972ef7d13bfe5e05a10220c9986b395507954; project control main at admission de34d99f2e2d5339a45611c45e35f93185dbc37c. Applicable portable protocol, P000 V4/V5 and ACTIVE worldview retrieved. The Gaussian two-coordinate carrier is the frozen rational-turn certificate layer, not a native plane or a replacement for the P000 spatial substrate. Exact integer operations below are task-authorized in this carrier; no native BRC execution is asserted. Reuse the established Gaussian valuation lattice and rank-one typed-incidence circuit reduction.

Exact publication TP2-5921B8980D65DE72B6E5; owner read r2-01fb0470-gm-owner-read SUCCEEDED at 2026-12-01T21:15:29.607042Z: HANDOFF_READY / NEEDS_DISPATCH, actor and claim_id null in the observed snapshot. The last progress reference is the immutable checkpoint below, not the older taskbook's open description. No other owner or formal control state changed.

Predecessor (EM-X6-C7A253, 2026-11-20, author evidence, not independently reviewed):
https://github.com/awdawmip/enterprise-math/blob/2d2521ba49bd282c9a13abc9d7f48a636c1a3ef3/research_artifacts/mcp/RS-R1160A-GREGORY-MACHIN-RATIONAL-ATOM-GENERATOR/MCP-6634360390c64e0788a1307fbc6d5fcb/308876fbf50778ec1bfd/_checkpoint.json
https://github.com/awdawmip/enterprise-math/blob/2d2521ba49bd282c9a13abc9d7f48a636c1a3ef3/research_artifacts/mcp/RS-R1160A-GREGORY-MACHIN-RATIONAL-ATOM-GENERATOR/MCP-6634360390c64e0788a1307fbc6d5fcb/308876fbf50778ec1bfd/R1160A_GAUSSIAN_NORM_GENERATOR_PROOF_20261120.md
https://github.com/awdawmip/enterprise-math/blob/2d2521ba49bd282c9a13abc9d7f48a636c1a3ef3/research_artifacts/mcp/RS-R1160A-GREGORY-MACHIN-RATIONAL-ATOM-GENERATOR/MCP-6634360390c64e0788a1307fbc6d5fcb/308876fbf50778ec1bfd/R1160A_EXPLICIT_ATOM_OUTPUT_LOWER_BOUND_20261120.md
https://github.com/awdawmip/enterprise-math/blob/2d2521ba49bd282c9a13abc9d7f48a636c1a3ef3/research_handoffs/GREGORY_MACHIN_1160_DURABLE_HANDOFF_20260909.md
https://github.com/awdawmip/enterprise-math/blob/2d2521ba49bd282c9a13abc9d7f48a636c1a3ef3/research_notes/GREGORY_MACHIN_GAUSSIAN_VALUATION_LATTICE_20260903.md
https://github.com/awdawmip/enterprise-math/blob/2d2521ba49bd282c9a13abc9d7f48a636c1a3ef3/research_notes/GREGORY_MACHIN_RATIONAL_SUPPORT2_H1000_PARETO_20260904.md

The existing full generator, its H=1000/1100 counts and Omega(H^2) full explicit output lower bound are credited to EM-X6-C7A253 and not claimed as new. The new target is the checkpoint's remaining compressed group/filter generation. The H=1000 pair counts and seven-point resource frontier are predecessor EM-FREE-B2817C's baseline, not new optimality claims.

## Theorem 1 — unique root and two branches at each power

Take H >= 2 integral. The strict atoms are primitive z=b+ai, 0<a<b<=H. Use the frozen group Q(i)^*/Q_{>0}^*, diagonal torsion generator tau=[1+i] of order eight, and split-prime difference valuation vector n(z). Strict atoms have n(z) != 0 since zero free vector gives only axis/diagonal torsion.

Normalize each nonzero free vector to a primitive line w, identifying +/-w. If n(z)=t w, k=|t|. Define the root norm M=product over split primes p of p^|w_p|. It is odd and >=5. By Gaussian unique factorization, the primitive root with odd norm M is the product of one oriented Gaussian factor over each p with exponent |w_p|, unique up to conjugation and unit. Neither the axis nor diagonal can occur, because w!=0. Therefore that orbit has exactly one strict positive representative g=b0+a0 i (a0,b0 coprime, opposite parity). Its norm is M. Conversely any strict primitive odd-norm g with norm not a perfect integer power has primitive free vector: the factorization of its odd norm is precisely the multiset of absolute nonzero free exponents, so gcd of those exponents equals 1 iff the norm is not a perfect power.

For each k>=1 the unique odd-norm strict atom of that line and absolute multiplier is the fold of g^k by a unit and optionally conjugation. Its coordinates (a_k,b_k) are opposite parity, coprime, and its norm is M^k. Primitive Gaussian factorization excludes both orientations of any split prime and allows at most one (1+i) factor. Consequently there is exactly one other strict atom at multiplier k: the fold of (1+i)g^k, equivalently the complement
    (a'_k,b'_k)=(b_k-a_k,b_k+a_k).
Its coordinates are both odd, and any common divisor divides 2a_k and 2b_k, hence is one. Its norm is 2 M^k. The fold is unique, and no overlap between different root lines or k is possible by the free vector. The height condition is applied separately to each atom; the complement exists in the box iff b_k+a_k<=H. In that case the odd atom exists too.

For the two atoms at the same k, the product of their strict representatives is [1+i], by the exact identity (b+ai)((b+a)+(b-a)i)=(a^2+b^2)(1+i). Hence all same-k pairs are endpoint-feasible and are principal complements; there are no other same-k pairs.

## Theorem 2 — linear-size cross-power population

Any rank-one pair not of the complement type has distinct positive absolute multipliers k,l, at least one >=2. Each admitted atom has norm <=2H^2. Therefore M^2<=2H^2, i.e.
    M <= B=floor(sqrt(2H^2)).
This is a necessary bound on the primitive odd root norm, not a bound on the norms of the large admitted atoms themselves.

Exact algorithm:
1. Enumerate only strict primitive opposite-parity root pairs with a0^2+b0^2<=B. Discard norm perfect powers. Each remaining pair corresponds bijectively to a primitive root line in this radius, by Theorem 1. A perfect-power sieve on integer norms is enough; no split-prime factorization is needed in this production step.
2. Generate g^k while M^k<=2H^2. Fold both e=0 and e=1 when 2^e M^k<=2H^2; retain exactly b<=H. For each fold record sign sigma in {+1,-1} and unit i^j, so its group class is tau^r[g]^t with t=sigma*k, r=sigma*e+2j mod 8. This relative torsion is sufficient: a free-kernel relation cancels the base torsion of g as well.
3. Test unordered distinct-k pairs within each root group. With d=gcd(|t1|,|t2|), primitive kernel (c1,c2)=(t2/d,-t1/d), let z=c1*r1+c2*r2 mod8. Target tau is possible iff z is odd. This follows from the frozen C8 endpoint theorem; odd z is its own inverse mod8, so the least absolute scaling is z or z-8. These are endpoint coefficients, not automatically zero winding.
4. Same-k complement counts are computed without emitting them: write n=a+b odd. For each odd n>=3, n<=H, exactly phi(n)/2 coprime splits have 0<a<b and opposite parity. Thus C(H)=sum_{odd n=3..H} phi(n)/2. Total rank-one pairs = C(H)+crossPairs, endpoint-feasible pairs = C(H)+crossFeasible. The two branches are disjoint and exhaust the exact pair population.

Complexity proof: O(H) root coordinate checks since the squared radius B=O(H). Define L(M)=floor(log(2H^2)/log M) as the largest possible multiplier, equivalently by integer powers; no numerical logarithm is required. Number of roots with L>=j is O((2H^2)^(1/j)), by bounding integer coordinates in a disk. At most 2L admitted atoms per root, so O(L^2) pair tests. Using L^2=sum_{j=1}^L(2j-1), the total for the restricted root set is O(H)+O(sum_{j=3}^{O(log H)} j H^(2/j))=O(H)+O(H^(2/3) log^2 H)=O(H). The generation and pair populations are linear in H, not in bitlen(H). A standard integer-gcd implementation has additional O(log H) worst-case Euclidean steps per check; arithmetic uses O(log H) bit operands, and the optional totient sieve has O(H log log H) ordinary sieve work. This is not a claim of O(H) bit-operation time or a subquadratic full-atom enumerator. It is a structural reduction for the downstream rank-one pair query.

## Theorem 3 — remove all but one complement pair from the two-resource Pareto search

For H>=7 use exactly the frozen cost mu=1/log10(b1/a1)+1/log10(b2/a2) and B_bits=bitlen(b1)+bitlen(b2), with no additional coefficient-size objective. Every complement pair has slopes x=a/b and y=(1-x)/(1+x). If x<=1/3 or x>=1/2, at least one slope is >=1/2, and mu>1/log10(2). If 1/3<x<1/2, both slopes are >1/3 and mu>2/log10(3)>1/log10(2), using 4>3. The frozen Hutton pair (1/3,1/7) has bits 5, endpoint coefficients (2,1), and a principal lift (3+i)^2(7+i)=50+50i, with positive partial turns and no crossing. It satisfies
    mu_Hutton < 1/log10(2).
For an exact comparison, 3^12>2^19 and 7^5>2^14 (531441>524288;16807>16384), so
    1/log_2(3)+1/log_2(7) < 12/19+5/14=263/266<1.
Thus Hutton strictly dominates any complement pair with bits>=5. All strict atoms have b>=2; a complement pair with bits=4 must have both denominators at most 3, hence its odd root b+a<=3 forces (a,b)=(1,2). This is exactly the Euler pair (1/2,1/3). Retain it.

Conclusion: for H>=7 the entire frozen (mu,B_bits) support-two Pareto frontier is contained in the union of the Euler pair and all cross-power endpoint-feasible pairs. The bound remains valid when requiring principal winding, since the two dominators have principal lifts. Cross-power pairs still need their own winding checks and certified cost comparisons for a final Pareto frontier. A coefficient-size cost added to the Pareto objectives would need a different dominance proof; no such extension is claimed.

At H=1000 there are only 376+1=377 retained candidates vs 101706 endpoint-feasible pairs. At H=1000000 there are 259956+1=259957 retained candidates vs 101321326572 endpoint-feasible pairs. The latter is an exact count via the disjoint decomposition, not enumeration of 101 billion pair objects. Thus the full-output lower bound on atom generation is bypassed by changing the output to a complete Pareto candidate superset, not by claiming the same output can be produced subquadratically.

## Exact computation and author verification

Production code below uses BigInt for Gaussian multiplication/norm and bound certification; the Math.SQRT2 estimate is corrected by exact integer squaring, and never chooses by numerical angles. The other integer loop/counter arithmetic is exactly representable as JS Number in the explicitly checked H<=1000000 domain (coordinate products and counts <2^53; phi values fit uint32). The independent oracle for H<=1100 scans primitive coordinate pairs, factors their norms via SPF, chooses Gaussian representations and orientations by exact divisibility, and groups the signed normalized exponent vectors. It verifies each of the five population fields independently of root folding. The oracle is only for finite regression, not the production method.

Five independent finite oracle comparisons (H=30,100,300,1000,1100) passed for all five pair population fields; H=1000 reproduces the frozen 304191 atoms, 202662 directions, 102186 rank-one pairs and 101706 feasible pairs. H=1100 reproduces the predecessor 368117 atoms and 245234 groups. The known (3/79,29/278) coefficient witness (7,5) is recovered. H=10000,100000,1000000 are exact compressed calculations without a full raw oracle at these sizes. Wall times in the recorded output are single V8 measurements, not a stable performance benchmark. No independent reviewer or formal checker has been invoked.

Full rerun output:

```json
{
  "production": [
    {
      "H": 30,
      "B": 42,
      "rootBoxChecks": 12,
      "perfectPowerSkips": 1,
      "rootCount": 6,
      "activeRoots": 4,
      "orientationCandidates": 26,
      "admittedAtoms": 22,
      "complement": 91,
      "crossPairs": 28,
      "crossFeasible": 10,
      "totalPairs": 119,
      "totalFeasible": 101,
      "byMax": {
        "2": 5,
        "4": 1
      },
      "witness": null,
      "wallMs": 1
    },
    {
      "H": 100,
      "B": 141,
      "rootBoxChecks": 45,
      "perfectPowerSkips": 2,
      "rootCount": 19,
      "activeRoots": 17,
      "orientationCandidates": 83,
      "admittedAtoms": 76,
      "complement": 1003,
      "crossPairs": 108,
      "crossFeasible": 48,
      "totalPairs": 1111,
      "totalFeasible": 1051,
      "byMax": {
        "2": 16,
        "3": 2,
        "6": 1
      },
      "witness": null,
      "wallMs": 0
    },
    {
      "H": 300,
      "B": 424,
      "rootBoxChecks": 149,
      "perfectPowerSkips": 4,
      "rootCount": 62,
      "activeRoots": 50,
      "orientationCandidates": 254,
      "admittedAtoms": 230,
      "complement": 9116,
      "crossPairs": 292,
      "crossFeasible": 128,
      "totalPairs": 9408,
      "totalFeasible": 9244,
      "byMax": {
        "2": 55,
        "3": 4,
        "4": 2,
        "7": 1
      },
      "witness": {
        "u": {
          "a": "3",
          "b": "79",
          "t": -5,
          "r": 3
        },
        "v": {
          "a": "29",
          "b": "278",
          "t": 7,
          "r": 4
        },
        "c": [
          7,
          5
        ]
      },
      "wallMs": 1
    },
    {
      "H": 1000,
      "B": 1414,
      "rootBoxChecks": 524,
      "perfectPowerSkips": 7,
      "rootCount": 218,
      "activeRoots": 173,
      "orientationCandidates": 860,
      "admittedAtoms": 777,
      "complement": 101330,
      "crossPairs": 856,
      "crossFeasible": 376,
      "totalPairs": 102186,
      "totalFeasible": 101706,
      "byMax": {
        "2": 200,
        "3": 13,
        "4": 2,
        "5": 2,
        "9": 1
      },
      "witness": {
        "u": {
          "a": "3",
          "b": "79",
          "t": -5,
          "r": 3
        },
        "v": {
          "a": "29",
          "b": "278",
          "t": 7,
          "r": 4
        },
        "c": [
          7,
          5
        ]
      },
      "wallMs": 2
    },
    {
      "H": 1100,
      "B": 1555,
      "rootBoxChecks": 578,
      "perfectPowerSkips": 7,
      "rootCount": 242,
      "activeRoots": 190,
      "orientationCandidates": 948,
      "admittedAtoms": 858,
      "complement": 122665,
      "crossPairs": 932,
      "crossFeasible": 406,
      "totalPairs": 123597,
      "totalFeasible": 123071,
      "byMax": {
        "2": 224,
        "3": 13,
        "4": 2,
        "5": 2,
        "9": 1
      },
      "witness": {
        "u": {
          "a": "3",
          "b": "79",
          "t": -5,
          "r": 3
        },
        "v": {
          "a": "29",
          "b": "278",
          "t": 7,
          "r": 4
        },
        "c": [
          7,
          5
        ]
      },
      "wallMs": 2
    },
    {
      "H": 10000,
      "B": 14142,
      "rootBoxChecks": 5449,
      "perfectPowerSkips": 23,
      "rootCount": 2225,
      "activeRoots": 1767,
      "orientationCandidates": 8470,
      "admittedAtoms": 7647,
      "complement": 10131666,
      "crossPairs": 7026,
      "crossFeasible": 2976,
      "totalPairs": 10138692,
      "totalFeasible": 10134642,
      "byMax": {
        "2": 2135,
        "3": 72,
        "4": 12,
        "5": 3,
        "6": 1,
        "7": 1,
        "11": 1
      },
      "witness": {
        "u": {
          "a": "3",
          "b": "79",
          "t": -5,
          "r": 3
        },
        "v": {
          "a": "29",
          "b": "278",
          "t": 7,
          "r": 4
        },
        "c": [
          7,
          5
        ]
      },
      "wallMs": 18
    },
    {
      "H": 100000,
      "B": 141421,
      "rootBoxChecks": 55210,
      "perfectPowerSkips": 67,
      "rootCount": 22442,
      "activeRoots": 17802,
      "orientationCandidates": 84118,
      "admittedAtoms": 76057,
      "complement": 1013206937,
      "crossPairs": 64620,
      "crossFeasible": 27054,
      "totalPairs": 1013271557,
      "totalFeasible": 1013233991,
      "byMax": {
        "2": 22017,
        "3": 370,
        "4": 37,
        "5": 12,
        "6": 2,
        "7": 1,
        "8": 1,
        "9": 1,
        "14": 1
      },
      "witness": {
        "u": {
          "a": "3",
          "b": "79",
          "t": -5,
          "r": 3
        },
        "v": {
          "a": "29",
          "b": "278",
          "t": 7,
          "r": 4
        },
        "c": [
          7,
          5
        ]
      },
      "wallMs": 127
    },
    {
      "H": 1000000,
      "B": 1414213,
      "rootBoxChecks": 554348,
      "perfectPowerSkips": 210,
      "rootCount": 224883,
      "activeRoots": 178415,
      "orientationCandidates": 837657,
      "admittedAtoms": 757785,
      "complement": 101321066616,
      "crossPairs": 624650,
      "crossFeasible": 259956,
      "totalPairs": 101321691266,
      "totalFeasible": 101321326572,
      "byMax": {
        "2": 222903,
        "3": 1796,
        "4": 142,
        "5": 25,
        "6": 10,
        "7": 3,
        "8": 1,
        "9": 1,
        "11": 1,
        "17": 1
      },
      "witness": {
        "u": {
          "a": "3",
          "b": "79",
          "t": -5,
          "r": 3
        },
        "v": {
          "a": "29",
          "b": "278",
          "t": 7,
          "r": 4
        },
        "c": [
          7,
          5
        ]
      },
      "wallMs": 1222
    }
  ],
  "oracle": [
    {
      "H": 30,
      "atomCount": 277,
      "groups": 180,
      "complement": 91,
      "crossPairs": 28,
      "crossFeasible": 10,
      "totalPairs": 119,
      "totalFeasible": 101,
      "wallMs": 1
    },
    {
      "H": 100,
      "atomCount": 3043,
      "groups": 2018,
      "complement": 1003,
      "crossPairs": 108,
      "crossFeasible": 48,
      "totalPairs": 1111,
      "totalFeasible": 1051,
      "wallMs": 13
    },
    {
      "H": 300,
      "atomCount": 27397,
      "groups": 18218,
      "complement": 9116,
      "crossPairs": 292,
      "crossFeasible": 128,
      "totalPairs": 9408,
      "totalFeasible": 9244,
      "wallMs": 83
    },
    {
      "H": 1000,
      "atomCount": 304191,
      "groups": 202662,
      "complement": 101330,
      "crossPairs": 856,
      "crossFeasible": 376,
      "totalPairs": 102186,
      "totalFeasible": 101706,
      "wallMs": 1076
    },
    {
      "H": 1100,
      "atomCount": 368117,
      "groups": 245234,
      "complement": 122665,
      "crossPairs": 932,
      "crossFeasible": 406,
      "totalPairs": 123597,
      "totalFeasible": 123071,
      "wallMs": 1401
    }
  ]
}
```

## Reproduction

The following is the actual code used for the rerun generating the stored results (standard JavaScript, no IO dependencies). For downstream use, expose the cross-power candidate tuples from the loop when needed; this run counts and checks torsion and records the known witness, rather than storing all pairs. The analytic Pareto domination proof above is by exact integer inequalities and monotonic logs, not by floating evaluation.


```js
function census(H){
  if(!Number.isSafeInteger(H)||H<2||H>1e6)throw Error("H outside checked integer scope");
  const gcd=(a,b)=>{while(b){let c=a%b;a=b;b=c}return a};
  const N=2n*BigInt(H)**2n;
  let B=Math.floor(Math.SQRT2*H);
  while(BigInt(B+1)**2n<=N)B++;
  while(BigInt(B)**2n>N)B--;
  const pp=new Uint8Array(B+1);
  for(let a=2;a*a<=B;a++)for(let n=a*a;n<=B;n*=a){pp[n]=1;if(n>B/a)break}
  const phi=new Uint32Array(H+1);
  for(let i=0;i<=H;i++)phi[i]=i;
  for(let p=2;p<=H;p++)if(phi[p]===p)for(let j=p;j<=H;j+=p)phi[j]-=phi[j]/p;
  let complement=0;for(let n=3;n<=H;n+=2)complement+=phi[n]/2;
  const fold=(x,y,e,k)=>{
    if(e)[x,y]=[x-y,x+y];
    for(let sign of [1,-1]){
      let u=x,v=BigInt(sign)*y;
      for(let j=0;j<4;j++){
        if(u>v&&v>0n)return {b:u,a:v,t:sign*k,r:((sign*e+2*j)%8+8)%8,k};
        [u,v]=[-v,u]
      }
    }
    throw Error("axis/diagonal for nonzero free direction")
  };
  let rootCount=0,activeRoots=0,admittedAtoms=0,orientationCandidates=0,crossPairs=0,crossFeasible=0,rootBoxChecks=0,perfectPowerSkips=0,byMax={};
  let witness=null;
  for(let b=2; b*b+1<=B;b++)for(let a=1;a<b&&a*a+b*b<=B;a++){
    rootBoxChecks++;
    let M=a*a+b*b;
    if((M&1)===0||gcd(a,b)!==1)continue;
    if(pp[M]){perfectPowerSkips++;continue;}
    rootCount++;
    let x=1n,y=0n,n=1n,k=0,atoms=[];
    const m=BigInt(M),A=BigInt(a),C=BigInt(b);
    while(n*m<=N){
      n*=m;k++;[x,y]=[x*C-y*A,x*A+y*C];
      if(x*x+y*y!==n)throw Error("norm");
      for(let e=0;e<=1;e++){
        if(e&&2n*n>N)continue;
        orientationCandidates++;
        let u=fold(x,y,e,k);
        if(u.b<=BigInt(H))atoms.push(u)
      }
    }
    admittedAtoms+=atoms.length;
    let hasCross=false;
    for(let i=0;i<atoms.length;i++)for(let j=i+1;j<atoms.length;j++){
      let u=atoms[i],v=atoms[j];
      if(u.k===v.k)continue;
      hasCross=true;crossPairs++;
      let d=gcd(Math.abs(u.t),Math.abs(v.t)),c1=v.t/d,c2=-u.t/d;
      let z=((c1*u.r+c2*v.r)%8+8)%8;
      if(z%2===1){
        crossFeasible++;
        let mult=z>4?z-8:z;
        if(((mult*(c1*u.r+c2*v.r)-1)%8)!==0)throw Error("torsion");
        if(u.a===3n&&u.b===79n&&v.a===29n&&v.b===278n)witness={u:{a:"3",b:"79",t:u.t,r:u.r},v:{a:"29",b:"278",t:v.t,r:v.r},c:[c1*mult,c2*mult]};
      }
    }
    if(hasCross)activeRoots++;
    byMax[k]=(byMax[k]||0)+1;
  }
  return {H,B,rootBoxChecks,perfectPowerSkips,rootCount,activeRoots,orientationCandidates,admittedAtoms,complement,crossPairs,crossFeasible,totalPairs:complement+crossPairs,totalFeasible:complement+crossFeasible,byMax,witness}
}
function oracle(H){
  if(!Number.isSafeInteger(H)||H<2||H>1100)throw Error("bounded oracle domain");
  const gcd=(a,b)=>{while(b){let c=a%b;a=b;b=c}return a};
  const N=2*H*H, spf=new Uint32Array(N+1);
  for(let p=2;p<=N;p++)if(!spf[p]){
    spf[p]=p;
    if(p*p<=N)for(let j=p*p;j<=N;j+=p)if(!spf[j])spf[j]=p;
  }
  const reps=new Map();
  for(let x=2;x*x+1<=N;x++)for(let y=1;y<x&&x*x+y*y<=N;y++){
    let n=x*x+y*y;if(spf[n]===n)reps.set(n,[x,y])
  }
  let groups=new Map(),atomCount=0;
  for(let b=2;b<=H;b++)for(let a=1;a<b;a++)if(gcd(a,b)===1){
    atomCount++;let n=a*a+b*b,e=0,fs=[];
    if(n%2===0){e=1;n/=2;if(n%2===0)throw Error("ramified primitive");}
    while(n>1){
      let p=spf[n],h=0;while(n%p===0){n/=p;h++}
      let xy=reps.get(p);if(!xy)throw Error("split representation");
      let [x,y]=xy;
      let pos=((b*x+a*y)%p===0&&(a*x-b*y)%p===0);
      let neg=((b*x-a*y)%p===0&&(a*x+b*y)%p===0);
      if(pos===neg)throw Error("orientation");
      fs.push([p,pos?h:-h])
    }
    if(!fs.length)throw Error("strict atom nonzero free vector");
    let d=fs.reduce((g,v)=>gcd(g,Math.abs(v[1])),0),sgn=Math.sign(fs[0][1]);
    let key=fs.map(([p,v])=>p+":"+v/d*sgn).join(",");
    if(!groups.has(key))groups.set(key,[]);
    groups.get(key).push({k:d,e})
  }
  let complement=0,crossPairs=0,crossFeasible=0;
  for(let ar of groups.values())for(let i=0;i<ar.length;i++)for(let j=i+1;j<ar.length;j++){
    let u=ar[i],v=ar[j],d=gcd(u.k,v.k),ok=((v.k/d)*u.e+(u.k/d)*v.e)%2===1;
    if(u.k===v.k){if(!ok)throw Error("same-power parity");complement++;}
    else{crossPairs++;if(ok)crossFeasible++}
  }
  return {H,atomCount,groups:groups.size,complement,crossPairs,crossFeasible,totalPairs:complement+crossPairs,totalFeasible:complement+crossFeasible}
}
const results=[],checks=[];
for(const H of [30,100,300,1000,1100,10000,100000,1000000]){
 const t=Date.now(),r=census(H);results.push({...r,wallMs:Date.now()-t});
 if(H<=1100){let t=Date.now(),o=oracle(H);for(const k of ["complement","crossPairs","crossFeasible","totalPairs","totalFeasible"])if(r[k]!==o[k])throw Error("oracle mismatch "+H+" "+k);checks.push({...o,wallMs:Date.now()-t});}
}
if(results[3].totalPairs!==102186||results[3].totalFeasible!==101706||checks[3].atomCount!==304191||checks[3].groups!==202662)throw Error("frozen regression");
console.log(JSON.stringify({production:results,oracle:checks},null,2));
```

## Next frontier

Do not regenerate the old full atom generator or reissue predecessor CLAIM/HANDOFF. On a future allocation to this mother, implement streaming cross-power candidate ranking with certified rational logarithm intervals and exact winding lift; first reproduce all seven H1000 Pareto points (the new code only reproduces counts and one coefficient witness), then examine H=10^4,10^5,10^6 for new Pareto points. Investigate an analogous safe support-three sparsity reduction separately. Preserve the actual predecessor authorship and independent review pending status. Activity association remains unconfirmed.
