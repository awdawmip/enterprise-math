# R284NA — Growing-gap resultant nonidentity and subquadratic exceptional-label bound

2026-12-01. Author proof with exact rational symbolic checks; NOT_REVIEWED. Ordinary auxiliary arithmetic in the declared MY/MZ observer scope, not native X6 or heartbeat/BRC-Shor attribution. Retain joint budget/label incidence and residuals. No shared task mutation, formal Result, or claim. Existing registration r1-20261124-0256-r284gd-session-v1 SUCCEEDED, EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4. Owner read r1-20261201-1203-owner-leased-read SUCCEEDED, as_of 2026-12-01T04:05:03.764877Z, 552 tasks, zero LEASED, execution_authorized=false. Source changed during observation; this is an as-of read, not fresh write authority. Global entry blobs matched immutable main@4ba68fefc4b259b9d1d68fc1ab0f47b683274934; global P000 V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source V5 and companion/worldview/portable rules read.

Frozen predecessor MZ@551ce81d30fecaf26b23b46e13207bd3bce5b81d:research_notes/portable_direct/R284MZ_SHORT_GAP_RESULTANTS_AND_FULL_BAND_5303_20261201.md (blob 1e71085fa81bee934eceb87f00c81a127ae91ebd); MY and its scientific pins unchanged. MV@2c56eac8b604d22983d3ad059c7e56ec910192b5 and MW@4cc18fbbbe23dfec875a501a85f331aecd4668c6 supply and CRT capacity at original scope (source notes read). This increment does not rerun the finite root-band scan or change its reported d<=5303 boundary.

## 1. Formal specialization with a growing gap

Use MZ's rational observation f_r(x) and affine transfer t_r(x)=alpha_r x+beta_r over Q(d,r), replacing h with 2d+2-r in the formal polynomial, m=d-2r, u=d-r. The following argument takes place over the real/complex numbers for a formal specialization, not in a legal finite-field observation. It proves nonidentity and nonvanishing of the integer resultant at r=1 for all sufficiently large positive integers d and every 1<=s<=eta*d, for some absolute eta>0. In particular R_s(d,1) is a nonzero polynomial for every fixed positive s, removing MZ's finite gap cutoff.

Let eps=1/d, y=r/d, H=h/d=2+2eps-y, M=m/d=1-2y, U=u/d=1-y, Lambda=lambda/d=6y-4-4eps. Put Xbar_j=X_j/d^j, Ybar_j=Y_j/d^j, and Vbar=V/d^2 etc. Each Xbar_j is affine in x with coefficients rational in (y,eps), regular near (0,0) for j<=6. Indeed the normalized moment polynomial is
  (H-z)(M-z)(z+eps)^j-(z-y)(M+z+2eps)z^j,
with leading coefficient Lambda+j eps, bounded away from zero in a small closed neighborhood. The normalized RHS is y(M+2eps) for j=0, zero otherwise. At (0,0) this polynomial is (2-4z)z^j; hence Xbar_j=2^(-j)x there. The constant coefficient of each Xbar_j is divisible by y in the local rational ring, by induction from Xbar_0=x and the RHS.

The normalized Y0 formula is
  [(Lambda(M+2eps)-(HM+y(M+2eps)))x+(y-H-Lambda)(M+2eps)]/[2(M+eps)(y-M-eps)].
The other moments satisfy
  Ybar_(j+1)=(M+eps)Ybar_j-(M+2eps)(Xbar_j-1_(j=0))-Xbar_(j+1).
All are regular near (0,0); Ybar_0=3x-1 and Ybar_j=3*2^(-j)x there for j>=1. The normalized V,Q weights are (1+eps-z)(z+eps) and (1+eps-z)z. The A weight adds (z-y)(H-z), and denominator 2U(2U+eps). It follows that at the origin Vbar=x/4, Qbar=3x/4, Abar=3x/16 (Y0 constant does not contribute at the origin). Their constant terms are O(y+eps) uniformly, by regularity; Ebar=O(y eps) since
  Ebar=-y eps(2+3eps)(M+2eps)/[2(2U+eps)(4M+2eps)].
