# HXPI: uniform boundary prime-norm upper bound, exact local wheel and original label valuation fibers

Date 2026-12-02. Actual author: ChatGPT portable TASK_RESEARCH worker 6aca19ad73b48191855f3936035e18f4; platform run 02992226-2e08-8323-b327-bd4ec675bd8b. Native Researcher-ID and Activity association unconfirmed. AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_FINITE_CHECK / NOT_REVIEWED. Mother OBJ-NOLLM-STRICT-HEX-PRIME-PI-20260916. Independent new derivation and exact finite checks, not a formal Task claim, Result, Review, native BRC experiment or mathematical promotion.

## Exact sources and scope

Prior author EM-DIRECT-C6C82 and previous portable author d411c88c retained. Use frozen publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/HXPI-20260916-01/TP2-8567245828F9BE60CCA8.json (blob bc4e34cb7ca41db5e8058437ed268dbca2d6f7a3), taskbook same commit research_tasks/HXPI-20260916-01.md (blob 2d49f3c0b6ab13ef27bdf7dd23e3fc760458aba5). Scientific inputs remain 12cb71806b655935d1c51861fa35d13a01c8ed2e:research_notes/nollm_strict_hex_prime_pi_20260916.md (blob 7a2c6bcf69b523adee4944eb40b5c21bc2312819), experiments/nollm_hex_prime_pi_20260916/CHECKPOINT.json (d853c6b84fc76ea6df9baabb72e4827333a454e7), same directory verify.py (f237ffd1940028996c1c62ece04d8cdd8bc26f11; original label decode explicitly here), experiments/nollm_elegant_selection_20260916/verify.py (092c7be0fcf1b7fc3bd07e341d5f3cfda0e38c47). Read these sources. Reuse the highest allocated prior portable frontier 18a0f44ab9ce381afb97fe2ee50d476a8c103d82:research_notes/portable_direct/HXPI_BOUNDARY_VALUATION_AND_NORM_MULTIPLICITY_20261202_d411c88c.md (ba5775f8316314bc3417d3613be4529564e53cb0). Behavioral rule docs/PORTABLE_RESEARCH_PROTOCOL.md blob 15c4b2a909baa5042adf95818751a99a4dca84bc. P000 current bcc2590d3168a28f72e8b9f0f9b1f76faadcd488 and ACTIVE worldview retained; use declared external A2 carrier and classical integer arithmetic, not a native plane or complete X6. All original labels, ports, capacity and composite/background records retained; norm sieve is a typed observation, not a state deletion. No original native runtime run.

Prior theorem: m=4^t=2^k (k even), h(q,r)=max(|2q+r|,|q+2r|,|q-r|), Q=q^2+qr+r^2. Boundary h=m has m-1 identities modulo m, two ports each. Distinct norm fibers Q_u=(m/2)^2+3u^2, 0<=u<=floor(m/6), multiplicity 3 for u=0 and 6 otherwise. For u>0, gcd=2^v2(u); u=0 has gcd=m/2. Use exact fibers and retain full original label n in [0,m^2). Capacity K=m^2-m+1 is separate.

## 1. Exact split-prime congruence and prime-power counts

In any nonempty reduced primitive layer write l=k-j>=3 (j=v2(gcd)), A=2^(l-1), 1<=u<=floor(A/3), u odd, F_A(u)=A^2+3u^2. Here u denotes the scaled positive face parameter, not its original value 2^j u. The l=1 reduced norm is 1, l=2 has no primitive fiber. Odd l in this section are reduced layers, not an extension of the original strict transversal claim to odd k. Index u=2i+1, 0<=i<L=ceil(floor(A/3)/2).

F_A(u) is 7 mod 12 and no primes p=2,3 or p=2 mod 3 divide it. For p=1 mod 3 there are exactly two roots of 3c^2=-1 mod p: take a nontrivial cubic unit w with w^2+w+1=0, then c=(2w+1)/3, and -c. The derivative 6c is nonzero mod p, so each root has a unique lift mod p^e for every e>=1: if c_e is a root mod p^e, choose the unique t mod p with (3c_e^2+1)/p^e+6c_e t=0 mod p and set c_(e+1)=c_e+p^e t. A is a unit. Thus p^e divides F_A(2i+1) exactly on two classes i=(+-A c_e-1)/2 mod p^e. All inverses are modular; no rounding. For any positive d composed entirely of split primes, CRT supplies exactly rho(d)=2^omega(d) classes modulo d, regardless of the prime exponents and A. For d=1 use the single class 0. Other d containing a nonsplit prime have no classes. For a class r in [0,d), its count is max(0,1+floor((L-1-r)/d)). Consequently A_d=#indices with d|F=L rho(d)/d + R_d, |R_d|<=rho(d). The same count applied to powers p^e and p^(e+1), then differenced, gives exact valuation frequencies. Joint valuation constraints and exclusions follow by CRT and inclusion-exclusion, not by assuming statistical independence.

