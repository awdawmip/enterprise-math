# JT2: inhomogeneous symmetric square, linear-time exact cubic Clausen tail

## Provenance and scope
2026-12-02 UTC. Portable independent derivation; author: ChatGPT TASK_RESEARCH, native researcher identity/Activity association unconfirmed. Mother EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE. AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_FINITE_CHECK / PARTIAL / NOT_REVIEWED. No formal Task claim, no native BRC experiment, no independent review. P000 and ACTIVE residual fidelity retained; this is external p-adic polynomial algebra, not a claim of native computational attribution.

Frozen taskbook: 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/EMW59A_JT2_UR_NORM_JET_GEN3_20260920.md (blob e08ac67571c99aee9cbf755d318035b38a5f6bfc; TP2-0BD864CD45E463BFD09C).
Original EQUIV norm-jet: 969846f1d451b3e086f34a19b217e333c8a90c8d:research_returns/EMW59A_JT2_UR_SUN_PARITY_DEFECT_RETURN_EF9380_20260910.md (b400bf432162cc5d67f51a1d2963de533c786afb).
First-digit transfer: 10062c1f3adc422aa366a539c7a4af1cadd4dd51:research_notes/portable_direct/JT2_ONHOUR_D24_UR_NORM_JET_TRANSFER_20261202_6d289bec.md (4a278ea2787aac0420598083e8d2f62d74bb20b9).
Latest scientific frontier reused: d6605f19be7bac367058959e178f7c45f2ac17d3:research_notes/portable_direct/2026-12-02_r6_jt2_clausen_cubic_tail_64ef56bb.md (fc42d34e5dcb7654789cee9e1fe55fdf0e2e317b). Its cubic triangular tail and D24 reviewed first-digit evaluation are prior results, not claimed here as new. D24 review reference as in frontier: 341b20c3a25d6865638a50e45cf0e3e6fadc641f:driver_reviews/mcp/MCP-98288d02291d47c9b0ebffd45b7e3be7/354f25b387a48ff263a2/D24_UR_JT0_DRIVER_REVIEW_20260924.md; RR-AC9B3BA5BD277CE043F5 / DR-610CB297F3195E8F2D9E.

Reserve commit 4d92596a4a46adc0da6b9236f00572d741491182; start bb9790691047907e423df851ecc1f6a0cc5b9818; both exact ledger readbacks. Source owner read 172e7edf-owner-read SUCCEEDED, snapshot INV-915a71b0304e2eda50d097dd0605bef3, as_of 2026-12-02T17:24:21.056103Z, 552 tasks, RUNNING filter empty, no protected native execution acquired.

## Theorem
Let rational a,b>0, a+b=1/2, a<=b; D a common denominator, p>D prime, p=1 mod D. Put m=a(p-1), l=b(p-1). Write c_k=(a)_k(b)_k/(k!)^2, A_k=(2a)_k(2b)_k(1/2)_k/(k!)^3, g=sum_{k<p}c_k z^k, F=sum_{k<p}A_k z^k, theta=z d/dz, h=(1+12theta)g, W=(1+6theta)F. All congruences are coefficientwise over the p-local ring. Then
g^2-F = p^2 z^p D_p(z) mod p^3,
D_p(z)=sum_{r=0}^{m-1}d_r z^r,
d_r=6ab A_r sum_{s=r+1}^m c_s/(s^2 A_s) in F_p.
In particular deg D_p=m-1. The weighted boundary is
gh-W = p^2 z^p (1+6theta)D_p(z) mod p^3.

## Proof
Clausen's formal square identity for a+b=1/2 gives equality of coefficients below p. In c_k the only p-divisible numerator factors in the range k<p are ap and bp at indices m and l, each valuation one. Thus c_k has valuation 0 through m, 1 for m<k<=l, 2 after l (if a=b the middle interval is empty). If both i,j>m and i+j>=p, they cannot both be <=l since 2l<p; their product has valuation >=3. The other surviving ordered pairs have i<=m and j>=p-i, or the reverse. Set C_j=c_{p-j}/p^2 mod p for 1<=j<=m. Consequently the coefficient of z^r in D_p is 2 sum_{j=1}^{m-r}c_{j+r} C_j. This also proves its degree bound and d_{m-1}=2c_m C_1. Wilson: the product over factors k+a, k=0,...,p-2, omitting the unique p factor, is -1/(a-1) mod p, since the full residue set omits only a-1. The same holds for b; ((p-1)!)^2=1 mod p. Therefore C_1=ab/((a-1)(b-1)) is a unit and the degree is exactly m-1.

