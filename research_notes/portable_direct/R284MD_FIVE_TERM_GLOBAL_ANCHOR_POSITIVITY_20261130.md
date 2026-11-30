# R284MD — Five-term exact anchor positivity, all-parameter valuation capacity

2026-11-30. Author mathematical proof with exact symbolic coefficient certificate and independent rational arithmetic checks; NOT_REVIEWED. Informed independent arithmetic continuation, not native geometry or typed BRC execution. Own session metadata recovered (r1-20261130-1304-recovery-read): MCP-8cd6c4fa26b9459d923ff73ba0082220, EM-DIRECT-0C386E, Activity RA-B82240E8488EF5A1DA5186C4, no RUN. No new identity, claim, or shared ownership mutation. Previous owner inventory r1-20261130-1200-leased-read SUCCEEDED, as_of 2026-11-30T04:20:57.929303Z, 550 tasks, no LEASED rows; current query r1-20261130-1304-leased-read WAITING_RESOURCE / SOURCE_LOCK_BUSY at last check. Global canonical main 09bb448b13f6b6731640cee889da4c01b8a9d6a3 entry and P000 V4, ACTIVE worldview, current Source foundation projection, portable protocol and method consulted. Keep frozen science: MC 96d746ad78120d56f8b0d646484de6d435c18f53:research_notes/portable_direct/R284MC_UNIFORM_FULL_GAP_ANCHOR_POSITIVITY_20261130.md; MB 0eeb9d5de556a13c4e940675accb3057449a71cd:research_notes/portable_direct/R284MB_OPPOSITE_POLE_ANCHOR_AND_STREAMING_JETS_20261130.md; MA 4466d2d4d207a9e28c5df5c28a3a57cd06d2dbcd and LZ 2d92c3805412d63635991104d36d6591fad7b2cd, LY 6d9a455c60662f43b08232e3c07a1ace8ce1da04 as linked there. Uses inherited author-level identities, not independent acceptance.

## 1. Uniform exact bound, no asymptotic threshold

For every integer d>=4 and 1<=h<=floor(d/2), the exact auxiliary anchor of MC satisfies
    A+E > d/16, Q<0, F_h(d)>0.
This removes the d>=16000 restriction, without extrapolating finite observations. In particular P_h(d)=B_h(d)^2 F_h(d) is nonzero for every such pair. At h=0 use LY's separate direct unit law. These are auxiliary rational anchor statements, not a mother-root exclusion.

Use MC notation R=2d+2-h, U=R-d, M=2R-d. T_0=N_0=1, N_-1=0,
    T_(s+1)=-(h-s)/(R-1-s) T_s,
    N_(s+1)=(M+s)/(M-s-3) N_s.
Set a_s=(d-s+1)(s+1)T_s N_s, b_s=(d-s+1)s T_s N_(s-1),
w_s=-(R-s)(h-s)/(2U(2U-1)), A=sum w_s(a_s+b_s), Q=sum b_s, V=sum a_s, E=R(2d+3)(M-2)/(2(2U-1)(4M-2)), with 0<=s<=h.

For 0<=j<h, alpha_j=(h-j)/(R-1-j)<1/3: it decreases in j and h<=d/2. beta_j=(M+j)/(M-j-3)<= (2.5d+4)/(1.5d+1)<=2 since M>=2d+4 and d>=4. Thus alpha_j beta_j<2/3. For s>=1, |a_(s+1)/a_s|<(s+2)/(s+1)*2/3<=1, whenever s<h. For s>=2, |b_(s+1)/b_s|<(s+1)/s*2/3<=1 because beta_(s-1)<=beta_s. For s=1 the bound is 2 alpha_1 beta_0 <(2/3)*M/(M-3)<=8/9 as M>=12. Hence Q<0 by alternating decreasing magnitudes, with first b_1 negative; h=1 also immediate. Both a_s and b_s have sign (-1)^s when nonzero, and |w_s| is decreasing (zero at h). Therefore the terms c_s=w_s(a_s+b_s) alternate with sign (-1)^(s+1), and their magnitudes decrease from s>=2. For h>=4 the finite alternating tail after s=4 is nonnegative; for smaller h keep all terms. Consequently
    A >= A4 := sum_(s=0..min(4,h)) c_s.
