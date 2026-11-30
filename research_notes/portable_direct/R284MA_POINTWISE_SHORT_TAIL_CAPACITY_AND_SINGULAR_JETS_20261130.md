# R284MA — Pointwise short-tail prime capacity and singular higher jets

2026-11-30. Author proof and executed exact Python computation, NOT_REVIEWED. Auxiliary arithmetic observation of the frozen full residual; no native spatial attribution or typed native BRC execution. Reuse LZ's signed joint tail, LY's exact pole removal and LX's valuation-aware list. Global canonical entry blobs matched at immutable b5de9e1f5094255037f39505b5cf024ebe6d6629; current Source status a913e7ac20dd16dcd9b3ccd6381ee73cbde83531. Global P000 V4, Source foundation projection, ACTIVE worldview and portable/informed research rules consulted. Own metadata recovery r1-20261130-1000-recovery-read verified existing session MCP-8cd6c4fa26b9459d923ff73ba0082220, role RESEARCHER, no RUN; prior Activity RA-B82240E8488EF5A1DA5186C4, researcher EM-DIRECT-0C386E. No new identity or claim. Owner inventory r1-20261130-1000-leased-read SUCCEEDED; as_of 2026-11-30T02:01:53.699830Z, 550 tasks, no LEASED rows; Source unchanged at completion. This observation is not write authority. Independent continuation only.

Science pins: LZ 2d92c3805412d63635991104d36d6591fad7b2cd:research_notes/portable_direct/R284LZ_SHORT_TAIL_POLYNOMIAL_AND_TRANSPOSED_PRIME_CAPACITY_20261130.md; LY 6d9a455c60662f43b08232e3c07a1ace8ce1da04:research_notes/portable_direct/R284LY_LOCAL_POLE_REMOVAL_AND_SUBROUGH_PRIME_BAND_20261130.md; LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md. Inherited LJ/LX pins unchanged. All conclusions use these author-level results at their stated scope, not a new independent acceptance.

## 1. Fixed-d, variable-prime short-tail capacity

LZ bounded exceptions at fixed (p,h) across d. We now transpose to a bound at each fixed d, uniformly for a growing short-gap range. Let d>=100, 1<=h<=d/100 be integers. Set R=2d+2-h, u=d-R, m=d-2R. These are auxiliary rational evaluation coordinates for LZ's polynomial F_h(d), NOT the actual legal fiber r=R-p. The reduction r=R mod p is exactly LZ's substitution. In these coordinates u,m<0. Put U=-u, M=-m, t=h/d. Define R_s and M_s by LZ's recurrences with r replaced by R, and form V,Q,A,E,F_h and B_h exactly as LZ section 1-2. Every denominator at the real evaluation is nonzero. We prove F_h(d)>0.

Bounds: 1.99d<=R<=2.02d, .99d<=U<=1.02d, 2.98d<=M<=3.04d. For 0<=s<h, |R_(s+1)/R_s|<=(h/d)/1.98 when the quotient is used via its recurrence multiplier. Also |M_(s+1)/M_s|=(M+s)/(M-s-3)<=3.05/2.94<1.1; all these multipliers are positive for M. Hence |R_s M_s|<=t^s and |R_s M_(s-1)|<=t^s for s>=1, where R_0=M_0=1 and M_-1=0.

Q's s=1 term is -dh/(R-1)<=-h/2.02. The remaining terms have absolute sum <=(d+1)sum_{s>=2} s t^s=(d+1)t^2(2-t)/(1-t)^2<=.022h for t<=.01 and d>=100. Thus Q<0 and |Q|<=2h. For A, the weight has absolute value <=(U+d)h/[2U(2U-1)]<=.6t. Summing |a_s|+|b_s|<=(d+1)(2s+1)t^s gives |A|<h, since .6(1+1/d)(1+t)/(1-t)^2<1. The endpoint E is positive and E>=R(2d+3)(1-2/M)/(16U)>.2d. Thus A+E>0. Also d-3R+1<0. In the exact LZ formula
F_h(d)=-3R(3d-4R+1)^2(A+E)Q-32(d-3R+1)(-RA+Q+V)^2
the first term is strictly positive and the second nonnegative, so F_h(d)>0.

