# X6 joint diagonal observer and exact least shell moduli in three and six signed axes

Date: 2026-12-02. Author: ChatGPT independent informed PORTABLE researcher4; native researcher identity unconfirmed. Mother problem PO-X6-SPATIAL-FOUNDATION-CONSISTENCY-20260905. AUTHOR_PROVED / EXACT_FINITE_CHECKS / NOT_INDEPENDENTLY_REVIEWED. This is independent continuation, not a new Result or review of historical RS-X6-LEGACY-PLANE-RECONCILIATION / TP2-B4A441B23DA3159232C2.

## 1. Provenance, exact object and scope

Frozen predecessor: 805d0b15270466fea7220e822db67fb7642ed32f:research_notes/portable_direct/x6_shell_composite_20261202_4583d090/REPORT.md, blob 115a84e24c803bf6f480bc9871e21eedc5e7ebe2 (read in full). Original driver direction: 4865ff715dd9a07762281aa1d59d9f483b0c2e78:research_notes/driver/2026-12-02_portfolio_e37119/x6.md, blob cd650193eb017a637a598bd618e9fff535ef913c. Native frozen definition: cf060ce9da51cbb29f6ecac22050412824c9a0c4:definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md, blob e266c103cae02550c8bbaa794958f3423b41d151, especially §§2,4–7,9–10; and definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md, blob 905e9962fa38c657f38ce39fcfe13a5d4a4c467a. This defines the full signed chart Z^6, squared component readout, joint relative quotient by the diagonal and its common-depth carry. The three-axis box is the actual centered sub-torsor with the other components fixed at zero, while the six-axis box below is the full signed chart relative to the same fixed Cell anchor. No two-dimensional native plane, seventh spatial axis or additional primitive displacement is assumed. P000 V4 global projection (canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc) and the current ACTIVE worldview were read; native Source V5 frozen science retained.

For n in {3,6}, integer H>=1, x in [-H,H]^n intersect Z^n, define h=min x_i, r=x-h*1, S=sum x_i, N=sum x_i^2, b=1_{S>0}. Write M_n(H) for the least positive integer M such that (r,N mod M,b) is injective throughout the box. These are signed raw spatial endpoints, not final registered nonnegative Cell addresses, not decorated state or BRC path history. The finite verification below is exact static integer observation arithmetic, not a new native dynamical experiment.

## 2. Six-axis collision and divisor theorem

Theorem: for n=6 a collision exists iff
    1<=d<=H, 3d<=t<=6H-3d, M | 2dt
for integers d,t. Equivalently, with m=M/gcd(M,2) and q=m/d,
    C6(M) = min_{d|m} ceil((3d + q*ceil(3d/q))/6),
where C6 is the first H with a collision. The minimum is over positive divisors.

Proof: equal r and distinct endpoints imply y=x+d*1, d>0 after reordering. Let S=sum x. N(y)-N(x)=2d(S+3d). Equal sign means S<=-6d or S>=1. Thus t=|S+3d|>=3d. Each x_i+y_i lies in [-2H+d,2H-d], giving t<=6H-3d. In particular d<=H. Conversely, for any such d,t put S=-t-3d in [-6H,-6d]. The integer sum of six variables in [-H,H-d] attains every integer in [-6H,6H-6d]; take the desired S by filling six capacities 2H-d from -H. Then y=x+d*1 lies in the box, both sums nonpositive, and N(y)-N(x)=-2dt. This constructs every admissible difference and proves the equivalence, including S(y)=0. For the divisor formula replace d by gcd(d,m), leaving t unchanged; m divides d*t iff m/gcd(d,m) divides t. The smaller d relaxes t>=3d and weakly decreases (3d+t)/6. Hence it suffices to minimize over divisors, taking the smallest multiple of q at least 3d. No polynomial factorization complexity claim is made.

The predecessor's n=3 condition, re-used without changing scope, is 1<=d<=H, 3d<=k<=6H-3d, k congruent to d mod 2, M|dk. The n=6 condition differs by removal of the parity constraint and the extra factor 2.

