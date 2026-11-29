# R284LN — Edge-prime reflection and exact full-moment anchors

2026-11-29. Author proof and exact author computation; NOT_REVIEWED. Auxiliary number-theoretic observer, not native spatial attribution. Own existing EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4; recovery r1-20261129-2058-recovery-read-v1 returned original registration SUCCEEDED, no runs, metadata only. Previous inventory r1-20261129-2001-owner-leased-v1 now SUCCEEDED. Fresh inventory r1-20261129-2058-owner-leased-v1 SUCCEEDED, as_of 2026-11-29T13:00:40.688066Z, Source 1cb67334f787c289b1bf034d6dfb030aba37b787, 550 tasks, LEASED filter empty, read snapshot only. No shared CLAIM/Task/Result mutation. Global canonical entry snapshot 14a84b24556b4972cd0891e93b578218f6f5b955; current EM normative read fafea705487914334695622b9aa28dc6a278c191. Global V4 P000 projection matched canonical blob; Source P000/foundation, ACTIVE worldview, research entries, portable and residual protocols consulted.

Frozen science: LM 1b2707f5a73c46aed65cd413e775eff36b36f89f:research_notes/portable_direct/R284LM_UNIT_ROOT_COUNTS_AND_RECTANGULAR_HEIGHT_20261129.md; LJ 076cf1bae13d18d33261cbb29ffa2528724c6efe:research_notes/portable_direct/R284LJ_CONSTANT_STATE_AFFINE_FIBER_TRANSPORT_20261129.md; LH 425f7d99a96f3b1f8e164ec66618f8c0a8ab6413:research_notes/portable_direct/R284LH_FIXED_GAP_QUADRATIC_MODULAR_OBSERVER_20261129.md; LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md. Their underlying pins unchanged; inherited d<=5000 positive-budget bridge not rerun.

## 1. Reflection at the edge prime

Let m>=0, j>=2, d=3m+2j, r=m+j, U=2m+j+1, M=m+1, u=U-1, g=j-1>=1. Suppose p=2d+3 is prime. Thus p=2U+2M+2g+1. Work in F_p; every denominator below is a unit. For each ordered stream (L,K)=(U,M),(M,U), define

f_h(a)=(-1)^a binom(2L,a) Beta(h+a,2K+1), 0<=a<=2L, h=g,g+1.

Wilson's theorem gives (n!)^{-1}=(-1)^{n+1}(p-1-n)! in F_p for 0<=n<p. Substituting n=h+a+2K, cancelling a! and (2L-a)!, yields

f_h(a)=(-1)^{h+1}(2L)!(2K)! (a+1)_{rising h-1} (2L-a+1)_{rising (2g-h)}.

All arguments and factorial indices are admissible: h<=g+1, and 2L+2K+g+1<=p-1 since g>=1. Reflection exchanges h=g and h=g+1, with opposite sign:

f_{g+1}(a)=-f_g(2L-a).

The LH branch multipliers mu*(-1)^{h-1} (mu=2 or 1) also change sign. Set t=a-L and C0=K+L+g=-1/2 mod p. The unweighted lower-half weight for h=g is (L-a)(K+g+a)=-t(C0+t)=t/2-t^2. The reflected upper-half weight for h=g+1 is (a-L)(K+g+1+2L-a)=t(C0+1-t)=t/2-t^2. The middle term is zero. Thus the two complementary gaps join to a full sum with polynomial w(t)=t/2-t^2, with no missing endpoint. For the first stream the LH extra weight is (U^2-t^2)/J; for the second it is (U^2-(t-1/2)^2)/J, J=2(U-1)(2U-1): the reflected second-coordinate weight has opposite signed argument and hence the same square. This is exact for the ACTUAL branch values at their factorial coordinate, not an identity in the freely varied formal X.

Write G=Beta(g,2U+2M+1), C=(-1)^{g-1}G. Both streams have the same full sum G, by the beta integral and finite binomial identity. If R_L(P)=sum_{a=0}^{2L} P(a-L) f_g(a)/G, we obtain
(V*+Q*)/C = 2 R_U(w)+R_M(w),
A*/C = [2 R_U(w(t)(U^2-t^2))+R_M(w(t)(U^2-(t-1/2)^2))]/J.
E*=0 exactly because p=2d+3; W*=A*. Q* by itself still has the original incomplete signed branch and must be retained.