For a finite split-prime wheel P, survivor count S_P=L prod_{p in P}(1-2/p)+R, |R|<=3^|P|-1, since the nonempty squarefree terms have errors bounded by 2^omega(d). This error is uniform in the scale A and the residues' translation. A wheel with P={7,13,19,31} has exact density 27115/53599 (about 0.506); the finite count uses the floors, not just the density. No inference about the distribution of the original label n follows from these norm congruences.

## 2. New quantitative all-scale bound on prime norms

The number of distinct prime norms in the primitive layer is O(L/log L)=O(A/log A), with an absolute constant, uniformly for the dyadic scales l>=3 (interpret small L separately). Therefore actual prime-norm boundary identity count is O(m/log m), and the same upper bound holds for boundary identities whose reduced norm is prime across all gcd layers. No prime asymptotic, positive lower bound or prime-producing guarantee is asserted. Below is a self-contained elementary Selberg-weight derivation for this specific congruence system; it uses no prime-distribution hypothesis.

Let z>=1 and D_z consist of squarefree d<=z with all prime factors split (includes 1). For d in D_z put g(d)=rho(d)/d, h(d)=prod_{p|d}(1-g(p))/g(p)=prod(p-2)/2, h(1)=1. For real weights lambda_d supported on D_z with lambda_1=1, the indicator that F is coprime to all split primes <=z is bounded by (sum_{d|F}lambda_d)^2: on a survivor the square is 1 and otherwise it is nonnegative. Summing, using the exact interval counts above, gives main term L Q(lambda), Q(lambda)=sum_{d,e}lambda_d lambda_e g(lcm(d,e)), with an error bounded by sum_{d,e}|lambda_d lambda_e|rho(lcm(d,e)).

By multiplicativity, g(lcm(d,e))=g(d)g(e)/g(gcd(d,e)), and 1/g(r)=sum_{b|r}h(b). Hence Q=sum_{b in D_z} h(b)y_b^2, y_b=sum_{d in D_z:b|d}lambda_d g(d). Finite divisibility inversion gives lambda_1=sum_b mu(b)y_b=1. Let G(z)=sum_{b in D_z}1/h(b). Set y_b=mu(b)/(h(b)G(z)); then lambda_d g(d)=sum_{b:d|b}mu(b/d)y_b. This realizes the constraint and exactly Q=1/G(z). Moreover
|lambda_d| <= [g(d)h(d)]^(-1) = prod_{p|d}p/(p-2) <= 2^omega(d).
Indeed inversion equals mu(d)/(h(d)G(z)) times sum_{r<=z/d, (r,d)=1, r in D_z}1/h(r) before division by g(d), and that sum is at most G(z). The error is thus <=(sum_{d in D_z}4^omega(d))^2 <=(sum_{1<=d<=z}d)^2=O(z^4), since each split prime is >=7. This is intentionally a crude but sufficient all-input bound. Every prime F exceeds z when A^2>z, so its index is a survivor.

For completeness prove G(z)>>log z without invoking a prime number theorem in arithmetic progressions. Define a(d)=2^omega(d) on squarefree split d, zero otherwise. Then G(z)>=sum_{d<=z} a(d)/d. Write chi modulo 3 with values 0,1,-1. For real s>1 the Euler product for sum a(n)n^(-s) equals zeta(s)L(s,chi)H(s), where H has local factors 1-x at p=3, (1+2x)(1-x)^2=1-3x^2+2x^3 at split p, and 1-x^2 at inert p, x=p^(-s). The product defining H converges absolutely as a Dirichlet series for every real sigma>1/2 (except the single finite p=3 factor, which causes no issue). Let H coefficients be h_n (distinct from h(d) above). All factors at s=1 are positive and their deviations from 1 at p!=3 have absolutely summable magnitudes; H(1)>0.

