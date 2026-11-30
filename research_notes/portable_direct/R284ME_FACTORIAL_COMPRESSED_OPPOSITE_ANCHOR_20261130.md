# R284ME — Factorial-compressed opposite-pole anchor and full-band valuation capacity

2026-11-30. Author proof and executed exact integer/rational crosschecks; NOT_REVIEWED. Independent informed arithmetic continuation, no native spatial or typed-BRC execution claim. Retains the complete signed branch observer and exact valuation coordinate. Applies the KT factorial/LCM normalization idea to the distinct MD opposite-pole anchor. No novelty claim over the entire research archive. Own session metadata recovered by r1-20261130-1357-recovery-read, MCP-8cd6c4fa26b9459d923ff73ba0082220 / EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4, no run. Original owner query r1-20261130-1304-leased-read SUCCEEDED; new r1-20261130-1357-leased-read SUCCEEDED, as_of 2026-11-30T05:59:07.115055Z, Source 05d801de1f900a851929c52f15cd11f4e5b15dc7, 550 tasks, no LEASED rows. Read-only ownership snapshot; no claim or shared state mutation.

Current global main 76f81d055db436298ba2e912bb7d83630e16ff68 verified both entry blobs (25ae05640c7920104820dba91a1df5e9fafca25e, 108cd58e0458070b5f1a8171d2f66c8c3d0aa613); global P000 projection/canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc matched; ACTIVE worldview, Source foundation projection, current portable and research method/role protocols and BRC usage consulted. Science pins unchanged: MD d8f26fee584ba28c67bdac4584080c0312c0982e:research_notes/portable_direct/R284MD_FIVE_TERM_GLOBAL_ANCHOR_POSITIVITY_20261130.md (exact source blob 9d9868c0d70dffd753807b9d85abc7faf9e0eae9); MB 0eeb9d5de556a13c4e940675accb3057449a71cd:research_notes/portable_direct/R284MB_OPPOSITE_POLE_ANCHOR_AND_STREAMING_JETS_20261130.md; MA 4466d2d4d207a9e28c5df5c28a3a57cd06d2dbcd, LZ 2d92c3805412d63635991104d36d6591fad7b2cd, LY 6d9a455c60662f43b08232e3c07a1ace8ce1da04 and LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99 as linked there. Related method KT 60fc4edf0a39e5972485b0eaf370096f5c5f4637:research_notes/portable_direct/R284KT_UNIFORM_EVALUATED_HEIGHT_AND_FACTORIAL_CARRIER_20261129.md. Inherit author-level identities and positivity, not independent acceptance.

## 1. Simultaneous exact factorial compression

Let integers d>=4, 1<=h<=floor(d/2), R=2d+2-h, U=R-d, M=2R-d. Use MD's exact auxiliary anchor F_h(d)>0 and its T_s,N_s recurrences:
 T_s=(-1)^s binom(h,s)/binom(R-1,s),
 N_s=binom(M+s-1,s)/binom(M-3,s), N_{-1}=0.
These follow by multiplying the respective recurrence ratios; all binomial domains are valid. Define
 L=lcm(1,...,h), S=2U(2U-1)(4M-2),
 D0=binom(R-1,h) binom(M-3,h) L, D=S D0.
For 0<=s<=h,
 binom(R-1,h) T_s=(-1)^s binom(R-1-s,h-s).
For 0<=j<=h,
 L binom(M-3,h) N_j
 =binom(M+j-1,j) binom(M-3-j,h-j) L/binom(h,j).
The latter expression is an integer: for every prime l, the floor formula gives v_l(binom(h,j))<=floor(log_l h)=v_l(L), since each summand is zero or one. Therefore D0 simultaneously clears all T_s N_s and T_s N_{s-1}, preserving the signed individual branch contributions.

The original A weight has denominator 2U(2U-1), and E denominator 2(2U-1)(4M-2); both divide S. Thus D V,D Q,D A,D E are integers. The quadratic residual with integer polynomial coefficients implies
 K_{d,h}=D^2 F_h(d) in Z_{>0}.
This is not a lossy truncation; it encodes the same complete anchor exactly.

Old LZ/MD common product denominator has absolute value
 |B_h(d)|=S prod_{s=1}^h (R-s)(M-s-2)
 = S binom(R-1,h) binom(M-3,h)(h!)^2.
Consequently
 P_h(d)=K_{d,h} ((h!)^2/L)^2.
In particular K divides P. For every prime p>d (not just those legally activated),
 v_p(K_{d,h})=v_p(P_h(d)).
No high-prime valuation is lost by removing this exact factorial square. For each legal subrough label p=2d-r+2-h with r in I_d and 0<=h<r, MB already proved the p-unit opposite-pole identity, so
 e_p=v_p(H(-p))=v_p(K_{d,h}).
