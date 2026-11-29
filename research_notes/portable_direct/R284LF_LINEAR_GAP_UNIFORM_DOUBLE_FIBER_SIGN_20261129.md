# R284LF - Uniform linear-gap signed-tail asymptotics and density-one exact double fibers

2026-11-29. Author proof and exact rational author checks; NOT_REVIEWED. Auxiliary residual arithmetic, not native spatial attribution. Own existing session MCP-8cd6c4fa26b9459d923ff73ba0082220 / EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4: recovery r1-20261129-1205-recover and original registration r1-20261124-0256-r284gd-session-v1 verified; no run. Owner query r1-20261129-1205-owners SUCCEEDED, 2026-11-29T04:06:30.970924Z, 550 tasks, empty LEASED filter, no shared claim or state mutation. Global main entry blobs jointly verified at 6e6b3ec452ccf411ead342eb5d819187fe550004; P000 V4 projection original blob matched; Source foundation projection, ACTIVE worldview, portable, residual, informed research and current method read. Frozen inputs: LE cd664339e520bc05aafa0951fe1f0620ca50c351:research_notes/portable_direct/R284LE_BILATERAL_TAIL_FIXED_GAP_SIGN_20261129.md; LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md and its unchanged scientific pins. This is a strict expansion of LE fixed-gap scope. No new positive-budget finite bridge or independent review. Prior bridge through d=5000 is inherited.

## 1. Statement

For every fixed real C>0, uniformly for integers m tending to infinity and 4<=j<=Cm, put r=m+j, d=3m+2j, u=2m+j, U=u+1, M=m+1, H=U+M+j-1, x=U+j-1, y=2M+1. Let V*,Q*,A*,E*,Z*,S be exactly the LE/LD normalized derivatives and second jet, i.e. Z*=-r A*+Q*+V* and S=-3r(5m+2j+1)^2(A*+E*)Q*+32(j-1)(Z*)^2. Define the positive exact rational scale

alpha_m=x/(x+y), B0=binom(2U,U) Beta(x,y),
T=2H B0 alpha_m/(1+alpha_m)^2,

and t=j/m, alpha=(1+t)/(2+t). Then

V*/T=-alpha+O_C(1/m),
Q*/T=1+O_C(1/m),
A*/T=(1-alpha)/4+O_C(1/m),
E*/T=O_C(exp(-c m)) (for some c>0, polynomial factors absorbed).

In particular

S/(m^3 T^2)=G(t)+O_C(1/m),
G(t)=-3(1+t)(5+2t)^2(1-alpha)/4 + 2t(1+t)^2(1-alpha)^2.

For t>=0 the ratio of the nonnegative second term to the absolute first term is (8/3)t(1+t)(1-alpha)/(5+2t)^2 <=1/15, since (1+t)(1-alpha)=(1+t)/(2+t)<=1 and t/(5+2t)^2<=1/40. The latter follows from (5-2t)^2>=0. Hence G(t)<0 uniformly away from zero on each compact t interval. For every C, there exists m_C such that S<0 throughout 4<=j<=Cm, m>=m_C. Exact multiplicity two follows from LD's D(q0) unit over Q and nonzero second jet. LE j=2,3 remain separate fixed-gap results. No effective numerical m_C or unbounded j/m uniformity is claimed.

## 2. Full signed sum remains negligible even at linear gaps

Use LE's exact bilateral decomposition with g=j-1 or j. The branch active index a=0,...,2L, (L,K,mult)=(U,M,2) or (M,U,1), has term
mult*(-1)^(g+a-1)*(L-a)*(K+g+a)*binom(2L,a)*Beta(g+a,2K+1).
The original positive-coordinate sum is the full sum minus a>L, with a=L exactly zero. For A* use weight v(t_coord)=(U^2-t_coord^2)/(2u(2u+1)), t_coord=U-a or U+g+a in the respective branches. Signs are retained.