Let B(x)=sum_{n<=x}(1*chi)(n). Bounded partial sums of chi and the hyperbola decomposition at floor(sqrt(x)) give B(x)=x L(1,chi)+O(sqrt(x)): the short chi-weighted harmonic sum differs from L(1,chi) by O(1/sqrt(x)), and each remaining partial chi sum is bounded. Also L(1,chi)=sum_{j>=0}(1/(3j+1)-1/(3j+2))>0. Convolving B with h_n gives, for fixed 1/2<sigma<1,
sum_{n<=x}a(n)=L(1,chi)H(1)x+O_sigma(x^sigma).
Indeed the omitted tail of sum h_n/n, after multiplying by x, is bounded by x^sigma sum |h_n|/n^sigma, and the hyperbola error sqrt(x)sum_{n<=x}|h_n|/sqrt(n) has the same bound. Partial summation gives sum_{n<=z}a(n)/n=C log z+O(1), C=L(1,chi)H(1)>0. Thus G(z)>>log z. Combining the constructed weights with interval counts yields S<=L/G(z)+O(z^4). Taking z=L^(1/8) (integer floor, for large L) makes the error O(sqrt L); A^2>z holds. This proves O(L/log L) uniformly. A=2^(l-1) and L comparable to A for large l. For actual boundary m=2^k, only j=0 can give prime Q, so multiplying by 6 gives O(m/log m). For reduced prime norms across all layers sum O(2^l/l), l=3..k; split at k/2 to bound the sum by O(2^k/k), with each norm fiber multiplied by 6. This uses no assertion of an asymptotic prime density. In particular the prime-norm proportion among the m-1 boundary identities tends to zero.

## 3. Exact label valuation fibers: retained residual, not merely norm

Use the actual frozen decode in verify.py, not a substitute lexicographic label. If a=q mod 2 and b=r mod 2 with a,b in {0,1}, the least base-four digit is a+2b, and the remaining state is W^(-1)((q-a)/2,(r-b)/2), W(q,r)=(-r,q+r). If q,r share exactly 2^j then the first j digits are zero; dividing those powers and applying W^(-j) gives a nonzero pair modulo 2. Consequently v2(n)=2j or 2j+1, with j=v2(gcd(q,r)) and v2(Q)=2j. This uses n>0: boundary coordinates satisfy |q|,|r|<=2m/3<m and cannot both be 0 mod m. Decode is injective on periodic residues: recovering the lowest digit recovers parity and W is unimodular, so induction recovers the complete residue mod 2^k. In each positive-u norm fiber the two sign families u and -u each traverse six rotations. Opposite ports pair within each family, so each gives three identities, one in each nonzero reduced parity type: W mod 2 permutes the three types cyclically, W^3=-I. The two sign families are disjoint in identity (a pair lies on opposite faces of a single normal, and no two different sites on the same face are congruent mod m). Thus the six identities have precisely two instances of each first nonzero digit 1,2,3; four have v2(n)=2j, two have v2(n)=2j+1. For u=0 the two sign families coincide and there are three identities; j=k-1, n in {4^(k-1),2*4^(k-1),3*4^(k-1)}. Equivalently if N_j is the prior gcd-layer identity count, label valuation counts are exactly (2/3)N_j at 2j and (1/3)N_j at 2j+1. This recovers the frozen odd-label count (m-4)/3 and proves the entire joint valuation distribution. At j=0 every prime-norm fiber has two even and four odd labels, and n=2 is not a boundary label (its representative (0,1) has h=2<m, with the strict transversal and periodic identity), so at most four prime original labels per prime-norm fiber. The actual primality pattern of the odd labels is not determined by Q or gcd.

Concrete exact witness: m=16, u=1, Q=67, gcd=1, original label fiber {59,73,90,126,181,195}. Prime labels are 59,73,181, composite labels 90,126,195. Thus even joint (Q,gcd) is insufficient for original-label primality; any observation quotient claiming to preserve it needs extra label information. At m=64,u=1,Q=1027=13*79 (composite), the label 3067 is prime, providing the other separation. Original capacity K has its own cyclotomic factor restrictions from the frozen note. Prime-norm primality, primitive coordinates, original label primality, and capacity are not interchanged.

## 4. Exact author calculation

