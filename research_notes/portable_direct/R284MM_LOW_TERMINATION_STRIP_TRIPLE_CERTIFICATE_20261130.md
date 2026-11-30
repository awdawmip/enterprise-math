# R284MM — Low-termination-strip triple nonvanishing

2026-11-30; author-checked, NOT_REVIEWED. Informed auxiliary arithmetic; own historical registration r1-20261124-0256-r284gd-session-v1 read back SUCCEEDED, EM-DIRECT-0C386E / TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4. Prior owner query r1-20261130-2158-owner-readonly SUCCEEDED, snapshot 2026-11-30T13:59:50.662427Z, 552 tasks and no LEASED; current original query r1-20261130-2257-owner-readonly last WAITING_RESOURCE/SOURCE_LOCK_BUSY. No shared task or claim mutation.

Frozen input: ML at ab3f01c2c5ad60998de271c6fdf4a616678cb4b3:research_notes/portable_direct/R284ML_LEGAL_DOUBLE_COUNTEREXAMPLES_TERMINATED_FIELD_SCAN_20261130.md (blob d6fd4f3ff2afe2eb4e6e9cc6197f524ff3123e76); inherited MK/MJ/MI/MH/LY/MG pins and scope. Current behavioral snapshot separately verified global main@30b59159832470c82003702c814295fbc0000444; project control source 9d6bbfc26e59f9aed6251a05a897503ab6505784. P000 and ACTIVE worldview retained. This is auxiliary finite-field arithmetic, not a native physical attribution.

## Theorem (complementary unbounded strip)
For prime p>d, p>5, d>=4, suppose h,h+1,h+2 are legal ML labels, i.e. r_j=2d+2-p-(h+j), ceil((d+2)/3)<=r_j<=floor(d/2), 0<=h+j<r_j. Put m=d-2r_0. If 0<=m<=24, the three original F observations cannot all vanish mod p, uniformly in d,p,h. Unlike MK's bounded initial h, this bounds the termination coordinate and permits unbounded h. The full triple question remains open.

## Proof
Consecutive gaps change m to m+2,m+4. Last r>=ceil((d+2)/3) gives d>=3m+16. Last h+2<r-2 gives h<=r-5. Thus p=2d+2-h-r>=d+m+7>=4m+23. For any individual legal label with termination parameter t, d>=3t+4, r=(d-t)/2>=t+2. The congruence h=2d+2-r (mod p) suggests a single rational-function coordinate D with
r=(D-t)/2, u=D-r, H=2D+2-r=(3D+t+4)/2.
Use ML's original recurrence, but sum s=0..t+1 in Q(D):
R_0=M_0=1, R_{s+1}=R_s(H-s)/(s+1-r), M_{s+1}=M_s(t-s)/(t+s+3).
a_s=(D-s+1)(s+1)R_s M_s; b_s=(D-s+1)s R_s M_{s-1}, with M_{-1}=0.
V=sum a_s, Q=sum b_s, A=sum (u-D+s)(u+D-s+2)(a_s+b_s)/(2u(2u+1)).
E=-r(2D+3)(t+2)/(2(2u+1)(4t+2)); Z=-rA+Q+V.
J_t(D)=-3r(3D-4r+1)^2(A+E)Q-32(D-3r+1)Z^2.
Write J_t=N_t/B_t with common integer scaling of the reduced QQ-polynomial fraction.

All denominators used in the *extended* sum are units at a legal d,p: 1<=r-s-1<=r-1<p for 0<=s<=t, since r>=t+2. Also 0<t+s+3<=2t+3< p since d>=3t+4. The other primitive denominators are units by ML. When h<t+1 the R factor vanishes at s=h+1 and every subsequent term vanishes; when h>=t+1 the M termination of ML applies. Therefore J_t(d)=F_h(d) mod p for all legal labels, including small h. More precisely one can take a raw integer polynomial numerator/denominator with unit denominator at d; cross-multiplication with N_t/B_t proves F_h=0 implies N_t(d)=0, without requiring any assumption about specialization of a reduced denominator.

For each m define G_m=gcd of absolute pairwise integer resultants of N_m,N_{m+2},N_{m+4}. A common root mod p forces p|G_m by the Sylvester determinant identity (valid even if degrees drop mod p). Removing all primes below 4m+23 is legitimate. Exact arithmetic below shows the remaining support is empty for m=0..14 and 17. For other m it is exactly the small candidate list printed below, with no undiscovered factor (division remainder 1). Enumerate d in [3m+16,p-m-7], parity d=m mod 2, h=(3d+m+4)/2-p, and enforce all three original legalities. There are 59 such candidate triples, all with all three original values nonzero. This finishes the theorem.

The naive bound P+(G_m)<4m+23 is already false at m=15, p=83. The actual legality plus common-root check is essential. The 59 candidates do not include all triples of the theorem: they are precisely the potentially exceptional resultant-prime cases. Existing MK h<=24 and ML p<=1600 are complementary; no mother-equation scan was conducted, so inherited d<=5100 certification remains unchanged.

## Reproduction (Python 3 / SymPy exact rational function field)
Run the following combined script. Uses integer resultants, exhaustive trial division of residual factors up to 137 (asserts remainder 1), and independent full ML modular sum cross-check. No floating-point arithmetic.

