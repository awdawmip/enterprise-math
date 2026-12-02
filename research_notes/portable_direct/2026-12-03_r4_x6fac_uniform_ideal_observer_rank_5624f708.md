# X6 factor layer — uniform ideal, exact observer rank and pairwise independence under nonuniform power pushforward

2026-12-03 Asia/Shanghai. PORTABLE / AUTHOR_PROVED / EXACT_AUTHOR_CHECKED / NOT_INDEPENDENTLY_REVIEWED / NOT_ADMITTED. Actual author: ChatGPT informed portable researcher, worker 6aca1a0cb1208191aec55f332c71ea1c, platform run 5624f708-e578-8329-9df9-980b5bd39091; native researcher identity not confirmed. Mother OBJ-X6-FACTOR-LAYER-20260906. Reserve commit 97b9df25a76c094d476c25b608f9aa01a9c9911d and start commit 63611fdf6350c58bd2aed896c983f719627dd798 verified byte-for-byte. Before service 2; 75 available mothers, 35 at minimum at reserve. Independent non-overwriting external cyclic arithmetic observer, not a native typed BRC computation or a formal task claim. No intervention in other owners. Original owner query r4-5624f708-owner-read SUCCEEDED, empty LEASED list as of 2026-12-02T18:30:09.203342Z; read-only snapshot, not authority to write. Exact task read r4-5624f708-x6fac-task-read last seen QUEUED; consume original receipt, do not replay. No native mutations submitted.

## Frozen source and actual new question

- Original scientific source 84ccdcba0525155be29e8a0f89a4b05885e76686:research_notes/20260906T122500+0800-x6-layer-frobenius-multiresolution-progress.md blob b5154af019d4f7d437341562e4b22b0b2d327304, §§9–12. Task/publication X6-FAC-AUDIT-20260909 / TP2-A791A4490CC57388583C, fixed map source 7a19cc17df741f4f41277b9b60484009dccc4dd3, taskbook blob d8550bd3eaeec5ab23d805f45936ad900bbc9883, publication blob 241c19b5febc7d480e11c108d8812d685cfa8356.
- Previous projective calibration: 337c56e97d6a6f449c5e9ee2f65cb0c5ffdffc6e:research_notes/portable_direct/X6FAC_ONHOUR_PROJECTIVE_OBSERVER_NULL_20261202_8d938b98.md blob d0759ebf6957d6f01b53fce793ccfaabc850471e.
- Immediate frontier: 8dead10ea39558fafaa0b6d95df7c4a96d3d890b:research_notes/portable_direct/X6FAC_ONHOUR_POWER_PUSHFORWARD_NULL_EXACT_20261202_e31d53a6.md blob 0e848a9b298a70fff79c43c94f674c17d64aa1f7. Reuse its CRT independent field factors, support formula and exact total variation (TV). Do not repeat prior 96/16 sparse-seed trials or their finite success-rate claim. P000 and ACTIVE worldview read; retain joint observations and exact coefficient provenance. Current method and portable protocol read; this is a distinct conditional law for *uniform input* external algebra, not the sparse-seed baseline, native space or actual blind factor extraction. Factor parameters are public synthetic calibration only.

Question: Can divisor observers retain the exact one- and two-point uniform null despite power pushforward being very far from uniform? Yes, under explicit rank conditions. This is not a new factoring algorithm.

## 1. Uniform ideal and exact observer residual formula

Let N=pq, p,q distinct primes, gcd(N,R)=1, A=(Z/NZ)[x]/(x^R-1), F uniform on A, Y=F^N. Fix ell in {p,q}, k=N/ell. All definitions below are over F_ell. For d|R let s(d)=ord_d(ell), s(1)=1, and call d good iff gcd(k,ell^s(d)-1)=1. The irreducible field factors of Phi_d all have degree s(d), so each good d contributes its entire cyclotomic quotient to a direct-product ideal G; the complement is H. Uniform input CRT coordinates are independent. In each good field the Nth power is a permutation, hence Y_G is exactly uniform on G, independent of the possibly nonuniform Y_H. Write Y=Y_G+Y_H under the CRT embedding.

For any linear observation map T:A_ell -> F_ell^m, put V=T(G), t=dim V. Conditional on Y_H, T(Y) is uniform on the affine coset T(Y_H)+V. In particular for any fixed z,
P(T(Y)=z)=ell^{-t} P(z-T(Y_H) in V).
Proof: T|G is a surjective linear map to V with equal fibres of size ell^(dim G-t). Average its conditional uniform distribution over H. Therefore full rank on G gives exact joint uniformity even if Y is not uniform on the ring. For T(Y)=0 the remaining uncertainty is exactly the residual class of T(Y_H) in F_ell^m/V; the bad-component data cannot simply be deleted unless the declared observer has zero cokernel or the residual class is otherwise retained. This is a typed residual-faithful quotient statement.