This inequality retains the remainder with a certified sign rather than deleting it as a zero residual.

## 2. Finite algebraic coefficient certificate for an infinite domain

Prove E+A4-d/16>0 by clearing rational denominators and substituting d=2h+y, y>=0. For h=1,2,3, substitute those fixed values. For the entire h>=4 domain substitute h=4+x, x>=0. The exact numerator and denominator in each case have strictly positive nonzero coefficients and positive constant coefficients. Certificate (numerator total degree, number of monomials, min coefficient, constant; then denominator analogous):
    h=1: 2 3 6 6 ; 1 2 32 80
    h=2: 4 5 36 1636 ; 3 4 192 7728
    h=3: 6 7 108 297624 ; 5 6 576 1160640
    h>=4: 11 78 23328 1301447347200 ; 10 66 124416 4036770017280
For h>=4 the denominator is exactly
    16*(x+y+6)*(2*x+2*y+11)*(3*x+2*y+11)*(3*x+2*y+12)*(3*x+2*y+13)*(4*x+3*y+14)*(4*x+3*y+15)*(4*x+3*y+16)*(4*x+3*y+17)*(8*x+6*y+39).
All expressions arise directly from the five terms above; the reproducible exact polynomial check is below. This proves the bound over an unbounded nonnegative quadrant, not a sampled grid. The first two branches h=1,2 include even d below 4 in the coefficient certificate, but the theorem is restricted to d>=4.

Since -3R(3d-4R+1)^2<0, A+E>0 and Q<0, the first term of
    F_h(d)=-3R(3d-4R+1)^2(A+E)Q-32(d-3R+1)(-RA+Q+V)^2
is positive; the second is nonnegative (d-3R+1<0). Thus F_h(d)>0 throughout.

## 3. Uniform capacity for every d>=4

For d>=4 the product bounds |T_s N_s|, |T_s N_(s-1)| <=(2/3)^s give |V|<=9(d+1)<=11.25d, |Q|<=6(d+1)<=7.5d. Since U>=d/2+2, |w_s|<=Rh/[2U(2U-1)]<=1.25, so |A|<=24d. Also E<d by (M-2)/(4M-2)<1/4, R<=2.5d, 2d+3<=2.75d and 2U-1>=d. Hence |-RA+Q+V|<=65d^2, |3d-4R+1|<=7d, |d-3R+1|<=6.5d, giving |F_h(d)|<(100d)^5. All 2h+3 scalar factors of the LZ B_h are bounded by 100d. Therefore 0<P_h(d)<=(100d)^(4h+11). For d>=100 this is <=d^(8h+22). The remaining finite d=4..99, all h=1..floor(d/2), are certified by exact rational calculation in the code below (2448 pairs). Consequently for EVERY integer d>=4 and legal h>=1, the sum over distinct legal p>d of v_p(P_h(d)) is <=8h+22. Inherit the MB opposite-pole equality and normalized polynomial list argument, including legal cofactor interval width <p. At uniform precision p^(8h+23) the total unresolved labeled (p,k) incidences at fixed (d,h) is <=8h+22; h=0 needs only order one. The anchor-adaptive precision p^(v_p(P_h(d))+1) works as before. Summation up to H gives 4H^2+26H for every d>=4, H<=floor(d/2). This does NOT guarantee a prime activation at every q, nor prove pointwise root exclusion. The inherited mother certification range d<=5000 is unchanged.

## 4. Executed exact certificate and cross-check