## 3. Exact least arbitrary modulus for all radii (closes predecessor's open minimum-modulus subproblem)

Write P(u) for the least prime strictly greater than the integer u. Then

    M6(1)=4;  M6(H)=P(6H-3) for every H>=2.

    M3(1)=2, M3(2)=8, M3(9)=50;
    M3(H)=min(P(6H-3), 2 P(3H-3)) for every other H>=3.

These results depend only on the frozen signed component observer and classical integer arithmetic. Use Bertrand–Chebyshev's established theorem P(u)<2u for integers u>=2. The proof below reduces all exceptional small radii to a completely enumerated finite domain, with independent exact checks in §6.

### Six axes, H>=27

A prime p=P(6H-3) is injective: p is odd, both positive factors d,t are strictly smaller than p, and p cannot divide 2dt. Let U=p, B=12H-6; by Bertrand U<B. For any M<U, if M is even then m=M/2<6H-3, and if M is odd and <=6H-3 then m=M<=6H-3. In either case d=1 and a multiple of m in [3,6H-3] gives a collision (m=1 use t=3, m=2 use t=4, otherwise t=m). The only remaining M is odd and 6H-3<M<U; it cannot be prime. Let d be its smallest prime factor, q=M/d. Then 3<=d<=sqrt(B) and q>=d.

If q>=3d take t=q. The convex function 3d+B/d on [3,sqrt(B)] is bounded above by max(9+B/3,4sqrt(B))<=6H when H>=27. Therefore 3d+t<=6H. If q<3d take t=q*ceil(3d/q)<3d+q<6d. Since sqrt(B)<=2H/3 for H>=27, 3d+t<9d<=6H. Both cases provide a collision by §2. For H=2..26 the complete finite calculation in §6 proves the same formula. H=1 allows only d=1,t=3; thus M=1,2,3 fail while M=4 succeeds.

### Three axes, H>=54

The predecessor proves the exact threshold for odd primes p>=5 (p>6H-3) and twice odd primes 2p (p>3H-3 for H>=2). Recheck: for an odd prime, the factors are smaller than p when p>6H-3; for 2p, parity requires d,k even, so write d=2a,k=2b. The condition reduces to p|ab and b>=3a, 3a+b<=3H. Then a<=H/2 and b<=3H-3, both strictly below p. Hence U=min(P(6H-3),2P(3H-3)) is injective. Bertrand gives U<12H-12=B. Fix M<U.

If M odd and M<=6H-3, take d=1,k=M (or k=3 for M=1). If M odd and M>6H-3, it is composite. Take d its smallest prime factor, q=M/d. Both are odd, 3<=d<=sqrt(B)<=H/2 for H>=54. If q>=3d take k=q; as before 3d+q<=max(9+B/3,4sqrt(B))<=6H. If q<3d take k=3q, an odd multiple of q satisfying 3d<=k<9d, and hence 3d+k<12d<=6H. Both give a collision.

If 4 divides M, take d=2,k=2b where b is the smallest multiple of M/4 at least 3. Since M/4<3H-3, b<=3H-3 (for 1 or 2 use 3 or 4). The parity and divisibility conditions hold. In the remaining even case M=2m, m odd. If m<=3H-3 use the same d=2,k=2b with b=m if m>=3 and b=3 otherwise. If m>3H-3 then m is composite, since M<U<=2P(3H-3). Let a be its smallest prime factor and q=m/a. Now 3<=a<=sqrt(6H-6)<=H/3, q>=a. Choose d=2a,k=2b. If q>=3a take b=q; convexity yields 3a+q<=max(9+(6H-6)/3,4sqrt(6H-6))<=3H. If q<3a take b=q*ceil(3a/q)<6a, so 3a+b<9a<=3H. We have m|ab, hence M|dk=4ab, and the collision condition holds. This excludes every smaller M for H>=54.

