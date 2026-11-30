# R284LZ — Short-tail polynomial and transposed prime capacity

2026-11-30. Author proof and executed exact Python modular scan; NOT_REVIEWED. Auxiliary arithmetic observer of the existing full residual, not native spatial attribution. Own session metadata recovered by r1-20261130-0900-recovery-read: MCP-8cd6c4fa26b9459d923ff73ba0082220, EM-DIRECT-0C386E, TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4; no RUN, metadata only, no execution authority. Owner inventory r1-20261130-0900-leased-read submitted, RUNNING at last observation before publication. No shared Task acquired or altered. Global main 23b3d19203660d773d95aa83f93b8e3d210ea170 entry blobs verified; current Source status reported 21a8f997f40108951cb690f1d77ce2890fa73116; global P000 V4, Source V5 projection, ACTIVE worldview, portable and informed research rules consulted. Science unchanged: LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md; LY 6d9a455c60662f43b08232e3c07a1ace8ce1da04:research_notes/portable_direct/R284LY_LOCAL_POLE_REMOVAL_AND_SUBROUGH_PRIME_BAND_20261130.md. LX/LJ inherited pins unchanged. Uses LY's exact pole cancellation, not an independent review of LY. No global novelty or mother proof claimed.

## 1. Exact short-tail compression

Let d>=4, ceil((d+2)/3)<=r<=floor(d/2), u=d-r, m=d-2r, N=u+d+2. Prime 2u+2<p<=N, h=N-p, so 0<=h<r. LY's S_tail is the residue of the pole-removed full residual H(pk) for every positive k. LY's U[d] is a unit. Put s=d-i, and divide every linear branch sum by U[d]. Only 0<=s<=h survives. The ratio R_s=U[d-s]/U[d] satisfies

R_0=1, R_(s+1)=R_s*(h-s)/(s+1-r) (mod p), 0<=s<h.

Proof: undo the U prefix factors with index a=d-b, b=1..s. Their denominator u+a+3=N+1-b=p+h+1-b; numerator u-a=b-r. They are units because s<=h<r and h<p. No exceptional factor is crossed. Define M_0=1, M_(s+1)=M_s*(m-s)/(m+s+3) for s<h, M_-1=0. These denominators are units since m+h+2<=u+1<p; the zero at s=m forces the correct vanishing for all s>m.

Set a_s=(d-s+1)(s+1)R_s M_s, b_s=(d-s+1)s R_s M_(s-1).
V=sum a_s, Q=sum b_s, A=sum [(u-d+s)(u+d-s+2)/(2u(2u+1))]*(a_s+b_s), E=-r(2d+3)(m+2)/(2(2u+1)(4m+2)), sums s=0..h.
F= -3r(3d-4r+1)^2(A+E)Q -32(d-3r+1)(-rA+Q+V)^2.
Exactly S_tail=U[d]^2 F mod p; all signed contributions retained, including endpoint E. Hence this is lossless for the declared mod-p zero observer, not for higher jets or integer magnitude. O(h+1) modular arithmetic steps plus inversions rather than a full d-prefix to decide nonzero (not a bit-complexity claim). The reduction keeps (d,r,p,h,k) provenance; no independent-marginal assumption. No native BRC execution claimed.

## 2. Unbounded polynomial capacity, including all admissible characteristics

For any fixed integer h>=0, use indeterminate D and substitute
r=2D+2-h, u=D-r, m=D-2r, q=-r
in the preceding rational formulas. This substitution is valid modulo every actual p=N-h. Denote the resulting rational function F_h(D). Define
B_h(D)=2u(2u+1)(4m+2) product_{s=1..h}(s-r)(m+s+2).
Then P_h=B_h^2 F_h is in Z[D]. Indeed both R_s and M_s denominators divide the corresponding product; E denominator divides the scalar factor; all denominators of V,Q,A,E divide B_h. At every admissible label B_h(d) is a unit: scalar factors satisfy LY's inequalities and the remaining factors are units by section 1. Hence S_tail=0 iff P_h(d)=0 mod p.

Claim: for h>=1, degree P_h=4h+10 and leading coefficient 43200*h*36^h. Proof by formal rational asymptotics as D tends to infinity at fixed h. r=2D+O(1), u=-D+O(1), m=-3D+O(1); R_s=O(D^-s), R_1=-h/(2D)+O(D^-2), M_s=1+O(D^-1). Consequently V=D+O(1), Q=-h/2+O(D^-1). The A weight is O(1/D) for every s (u+D-s+2=h-s), the s=0 term gives A=-h/2+O(D^-1), all other terms O(D^-1). E=D/4+O(1). Therefore -rA+Q+V=O(D) and
F_h(D)= (75h/4) D^4+O(D^3),
because -3r(3D-4r+1)^2=-150D^3+O(D^2), (A+E)Q=-hD/8+O(1), and the second quadratic term is O(D^3). B_h has degree 2h+3 and leading coefficient -48*6^h. Squaring proves the stated degree and leading coefficient. For h=0, F_0=160(D+1)^3 as a rational function, in agreement with LY's unconditional boundary theorem.