## 2. Full moments and rational anchors

For k<=3, telescope the LJ ratio
(a+1)(a+c)f_g(a+1)=(a-2L)(a+g)f_g(a), c=g+2K+1.
At full cutoff 2L the boundary term vanishes. With normalized moments F_i=sum a^i f_g(a)/G, F_0=1, and c=-2L-g in the edge field,
sum_i [a^i]((a-2L)(a+g)(a+1)^k-a^{k+1}(a+c-1)) F_i=0.
Highest surviving coefficient is k+2g+1, nonzero for k=0..3 since p>=4g+7. This uniquely gives

F1=2Lg/(2g+1)
F2=Lg(2L+1)/(2g+1)
F3=Lg(4L^2g+8L^2+6Lg+6L+1)/((2g+1)(2g+3))
F4=Lg(2L+1)(2L^2g+6L^2+5Lg+3L-g)/((2g+1)(2g+3)).

Evaluate the polynomial w and the two weighted polynomials in these moments. For explicit reproducibility the three evaluations (weighted ones already divided by J) are:
R_L(w)=-L(2L+2g+1)/(2(2g+1));
R_L(w(U^2-t^2))/J=L(2L+2g+1)(3L^2+3Lg-2U^2g-3U^2-g)/(4(U-1)(2U-1)(2g+1)(2g+3));
R_L(w(U^2-(t-1/2)^2))/J=L(2L+2g+1)(12L^2+12Lg+12L-8U^2g-12U^2+2g+3)/(16(U-1)(2U-1)(2g+1)(2g+3)).

Here U=2M+g and 3M+2g=-1/2, so M=-(4g+1)/6 and U=-(g+1)/3 in F_p. Combining the two streams yields the following anchors:
(V*+Q*)/C=(g+1)(4g+1)/(6(2g+1)),
A*/C=g(g+1)(4g+1)/(12(2g+1)(2g+3)),
Z*/C=-(g+1)(4g+1)(2g^2-25g-36)/(72(2g+1)(2g+3)).
Here Z*=-r A*+Q*+V*, r=M+g=(2g-1)/6. These rational simplifications were derived by symbolic expansion. C is a unit by its factorial representation, and 0<g,g+1,4g+1<p; thus V*+Q* and A*=W* are NONZERO at the actual coordinate for every legal edge prime. This rules out joint rank zero there, even though rank one can occur (LM). It also shows Z*=0 iff 2g^2-25g-36=0 mod p.

## 3. Remaining incomplete scalar and exact obstruction

Using the full LD second jet, S=-3r(5m+2j+1)^2 A*Q*+32g(Z*)^2, all factors of 3r(5m+2j+1)^2 A* are units (3, r, 5m+2j+1 in [1,p-1]; A* above). Therefore

S=0 iff Q*/C = 16(g+1)(4g+1)(2g^2-25g-36)^2 / [3(2g-1)(2g+1)(2g+3)(8g+17)^2] mod p.

The last denominator is a unit since 8g+17=-6(5m+2j+1). This is a single incomplete scalar congruence with explicit rational target, not a proof of universal edge nonvanishing. Exact evaluation of Q* by LJ truncated moment gives a further expression: for h=g, B=f_g(L), F0=sum_{a=0}^L f_g(a) (unnormalized),
sum_{a=0}^L w(a-L)f_g(a)=
-L[B L(L+g)+F0(2Lg+2L+2g^2+3g+1)]/[2(g+1)(2g+1)].
Hence Q* is a signed linear combination of two incomplete totals and two explicit boundaries, retaining stream labels. The edge anchors do not give a formal-X identity or uniform primitivity. In particular the actual value of S can vanish even though A* and V*+Q* cannot.

## 4. Executed author verification