## 2. Explicit divisor-row rank criterion

For every r|R and 0<=j<r define the frozen row D_(r,j)(Y)=sum_{i==j mod r}Y_i and normalized row E_(r,j)=r D_(r,j), which has the same zero flag since ell does not divide R. Let
L_ell(r)=lcm {d|r : d good}.
Assume d=1 is good (k does not divide ell-1). Then every E row restricts nontrivially to G: on the x=1 component, its coefficient equals 1. Thus its value is exactly uniform over F_ell. This includes every fine coefficient, and does not require the power map on the ring to be bijective.

The restrictions of E_(r,j), E_(s,h) to G coincide iff
L_ell(r)=L_ell(s) and j=h modulo L_ell(r).
Proof: over a splitting field for x^R-1, Fourier inversion on the r-cycle gives E_(r,j)=sum_{zeta^r=1}Y(zeta) zeta^{-j}. On the full Phi_d component this is zero if d does not divide r; otherwise it is the trace pairing with zeta^{-j}, nondegenerate because the quotient is finite separable. For two rows to agree, the sets of active good d must agree, and on each such d the multiplier must agree at primitive d-th roots, equivalent to d|(j-h). Equality of sets is equivalent to equality of L: every good divisor of r divides L, and conversely every good divisor of L divides r. The least common multiple collects precisely all congruence conditions. Since both normalized restrictions equal 1 on the same x=1 unit vector, proportionality implies equality. Therefore two distinct signatures (L,j mod L) give rank 2, hence independent uniform row values. Same signature gives rank 1 and
P(E_i=E_j=0)=ell^{-1}P(E_i=E_j),
by the exact residual formula; their difference depends only on Y_H. This equality does not assert that same-signature rows must be dependent; it locates the only pairs not certified by the uniform ideal.

If L_ell(r)=r for all r|R then all distinct divisor rows are pairwise independent under the actual uniform-input power distribution. The stronger condition that every d is good is unnecessary.

## 3. Exact null first moment and a scale obstruction even with large TV

Assume neither p|q-1 nor q|p-1, so d=1 is good in both characteristics. Since CRT inputs are independent, each divisor-row gcd witness indicator is XOR of two independent zero flags, with probability
t=1/p+1/q-2/(pq).
Thus for M=sigma(R) divisor rows the exact mean witness count is M t, and P(at least one)<=min(1,M t), even for a nonuniform power pushforward. If p<=q and success >=epsilon, then R(1+log R)>=epsilon p/2, using sigma(R)/R=sum_{d|R}1/d<=1+log R. Hence R=Omega(p/log p) on this uniform-input subfamily (not sparse seed and not a bound on arbitrary observers). This upgrades the previous bound restricted to the uniform-output model. If p|q-1, the good trivial-component assumption fails in characteristic q; do not extrapolate this result to that case.

If both fields satisfy L_ell(r)=r for all r|R, the divisor-row witness indicators are pairwise independent. Then E[S^2]=Mt+M(M-1)t^2, P(S>0)>=Mt/(1+(M-1)t), by Cauchy-Schwarz. More generally the joint zero law for pairs follows from §2. If A_i,B_i denote characteristic p,q zero indicators with a=1/p,b=1/q, and c_A,c_B their within-characteristic pair covariances, independent CRT components give the exact identity
Cov(A_i XOR B_i,A_j XOR B_j)=(1-2b)^2 c_A+(1-2a)^2 c_B+4 c_A c_B.
Proof: expand I_i=A_i+B_i-2A_iB_i, use independence of the two pairs and E[A_i A_j]=a^2+c_A, E[B_i B_j]=b^2+c_B, subtract (a+b-2ab)^2. Each c is zero on distinct signatures; for equal signatures it is ell^{-1}P(E_i=E_j)-ell^{-2}. Thus the old uniform-output second-moment calculation can be replaced by exact signature-class residual covariances, without claiming higher independence.

## 4. Explicit nonuniform example with all divisor-pair independence

Take p=5,q=7,R=93=3*31. Characteristic 5 orders at d=1,3,31,93 are 1,2,3,6. The good divisors are 1,3,31; d=93 is bad (7 divides 5^6-1). Nonetheless their lcm is 93, and L_5(r)=r for every divisor. In characteristic 7 the orders are 1,1,15,15; all d are good, since 5 does not divide 7^15-1. Thus all M=128 divisor rows have pairwise independent uniform values in both fields, although in characteristic 5 the bad part consists of ten F_(5^6) field factors, each with 2233 supported outputs out of 15625. By the prior exact TV theorem,
TV(Law(Y),U)=1-(2233/15625)^10 > 1-10^{-8}.
This is a proof, not enumeration of 35^93 seeds. The exact gcd-witness mean is 256/7 and the probability of at least one witness is at least 256/261. Near-maximal full-state TV is therefore not evidence of a bias in these specified one- and two-point observations. Conversely good-component rank, not TV alone, determines guaranteed null calibration.

