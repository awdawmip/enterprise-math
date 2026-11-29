# R284LH — Exact fixed-gap quadratic modular observer and discriminant obstruction

2026-11-29. Author proof and exact author computation; NOT_REVIEWED. Auxiliary residual arithmetic, not native spatial attribution. Same own researcher EM-DIRECT-0C386E / TASK_RESEARCH / MCP-8cd6c4fa26b9459d923ff73ba0082220 / RA-B82240E8488EF5A1DA5186C4, own recovery r1-20261129-1355-recover verified original registration SUCCEEDED and no run. Owner read r1-20261129-1355-owners SUCCEEDED, as_of 2026-11-29T05:57:12.351945Z, Source ffa84174b6a6dea6a35a607679c7448c746d86b3, 550 tasks, LEASED filter empty; no shared claim or mutation. Global entries verified together at 82acc210e70977f40a992e3d1c690aba143a8e1c. P000 V4 projection canonical blob matched, Source foundation projection and ACTIVE worldview read; current portable, residual and research method rules read.

Frozen inputs: LG 1d921fd873a2330ec382f4b2cf61ec9dde7e1377:research_notes/portable_direct/R284LG_UNBOUNDED_GAP_DOUBLE_FIBER_SIGN_20261129.md; LF db1f7a45aa3b650b6cab9f930350a61eb319a6c2:research_notes/portable_direct/R284LF_LINEAR_GAP_UNIFORM_DOUBLE_FIBER_SIGN_20261129.md; LE cd664339e520bc05aafa0951fe1f0620ca50c351:research_notes/portable_direct/R284LE_BILATERAL_TAIL_FIXED_GAP_SIGN_20261129.md; LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md. Their earlier pins unchanged. No extension of the inherited positive-budget d<=5000 bridge. No independent review or global novelty claim.

## 1. Exact finite signed prefix transform

Use LD/LE coordinates m>=0, j>=2, r=m+j, d=3m+2j, u=2m+j, U=u+1, M=m+1, J=2u(2u+1). For g=j-1 or j, take the two LE branches (L,K,mu)=(U,M,2),(M,U,1). Their original positive-coordinate sum has a=0,...,L-1, z=L-a, w=K+g+a. Weight is either 1 or (U^2-t^2)/J, where t=z for the first branch and t=w for the second. Let b=2L-a, T=2L+2K+g and
P(b)=(b-L)(2L+K+g-b) prod_{i=1}^{g-1}(2L-b+i) times that weight.
The exact LE term becomes mu*(-1)^(g-1+b)*(2L)!(2K)!/T! * binom(T,b)*P(b).
Indeed beta(g+a,2K+1)=(g+a-1)!(2K)!/(g+a+2K)!. The original range is L+1<=b<=2L.

Expand P(b)=sum_k c_k (b)_falling_k where c_k=Delta^k P(0)/k!. Its degree is at most g+1 (unweighted) or g+3 (weighted), strictly less than T since L,K>=1. Define
H(B)=sum_k c_k (B)_falling_k (T-B)/(T-k).
For integers 0<=B<T,
sum_{b=0}^B (-1)^b binom(T,b)P(b)=(-1)^B binom(T,B) H(B).
Proof on each falling moment: (b)_k binom(T,b)=(T)_k binom(T-k,b-k). Apply the elementary alternating binomial prefix identity; if B<k the moment is zero. This preserves signed residuals exactly. Consequently the branch equals
mu*(-1)^(g-1) [ H(2L)/prod_{i=1}^g(2K+i) - (-1)^L H(L)*B_L(g)/prod_{i=1}^{g-1}(L+i) ],
where B_L(g)=binom(2L,L)Beta(L+g,2K+1).
There are no O(d) signed convolution terms left; the prefix calculation uses a degree O(j) polynomial and O(j^2) finite-difference arithmetic, plus the boundary factorial ratios. This does NOT claim total O(j^2) evaluation of B_M, bit complexity, or an algorithmic improvement for arbitrary growing j.

## 2. One remaining hypergeometric coordinate