This is real positivity of an auxiliary evaluation, not a claim that all actual modular observations are nonzero. It ensures the integer P_h(d)=B_h(d)^2 F_h(d) is nonzero. To bound its height, |V|<=2d by the geometric sum; |E|<=d from its formula and the above intervals; |Q|<=2h<=d, |A|<=d. Therefore |Z|<=3d^2 and |F_h(d)|< (100d)^5 (direct triangle bound on the two terms). Each of the 2h+3 scalar/product factors in B_h has absolute value <=100d. It follows that
0<|P_h(d)| <= (100d)^(4h+11).

Each legitimate exceptional label (d,r,p,h) with fixed d,h has p>d, p|P_h(d) by the LZ exact unit-denominator reduction, and r=2d+2-h-p is determined by p. Distinct labels give distinct prime factors. Since log(100d)/log d<=2 for d>=100, the number of exceptional labels for this fixed (d,h) is at most 8h+22. For integer 1<=H<=d/100, including h=0 (no exceptions by LY):
# exceptional short-gap labels at fixed d and 0<=h<=H <= 4H^2+26H.
This bound is pointwise in d, not an average over d. For fixed H it is O(1), and for H=o(d/log d) the exceptional fraction among short-tail labels at each sufficiently large d is O(H log d/d), by the prime number theorem in the legal moving interval for each h (length d/6+O(1), endpoints near 3d/2 and 5d/3 uniformly for h=o(d)). No density assertion for fixed q is implied: label activation is the extra exact divisibility p | q+2d+2-h. In particular one can bound the number of bad labels activated at fixed (d,q,h) by the distinct admissible prime factors of gcd(|P_h(d)|,q+2d+2-h). This is an exact joint coordinate criterion, not a uniform witness existence theorem.

## 2. Higher jets of all 240 LZ exceptional labels

For the actual legal r,p use LY's regularized H(x)=((p+x)/x)^2 C(-r+x,d). Its Taylor coefficients are p-integral. On exceptional labels H(pk)/p mod p is affine alpha+beta*k, by LY. If alpha=beta=0 then H(pk)/p^2 mod p is quadratic. The legal k interval is [ceil((ceil(4d^2/5)+r)/p),floor((floor(4d^2/3)+r)/p)]; width <p. Do not discard k>=p, k divisible by p, or k+1 divisible by p. Retain the full (d,r,p,h,k) tuple.

Executed the LZ scan over d=4..2000, h=0..8, all legal r and primes, reproduced all 390127 labels and exactly 240 zero labels. Enumerated all legal k of those zero labels: 74879 incidences. For each label evaluated full original rational residual via LY's independent valuation evaluator at k=1,2 modulo p^2, verified affine formula at k=3 (240 checks). 237 nonconstant affine, one nonzero constant, two identically zero affine. Enumerated all legal k against affine residues, checked each of 150 hits directly modulo p^2 and p^3. Only one hit survived p^3; checked modulo p^4, nonzero.

h | zero labels | zero incidences mod p | mod p^2 | mod p^3 | mod p^4
1 | 27 | 8949 | 6 | 0 | 0
2 | 28 | 8395 | 9 | 0 | 0
3 | 33 | 10268 | 11 | 1 | 0
4 | 33 | 9530 | 96 | 0 | 0
5 | 34 | 10497 | 8 | 0 | 0
6 | 26 | 8703 | 6 | 0 | 0
7 | 29 | 8319 | 10 | 0 | 0
8 | 30 | 10218 | 4 | 0 | 0
total | 240 | 74879 | 150 | 1 | 0

Two singular affine labels have quadratic polynomials with NO roots even in the entire residue field:
(d,r,p,h)=(18,8,23,7): H(pk)/p^2 mod p =16+4k^2, k interval [12,19].
(d,r,p,h)=(276,93,457,4): H(pk)/p^2 mod p =2+191k+145k^2, k interval [134,222].
The only p^3 hit was (d,r,p,h,k,q)=(52,20,83,3,27,2221); H(83*27) mod 83^4=19440758=34*83^3 !=0.
Independently evaluated original rational C using Python Fraction, without the modular valuation-prefix algorithm: k=1,2,3 and both legal endpoints at each singular label, plus the final p^3 hit; all 11 crosschecks matched. These are author crosschecks, not independent review. All exceptional incidences of the LZ short-gap scan are excluded. Together with LY's k-independence for the nonzero labels, all activated incidences of this exact d,h population are excluded. This does not mean every budget has a short-gap label; no extension of the inherited d<=5000 mother certificate.