Set L2=theta^2-z(theta+a)(theta+b). The exact finite recurrence gives L2 g=E=-(p-1+a)(p-1+b)c_{p-1}z^p, hence E/p^2=-ab z^p mod p. Divide the equation by z^2(1-z) in the p-integral localization at z and 1-z. Then g''+P g'+Q g=e, P=1/z-1/(2(1-z)), Q=-ab/(z(1-z)), e=E/(z^2(1-z)).
For u=g^2, differentiation gives
u''=2g'^2-Pu'-2Qu+2ge;
u'''+3Pu''+(P'+4Q+2P^2)u'+(2Q'+4PQ)u=2g e'+(6g'+4Pg)e.
Expansion using a+b=1/2 identifies the left side with L3 u/[z^3(1-z)], where L3=theta^3-z(theta+2a)(theta+2b)(theta+1/2).
Modulo p, e0=e/p^2=-ab z^{p-2}/(1-z) has e0'=-2P e0 (because p=0 in F_p). Thus the two g terms cancel, leaving 6g'e0. Write U=g mod p of degree m. Multiplication by z^3(1-z) yields
L3(g^2)/p^2=-6ab z^{p+1}U'=-6ab z^p theta U mod p.
The terminating recurrence for F gives L3 F=-(p-1+2a)(p-1+2b)(p-1+1/2)A_{p-1} z^p. Its numerator has three p factors in A_{p-1}, including multiplicity when two parameters coincide; hence L3 F=0 mod p^3. As theta(z^pD_p)=z^p theta D_p mod p, subtraction proves
L3 D_p=-6ab theta U in F_p[z].
All A_0,...,A_m are units since first numerator p factor appears only beyond min(2m,2l,(p-1)/2)>=m. Extract coefficient r=1,...,m with d_m=0:
r^3 d_r-(r-1+2a)(r-1+2b)(r-1+1/2)d_{r-1}=-6ab r c_r.
Divide by r^3 A_r and use the exact recurrence for A_r:
d_r/A_r-d_{r-1}/A_{r-1}=-6ab c_r/(r^2 A_r).
Telescoping backwards from d_m=0 gives the formula. Finally gh=(1+6theta)g^2; differentiation preserves coefficientwise divisibility, and the p factor in theta z^p disappears mod p. This proves the weighted result.

## JT2 consequence and cost
For a=1/6,b=1/3,p=6m+1, the previous triangular boundary at z=1/2 is exactly
T_p=(1/6) sum_{r=0}^{m-1}(6r+1) A_r 2^{-r} sum_{s=r+1}^m c_s/(s^2 A_s) mod p.
For the frozen inert classes p=13,19 mod 24, use prior W=p mod p^2, then Delta=(gh-p)/p^2=W2+T_p mod p, W2=(W-p)/p^2 mod p. The required LIFT comparison remains W2+T_p=R_p mod p. Neither uniform W2=0 nor R_p evaluation is proved here.
The suffix accumulator computes all m coefficients using O(m) field operations/inversions, compared to m(m+1)/2 triangular summands; scalar evaluation can use constant field storage by generating c_m,A_m,z^{m-1} forward, descending through their unit ratios and accumulating the weighted result. For z=0 evaluate directly; for z nonzero use inverse z in descending powers. This is a field-operation statement, not a linear bit-complexity or polylog(p) claim. Full g,h,W evaluation remains O(p) modular steps. Polynomial identity scope extends to all p=1 mod 6 in JT2 and to the declared rational family; no extension of the frozen scalar supercongruence to the other residue classes is inferred.

## Author verification
Executed exact V8 check: all 330 primes p=1 mod 6 up to 5000, including 166 in frozen classes. Independently of the suffix recurrence, enumerate all triangular coefficients and compute full g,h,W modulo p^3 at z=1/2. 35,186,809 triangular summands, 128,715 coefficients, 330 scalar equalities and degree checks. W2=0 for all 166 target primes in this window, T_p=0 only at 13 and 1171; this is finite evidence. Additional six rational parameter pairs, all admissible primes up to 800: 207 cases, 673,431 triangular summands, 13,088 coefficients. Total 537 prime/parameter cases, 35,860,240 summands, 141,803 coefficient comparisons. No mismatch. BigInt for mod p^3; triangular Number intermediates bounded by 2p^2+p<2^53, exact. The consolidated checker below was actually run before this save, reproducing the preceding two checks; it returns per-family totals and exact target exceptions. Not independent review.

```javascript
function checkFamily(p,A,B,D){
 const P=BigInt(p),M=P**3n,m=Math.min(A,B)*(p-1)/D,mod=(x,q=M)=>(x%q+q)%q;
 function inv(a,q=M){let x=mod(a,q),y=q,u=1n,v=0n;while(y){let k=x/y;[x,y]=[y,x-k*y];[u,v]=[v,u-k*v]}if(x!==1n)throw Error("nonunit");return mod(u,q)}
 const aa=BigInt(A),bb=BigInt(B),dd=BigInt(D),a0=aa*inv(dd)%M,b0=bb*inv(dd)%M,half=inv(2n),K0=mod(6n*a0*b0,P);
 let c=[1n],a=[1n],g=0n,h=0n,W=0n,z=1n;
 for(let k=0;k<p;k++){let K=BigInt(k);g=mod(g+c[k]*z);h=mod(h+(12n*K+1n)*c[k]*z);W=mod(W+(6n*K+1n)*a[k]*z);if(k+1<p){c.push(mod(c[k]*(K+a0)*(K+b0)*inv((K+1n)**2n)));a.push(mod(a[k]*(K+2n*a0)*(K+2n*b0)*(K+half)*inv((K+1n)**3n)));z=z*half%M}}
 const d=Array(m+1).fill(0n);let sum=0n;
 for(let r=m;r>=1;r--){let R=BigInt(r);sum=mod(sum+K0*c[r]*inv(R*R*a[r],P),P);d[r-1]=mod(a[r-1]*sum,P)}
 let T=0n,power=inv(2n,P);for(let r=0;r<m;r++){T=mod(T+BigInt(6*r+1)*d[r]*power,P);power=mod(power*inv(2n,P),P)}
 if(mod(g*h-W)!==P*P*T)throw Error("scalar "+[p,A,B,D]);
 let pairs=0;const cc=c.slice(0,m+1).map(x=>Number(x%P));const C=Array.from({length:m+1},(_,j)=>{if(!j)return 0;if(c[p-j]%(P*P))throw Error("valuation");return Number(c[p-j]/(P*P))});for(let r=0;r<m;r++){let D0=0;for(let j=1;j<=m-r;j++){D0=(D0+2*C[j]*cc[j+r])%p;pairs++}if(BigInt(D0)!==d[r])throw Error("coefficient "+[p,A,B,D,r])}
 if(!d[m-1])throw Error("leading");
 const target=A===1&&B===2&&D===6&&[13,19].includes(p%24);
 if(target&&(g%P||W%(P*P)!==P))throw Error("first digit mismatch");
 return {p,m,pairs,coeffs:m,target,T:Number(T),W2:target?Number((W-P)/(P*P)):null}
}
const prime=n=>{if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true};
function runAll(){const out=[];for(const [A,B,D,max] of [[1,2,6,5000],[1,1,4,800],[1,3,8,800],[1,5,12,800],[1,4,10,800],[2,5,14,800],[3,4,14,800]]){let rows=[];for(let p=D+1;p<=max;p+=D)if(prime(p))rows.push(checkFamily(p,A,B,D));const targets=rows.filter(x=>x.target);out.push({A,B,D,max,count:rows.length,pairs:rows.reduce((s,x)=>s+x.pairs,0),coeffs:rows.reduce((s,x)=>s+x.coeffs,0),targetCount:targets.length,targetW2nonzero:targets.filter(x=>x.W2!==0),targetZeros:targets.filter(x=>x.T===0)})}return out}
return runAll();
```

Consolidated execution result:
```json
[
  {
    "A": 1,
    "B": 2,
    "D": 6,
    "max": 5000,
    "count": 330,
    "pairs": 35186809,
    "coeffs": 128715,
    "targetCount": 166,
    "targetW2nonzero": [],
    "targetZeros": [
      {
        "p": 13,
        "m": 2,
        "pairs": 3,
        "coeffs": 2,
        "target": true,
        "T": 0,
        "W2": 0
      },
      {
        "p": 1171,
        "m": 195,
        "pairs": 19110,
        "coeffs": 195,
        "target": true,
        "T": 0,
        "W2": 0
      }
    ]
  },
  {
    "A": 1,
    "B": 1,
    "D": 4,
    "max": 800,
    "count": 67,
    "pairs": 410691,
    "coeffs": 6225,
    "targetCount": 0,
    "targetW2nonzero": [],
    "targetZeros": []
  },
  {
    "A": 1,
    "B": 3,
    "D": 8,
    "max": 800,
    "count": 30,
    "pairs": 44814,
    "coeffs": 1402,
    "targetCount": 0,
    "targetW2nonzero": [],
    "targetZeros": []
  },
  {
    "A": 1,
    "B": 5,
    "D": 12,
    "max": 800,
    "count": 31,
    "pairs": 21733,
    "coeffs": 980,
    "targetCount": 0,
    "targetW2nonzero": [],
    "targetZeros": []
  },
  {
    "A": 1,
    "B": 4,
    "D": 10,
    "max": 800,
    "count": 33,
    "pairs": 31694,
    "coeffs": 1211,
    "targetCount": 0,
    "targetW2nonzero": [],
    "targetZeros": []
  },
  {
    "A": 2,
    "B": 5,
    "D": 14,
    "max": 800,
    "count": 23,
    "pairs": 50766,
    "coeffs": 1308,
    "targetCount": 0,
    "targetW2nonzero": [],
    "targetZeros": []
  },
  {
    "A": 3,
    "B": 4,
    "D": 14,
    "max": 800,
    "count": 23,
    "pairs": 113733,
    "coeffs": 1962,
    "targetCount": 0,
    "targetW2nonzero": [],
    "targetZeros": []
  }
]
```

## Next
Seek uniform cubic W_p evaluation in the frozen inert classes (the accepted first-digit D24 theorem does not supply it), or directly compare the suffix boundary with R_p in the norm-jet identity. Preserve both residuals, no implication of JT2 closure. A useful further mathematical route is a summation-by-parts or hypergeometric certificate for the suffix expression coupled to the frozen R_p. No change to scientific pins or parent openness.