For H=1..53 exact exhaustive verification in §6 compares every smaller modulus, and identifies exactly the three exceptions H=1,2,9. For example M=50 at H=9 is injective: d=2a,k=2b, a<=4,b<=24, so 25|ab is impossible because a is coprime to 25 and b<25. For even M<=48 all 4-multiples and twice odd m<=24 have d=2 witnesses as above; all smaller odd M have d=1 witnesses. At H=2, M=8 cannot divide d*k: d=1 yields odd product, d=2 forces k=6, product 12. These exceptions explain the small composite minima from the predecessor's finite data. The prime formula is not an assumption about prime gaps: it follows from explicit collision constructions and the finite checks.

## 4. Exact binary threshold and optimal common-depth alternative

For w>=1, let e=w-1. For n=6 and M=2^w:
    C6(2)=1, C6(4)=2,
    C6(2^w)=ceil(7*2^(e/2-1)/6) for even e>=2,
    C6(2^w)=ceil(11*2^((e-1)/2-1)/6) for odd e>=3.
Proof via the predecessor's already proved binary formula: in n=3, modulus 2^(w+1) forces d=2a,k=2b, and the condition is 2^(w-1)|ab, b>=3a; the first-radius cost is ceil((3a+b)/3). For n=6, M=2^w, the identical (a,b) pair has cost ceil((3a+b)/6). Since ceil(ceil(v)/2)=ceil(v/2), and minima commute with a nondecreasing ceiling, C6(2^w)=ceil(C3(2^(w+1))/2). Substituting the predecessor's formula yields the displayed thresholds. An independent BigInt divisor minimization checks w=1..64. Both n=3 and n=6 require 2log2(H)+O(1) bits for binary shell truncation, while M_n(H) needs log2(H)+O(1).

The depth alternative (r,h mod (H+1),b) remains exactly optimal in six axes: for fixed r, R=max r_i, s=sum r_i, h lies in [-H,H-R]. The nonpositive sign sector restricts h<=floor(-s/6)<=0, so at most H+1 consecutive possibilities. The positive sector restricts h>=floor(-s/6)+1, so at most H-R+ceil(s/6)<=H since s<=6R. Thus the residue determines h uniquely; r=0,b=0 has H+1 values, establishing the alphabet lower bound. If r is known, decoding is the unique integer in the specified interval congruent to the stored residue; no endpoint enumeration needed.

## 5. Only three triple observers required for full relative coordinate and depth decoding

The frozen native definition uses the joint family of all 20 three-axis min-zero observers. For coordinate selections viewed as a hypergraph on six axis labels, their joint relative observation determines r=can6(x) iff the hypergraph is connected (all axes covered). Indeed each selected triple supplies every pairwise coordinate difference within it. Connectivity propagates relative differences from one anchor label and recovers all coordinates modulo one common shift; disconnected components may be shifted separately, so recovery fails over the unrestricted chart. On the H>=1 box the failure is witnessed by x=0 and shifting one proper component by 1, leaving every triple observer unchanged.

Three selections suffice: {1,2,3},{3,4,5},{1,5,6}. Set relative coordinate 1 to zero, use the first triple to get x2-x1 and x3-x1, the second to get x4-x3 and x5-x3, and the third to get x6-x1. Subtract the minimum of the recovered six relative coordinates. Two triples cannot connect and cover six vertices: disjoint triples do not connect, intersecting triples cover at most five. Thus three is the exact minimum number of such triple selections to recover the relative coordinate alone, reducing the family size from 20 to 3, not claiming that three are necessary if other observers supply extra differences. Combining those three with the depth residue and sign reconstructs every endpoint in the bounded box. The carry law from frozen §6 updates the relative and modular-depth fields under chart translations; sign must be recomputed from the decoded endpoint, so the claimed lossless operation scope is translations whose input and output remain in the declared box. Full endpoint restoration permits recomputation of frozen static signed shortest-event count and unit-weight shortest-word multiplicity, but is not a claim of retaining arbitrary Path-formal branch identities or BRC dynamical state. No new primitive direction or new native plane is introduced.

## 6. Executed exact verification and reproduction code