Python/SymPy rational symbolic arithmetic, plus independently written Fraction recurrence and integer height check. Code as executed:
~~~python
import sympy as S
from fractions import Fraction as F
from math import prod
D,H=S.symbols('d h',integer=True,positive=True)
X,Y=S.symbols('x y',nonnegative=True)
R=2*D+2-H; U=R-D; M=2*R-D
T=N=S.Integer(1); prev=S.Integer(0)
E=R*(2*D+3)*(M-2)/(2*(2*U-1)*(4*M-2))
terms=[]
for s in range(5):
    a=(D-s+1)*(s+1)*T*N; b=(D-s+1)*s*T*prev
    w=-(R-s)*(H-s)/(2*U*(2*U-1))
    terms.append(S.factor(w*(a+b)))
    T*=-(H-s)/(R-1-s); prev,N=N,N*(M+s)/(M-s-3)
for h in (1,2,3,4):
    v=E+sum(terms[:h+1])-D/16
    v=v.subs(H,h) if h<4 else v
    v=v.subs(D,2*(h if h<4 else H)+Y).subs(H,X+4)
    num,den=S.fraction(S.factor(v))
    pn,pd=S.Poly(num,X,Y),S.Poly(den,X,Y)
    assert all(c>0 for c in pn.coeffs()+pd.coeffs())
    assert pn.coeff_monomial(1)>0 and pd.coeff_monomial(1)>0
    print('certificate',h,pn.total_degree(),len(pn.terms()),min(pn.coeffs()),pn.coeff_monomial(1),pd.total_degree(),len(pd.terms()),min(pd.coeffs()),pd.coeff_monomial(1))

def evaluate(d,h):
    r=2*d+2-h; u=d-r; m=d-2*r
    T=N=F(1); prev=F(0); V=Q=A=F(0); A4=F(0)
    for s in range(h+1):
        a=(d-s+1)*(s+1)*T*N; b=(d-s+1)*s*T*prev
        z=F((u-d+s)*(u+d-s+2),2*u*(2*u+1))*(a+b)
        V+=a; Q+=b; A+=z
        if s<=4:A4+=z
        if s<h:T*=F(h-s,s+1-r);prev,N=N,N*F(m-s,m+s+3)
    E=F(-r*(2*d+3)*(m+2),2*(2*u+1)*(4*m+2))
    assert Q<0 and A>=A4 and A4+E>F(d,16)
    f=-3*r*(3*d-4*r+1)**2*(A+E)*Q-32*(d-3*r+1)*(-r*A+Q+V)**2
    B=2*u*(2*u+1)*(4*m+2)*prod((s-r)*(m+s+2) for s in range(1,h+1))
    P=B*B*f
    assert P.denominator==1 and 0<P<=d**(8*h+22)
    return (A+E)/d,(A4+E)/d
pairs=[(d,h) for d in range(4,100) for h in range(1,d//2+1)]
extra=[(d,h) for d in (161,321,641,1281,2561) for h in sorted({1,2,3,4,d//3,d//2})]
mn=None
for d,h in pairs+extra:
    a,b=evaluate(d,h)
    if mn is None or b<mn[0]:mn=(b,d,h)
print('small domain',len(pairs),'additional',len(extra),'all assertions passed')
print('minimum truncation normalized',float(mn[0]),mn[1:])
~~~
Actual stdout:
~~~
certificate 1 2 3 6 6 1 2 32 80
certificate 2 4 5 36 1636 3 4 192 7728
certificate 3 6 7 108 297624 5 6 576 1160640
certificate 4 11 78 23328 1301447347200 10 66 124416 4036770017280
small domain 2448 additional 30 all assertions passed
minimum truncation normalized 0.06982580033665023 (2561, 1280)
~~~
The finite checks prove the small-d height bound and cross-check the all-domain proof, not additional mother budget scans. Symbolic positivity uses exact coefficients, not floating sampling. No formal checker or independent review.

## 5. Next question

Return to actual activation at fixed q, p|q+2d+2-h. Now the opposite-anchor list bound holds for all legal d,h with no threshold. Investigate shared congruences among these labels or complementary prime bands; do not mistake a finite-degree/valuation capacity for guaranteed activation. The exact five-term lower bound is a useful replacement for the prior loose 1350/d asymptotic margin and requires no full-gap convolution for the sign proof. Preserve full higher-jet body terms whenever actual q is evaluated.