These estimates are coefficientwise, not just at fixed x.

Writing Bbar=Vbar+Qbar, the exact normalized observation is
 f_r(x)/(r d^6) = -3(3-4y+eps)^2(Abar+Ebar)Qbar
   -32(1-3y+eps)[y Abar^2-2eps Abar Bbar+(eps/r) Bbar^2].
For integer r>=1, eps/r<=eps. Its quadratic coefficient tends uniformly to -243/64 as y+eps tends to zero, its linear coefficient is O(y+eps), and its constant coefficient is O((y+eps)^2). Thus all complex roots of f_r satisfy |x|<=C(y+eps) for 1<=r<=eta0*d and d large, with absolute C,eta0>0. This follows directly by dividing by the bounded-away-from-zero quadratic coefficient and applying the quadratic formula. In particular every fixed-r root is O(1/d).

For the transfer, the normalized six-factor weight is
  (H-z)(y-z)(M-z)(M-z-eps)(M+z+eps)(M+z+2eps)
with denominator H*y*M*(M-eps)*(M+eps)*(M+2eps). Its x coefficient times y is regular and at (0,0) equals -27/128, by substituting z=1/2 in the weight and dividing by 2. Its constant coefficient is regular because all Xbar_j constant terms contain y. Consequently for sufficiently small eta0 and large d there exist absolute a>0,B<infinity with
  |alpha_r|>=a*d/r, |beta_r|<=B
uniformly for 1<=r<=eta0*d. All formal denominators used by MZ, including the six pivots, are nonzero on this region. Shrinking eta0 ensures |alpha_r|>=2.

## 2. Exact starting separation and subsequent escape

For r=1,2 define the center c_r=-b/(2a) and squared radius v_r=(b^2-4ac)/(4a^2) of the roots of f_r=a x^2+b x+c. Exact rational expansion (reproducible checker below) gives
 c_1=1/(2d)+1/(6d^2)+O(d^-3),
 v_1=-32/(2187d^5)+O(d^-6),
 alpha_1=-27d/128+783/512+O(d^-1),
 beta_1=27/256+133/(1024d)+O(d^-2);
 c_2=1/d+1/(3d^2)+O(d^-3),
 v_2=-256/(2187d^5)+O(d^-6),
 alpha_2=-27d/256+1269/1024+O(d^-1),
 beta_2=27/256+159/(1024d)+O(d^-2).

The two roots x_1=c_1+O(d^-5/2), including their complex displacement, both satisfy
 x_2=t_1(x_1)=55/(64d)+O(d^-3/2).
The coefficient differs from 1 of both roots at r=2, so no common root for gap 1. Then
 x_3=t_2(x_2)=243/16384+O(d^-1/2).
All roots at r=3 are O(1/d); no common root for gap 2. Since |alpha_3|>=a*d/3, |beta_3|<=B, both |x_4| tend to infinity at least linearly with d.

Choose a fixed threshold M0>B+1 and larger than the uniform upper bound for all roots of f_r in 1<=r<=eta0*d. For d sufficiently large both transported roots at r=4 have modulus >=M0. Subsequently |t_r(x)|>=2|x|-B>=M0 whenever |x|>=M0, for every r in that region. Thus neither transported root can meet a root at any r>=4 in that region. Since every leading coefficient and transfer slope is nonzero, both quadratic polynomials in the padded resultant genuinely have degree two; absence of a common complex root implies a nonzero resultant. MZ's cleared denominators are nonzero here. Taking eta=eta0/2 and d sufficiently large proves R_s(d,1)!=0 for every 1<=s<=eta*d, simultaneously. No effective numerical threshold claimed.

## 3. Uniform height and arithmetic count for growing gaps