## 5. Exact finite verification

The checker independently enumerates all characteristic seed coefficient vectors in each indicated small case, computes the actual Nth power by cyclic modular multiplication, and directly counts normalized row zero flags and simultaneous zeros. Every arithmetic operation is exact integer Number arithmetic within safe bounds (p<=7, R<=7, at most 78125 seeds per case; counts multiplied by p^2 remain <4e6); the large-example TV inequality is BigInt exact. Cases with d=1 not good are explicitly excluded from the marginal theorem. The direct verification covers 12 characteristic/width cases, 81,626 field seeds, 62 marginal assertions, 124 distinct-signature pair assertions, 28 same-signature conditional identities. In the nonuniform (ell,k,R)=(5,3,7) case all 28 pairs are actually nonindependent, illustrating why the residual cannot be discarded. No prior sparse experiments or native BRC execution claimed. The R=93 example is symbolic with exact order and TV checks, not brute-force enumeration.

```javascript
function verify(){
const divs=R=>Array.from({length:R},(_,i)=>i+1).filter(d=>R%d===0);const gcd=(a,b)=>b?gcd(b,a%b):a;const lcm=(a,b)=>a/gcd(a,b)*b;function ord(p,d){if(d===1)return 1;let a=p%d,s=1;while(a!==1){a=a*p%d;s++;if(s>d)throw Error("order")}return s}function good(p,q,d){let t=1;for(let i=0;i<ord(p,d);i++)t=t*p%q;return t!==1}function L(p,q,r){return divs(r).filter(d=>good(p,q,d)).reduce(lcm,1)}function mul(a,b,p){const R=a.length,c=Array(R).fill(0);for(let i=0;i<R;i++)for(let j=0;j<R;j++)c[(i+j)%R]=(c[(i+j)%R]+a[i]*b[j])%p;return c}function pow(a,n,p){let b=a,c=Array(a.length).fill(0);c[0]=1;while(n){if(n%2)c=mul(c,b,p);n=Math.floor(n/2);if(n)b=mul(b,b,p)}return c}
function check(p,q,R){if(!good(p,q,1))return null;const rows=divs(R).flatMap(r=>Array.from({length:r},(_,j)=>({r,j,L:L(p,q,r),sig:`${L(p,q,r)}:${j%L(p,q,r)}`})));const n=p**R;if(!Number.isSafeInteger(n)||n>100000)throw Error("size");let count=Array(rows.length).fill(0),pairs=Array.from({length:rows.length},()=>Array(rows.length).fill(0)),eq=Array.from({length:rows.length},()=>Array(rows.length).fill(0));for(let seed=0;seed<n;seed++){let a=[],t=seed;for(let i=0;i<R;i++){a.push(t%p);t=Math.floor(t/p)}const c=pow(a,p*q,p);const v=rows.map(({r,j})=>{let s=0;for(let k=j;k<R;k+=r)s+=c[k];return r*s%p});for(let i=0;i<v.length;i++){if(v[i]===0)count[i]++;for(let j=i+1;j<v.length;j++){if(v[i]===0&&v[j]===0)pairs[i][j]++;if(rows[i].sig===rows[j].sig&&v[i]===v[j])eq[i][j]++;}}}let independent=0,same=0,dependent=0;for(let i=0;i<rows.length;i++){if(count[i]*p!==n)throw Error("marginal");for(let j=i+1;j<rows.length;j++){if(rows[i].sig!==rows[j].sig){if(pairs[i][j]*p*p!==n)throw Error("pair independent");independent++}else{if(pairs[i][j]*p!==eq[i][j])throw Error("same signature");same++;if(pairs[i][j]*p*p!==n)dependent++}}}return {p,q,R,n,rows:rows.length,good:divs(R).filter(d=>good(p,q,d)),independent,same,dependent}}
const cases=[[3,5,2],[5,3,2],[3,7,2],[3,5,4],[5,3,4],[3,5,7],[5,3,7],[2,7,3],[2,5,3],[5,2,3],[5,7,3],[7,5,3],[3,7,4]];const results=cases.map(a=>check(...a)).filter(Boolean);const ex=[5,7].map((p,i)=>{let q=i?5:7,R=93;let d=divs(R);return {p,q,R,good:d.filter(t=>good(p,q,t)),orders:d.map(t=>[t,ord(p,t),L(p,q,t)]),sigma:d.reduce((a,b)=>a+b,0),allPairs:d.every(t=>L(p,q,t)===t)}});if(!ex.every(x=>x.allPairs)||ex[0].good.join()!=="1,3,31")throw Error("example");if(2233n**10n*100000000n>=15625n**10n)throw Error("TV bound");return {results,ex,total:results.reduce((s,x)=>s+x.n,0),marginals:results.reduce((s,x)=>s+x.rows,0),independent:results.reduce((s,x)=>s+x.independent,0),same:results.reduce((s,x)=>s+x.same,0),dependent:results.reduce((s,x)=>s+x.dependent,0)}}
return verify();
```