Standard integer JS arithmetic; all integer quantities/products used in the verification are below 2^53 (largest scale A=524288, norm <606000^2, modular products < several times 10^12; prime-power loop retains c,d <=100000 on checked iterations and lifting multiplication remains below 2^53). Sieve of Eratosthenes to 606000 gives complete prime list. For every split prime p below the square-root bound, generate a nontrivial cubic unit by modular exponentiation and check 3c^2=-1 mod p. Mark each arithmetic progression in i; each marked composite has an actual divisor, and any composite must have a prime divisor <=sqrt(max F) in a split residue class. Do not mark F=p (prime exception). Thus finite sieve gives complete primality classification in this interval. Independently trial-divide all F at l<=16 and deterministic samples at l>16; separately trial-divide all original labels and norms in even k<=16. Trial divisions reuse the complete prime list but do not reuse the modular marking logic. The CRT and lifted prime-power counts are cross-checked by direct full interval scans. Wheel counts include all four named primes, including when a value equals a wheel prime. Original labels from the frozen decoder, not capacity labels. All results below from executed JS; the analytic bound above does not depend on finite verification. No floating geometry or native runtime claim.

```json
{
  "limit": 606000,
  "primeCount": 49553,
  "splitRoots": 24744,
  "rows": [
    {
      "l": 3,
      "A": 4,
      "L": 1,
      "prime": 1,
      "composite": 0,
      "wheelSurvivors": 0
    },
    {
      "l": 4,
      "A": 8,
      "L": 1,
      "prime": 1,
      "composite": 0,
      "wheelSurvivors": 1
    },
    {
      "l": 5,
      "A": 16,
      "L": 3,
      "prime": 2,
      "composite": 1,
      "wheelSurvivors": 2
    },
    {
      "l": 6,
      "A": 32,
      "L": 5,
      "prime": 2,
      "composite": 3,
      "wheelSurvivors": 2
    },
    {
      "l": 7,
      "A": 64,
      "L": 11,
      "prime": 6,
      "composite": 5,
      "wheelSurvivors": 7
    },
    {
      "l": 8,
      "A": 128,
      "L": 21,
      "prime": 7,
      "composite": 14,
      "wheelSurvivors": 10
    },
    {
      "l": 9,
      "A": 256,
      "L": 43,
      "prime": 12,
      "composite": 31,
      "wheelSurvivors": 21
    },
    {
      "l": 10,
      "A": 512,
      "L": 85,
      "prime": 21,
      "composite": 64,
      "wheelSurvivors": 41
    },
    {
      "l": 11,
      "A": 1024,
      "L": 171,
      "prime": 34,
      "composite": 137,
      "wheelSurvivors": 86
    },
    {
      "l": 12,
      "A": 2048,
      "L": 341,
      "prime": 74,
      "composite": 267,
      "wheelSurvivors": 174
    },
    {
      "l": 13,
      "A": 4096,
      "L": 683,
      "prime": 148,
      "composite": 535,
      "wheelSurvivors": 347
    },
    {
      "l": 14,
      "A": 8192,
      "L": 1365,
      "prime": 257,
      "composite": 1108,
      "wheelSurvivors": 692
    },
    {
      "l": 15,
      "A": 16384,
      "L": 2731,
      "prime": 460,
      "composite": 2271,
      "wheelSurvivors": 1379
    },
    {
      "l": 16,
      "A": 32768,
      "L": 5461,
      "prime": 885,
      "composite": 4576,
      "wheelSurvivors": 2765
    },
    {
      "l": 17,
      "A": 65536,
      "L": 10923,
      "prime": 1668,
      "composite": 9255,
      "wheelSurvivors": 5529
    },
    {
      "l": 18,
      "A": 131072,
      "L": 21845,
      "prime": 3085,
      "composite": 18760,
      "wheelSurvivors": 11048
    },
    {
      "l": 19,
      "A": 262144,
      "L": 43691,
      "prime": 5844,
      "composite": 37847,
      "wheelSurvivors": 22105
    },
    {
      "l": 20,
      "A": 524288,
      "L": 87381,
      "prime": 11055,
      "composite": 76326,
      "wheelSurvivors": 44200
    }
  ],
  "total": 174762,
  "rootChecks": 317752,
  "witnessChecks": 151200,
  "trialChecks": 11186,
  "localChecks": 270,
  "crtChecks": 288,
  "labels": [
    {
      "k": 2,
      "m": 4,
      "primeLabel": 0,
      "primeNormIds": 0,
      "jointPrime": 0,
      "mixedFibers": 0,
      "valuation": [
        0,
        0,
        2,
        1
      ]
    },
    {
      "k": 4,
      "m": 16,
      "primeLabel": 3,
      "primeNormIds": 6,
      "jointPrime": 3,
      "mixedFibers": 1,
      "valuation": [
        4,
        2,
        4,
        2,
        0,
        0,
        2,
        1
      ]
    },
    {
      "k": 6,
      "m": 64,
      "primeLabel": 5,
      "primeNormIds": 12,
      "jointPrime": 3,
      "mixedFibers": 4,
      "valuation": [
        20,
        10,
        12,
        6,
        4,
        2,
        4,
        2,
        0,
        0,
        2,
        1
      ]
    },
    {
      "k": 8,
      "m": 256,
      "primeLabel": 14,
      "primeNormIds": 42,
      "jointPrime": 6,
      "mixedFibers": 13,
      "valuation": [
        84,
        42,
        44,
        22,
        20,
        10,
        12,
        6,
        4,
        2,
        4,
        2,
        0,
        0,
        2,
        1
      ]
    },
    {
      "k": 10,
      "m": 1024,
      "primeLabel": 66,
      "primeNormIds": 126,
      "jointPrime": 18,
      "mixedFibers": 50,
      "valuation": [
        340,
        170,
        172,
        86,
        84,
        42,
        44,
        22,
        20,
        10,
        12,
        6,
        4,
        2,
        4,
        2,
        0,
        0,
        2,
        1
      ]
    },
    {
      "k": 12,
      "m": 4096,
      "primeLabel": 206,
      "primeNormIds": 444,
      "jointPrime": 53,
      "mixedFibers": 168,
      "valuation": [
        1364,
        682,
        684,
        342,
        340,
        170,
        172,
        86,
        84,
        42,
        44,
        22,
        20,
        10,
        12,
        6,
        4,
        2,
        4,
        2,
        0,
        0,
        2,
        1
      ]
    },
    {
      "k": 14,
      "m": 16384,
      "primeLabel": 406,
      "primeNormIds": 1542,
      "jointPrime": 96,
      "mixedFibers": 374,
      "valuation": [
        5460,
        2730,
        2732,
        1366,
        1364,
        682,
        684,
        342,
        340,
        170,
        172,
        86,
        84,
        42,
        44,
        22,
        20,
        10,
        12,
        6,
        4,
        2,
        4,
        2,
        0,
        0,
        2,
        1
      ]
    },
    {
      "k": 16,
      "m": 65536,
      "primeLabel": 2427,
      "primeNormIds": 5310,
      "jointPrime": 443,
      "mixedFibers": 2097,
      "valuation": [
        21844,
        10922,
        10924,
        5462,
        5460,
        2730,
        2732,
        1366,
        1364,
        682,
        684,
        342,
        340,
        170,
        172,
        86,
        84,
        42,
        44,
        22,
        20,
        10,
        12,
        6,
        4,
        2,
        4,
        2,
        0,
        0,
        2,
        1
      ]
    }
  ],
  "labelChecks": 87372,
  "mixed": 2707,
  "examples": [
    {
      "m": 16,
      "u": 1,
      "Q": 67,
      "primeQ": true,
      "labels": [
        [
          59,
          true
        ],
        [
          73,
          true
        ],
        [
          90,
          false
        ],
        [
          126,
          false
        ],
        [
          181,
          true
        ],
        [
          195,
          false
        ]
      ]
    },
    {
      "m": 64,
      "u": 1,
      "Q": 1027,
      "primeQ": false,
      "labels": [
        [
          986,
          false
        ],
        [
          1022,
          false
        ],
        [
          1027,
          false
        ],
        [
          2037,
          false
        ],
        [
          2057,
          false
        ],
        [
          3067,
          true
        ]
      ]
    },
    {
      "m": 64,
      "u": 3,
      "Q": 1051,
      "primeQ": true,
      "labels": [
        [
          974,
          false
        ],
        [
          1171,
          true
        ],
        [
          2025,
          false
        ],
        [
          2069,
          true
        ],
        [
          2923,
          false
        ],
        [
          3114,
          false
        ]
      ]
    },
    {
      "m": 64,
      "u": 7,
      "Q": 1171,
      "primeQ": true,
      "labels": [
        [
          1219,
          false
        ],
        [
          1406,
          false
        ],
        [
          1461,
          false
        ],
        [
          2633,
          true
        ],
        [
          2875,
          false
        ],
        [
          3162,
          false
        ]
      ]
    },
    {
      "m": 64,
      "u": 9,
      "Q": 1267,
      "primeQ": false,
      "labels": [
        [
          1339,
          false
        ],
        [
          1353,
          false
        ],
        [
          1370,
          false
        ],
        [
          2741,
          true
        ],
        [
          2755,
          false
        ],
        [
          3198,
          false
        ]
      ]
    }
  ]
}
```