Retain the actual MZ cleared polynomial choices: U_r of x-degree <=2 and parameter degree <=27; the one-step affine numerator pair and denominator of parameter degree <=12. All are fixed integer polynomials before shift. Write ||.||_1 for the sum of absolute coefficients, also for a matrix by summing entries. For a fixed polynomial of degree D and fixed coefficients, substitution r=1+i increases its norm in d,x by at most a fixed constant times (i+2)^D. Composition of affine rational maps is represented by multiplication of upper triangular 2x2 polynomial matrices with entries A,B,0,C. Submultiplicativity and the product over i=0..s-1 give log of the composed norm O((s+1)log(s+2)), with absolute constants independent of d,s. Substituting the composition into the shifted quadratic and multiplying by C_s^2 gives the same log-height bound (only fixed degree two operations); the Sylvester determinant is a fixed degree four expression in coefficient triples. Thus for H_s(d)=R_s(d,1),
 deg H_s<=108+48s, log max(1,||H_s||_1)=O((s+1)log(s+2)).
This counts the actual unreduced integer representation, with no unproved cancellation or division.

For d sufficiently large and 1<=s<=eta*d, section 2 ensures H_s(d) is a nonzero integer. Its log absolute value is O((s+1)log d), by the height and degree bounds. Therefore at most O(s+1) distinct primes p>d divide H_s(d) (their product is at least d to their count). For any other eligible p, R_s(d,r) is nonzero as a polynomial in r modulo p, degree <=108+48s. Legal r is in one interval shorter than p. Hence at most 108+48s starting r's of regular chains can be true bad pairs. Each of MY's at most six singular positions excludes at most s+1 starts. Exceptional primes may each contribute O(d) starts. With O(d/log d) eligible primes, the total number C_s(d) of same-prime actual zero pairs separated by s satisfies
  C_s(d)=O(d(s+1))
uniformly throughout 1<=s<=eta*d. Unlike MZ's O_s(d), the implicit constant is absolute. This also accounts for all singular chains, not just regular ones.

Let T_d be total legal labels, K_d bad labels. T_d=O(d^2/log d) by the prime count and legal interval length. Partition each prime's legal interval into blocks of L+1 consecutive labels, 1<=L<=eta*d. A block with k bad labels has k<=1+binom(k,2). Therefore
  K_d <= T_d/(L+1)+O(d/log d)+sum_{s=1}^L C_s(d)
      <= O(d^2/(L log d)+d L^2).
Take L=floor((d/log d)^(1/3)), which eventually lies in the permitted range. This yields
  K_d=O(d^(5/3)/(log d)^(2/3)).
In particular K_d=o(d^2/(log d)^2), and, using the inherited lower bound T_d=Theta(d^2/log d), K_d/T_d=O((log d/d)^(1/3)). This is a growing-gap estimate, not merely an arbitrary-fixed-gap density argument.

## 4. Mother-objective reduction via MV/MW

For all sufficiently large d, MV gives the uniform pointwise supply S_min>=c' d/log d with fixed c'>0 (as stated and proved in pinned MV; this new proof does not independently rederive that prime estimate). Let E_d be budgets with no unit-anchor nonzero witness. MW's CRT collision capacity gives |E_d|<=K_d(S_min-1)/(S_min^2-K_d) when K_d<S_min^2. The new K bound establishes this inequality eventually without a further unproved exceptional-count hypothesis. Consequently, on the inherited MV/MW and root-band reduction,
  |E_d|=O(d^(2/3)(log d)^(1/3)).
This is an asymptotic reduction to sublinear many budgets out of Theta(d^2), not a proof that E_d is empty. No higher precision residual capacity or independence is assumed. Every remaining budget retains its original cofactor and joint observation obligations. Finite certification through d=5303 unchanged; no new finite scan claimed.

## 5. Executed exact rational checker

Python 3 / SymPy exact rational polynomial arithmetic. This reconstructs MZ's observation and transfer for r=1,2 and checks the eight remainder degrees by exact polynomial degree after rational cancellation (not floating-point fitting). The uniform estimates and counting argument above are human proofs, not a finite extrapolation. Source used in local run had the same recurrences; the following is its combined standalone form.