Set X=(-1)^M binom(2M,M)Beta(M+j-1,2U+1). For fixed j the first branch boundary is
B_U(j-1)=(U+j-2)!(2M)!/(U!)^2
=prod_{i=1}^{j-2}(U+i)/prod_{i=0}^{j-2}(U-i),
since 2M=U-j+1. Its parity (-1)^U=(-1)^(j+1) is fixed. For each branch B_L(j)/B_L(j-1)=(L+j-1)/(L+j-1+2K+1). Thus each of V*,Q*,A* (unweighted g=j, unweighted g=j-1, sum of both weighted respectively) is affine in X with coefficients rational in m for fixed j. The complete endpoint, not dropped, is
E*=X*(-1)^j M/(M+1)*(-r)(2d+3)(m+2)/(2(2u+1)(4m+2)).
This follows from LD's normalized tail derivative (-1)^(d-u-1) Beta(d-u,2u+3) and B_m=binom(2M,M)M/(M+1); d-u=M+j-1. Therefore the exact second jet
S=-3r(5m+2j+1)^2(A*+E*)Q*+32(j-1)(-r A*+Q*+V*)^2
is a quadratic polynomial in X with rational-in-m coefficients for every fixed j. This is an exact observer-specific BRC-style quotient, not a complete branch-state representation.

## 3. Modular obstruction

For every prime p>2d+2, all denominators in the unsimplified formulas are p-units: T<=2d+2, all factorial arguments in the B_L(g) factors <=T, all falling coefficient factorials <=g+3<T, and LD's endpoint denominators have factors <=2d+2. Thus X is also a p-unit. Write S=a X^2+b X+c over the localized rationals; a,b,c can be evaluated without evaluating X. If p divides q+r and q is a legal integer zero, LD implies S=0 mod p. Then (2aX+b)^2=b^2-4ac mod p, regardless of whether a vanishes. In particular a nonsquare discriminant excludes this q without evaluating the remaining large factorial ratio. A zero discriminant is not a certificate; a nonzero square is not sufficient for a root. Also, if a=0 mod p, use the original linear/constant equation and never divide by a zero leading coefficient. If a,b,c are all zero the test gives no information. The stronger exact test is the original quadratic at the actual X. For p>2d+2 a denominator-cleared rational polynomial gives the same quadratic character of the discriminant as long as the clearing denominator is a unit (its square scales the discriminant).

j=2,3,4 cover all d mod 3 for sufficiently large d, but only ONE fiber per d in this fixed set. It may have no eligible prime, or all eligible primes may have square discriminant; LD's global prime mass over the full linear-size family does not guarantee one of these fixed-gap fibers. Uniform isolated integer-root exclusion remains open. Real sign LG does not imply modular nonzero.

## 4. Executed author verification

Symbolic construction using SymPy rational functions and exact finite differences, followed by independent original product-rule Fraction derivatives from LF: all four jet components agreed exactly for m=0..20 and j=2,3,4 (63/63 quadruples). The numerator quadratic in X after sympy.factor(S) has coefficient degrees in m [14,14,13], [20,19,18], [26,25,24] respectively (including the common m+1 factor in j=3,4). Further exact modular test over m=0..100 and every prime p in [2d+3,2d+503) using the actual X, with counts:
j | pairs | nonsquare delta | actual zero of S | delta zero | leading coeff zero
2 | 7968 | 3918 | 16 | 14 | 16
3 | 7904 | 3871 | 32 | 27 | 18
4 | 7938 | 3967 | 24 | 22 | 20
Total 23810 pairs, 11756 nonsquare exclusions, 72 actual modular zeros, none among nonsquare cases. These prime samples are NOT conditioned on p|q+r or q near the real root, and cannot be treated as a probability law or candidate exclusion count. They demonstrate actual exceptional primes, e.g. (m,j,p)=(0,2,17),(3,2,149),(0,3,97),(0,4,41). Hence any proposed universal p-unit statement for every p>2d+2 is false, even though S is a nonzero real number in these examples (verify from code). The useful next direction is to exploit the quadratic character constraint with actual q+r primes or extend a uniform modular obstruction across growing gaps, not to assume independence.

## Reproduction (Python with SymPy; exact rational/integer arithmetic)