Independent original LD product derivative, exact modular integers; every p=2d+3 prime, 4<=d<=700, and every legal fiber. 11,581 cases. All three rational anchors and the scalar equivalence verified; A*, V*+Q* nonzero throughout. 19 actual S=0 and 20 Z*=0, disjoint in this finite scan. The 19 actual zeros (m,j,p,Q*,A*,Z*) are:
(0,5,23,14,2,1); (5,2,41,8,33,17); (11,5,89,58,42,4); (26,5,179,11,25,168); (11,43,241,219,161,167); (46,38,431,274,153,377); (50,47,491,201,71,387); (62,32,503,478,414,464); (7,131,569,327,518,240); (99,5,617,504,252,475); (1,152,617,161,14,546); (105,10,673,7,633,151); (1,191,773,130,108,546); (157,2,953,148,450,613); (76,128,971,516,367,658); (132,47,983,809,908,208); (104,151,1231,1115,513,611); (166,76,1303,264,632,105); (183,70,1381,1260,174,701).
These are actual-coordinate modular zeros, not formal identically zero quadratics and not certified root-adjacent positive q labels. The smallest counterexample d=10,m=0,j=5,p=23 invalidates universal edge actual nonvanishing. Neither this finite scan nor the anchors establishes uniform nonzero Q or exclusion of all q.

Reproduction (executed Python, semantically equivalent formatting):
```python
from sympy import primerange
from collections import Counter
counts=Counter(); examples=[]; zeroz=[]
for p in primerange(11,1404):
 p=int(p); d=(p-3)//2
 iv=[0]*p;iv[1]=1;f=[1]*p;fi=[1]*p
 for i in range(1,p):
  if i>1:iv[i]=p-p//i*iv[p%i]%p
  f[i]=f[i-1]*i%p;fi[i]=fi[i-1]*iv[i]%p
 def choose(n,k):return f[n]*fi[k]*fi[n-k]%p
 def norm(n,k):
  if k<=n:return choose(2*n+2,n-k),0
  i=k-n;return 0,(-1)**(i-1)*iv[i]*iv[choose(2*n+i+2,i)]%p
 for j in range(2,d//2+1):
  if (d-2*j)%3:continue
  m=(d-2*j)//3;u=2*m+j;r=m+j;g=j-1;U=u+1;M=m+1
  V=Q=A=0;J=iv[2*u]*iv[2*u+1]%p
  for k in range(d+1):
   l=d-k;a,da=norm(u,k);b,db=norm(m,l)
   ad=(k+1)*(l+1)*(da*b+2*a*db)
   if l:b,db=norm(m,l-1);bd=(k+1)*l*(da*b+2*a*db)
   else:bd=0
   V=(V+ad)%p;Q=(Q+bd)%p;A=(A+(u-k)*(u+k+2)*J*(ad+bd))%p
  G=f[g-1]*f[2*U+2*M]*fi[g+2*U+2*M]%p;C=(-1)**(g-1)*G%p
  vq=C*(g+1)*(4*g+1)*iv[6]*iv[2*g+1]%p
  aa=C*g*(g+1)*(4*g+1)*pow(12,-1,p)*iv[2*g+1]*iv[2*g+3]%p
  zz=-C*(g+1)*(4*g+1)*(2*g*g-25*g-36)*pow(72,-1,p)*iv[2*g+1]*iv[2*g+3]%p
  assert (V+Q)%p==vq and A==aa
  Z=(-r*A+Q+V)%p;assert Z==zz and A!=0 and vq!=0
  S=(-3*r*(5*m+2*j+1)**2*A*Q+32*g*Z*Z)%p
  crit=32*g*Z*Z*pow(3*r*(5*m+2*j+1)**2*A,-1,p)%p
  crit2=16*(g+1)*(4*g+1)*(2*g*g-25*g-36)**2*pow(3*(2*g-1)*(2*g+1)*(2*g+3)*(8*g+17)**2,-1,p)%p
  assert crit==C*crit2%p and (S==0)==(Q==crit)
  counts['fibers']+=1
  if S==0:counts['zero']+=1;examples.append((m,j,p,Q,A,Z))
  if Z==0:counts['Zzero']+=1;zeroz.append((m,j,p,Q,S))
print(counts,examples,zeroz)
```

## Next

Use reflected full-moment anchors to constrain edge formal rank-one scalar residual (not conflate actual evaluation with formal identity); study remaining incomplete Q scalar only if needed. Edge p alone cannot guarantee exclusion; focus on weighted effective prime mass on actual LD root-adjacent candidates and other prime labels, or a uniform argument for formal primitivity. No change to inherited d<=5000 bridge. NOT_REVIEWED.