The polynomial P(a)=(L-a)(K+g+a), or P(a)v(t_coord), has degree at most four; its falling-factorial coefficient at order k is O_C(m^(2-k)) (expand monomials, then use the fixed-degree Stirling-number basis change). The weighted polynomial has this bound because v has coefficient at degree k bounded by O_C(m^(-k)) for k=0,1,2. Using LE's exact binomial falling-moment identity under the beta integral, the integral at falling order k relative to Beta(g,2(U+M)+1) is, in absolute value,
(2L)_falling_k (g)_rising_k / (2(U+M))_falling_k = O_C(m^k).
Thus all full weighted and unweighted sums are O_C(m^2 Beta(g,2(U+M)+1))=O_C(1/m), as g>=3 and Beta decreases in its first positive argument. No absolute-value bound on the original alternating sum is used.

## 3. Exact normalization and uniform geometric tail

For g=j-1 and active U put a=U+b, b>=1. Let B_b=binom(2U,U+b) Beta(x+b,y), extended by zero for b>U. Its ratio for 0<=b<U is
B_(b+1)/B_b=(U-b)/(U+b+1)*(x+b)/(x+y+b).
For g=j replace x by x+1 and H by H+1; denote these factors B'_b. Then B'_0/B0=alpha_m exactly. The sign for the first correction is (-1)^(g+U+b-1) times the negative coordinate -b. Since U=2m+j+1, at g=j-1 this gives +2 b(-1)^b(H+b)B_b and at g=j it gives -2 b(-1)^b(H+1+b)B'_b.

All consecutive ratios of both normalized factor sequences are bounded by a fixed theta_C<1 uniformly in m and j (for large m): use (g+2U)/(g+2U+2M+1), with U,g=O_C(m), M>=m. Also alpha_m<=theta_C after enlarging theta_C if needed. Each ratio differs from alpha_m by O_C((b+1)/m): the binomial ratio differs from 1 by (2b+1)/(U+b+1); the beta ratio differs by at most (b+1)/(x+y). Extending the ratio by zero beyond U preserves the bound as b>=U>=2m. The product telescoping inequality therefore gives
|B_b/B0-alpha_m^b| <= O_C(b(b+1) theta_C^(b-1)/m),
and the identical estimate for B'_b/B'_0. This is summable after multiplication by any fixed polynomial in b. H~_C m, (H+b)/H=1+O(b/m); v(-b)=1/4+O_C(1/m+b^2/m^2).

Using sum_(b>=1) b(-alpha_m)^b=-alpha_m/(1+alpha_m)^2, the first mixed-sign correction is -T+O_C(T/m) for g=j-1, +alpha_m T+O_C(T/m) for g=j. The corresponding v-weighted corrections are one fourth of these up to O_C(T/m).

The scale cannot vanish: x+y=2U+1, and x>=U, y<=U+1. The factorial product (x-1)!(y-1)! at this fixed sum is minimized at x,y=U,U+1, by the successive factorial ratio (or log convexity). Hence B0>=binom(2U,U) Beta(U,U+1)=1/U. As alpha_m is bounded below by a positive constant and H>=U, T>=c0>0 uniformly. This absorbs the O_C(1/m) full sums.

For the other mixed-sign correction (active M), the central factor is bounded by 4^(m+1) Beta(m+1,4m+1), by monotonicity of Beta in each positive argument. Its m-th root tends to 1024/3125<1 by Stirling. Consecutive factor ratios are uniformly bounded below one by the same argument, and the polynomial weights are O_C(poly(m)); its full correction is O_C(exp(-c m)). LD's exact endpoint has B_m Beta(d-u,2U+1) times a polynomially bounded scalar, with d-u=m+j; it admits the same bound. Retain this endpoint in S, rather than assuming its exact vanishing. Combining all terms yields the assertions in section 1 using alpha_m=alpha+O_C(1/m).

Substitution gives Z*/(mT)=-(1+t)(1-alpha)/4+O_C(1/m), and both terms of S/m^3T^2 yield the displayed G, with uniform error. This completes the proof.

## 4. Density-one corollary for the full LD double-fiber family