Every admissible p>2u+2>=d+2>=6 and p>h. Thus p cannot divide 43200*h*36^h (only prime factors 2,3,5 and those of h), and P_h remains a nonzero polynomial of degree exactly 4h+10 modulo p. This is true for arbitrary h satisfying the band, not only the eight tested gaps.

For fixed (p,h), allowed d lie in
ceil((3p+3h-4)/5)<=d<=floor((2p+2h-4)/3)
and h<2d+2-p-h, d>=4, r=2d+2-p-h. Also d<p-2. Thus the admissible d's have distinct residues modulo p. The exceptional label count for fixed (p,h>=1) is <=min(number of admissible d,4h+10); for h=0 it is zero. This transposes the observer from fixed d to fixed (p,h), with a deterministic root bound and no randomness. It is not a pointwise bound for a particular d.

For X>=4, H>=1, count exceptions for d<=X and 0<=h<=H. Since p<=2X+2, summing gives
E(X,H)<=pi(2X+2)*(2H^2+12H).
For H=o(X), the eligible label population is Theta((H+1)X^2/log X), by elementary prime-count upper bound and PNT for p in [X,1.4X]: each such prime has an admissible d interval of length p/15+O(1), within [4,X] for sufficiently large X, uniformly for h<=H; h<r holds. Consequently exceptional fraction O(H/X) for 1<=H=o(X). This concerns the labeled population, not all budgets; no claim of coverage for a single d or q.

For example h=1 gives
F_1=(1350D^6+46125D^5-14442D^4-53890D^3-454D^2+17781D+4554)/(8(3D-1)^2).
Reduced degree gives at most six roots in p where the reduced leading coefficient survives, but the universal unreduced bound above avoids characteristic qualifications. At d=144,r=60,p=229,h=1 this is zero; all hypotheses hold. Thus the h=0 universal unit law does not extend even to h=1. Nor can one infer C=0 from this modular zero.

## 3. Exact finite evidence

Executed Python scan, d=4..2000 inclusive, h=0..8, all legal r and primes p=N-h satisfying 0<=h<r. No enumeration of budget k needed; this scan is of labels, not distinct budgets.
h: labels, zero labels, first zero (d,r,p)
0: 43450,0,none
1: 43310,27,(144,60,229)
2: 43295,28,(12,5,19)
3: 43371,33,(52,20,83)
4: 43346,33,(16,7,23)
5: 43328,34,(17,8,23)
6: 43405,26,(109,47,167)
7: 43376,29,(16,8,19)
8: 43246,30,(31,13,43)
Total 390127 labels, 240 zero, 389887 nonzero. 5080 equality assertions with full LY prefix calculation (all d<=180, sparse larger sample, and all zero labels; duplicates may occur in counts). Every h=1..8 has an exact exception. These are failures of the unit observer, not roots of the mother equation. No change to inherited d<=5000 certificate. Higher jets of new exceptions remain untested.

## 4. Executed reproduction code

```python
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

def direct(d,r,p):
    u,m=d-r,d-2*r;z=1;U=[0]
    for i in range(d):
        if u-i:z=z*(u-i)%p
        if u+i+3!=p:z=z*pow(u+i+3,-1,p)%p
        U.append(z if i>=p-u-3 else 0)
    M=[1];z=1
    for i in range(m):
        z=z*(m-i)*pow(m+i+3,-1,p)%p;M.append(z)
    V=Q=A=0;den=pow(2*u*(2*u+1),-1,p)
    for i in range(p-u-2,d+1):
        l=d-i
        a=(i+1)*(l+1)*U[i]*M[l] if l<=m else 0
        b=(i+1)*l*U[i]*M[l-1] if 1<=l<=m+1 else 0
        V+=a;Q+=b;A+=(u-i)*(u+i+2)*den*(a+b)
    E=U[d]*(-r)*(2*d+3)*(m+2)*pow(2*(2*u+1)*(4*m+2),-1,p)
    Z=-r*A+Q+V
    return (-3*r*(3*d-4*r+1)**2*(A+E)*Q-32*(d-3*r+1)*Z*Z)%p*pow(U[d],-2,p)%p

ps=primes(2*2000+2);counts=Counter();zeros=Counter();first={};checks=0
for d in range(4,2001):
    for r in range((d+4)//3,d//2+1):
        for h in range(min(8,r-1)+1):
            p=2*d-r+2-h
            if not ps[p]:continue
            v=short(d,r,p);counts[h]+=1
            if d<=180 or (d%101==0 and r%13==0):
                assert v==direct(d,r,p);checks+=1
            if v==0:
                zeros[h]+=1;first.setdefault(h,(d,r,p));assert v==direct(d,r,p);checks+=1
print('counts',sorted(counts.items()),'zeros',sorted(zeros.items()),'first',sorted(first.items()),'checks',checks)
```

## 5. Next

Carry the short-tail coordinate into the first and second p-adic jets rather than deleting the exceptional labels. Seek a uniform polynomial joint-root bound for F_h and its normalized slope, or a direct cofactor-list constraint that reduces the remaining pointwise obstruction. The present capacity theorem is across d at fixed p,h; it does not prove unbounded isolated budget exclusion. Preserve all 240 zero labels via reproducible scan and the original LY higher-jet observer. The scientific pins remain unchanged.