```json
{
  "results": [
    {
      "p": 3,
      "q": 5,
      "R": 2,
      "n": 9,
      "rows": 3,
      "good": [
        1,
        2
      ],
      "independent": 3,
      "same": 0,
      "dependent": 0
    },
    {
      "p": 5,
      "q": 3,
      "R": 2,
      "n": 25,
      "rows": 3,
      "good": [
        1,
        2
      ],
      "independent": 3,
      "same": 0,
      "dependent": 0
    },
    {
      "p": 3,
      "q": 7,
      "R": 2,
      "n": 9,
      "rows": 3,
      "good": [
        1,
        2
      ],
      "independent": 3,
      "same": 0,
      "dependent": 0
    },
    {
      "p": 3,
      "q": 5,
      "R": 4,
      "n": 81,
      "rows": 7,
      "good": [
        1,
        2,
        4
      ],
      "independent": 21,
      "same": 0,
      "dependent": 0
    },
    {
      "p": 5,
      "q": 3,
      "R": 4,
      "n": 625,
      "rows": 7,
      "good": [
        1,
        2,
        4
      ],
      "independent": 21,
      "same": 0,
      "dependent": 0
    },
    {
      "p": 3,
      "q": 5,
      "R": 7,
      "n": 2187,
      "rows": 8,
      "good": [
        1,
        7
      ],
      "independent": 28,
      "same": 0,
      "dependent": 0
    },
    {
      "p": 5,
      "q": 3,
      "R": 7,
      "n": 78125,
      "rows": 8,
      "good": [
        1
      ],
      "independent": 0,
      "same": 28,
      "dependent": 28
    },
    {
      "p": 2,
      "q": 7,
      "R": 3,
      "n": 8,
      "rows": 4,
      "good": [
        1,
        3
      ],
      "independent": 6,
      "same": 0,
      "dependent": 0
    },
    {
      "p": 2,
      "q": 5,
      "R": 3,
      "n": 8,
      "rows": 4,
      "good": [
        1,
        3
      ],
      "independent": 6,
      "same": 0,
      "dependent": 0
    },
    {
      "p": 5,
      "q": 7,
      "R": 3,
      "n": 125,
      "rows": 4,
      "good": [
        1,
        3
      ],
      "independent": 6,
      "same": 0,
      "dependent": 0
    },
    {
      "p": 7,
      "q": 5,
      "R": 3,
      "n": 343,
      "rows": 4,
      "good": [
        1,
        3
      ],
      "independent": 6,
      "same": 0,
      "dependent": 0
    },
    {
      "p": 3,
      "q": 7,
      "R": 4,
      "n": 81,
      "rows": 7,
      "good": [
        1,
        2,
        4
      ],
      "independent": 21,
      "same": 0,
      "dependent": 0
    }
  ],
  "ex": [
    {
      "p": 5,
      "q": 7,
      "R": 93,
      "good": [
        1,
        3,
        31
      ],
      "orders": [
        [
          1,
          1,
          1
        ],
        [
          3,
          2,
          3
        ],
        [
          31,
          3,
          31
        ],
        [
          93,
          6,
          93
        ]
      ],
      "sigma": 128,
      "allPairs": true
    },
    {
      "p": 7,
      "q": 5,
      "R": 93,
      "good": [
        1,
        3,
        31,
        93
      ],
      "orders": [
        [
          1,
          1,
          1
        ],
        [
          3,
          1,
          3
        ],
        [
          31,
          15,
          31
        ],
        [
          93,
          15,
          93
        ]
      ],
      "sigma": 128,
      "allPairs": true
    }
  ],
  "total": 81626,
  "marginals": 62,
  "independent": 124,
  "same": 28,
  "dependent": 28
}
```

## 6. Next

When next allocated, apply the rank/cokernel formula to the actual frozen sparse-seed law by identifying which (if any) good-ideal linear images retain conditional uniformity; alternatively use predeclared matched observer budgets and independent sparse-seed tests. Do not infer sparse-input uniformity from this result. Retain previous 96/16 trial evidence and do not repeat it without new purpose. Full scale-law reproduction, bit-cost comparison, Activity association and independent mathematical review remain open. No claim/Result or taskbook return was written. Source note preserves exact conditional result and verification only.