The LD range I_d=[ceil((d+2)/3),floor(d/2)] intersect Z has d/6+O(1) elements. For fixed C, 4<=j=3r-d<=C(d-2r) implies r<=((C+1)/(2C+3))d and m>=d/(2C+3). Thus there are C d/[3(2C+3)]+O(1) such r and all have S<0 for sufficiently large d. The fraction of the full LD family certified negative has liminf at least 2C/(2C+3), for each fixed C. Letting C grow AFTER the liminf proves that the fraction tends to one. Equivalently all but o(d) LD structural fibers have strictly negative S and exact multiplicity two. This does not assert a single uniform threshold for arbitrary j/m or eliminate the small-m boundary. LD's forced eligible-prime count remains M_d/2-O(d/log d); removing the o(d) potentially zero jets leaves at least M_d/2-o(d) coordinates with an eligible distinct prime and a real nonzero jet. Real nonzero is not a p-unit test; the compatible modular assignments remain the obstruction.

## 5. Executed exact author checks

Original product-rule derivatives from LE, not the asymptotic formula, were evaluated with Python Fraction at m=16,32,64,128,256 and distinct j in {4,m//4,m//2,m,2m,4m}. All 29 exact S values negative, including slopes 4. The maximum absolute relative error |S/(m^3 T^2 G(j/m))-1|, reported as rounded decimal, by m: 16:0.1271107943 (5 points); 32:0.06328520333; 64:0.03153389861; 128:0.01573322363; 256:0.007857250902 (6 points each). These are author checks, not a finite exhaustive sign proof. Reproduce (all rational arithmetic before float display):

```python
from fractions import Fraction as F
from math import comb
def jets(m,j):
 r=m+j;d=3*m+2*j;u=2*m+j;q=-r
 def rr(n,a):
  R=[F(1)];D=[F(0)]
  for i in range(d):
   x=F(n-i,n+i+3);dx=F(a*(2*i+3),(n+i+3)**2)
   R.append(R[-1]*x);D.append(D[-1]*x+R[-2]*dx)
  return R,D
 U,Ud=rr(u,1);M,Md=rr(m,2);J=2*u*(2*u+1)
 v=b=a=F(0)
 for k in range(d+1):
  l=d-k;w=F((u-k)*(u+k+2),J)
  ad=(k+1)*(l+1)*(Ud[k]*M[l]+U[k]*Md[l])
  bd=(k+1)*l*(Ud[k]*M[l-1]+U[k]*Md[l-1]) if l else 0
  v+=ad;b+=bd;a+=w*(ad+bd)
 e=Ud[d]*F(q*(2*d+3)*(m+2),2*(2*u+1)*(4*m+2))
 B=comb(2*u+2,u)*comb(2*m+2,m)
 return tuple(x*B for x in (v,b,a,e))
def beta(a,b): return F(1,a*comb(a+b-1,a))
def check(m,j):
 u=2*m+j;U=u+1;M=m+1;H=U+M+j-1;x=U+j-1;y=2*M+1
 alpha=F(x,x+y);C0=comb(2*U,U)*beta(x,y);T=2*H*C0*alpha/(1+alpha)**2
 v,q,a,e=jets(m,j);r=m+j;z=-r*a+q+v
 S=-3*r*(5*m+2*j+1)**2*(a+e)*q+32*(j-1)*z*z
 t=F(j,m);rho=(1+t)/(2+t);G=-3*(1+t)*(5+2*t)**2*(1-rho)/4+2*t*(1+t)**2*(1-rho)**2
 norm=S/(m**3*T*T)
 assert S<0
 return [float(norm),float(G),float(abs(norm/G-1)),float(v/T),float(q/T),float(a/T)]
for m in (16,32,64,128,256):
 rows=[]
 for j in sorted({4,m//4,m//2,m,2*m,4*m}):
  row=check(m,j);rows.append(row[2]);print(m,j,*(f'{x:.9g}' for x in row))
 print('max_rel',m,max(rows))
```

## 6. Continuation

Investigate the boundary j/m tending to infinity (including fixed m) via the exact correction ratios, where the uniform geometric bound degenerates. More importantly, the exact normalized scale and signed correction formula should be tested modulo eligible primes with explicit denominators and valuation; the real asymptotic sign cannot substitute for that arithmetic proof. Seek a single-point modular obstruction or a bound on compatible large-prime assignments. No new formal Task, Result, review, or theorem admission.