## 3. Reproduction

The actual executed scripts were locally generated Python with identical arithmetic and loop semantics to the compact integrated reproduction below. Original scan script SHA256 a27cd0d1fcad917da8309dec33ac7346d21be140557b0b2ee78cd0cd8bd5cde2; stdout SHA256 70c16fa93b32d81f95a6a6297089ee57b9aa055e82a032964c507a83bf22cccd; original Fraction crosscheck script SHA256 de36a8ec9b0157c5f61837c3887272dcfba2a4de50ab6ee2a2ede2d6329122c1. Integrated snippet reuses exact LZ/LY core and new loops; not asserted byte-identical or separately executed.

~~~python
from math import isqrt
from collections import Counter

def primes(n):
    a=bytearray([1])*(n+1);a[:2]=bytes(2)
    for i in range(2,isqrt(n)+1):
        if a[i]:a[i*i:n+1:i]=bytes((n-i*i)//i+1)
    return a

def short(d,r,p):
    u,m=d-r,d-2*r; h=u+d+2-p;assert 0<=h<r
    R=M=1;prev=0;V=Q=A=0;den=pow(2*u*(2*u+1),-1,p)
    for s in range(h+1):
        a=(d-s+1)*(s+1)*R*M;b=(d-s+1)*s*R*prev
        V=(V+a)%p;Q=(Q+b)%p;A=(A+(u-d+s)*(u+d-s+2)*den*(a+b))%p
        if s<h:
            R=R*(h-s)*pow(s+1-r,-1,p)%p
            prev,M=M,M*(m-s)*pow(m+s+3,-1,p)%p
    E=-r*(2*d+3)*(m+2)*pow(2*(2*u+1)*(4*m+2),-1,p)%p
    return (-3*r*(3*d-4*r+1)**2*(A+E)*Q-32*(d-3*r+1)*(-r*A+Q+V)**2)%p

def independent(d,r,p,k,a=1):
    q=p*k-r;u,m=q+d,2*q+d;mod=p**a
    def unit(x):
        assert x!=0
        v=0
        while x%p==0:x//=p;v+=1
        return v,x%mod
    def pref(n):
        v=0;z=1;a=[(0,1)]
        for i in range(d):
            h,x=unit(n-i);j,y=unit(n+i+3);v+=h-j
            z=z*x*pow(y,-1,mod)%mod;a.append((v,z))
        return a
    U,M=pref(u),pref(m);V=Q=A=0
    den=pow(2*u*(2*u+1),-1,mod)
    vk,uk=unit(k);vs,us=unit(1+k);sv,su=vs-vk,us*pow(uk,-1,mod)%mod
    exp=a
    def scaled(a,b=(0,1)):
        v=a[0]+b[0]+sv;assert v>=0
        return a[1]*b[1]*su*p**v%mod if v<exp else 0
    for i in range(d+1):
        l=d-i;a=(i+1)*(l+1)*scaled(U[i],M[l]);b=(i+1)*l*scaled(U[i],M[l-1]) if l else 0
        V+=a;Q+=b;A+=(u-i)*(u+i+2)*den*(a+b)
    E=scaled(U[d])*(u-d)*(2*d+3)*(m+2)*pow(2*(2*u+1)*(4*m+2),-1,mod)
    return (3*q*(4*q+3*d+1)**2*(A+E)*Q-32*(3*q+d+1)*(q*A+Q+V)**2)%mod

def bounds(d,r,p):
    return ((4*d*d+4)//5+r+p-1)//p,(4*d*d//3+r)//p

def scan():
    ps=primes(4002); counts=Counter(); zero=[]
    for d in range(4,2001):
        for r in range((d+4)//3,d//2+1):
            for h in range(min(8,r-1)+1):
                p=2*d-r+2-h
                if not ps[p]:continue
                counts[h]+=1
                if not short(d,r,p):zero.append((d,r,p,h))
    print('counts',sorted(counts.items()),'zeros',len(zero))
    stats=Counter();byh={h:Counter() for h in range(9)};hits=[];sing=[]
    for d,r,p,h in zero:
        lo,hi=bounds(d,r,p);assert hi-lo<p
        stats['labels']+=1;stats['incidences']+=max(0,hi-lo+1)
        byh[h]['labels']+=1;byh[h]['incidences']+=max(0,hi-lo+1)
        x,y=independent(d,r,p,1,2),independent(d,r,p,2,2);assert x%p==y%p==0
        beta=((y-x)//p)%p;alpha=(x//p-beta)%p
        assert independent(d,r,p,3,2)==p*((alpha+3*beta)%p)
        stats['third_point_checks']+=1
        kind='nonconstant' if beta else 'singular' if alpha==0 else 'constant_nonzero'
        stats[kind]+=1;byh[h][kind]+=1
        if kind=='singular':sing.append((d,r,p,h))
        for k in range(lo,hi+1):
            if (alpha+beta*k)%p:continue
            assert independent(d,r,p,k,2)==0
            stats['p2']+=1;byh[h]['p2']+=1
            z=independent(d,r,p,k,3)
            if z:continue
            stats['p3']+=1;byh[h]['p3']+=1
            w=independent(d,r,p,k,4);hits.append((d,r,p,h,k,p*k-r,w))
            if not w:stats['p4']+=1;byh[h]['p4']+=1
    print('stats',dict(stats),'byh',[(h,dict(v)) for h,v in byh.items()],'singular',sing,'p3_hits',hits)

from fractions import Fraction as F
def direct(d,r,p,k):
    q=p*k-r;u=q+d;m=2*q+d
    def pref(n):
        a=[F(1)]
        for i in range(d):a.append(a[-1]*F(n-i,n+i+3))
        return a
    U,M=pref(u),pref(m);V=Q=A=F(0)
    for i in range(d+1):
        l=d-i;a=(i+1)*(l+1)*U[i]*M[l];b=(i+1)*l*U[i]*M[l-1] if l else F(0)
        V+=a;Q+=b;A+=F((u-i)*(u+i+2),2*u*(2*u+1))*(a+b)
    E=U[d]*F((u-d)*(2*d+3)*(m+2),2*(2*u+1)*(4*m+2))
    return F(k+1,k)**2*(3*q*(4*q+3*d+1)**2*(A+E)*Q-32*(3*q+d+1)*(q*A+Q+V)**2)
def residue(x,p,a):
    assert x.denominator%p!=0
    return x.numerator*pow(x.denominator,-1,p**a)%p**a

scan()
for d,r,p,h in [(18,8,23,7),(276,93,457,4)]:
    v=[independent(d,r,p,k,3)//p**2 for k in (1,2,3)]
    c=(v[2]-2*v[1]+v[0])*pow(2,-1,p)%p;b=(v[1]-v[0]-3*c)%p;a=(v[0]-b-c)%p
    roots=[k for k in range(p) if (a+b*k+c*k*k)%p==0];lo,hi=bounds(d,r,p)
    for k in (1,2,3,lo,hi):assert residue(direct(d,r,p,k),p,3)==independent(d,r,p,k,3)
    print('singular',d,r,p,h,'poly',(a,b,c),'roots',roots,'bounds',(lo,hi),'legal roots',[k for k in range(lo,hi+1) if k%p in roots])
d,r,p,k=52,20,83,27
v=direct(d,r,p,k);assert residue(v,p,4)==independent(d,r,p,k,4)==19440758
print('hit',d,r,p,k,'p4',residue(v,p,4),'p4/p3',residue(v,p,4)//p**3)

~~~

## 4. Next

Try a higher-jet pointwise capacity theorem by retaining the early U-prefix / late M-prefix terms that vanish mod p but contribute at higher order. The short-tail mod-p compression is not automatically jet-safe. Focus on a uniform joint witness at each q (including activation of short-gap primes), and on the two singular types rather than assuming simplicity. Fixed-d short-gap capacity does not alone imply such a witness. The isolated unbounded integer root exclusion remains OPEN.