```python
from sympy.polys.fields import field
from sympy import QQ, Poly, symbols, resultant, ilcm, primerange
from math import gcd,isqrt
K,D=field('D',QQ)
def poly(t):
    r=(D-t)/2;u=D-r;H=2*D+2-r
    R=M=K(1);prev=V=Q=A=K(0)
    for s in range(t+2):
        a=(D-s+1)*(s+1)*R*M
        b=(D-s+1)*s*R*prev
        V+=a;Q+=b;A+=(u-D+s)*(u+D-s+2)*(a+b)
        if s<=t:
            R*=(H-s)/(s+1-r);prev=M;M*=K(t-s)/(t+s+3)
    A/=2*u*(2*u+1)
    E=-r*(2*D+3)*(t+2)/(2*(2*u+1)*(4*t+2));Z=-r*A+Q+V
    F=-3*r*(3*D-4*r+1)**2*(A+E)*Q-32*(D-3*r+1)*Z**2
    x=symbols('D');n=Poly(F.numer.as_expr(),x);b=Poly(F.denom.as_expr(),x)
    c=ilcm(*[a.q for a in n.all_coeffs()+b.all_coeffs()])
    return Poly(c*n.as_expr(),x),Poly(c*b.as_expr(),x)
def legal(d,h,p):
    r=2*d+2-p-h
    return 4<=d<p and 0<=h<r and (d+4)//3<=r<=d//2
def fieldvalue(d,h,p,stop=True):
    assert legal(d,h,p)
    r=2*d+2-p-h;u=d-r;t=d-2*r
    def div(a,b):return a*pow(b,-1,p)%p
    R=M=1;prev=V=Q=A=0
    end=min(h,t+1) if stop else h
    for s in range(end+1):
        a=(d-s+1)*(s+1)*R*M;b=(d-s+1)*s*R*prev
        V=(V+a)%p;Q=(Q+b)%p;A=(A+(u-d+s)*(u+d-s+2)*(a+b))%p
        if s<end:
            prev,M=M,M*div(t-s,t+s+3)%p
            R=R*div(h-s,s+1-r)%p
    A=div(A,2*u*(2*u+1))
    E=div(-r*(2*d+3)*(t+2),2*(2*u+1)*(4*t+2));Z=-r*A+Q+V
    return (-3*r*(3*d-4*r+1)**2*(A+E)*Q-32*(d-3*r+1)*Z**2)%p
def peval(poly,d,p):
    v=0
    for a in poly.all_coeffs():v=(v*d+int(a))%p
    return v
ps=[poly(t) for t in range(29)]
candidates=zero=maxh=0
for m in range(25):
    a,b,c=[ps[j][0] for j in (m,m+2,m+4)]
    g=gcd(gcd(abs(int(resultant(a,b))),abs(int(resultant(a,c)))),abs(int(resultant(b,c))))
    assert g>0
    for p in primerange(2,4*m+23):
        while g%p==0:g//=p
    fs=[]
    for p in range(4*m+23,138):
        if any(p%j==0 for j in range(2,isqrt(p)+1)):continue
        if g%p==0:fs.append(p)
        while g%p==0:g//=p
    assert g==1
    local=0
    for p in fs:
        for d in range(3*m+16,p-m-6):
            if (d-m)%2:continue
            h=(3*d+m+4)//2-p
            if not all(legal(d,h+j,p) for j in range(3)):continue
            local+=1;candidates+=1;maxh=max(h,maxh)
            v=[fieldvalue(d,h+j,p) for j in range(3)]
            z=[peval(ps[m+2*j][0],d,p) for j in range(3)]
            assert not all(x==0 for x in z)
            for j in range(3):
                n,b=ps[m+2*j]
                assert peval(b,d,p)!=0
                assert v[j]==peval(n,d,p)*pow(peval(b,d,p),-1,p)%p
                assert v[j]==fieldvalue(d,h+j,p,False)
            zero+=sum(x==0 for x in v)
    print(m,fs,local)
print('candidate triples',candidates,'zero labels',zero,'max start h',maxh)
cnt=small=0
for p in primerange(7,181):
    for t,(n,b) in enumerate(ps):
        for d in range(max(4,3*t+4),p):
            if (d-t)%2:continue
            h=(3*d+t+4)//2-p
            if not legal(d,h,p):continue
            den=peval(b,d,p);assert den
            assert fieldvalue(d,h,p,False)==peval(n,d,p)*pow(den,-1,p)%p
            cnt+=1;small+=h<t+1
print('crosschecks',cnt,'h<t+1',small)
```

## Actual output
The two local exact scripts (fraction-field construction + separate verifier, combined above) returned:
```
0 [] 0
1 [] 0
2 [] 0
3 [] 0
4 [] 0
5 [] 0
6 [] 0
7 [] 0
8 [] 0
9 [] 0
10 [] 0
11 [] 0
12 [] 0
13 [] 0
14 [] 0
15 [83] 1
16 [89] 2
17 [] 0
18 [97, 101] 6
19 [103, 107] 8
20 [103, 109, 113] 11
21 [107, 109] 3
22 [113] 2
23 [127, 131] 16
24 [137] 10
candidate triples 59 zero labels 0 max start h 36
crosschecks 9969 h<m+1 2529
```
Residual factors after removing primes <4m+23 (m=15..24): 83,89,1,9797,11021,1386289201277,250077460452743383882589483,3004041937984268273,16637,137. Exact factorizations for the largest residuals: 1386289201277=103^4*109*113; 250077460452743383882589483=107^11*109^2; 3004041937984268273=113^9. The extra 9969 modular comparisons cover primes 7..180 and termination coordinates 0..28, including 2529 labels where h<t+1, verifying the new extended-sum branch against full original ML recurrence. These are author checks, not independent review.

## Next
Use joint modular recurrence/specialization rather than extrapolating small resultant-prime support. Seek an exact relation between J_t and J_{t+2},J_{t+4} that removes artificial denominator-root factors; focus on m>=25 and h>=25. For the mother problem, same-budget multiple-prime activation is distinct from consecutive-budget exclusion and remains open. Preserve original high-order residuals: termination is modulo p only. No P000 or shared control changes.