The h=0 unit law remains LY's separate case. This is a new normalization of the opposite-pole anchor, not a replacement for the complete H(pk) higher jets or their body contributions.

## 2. Improved nonasymptotic height and uniform high-jet list capacity

The elementary estimate L<=8^h follows from L_n | L_{ceil(n/2)} binom(n,floor(n/2)): each prime power in (ceil(n/2),n] contributes a factor of its prime to the binomial, and at most one such power occurs per prime. Induct using binom<=2^n, n+3 ceil(n/2)<=3n for n>=3, with n=1,2 checked directly. This is the same elementary estimate used by KT.

MD's bounds give |F_h(d)|<(100d)^5 and S<=(100d)^3 throughout the domain. Since R-1,M-3<=3d, binom(n,h)<=(en/h)^h. Thus
 0<K_{d,h} < (100d)^11 [binom(R-1,h) binom(M-3,h) L]^2
 <= (100d)^11 (3 e d/h)^(4h) 2^(6h).
In particular
 log K_{d,h} <= 11 log(100d)+4h log(3 e d/h)+6h log 2
 = O(log d+h log(ed/h))
uniformly. The evaluated anchor now has O(d) bits across the entire gap domain rather than the O(d log d) product-carrier bound for h comparable to d.

For fixed d,h define E(d,h)=sum over distinct legal p of v_p(K_{d,h}). Since all p>d,
 E(d,h) <= log K_{d,h}/log d.
This improves the previous uniform 8h+22 estimate to
 E(d,h)=O(1+h log(ed/h)/log d).
One may take the minimum with MD's original bound. At depth p^(e_p+1), MB's nonzero normalized cofactor polynomial leaves at most e_p legal k, because the legal k interval has width <p. Thus the TOTAL unresolved labeled (p,k) incidences at fixed d,h is bounded by E(d,h); the same holds with uniform depth p^(floor(log K/log d)+1). This is conditional on inherited MD positivity and MB list proof at their stated author-checked scope, and requires no independence of prime labels.

Summing over 1<=h<=H<=floor(d/2) gives the explicit inequality
 sum E(d,h) <= [11H log(100d)+2H(H+1)log(d/H)+2H(H-1)
 +(4log(3e)+6log 2)H(H+1)/2]/log d.
Indeed h log(H/h)<=H-h by log x<=x-1. Hence the full-band capacity is O(d^2/log d), improving MD's O(d^2). More generally it is O(H+H^2 log(ed/H)/log d). For h proportional to d the per-gap capacity is O(d/log d), an order-logarithmic improvement, and at fixed h the old constant bound can still be preferable.

For comparison with the incidence denominator, the total legal subrough (h,p,k) population for fixed d over q in [ceil(4d^2/5),floor(4d^2/3)] is Theta(d^3/log d) as d tends to infinity. Upper bound: O(d) possible h, O(d/log d) primes p between d and 2d+2 by the prime number theorem, and O(d) k for each. Lower bound: restrict h to 1..floor(d/20) and p to [1.52d,1.58d]. Then r=2d+2-h-p is in I_d and h<r for all sufficiently large d, and each p has Theta(d) legal k by the budget interval length. The prime number theorem on this fixed-ratio interval gives Theta(d/log d) primes. Consequently the proportion of high-jet unresolved labeled incidences across the whole subrough band is O(1/d), improving the earlier O(log d/d) implied by MD's raw height. This is a labeled incidence density, NOT a density bound for budgets with no witness: a fixed q may have no such prime or may have its activations concentrated among exceptional pairs. The previous d<=5000 mother certification range is unchanged.

The compressed carrier may now be combined with the exact activation constraint p | q+2d+2-h via gcd(K_{d,h},q+2d+2-h); it has exactly the same admissible prime factors and valuations as the old product carrier. It does not prove that the active set at every q is nonempty.

## 3. Executed exact crosschecks

A separate binomial-integer construction of all D-scaled branch components was compared against the Fraction recurrence, in the complete auxiliary domain 4<=d<=100, 1<=h<=floor(d/2), and 25 additional pairs. Every legal prime label in the small domain was checked against the uncompressed carrier valuation AND MA's short modular recurrence; this is an author crosscheck, not independent review. Actual executed Python code:

```python
from fractions import Fraction as F
from math import comb, lcm, factorial, prod, isqrt

def check(d,h):
    R=2*d+2-h; U=R-d; M=2*R-d
    L=lcm(*range(1,h+1)); S=2*U*(2*U-1)*(4*M-2)
    D0=comb(R-1,h)*comb(M-3,h)*L; D=S*D0
    B=S*prod((R-s)*(M-s-2) for s in range(1,h+1))
    assert B==D*(factorial(h)**2//L)
    T=N=F(1); prev=F(0);V=Q=A=F(0)
    v=q=a0=0
    def n(j):
        if j<0:return 0
        z,rem=divmod(L,comb(h,j));assert rem==0
        return comb(M+j-1,j)*comb(M-3-j,h-j)*z
    for s in range(h+1):
        a=(d-s+1)*(s+1)*T*N; b=(d-s+1)*s*T*prev
        w=F(-(R-s)*(h-s),2*U*(2*U-1))
        assert (D*T*N).denominator==1 and (D*T*prev).denominator==1
        assert (D*w*(a+b)).denominator==1
        V+=a;Q+=b;A+=w*(a+b)
        # Independent binomial-integer construction of the scaled branch values.
        t=(-1)**s*comb(R-1-s,h-s)
        aa=(d-s+1)*(s+1)*t*n(s);bb=(d-s+1)*s*t*n(s-1)
        v+=S*aa;q+=S*bb;a0+=-(R-s)*(h-s)*(4*M-2)*(aa+bb)
        if s<h:
            T*=F(-(h-s),R-1-s);prev,N=N,N*F(M+s,M-s-3)
    E=F(R*(2*d+3)*(M-2),2*(2*U-1)*(4*M-2))
    ee=D0*U*R*(2*d+3)*(M-2)
    assert (v,q,a0,ee)==(D*V,D*Q,D*A,D*E)
    Z=-R*A+Q+V
    f=-3*R*(3*d-4*R+1)**2*(A+E)*Q-32*(d-3*R+1)*Z**2
    K=D*D*f;P=B*B*f
    assert K.denominator==1 and K>0
    k2=-3*R*(3*d-4*R+1)**2*(a0+ee)*q-32*(d-3*R+1)*(-R*a0+q+v)**2
    assert K==k2 and P==K*(factorial(h)**2//L)**2
    assert L<=2**(3*h)
    assert K < (100*d)**11*D0**2
    return K.numerator,P.numerator

def short(d,r,p):
    u,m=d-r,d-2*r;h=u+d+2-p
    R=M=1;prev=0;V=Q=A=0;den=pow(2*u*(2*u+1),-1,p)
    for s in range(h+1):
        a=(d-s+1)*(s+1)*R*M;b=(d-s+1)*s*R*prev
        V=(V+a)%p;Q=(Q+b)%p;A=(A+(u-d+s)*(u+d-s+2)*den*(a+b))%p
        if s<h:
            R=R*(h-s)*pow(s+1-r,-1,p)%p
            prev,M=M,M*(m-s)*pow(m+s+3,-1,p)%p
    E=-r*(2*d+3)*(m+2)*pow(2*(2*u+1)*(4*m+2),-1,p)%p
    return (-3*r*(3*d-4*r+1)**2*(A+E)*Q-32*(d-3*r+1)*(-r*A+Q+V)**2)%p

def prime(n):return n>1 and all(n%i for i in range(2,isqrt(n)+1))
def val(n,p):
    e=0
    while n%p==0:n//=p;e+=1
    return e

if __name__=='__main__':
    pairs=[(d,h) for d in range(4,101) for h in range(1,d//2+1)]
    extra=[(d,h) for d in (128,256,512,1024,2048) for h in (1,4,d//10,d//4,d//2)]
    labels=bad=mass=0
    for d,h in pairs:
        K,P=check(d,h)
        for r in range((d+4)//3,d//2+1):
            if not h<r:continue
            p=2*d-r+2-h
            if not prime(p):continue
            e=val(K,p);assert e==val(P,p) and (e>0)==(short(d,r,p)==0)
            labels+=1;bad+=e>0;mass+=e
    for d,h in extra:check(d,h)
    print('pairs',len(pairs),'extra',len(extra),'all assertions passed')
    print('legal labels',labels,'exceptions',bad,'valuation sum',mass)
    for d in (100,256,512,1024,2048):
        K,P=check(d,d//2)
        print(d,d//2,K.bit_length(),P.bit_length())
```

Actual stdout:
```
pairs 2498 extra 25 all assertions passed
legal labels 4556 exceptions 47 valuation sum 48
100 50 813 1527
256 128 1985 4483
512 256 3889 9900
1024 512 7730 21745
2048 1024 15355 47474
```
Bit-length columns: d, h, K bits, old P bits. h=d/2 in these even-d samples is an auxiliary endpoint, not necessarily an activated legal label. No new full-budget scan, native BRC execution, formal checking or independent review.

## 4. Next problem

Use the compressed K family to study cross-gap common factors and the fixed-q gcd sequence gcd(K_{d,h}, q+2d+2-h). Seek a bound on compatible exceptional incidences at each q rather than only their global sum, or a complementary observer for budgets without subrough activation. Preserve exact high jets as in MB; the integer compression only concerns the opposite-pole anchor. No claim of universal pointwise root exclusion.