```python
import sympy as S
from math import comb
d,x,z=S.symbols('d x z')
def ft(r):
    h=2*d+2-r; m=d-2*r; u=d-r; la=r-h-2*m-2
    X=[x]
    for j in range(6):
        c=[0]*(j+3)
        for i in range(j+1):
            b=comb(j,i); c[i]+=b*h*m; c[i+1]-=b*(h+m); c[i+2]+=b
        c[j]+=r*(m+2); c[j+1]-=m+2-r; c[j+2]-=1
        assert S.expand(c[j+2])==0 and S.expand(c[j+1]-la-j)==0
        X.append(S.cancel(((r*(m+2) if j==0 else 0)-sum(c[i]*X[i] for i in range(j+1)))/(la+j)))
    Y=[S.cancel(((la*(m+2)-(h*m+r*(m+2)))*X[0]+r*(m+2)-h*(m+2)-la*(m+2))/(2*(m+1)*(r-m-1)))]
    for j in range(4):
        Y.append(S.cancel((m+1)*Y[j]-(m+2)*(X[j]-(1 if j==0 else 0))-X[j+1]))
    w=(d+1-z)*(z+1); q=(d+1-z)*z
    def dot(w,xx): return sum(c*xx[i[0]] for i,c in S.Poly(w,z).terms())
    V=S.cancel(dot(w,X)); Q=S.cancel(dot(q,Y))
    A=S.cancel((dot(w*(z-r)*(h-z),X)+dot(q*(z-r)*(h-z),Y))/(2*u*(2*u+1)))
    E=-r*(2*d+3)*(m+2)/(2*(2*u+1)*(4*m+2))
    Z=S.cancel(-r*A+Q+V); k=3*d-4*r+1
    F=S.Poly(S.cancel(-3*r*k*k*(A+E)*Q-32*(d-3*r+1)*Z*Z).as_numer_denom()[0],x)
    T=S.cancel(dot((h-z)*(r-z)*(m-z)*(m-z-1)*(m+z+1)*(m+z+2),X)/(h*r*m*(m-1)*(m+1)*(m+2)))
    return F,T
def degree_at_infty(v):
    if v==0: return -S.oo
    n,b=S.cancel(v).as_numer_denom()
    return S.Poly(n,d).degree()-S.Poly(b,d).degree()
R=S.Rational
for r,center,radius2,alpha,beta in [
    (1,1/(2*d)+1/(6*d**2),-R(32,2187)/d**5,-27*d/128+R(783,512),R(27,256)+R(133,1024)/d),
    (2,1/d+1/(3*d**2),-R(256,2187)/d**5,-27*d/256+R(1269,1024),R(27,256)+R(159,1024)/d)]:
    f,t=ft(r); a,b,c=[f.nth(i) for i in (2,1,0)]
    for name,actual,expected,max_degree in [
        ('center',-b/(2*a),center,-3),('radius2',(b*b-4*a*c)/(4*a*a),radius2,-6),
        ('alpha',t.diff(x),alpha,-1),('beta',t.subs(x,0),beta,-2)]:
        deg=degree_at_infty(S.cancel(actual-expected))
        assert deg<=max_degree,(r,name,deg)
        print(r,name,expected,'remainder_degree',deg)
print('mapped center 1/d coefficient',-R(27,128)/6+R(783,512)/2+R(133,1024))
print('second transfer limit',R(27,256)*(1-R(55,64)))
```

Actual output:
```
1 center 1/(2*d) + 1/(6*d**2) remainder_degree -3
1 radius2 -32/(2187*d**5) remainder_degree -6
1 alpha 783/512 - 27*d/128 remainder_degree -1
1 beta 27/256 + 133/(1024*d) remainder_degree -2
2 center 1/d + 1/(3*d**2) remainder_degree -3
2 radius2 -256/(2187*d**5) remainder_degree -6
2 alpha 1269/1024 - 27*d/256 remainder_degree -1
2 beta 27/256 + 159/(1024*d) remainder_degree -2
mapped center 1/d coefficient 55/64
second transfer limit 243/16384
```

## 6. Next
Exploit the sublinear unresolved budget count by an independent complementary coarse-prime observer or higher-order cofactor candidates; seek improved exceptional-prime counting or multi-gap capacity to reduce E_d to O(1) or zero. In particular, the next needed bound concerns actual same-budget intersections, not merely vanishing density of single labels. Do not declare universal exclusion or a finite numerical threshold without that evidence.