Exact reproducible code, evaluate the parenthesized function then call it:
```javascript
function(){
 const mod=(x,p)=>(x%p+p)%p, pow=(a,n,p)=>{let r=1;while(n){if(n%2)r=r*a%p;a=a*a%p;n=Math.floor(n/2)}return r};
 const assert=(ok,s)=>{if(!ok)throw Error(s)};
 const limit=606000,flags=new Uint8Array(limit+1).fill(1);flags[0]=flags[1]=0;for(let p=2;p*p<=limit;p++)if(flags[p])for(let j=p*p;j<=limit;j+=p)flags[j]=0;
 const primes=[];for(let p=2;p<=limit;p++)if(flags[p])primes.push(p);
 const roots=new Map();for(const p of primes)if(p%3===1){let a=2,w=1;while(w===1){w=pow(a++,(p-1)/3,p)}const c=mod((2*w+1)*pow(3,p-2,p),p);assert(mod(3*c*c+1,p)===0&&c!==0,"root "+p);roots.set(p,c)}
 const decode=(q,r,k)=>{let n=0,base=1;for(let j=0;j<k;j++){const a=mod(q,2),b=mod(r,2);n+=(a+2*b)*base;base*=4;const u=(q-a)/2,v=(r-b)/2;[q,r]=[u+v,-u]}return n};
 const valuation=n=>{assert(n>0,"positive label");let j=0;while(n%2===0){n/=2;j++}return j};
 const trial=n=>{if(n<2)return false;for(const p of primes){if(p*p>n)return true;if(n%p===0)return n===p}throw Error("trial bound")};
 const count=(L,t,d)=>t<L?1+Math.floor((L-1-t)/d):0;
 const idx=(A,c,d)=>mod((mod(A*c,d)-1)*((d+1)/2),d);
 const wheelPrimes=[7,13,19,31];
 let total=0,rootChecks=0,trialChecks=0,witnessChecks=0,labelChecks=0,mixed=0,localChecks=0,crtChecks=0;
 const rows=[], examples=[];
 for(let l=3;l<=20;l++){
  const A=2**(l-1),M=Math.floor(A/3),L=Math.ceil(M/2),max=A*A+3*(2*L-1)**2,mark=new Uint32Array(L);
  assert(max<limit*limit,"bound");
  for(const p of primes){if(p*p>max)break;if(p%3!==1)continue;const c=roots.get(p),r=mod(A*c,p),inv2=(p+1)/2;
   for(const z of [r,p-r]){const start=mod((z-1)*inv2,p);for(let i=start;i<L;i+=p){const u=2*i+1,N=A*A+3*u*u;assert(N%p===0,"mark");rootChecks++;if(N!==p&&mark[i]===0)mark[i]=p}}
  }
  let pc=0,surv=0,composite=0;
  for(let i=0;i<L;i++){const u=2*i+1,N=A*A+3*u*u;assert(N%12===7,"norm");if(!mark[i])pc++;else{assert(N%mark[i]===0&&N>mark[i],"witness");witnessChecks++;composite++}if(wheelPrimes.every(p=>N%p!==0))surv++;if(l<=16||i%Math.max(1,Math.floor(L/64))===0||i===L-1){assert(trial(N)===!mark[i],"independent trial");trialChecks++}}
  for(const p of wheelPrimes){let c=roots.get(p),d=p;while(d<=100000){
    assert(mod(3*c*c+1,d)===0,"lift");const expected=count(L,idx(A,c,d),d)+count(L,idx(A,d-c,d),d);let observed=0;
    for(let i=0;i<L;i++){const u=2*i+1;if((A*A+3*u*u)%d===0)observed++}assert(expected===observed,"prime power count");localChecks++;
    const delta=mod(-((3*c*c+1)/d)*pow(mod(6*c,p),p-2,p),p);c+=d*delta;d*=p;
  }}
  let incl=0;
  for(let mask=0;mask<16;mask++){let d=1,ts=[0],sign=1;for(let j=0;j<4;j++)if(mask&(1<<j)){const p=wheelPrimes[j],c=roots.get(p),rs=[idx(A,c,p),idx(A,p-c,p)],inv=pow(d%p,p-2,p);ts=ts.flatMap(x=>rs.map(r=>x+d*mod((r-x)*inv,p)));d*=p;sign=-sign}
   const expected=ts.reduce((s,t)=>s+count(L,t,d),0);let observed=0;for(let i=0;i<L;i++){const u=2*i+1;if((A*A+3*u*u)%d===0)observed++}assert(expected===observed,"CRT count");crtChecks++;incl+=sign*expected;
  }assert(incl===surv,"wheel inclusion-exclusion");
  rows.push({l,A,L,prime:pc,composite,wheelSurvivors:surv});total+=L;
 }
 const labels=[];
 for(let k=2;k<=16;k+=2){const m=2**k,A=m/2,M=Math.floor(m/6),layer=new Array(2*k).fill(0);let primeN=0,primeQ=0,joint=0,mixedFibers=0;const seen=new Set();
  for(let u=0;u<=M;u++){const d=u===0?A:2**valuation(u),j=valuation(d),Q=A*A+3*u*u,pQ=trial(Q),ids=new Set();
   for(const v of new Set([u,-u])){let q=A-v,r=2*v;for(let t=0;t<6;t++){ids.add(decode(q,r,k));[q,r]=[-r,q+r]}}
   const expected=u===0?3:6;assert(ids.size===expected,"fiber size");let even=0,localPrime=0;
   for(const n of ids){assert(!seen.has(n),"distinct labels");seen.add(n);assert(n%(4**j)===0,"label divisor");const v=valuation(n);assert(v===2*j||v===2*j+1,"label valuation");layer[v]++;if(v===2*j+1)even++;const pn=trial(n);if(pn){primeN++;localPrime++}if(pQ)primeQ++;if(pn&&pQ)joint++;labelChecks++}
   assert(even===expected/3,"valuation multiplicity");if(localPrime>0&&localPrime<expected){mixedFibers++;if(examples.length<5)examples.push({m,u,Q,primeQ:pQ,labels:[...ids].sort((a,b)=>a-b).map(n=>[n,trial(n)])})}
  }assert(seen.size===m-1,"total boundary");labels.push({k,m,primeLabel:primeN,primeNormIds:primeQ,jointPrime:joint,mixedFibers,valuation:layer});mixed+=mixedFibers;
 }
 return {limit,primeCount:primes.length,splitRoots:roots.size,rows,total,rootChecks,witnessChecks,trialChecks,localChecks,crtChecks,labels,labelChecks,mixed,examples}
}
```

## 5. Next open question and control provenance

The main next scientific question is whether a matching lower bound or any asymptotic can be established for the sequence A=2^(l-1), u odd in [1,A/3]; the present proof is only an upper-bound sieve, with the parity barrier left open. The label-n distribution and correlation with norm primality also remain open; the mixed fibers show that a norm-only certificate cannot answer them. Existing frozen six-claim HXPI audit remains independently open, especially out-of-scope odd-k transversal and actual source-bound formal audit. No formal review or Task completion is claimed.

Control evidence: original owner-read request 02992226-owner-read returned SUCCEEDED, snapshot INV-7450956fefd6f9d35264e13e92d1c36b as of 2026-12-02T08:20:24.277019Z; 552 total, RUNNING filter empty; no live write authority. Selected prior scientific source d411c88c has its original author preserved; current lane last own 8c53f51c YIELDED, original owner read equal-share-8c53f51c-owner-inventory-bounded SUCCEEDED. No native protected mutation made here. Reserve commit 11570e7e8dfa1645fd9574d23d99143dbd4ce795 and start commit 69c826f53678d50be4e0c43991f40c29730dd517 both read back exactly. No other identity adopted. Native Activity association remains unconfirmed.