For H=1..100, both n=3 and n=6: construct the entire set of permitted nonzero norm differences by the respective collision characterization and test divisibility by each modulus through ten beyond the formula candidate. Independently calculate the smallest admissible multiple with the gcd constraint for each d. Check agreement for all tested moduli and the first injective modulus. In particular this covers every modulus up to the claimed minimum for all small H needed by the proofs. No rounded arithmetic: all these ordinary integers are within safe exact JS ranges, and binary checks use BigInt. For H=1..3 enumerate every full six-component integer endpoint, directly group by actual r and b, compare every within-fiber norm difference against the complete criterion, check depth encoding uniqueness and recover r from the specified three triple observations for every endpoint. These are author computations, not independent review. The symbolic general proof is not inferred from finite testing.

Executed deterministic JSON:

```json
{
  "finiteChecks": 62517,
  "minima": [
    {
      "H": 1,
      "M3": 2,
      "M6": 4
    },
    {
      "H": 2,
      "M3": 8,
      "M6": 11
    },
    {
      "H": 3,
      "M3": 14,
      "M6": 17
    },
    {
      "H": 4,
      "M3": 22,
      "M6": 23
    },
    {
      "H": 5,
      "M3": 26,
      "M6": 29
    },
    {
      "H": 6,
      "M3": 34,
      "M6": 37
    },
    {
      "H": 7,
      "M3": 38,
      "M6": 41
    },
    {
      "H": 8,
      "M3": 46,
      "M6": 47
    },
    {
      "H": 9,
      "M3": 50,
      "M6": 53
    },
    {
      "H": 10,
      "M3": 58,
      "M6": 59
    },
    {
      "H": 11,
      "M3": 62,
      "M6": 67
    },
    {
      "H": 12,
      "M3": 71,
      "M6": 71
    },
    {
      "H": 13,
      "M3": 74,
      "M6": 79
    },
    {
      "H": 14,
      "M3": 82,
      "M6": 83
    },
    {
      "H": 15,
      "M3": 86,
      "M6": 89
    },
    {
      "H": 16,
      "M3": 94,
      "M6": 97
    }
  ],
  "endpoints": 134003,
  "pairs": 25156,
  "depthChecks": 134003,
  "tripleChecks": 134003,
  "differenceChecks": 84,
  "binaryChecks": 64,
  "assertionFailures": 0
}
```