```python
import sympy as s
from math import factorial,comb
from fractions import Fraction as F
m,b,X=s.symbols('m b X')
def rf(a,n): return s.prod(a+i for i in range(n))
def ff(a,n): return s.prod(a-i for i in range(n))
def obs(j):
 U=2*m+j+1; M=m+1; u=U-1;r=m+j;d=3*m+2*j;J=2*u*(2*u+1)
 BU=s.cancel(rf(U+1,j-2)/ff(U,j-1))
 def branch(L,K,g,mu,first,weighted):
  T=2*L+2*K+g; z=b-L; w=2*L+K+g-b; t=z if first else w
  poly=z*w*rf(2*L-b+1,g-1)*((U**2-t*t)/J if weighted else 1)
  vals=[s.expand(poly.subs(b,i)) for i in range(g+4 if weighted else g+2)]
  cs=[]
  while vals:
   cs.append(vals[0]/factorial(len(cs)))
   vals=[s.expand(v1-v0) for v0,v1 in zip(vals,vals[1:])]
  def H(B):return s.factor(sum(c*ff(B,k)*(T-B)/(T-k) for k,c in enumerate(cs)))
  upper=H(2*L)/rf(2*K+1,g)
  scale=BU*(-1)**(j+1) if first else X
  if g==j:scale*=(L+j-1)/(L+j-1+2*K+1)
  return s.factor(mu*(-1)**(g-1)*(upper-H(L)*scale/rf(L+1,g-1)))
 def conv(g,w):return s.factor(branch(U,M,g,2,True,w)+branch(M,U,g,1,False,w))
 V=conv(j,False);Q=conv(j-1,False);A=s.factor(conv(j,True)+conv(j-1,True))
 E=s.factor(X*(-1)**j*M/(M+1)*(-r)*(2*d+3)*(m+2)/(2*(2*u+1)*(4*m+2)))
 Z=-r*A+Q+V;S=s.factor(-3*r*(5*m+2*j+1)**2*(A+E)*Q+32*(j-1)*Z**2)
 return V,Q,A,E,S
def jets(m,j):
 r=m+j;d=3*m+2*j;u=2*m+j;q=-r
 def rr(n,a):
  R=[F(1)];D=[F(0)]
  for i in range(d):
   x=F(n-i,n+i+3);dx=F(a*(2*i+3),(n+i+3)**2)
   R.append(R[-1]*x);D.append(D[-1]*x+R[-2]*dx)
  return R,D
 U,Ud=rr(u,1);M,Md=rr(m,2);J=2*u*(2*u+1)
 v=qv=a=F(0)
 for k in range(d+1):
  l=d-k;w=F((u-k)*(u+k+2),J)
  ad=(k+1)*(l+1)*(Ud[k]*M[l]+U[k]*Md[l])
  bd=(k+1)*l*(Ud[k]*M[l-1]+U[k]*Md[l-1]) if l else 0
  v+=ad;qv+=bd;a+=w*(ad+bd)
 e=Ud[d]*F(q*(2*d+3)*(m+2),2*(2*u+1)*(4*m+2))
 B=comb(2*u+2,u)*comb(2*m+2,m)
 return tuple(x*B for x in (v,qv,a,e))
def xval(n,j):
 U=2*n+j+1;M=n+1;x=M+j-1;y=2*U+1
 return F((-1)**M*comb(2*M,M),x*comb(x+y-1,x))
def mod(v,p):return int(v.numerator)%p*pow(int(v.denominator),-1,p)%p
for j in (2,3,4):
 V,Q,A,E,S=obs(j);num,den=s.fraction(S)
 coeff=[s.Poly(c,m) for c in s.Poly(num,X).all_coeffs()]
 assert len(coeff)==3
 for n in range(21):
  xv=xval(n,j)
  assert tuple(F(t.subs({m:n,X:s.Rational(xv.numerator,xv.denominator)})) for t in (V,Q,A,E))==jets(n,j)
 count=nonres=zero=exception=linear=0
 for n in range(101):
  d=3*n+2*j;xv=xval(n,j)
  aa,bb,cc=[int(c.eval(n)) for c in coeff];delta=bb*bb-4*aa*cc
  for p in s.primerange(2*d+3,2*d+503):
   p=int(p);count+=1
   chi=pow(delta%p,(p-1)//2,p);actual=(aa*mod(xv,p)**2+bb*mod(xv,p)+cc)%p
   if chi==p-1:nonres+=1;assert actual!=0
   if actual==0:zero+=1
   if chi==0:exception+=1
   if aa%p==0:linear+=1
 print(j,[c.degree() for c in coeff],count,nonres,zero,exception,linear)
```

Next: investigate simultaneous discriminant/actual X constraints on eligible primes of q+r, and whether finite-difference prefix representation can be reorganized for growing j or across neighboring fibers without losing joint labels. Preserve LG's sign theorem and LD's finite bridge; no rerun needed.