```js
function verify() {
  const assert=(b,msg)=>{if(!b)throw Error(msg)};
  const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a};
  const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
  const next=n=>{while(!prime(++n));return n};
  const expected=(n,H)=>n===3?({1:2,2:8,9:50}[H]??Math.min(next(6*H-3),2*next(3*H-3))):(H===1?4:next(6*H-3));
  function products(n,H) {
    const p=new Uint8Array(n*H*H+1);
    for(let d=1;d<=H;d++)for(let k=3*d;k<=6*H-3*d;k+=n===3?2:1)p[(n===6?2:1)*d*k]=1;
    return p;
  }
  function collProduct(p,M){for(let j=M;j<p.length;j+=M)if(p[j])return true;return false}
  function collGcd(n,H,M){
    for(let d=1;d<=H;d++){
      let q=M/gcd(M,(n===6?2:1)*d),v;
      if(n===6)v=Math.ceil(3*d/q)*q;
      else if(d%2){if(q%2===0)continue;let t=Math.ceil(3*d/q);if(t%2===0)t++;v=q*t;}
      else {if(q%2)q*=2;v=Math.ceil(3*d/q)*q;}
      if(v<=6*H-3*d)return true;
    }
    return false;
  }
  let finiteChecks=0, minima=[];
  for(let H=1;H<=100;H++){
    const row={H};
    for(const n of [3,6]){
      const p=products(n,H),E=expected(n,H);let best=null;
      for(let M=1;M<=E+10;M++){
        const a=collProduct(p,M),b=collGcd(n,H,M);
        assert(a===b,`gcd/product ${n},${H},${M}`);
        if(!a&&best===null)best=M;finiteChecks++;
      }
      assert(best===E,`minimum ${n},${H},${best},${E}`);
      row[`M${n}`]=best;
    }
    if(H<=16)minima.push(row);
  }
  let endpoints=0,pairs=0,depthChecks=0,tripleChecks=0,differenceChecks=0;
  for(let H=1;H<=3;H++){
    const f=new Map(),seen=new Set(),p=products(6,H),actual=new Uint8Array(p.length);
    const x=Array(6).fill(-H);
    const obs=indices=>{const a=indices.map(i=>x[i]),h=Math.min(...a);return a.map(y=>y-h)};
    function visit(i){
      if(i<6){for(let v=-H;v<=H;v++){x[i]=v;visit(i+1)}return}
      const h=Math.min(...x),r=x.map(y=>y-h),S=x.reduce((s,y)=>s+y,0),N=x.reduce((s,y)=>s+y*y,0),b=+(S>0);
      const key=r.join(",")+"|"+b,dep=((h%(H+1))+(H+1))%(H+1);
      assert(!seen.has(key+"|"+dep),"depth collision");seen.add(key+"|"+dep);depthChecks++;
      const a=obs([0,1,2]),c=obs([2,3,4]),e=obs([0,4,5]);
      let rel=[0,a[1]-a[0],a[2]-a[0]];
      rel.push(rel[2]+c[1]-c[0],rel[2]+c[2]-c[0],e[2]-e[0]);
      const v=Math.min(...rel);
      assert(rel.every((y,j)=>y-v===r[j]),"three triple reconstruction");tripleChecks++;
      const old=f.get(key)??[];
      for(const n of old){const d=Math.abs(N-n);assert(d>0,"equal shell/same sign");actual[d]=1;pairs++}
      old.push(N);f.set(key,old);endpoints++;
    }
    visit(0);
    for(let d=1;d<p.length;d++){assert(p[d]===actual[d],`full endpoint difference ${H},${d}`);differenceChecks++}
  }
  let binaryChecks=0;const ceil=(a,b)=>(a+b-1n)/b;
  for(let w=1;w<=64;w++){
    let best=null;const m=1n<<BigInt(w-1);
    for(let d=1n;d<=m;d*=2n){const q=m/d,t=q*ceil(3n*d,q),C=ceil(3n*d+t,6n);if(best===null||C<best)best=C}
    const e=w-1;
    const formula=e===0?1n:e===1?2n:e%2===0?ceil(7n*(1n<<BigInt(e/2-1)),6n):ceil(11n*(1n<<BigInt((e-1)/2-1)),6n);
    assert(best===formula,`binary ${w}`);binaryChecks++;
  }
  return {finiteChecks,minima,endpoints,pairs,depthChecks,tripleChecks,differenceChecks,binaryChecks,assertionFailures:0};
}
console.log(JSON.stringify(verify()));
```

## 7. Control and continuation

Reserve/start CAS readbacks d8df93d406ec88b3a22049b03098f64fbe91d6e7 / d1949913b126d6b9eee1fc65e9dd6128fa9d4064. Prior own slot YIELDED; no prior unknown native mutation in that record. Native identity-only status succeeded; no native researcher registration or CLAIM adopted. Active-owner read r4-d65e6194-active-owners SUCCEEDED (empty ACTIVE-filter projection; LEASED query r4-d65e6194-leased-owners still RUNNING at latest observation). Exact protected historical task query r4-d65e6194-x6-exact-read SUCCEEDED with NO_CANONICAL_PUBLICATION_DIRECTORY at its pinned lookup; this is not a finding about native owner or task invalidity. No formal native mutation or review performed; original historical contribution preserved. Activity association and independent mathematical review pending. Next on reallocation: characterize optimal observation alphabets for irregular (non-box) bounded state sets, or prove which signed/permuted rotation and path-composition contexts admit the depth-carry codec without losing future-relevant residual. The minimum modulus and three-triple results here are static, and the old all-modulus three-axis proof need not be repeated.
