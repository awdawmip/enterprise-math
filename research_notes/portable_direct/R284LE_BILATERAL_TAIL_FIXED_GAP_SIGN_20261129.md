# R284LE — Bilateral signed-tail convolution and fixed-gap double-fiber sign theorem

2026-11-29. Author proof, NOT_REVIEWED. Auxiliary exact residual arithmetic, not native spatial attribution. Own session MCP-8cd6c4fa26b9459d923ff73ba0082220 / EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4 recovered by exact SID (registration succeeded, no run). Owner read r1-20261129-1101-owners was RUNNING at last observation (previous transient EVENT_READ_CONTROL_BUSY); no shared claim or mutation. Global entry blobs verified together at c0a1afcd9b17b6496907035683cf3fb50b77e664; P000 V4 projection canonical blob matched, Source foundation startup, ACTIVE worldview and portable/residual/current-method rules read. Frozen science: LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md, and its unchanged JR/KD/LC pins. This note extends LD's finite sign conjecture, not the finite positive-budget bridge. Prior bridge through d=5000 is inherited, not rerun or extended.

## 1. Result

Fix any integer j>=2, let m>=0 vary, r=m+j, d=3m+2j, u=2m+j, q0=-r. Use LD's exact definitions and normalization B=B_u B_m, B_n=binom(2n+2,n). Write V*=B V'_0, Q*=B Q'_0, A*=B A'_0, E*=B E'_0, Z*=-r A*+Q*+V*. All derivatives are with respect to q. The full double jet is

S=-3r(5m+2j+1)^2 (A*+E*)Q*+32(j-1)(Z*)^2.

As m tends to infinity with j fixed:
- j=2: V* -> -1/2, Q*/m -> 1, A* -> -1/12, E* -> 0, S/m^4 -> 25/4.
- j=3: V* -> -1/3, Q* -> 1/2, A* -> 1/12, E* -> 0, S/m^3 -> -25/8.
- each fixed j>=4: V* -> -1/3, Q* -> 2/3, A* -> 1/12, E* -> 0, S/m^3 -> -25/6.

Thus for every fixed j>=2, all sufficiently large m have nonzero S, positive for j=2, negative for j>=3. The structural fiber has exactly multiplicity two in C and P_d. In particular the three fixed gaps j=2,3,4 supply a multiplicity-exact fiber for every sufficiently large d (choose j with d=2j mod 3). Threshold depends on j; no explicit threshold or uniform growing-j estimate is claimed. This closes an infinite-family part of the LD sign conjecture, not the full family.

## 2. Exact signed bilateral decomposition

Put U=u+1, M=m+1 and J=2u(2u+1). For the first-tail convolution with gap g>=1, H=U+M+g. Use signed integer coordinates t+h=H, with original t,h>=1. The two surviving derivative branches (LD's support argument) have one active binomial with index z in [-L,L], where (L,K,mult) is (U,M,2) or (M,U,1). The other coordinate w=H-z>K lies in its derivative tail. Let a=L-z. The normalized term is exactly

D(L,K,g,a)=mult*(-1)^(g+a-1)*(L-a)*(K+g+a)*binom(2L,a)*Beta(g+a,2K+1),

where Beta(x,y)=(x-1)!(y-1)!/(x+y-1)! for positive integers. This follows directly from LD's normalized derivative formula. For the first branch the u-coordinate t=z; for the second t=w. The weight v(t)=(U^2-t^2)/J is exactly LD's v. Define full sums over 0<=a<=2L, and subtract the correction a>L (a=L is zero). This leaves precisely the original positive half-line convolution; no reflected signed term is discarded. For g=j the result is V*; for g=j-1 it is Q*. The weighted sum of these two convolutions is A*. This is an exact signed-residual decomposition, not a positive mass replacement.

## 3. Full sums by beta integral and falling moments

For any polynomial P in a, the sum of binom(2L,a)(-x)^a P(a) is a finite polynomial; expand P in falling factorials. In particular

sum binom(2L,a)(-x)^a (a)_k = (2L)_k (-x)^k (1-x)^(2L-k).

Integrate against x^(g-1)(1-x)^(2K) on [0,1], with common sign (-1)^(g-1) and the branch multiplier. All terms are exact beta integrals. For fixed g, each fixed falling moment integral has ratio to Beta(g,2(U+M)+1) bounded as m grows: the ratio before multiplication by (2L)_k is (g)_rising_k / (2(U+M))_falling_k. Thus fixed-degree lower-order polynomial coefficients are controlled without requiring absolute convergence of the original alternating terms.

Unweighted polynomial (L-a)(K+g+a) has constant term LK+O(m) and all other coefficients O(m). With U/m->2, M/m->1, sum of the two full unweighted branches is asymptotic to

(-1)^(g-1) (g-1)! 6^(1-g) m^(2-g).

For weighted sums, v is O(m^-1) as a polynomial in a of fixed degree with coefficients O(m^-1), because t=U-a or U+g+a. Hence full weighted sums are O(m^(1-g)), and vanish for g>=2. For g=1 retain the leading polynomial: in the first branch v=a/(4m)+O((1+a^2)/m^2); in the second v=-(1+a)/(4m)+O((1+a^2)/m^2), where the O statement is coefficientwise. The exact beta moment ratio for a is -2L*g/(2(U+M)). It tends to -2/3 in the first and -1/3 in the second when g=1. Consequently the first weighted full branch tends to (4m^2/(6m))*[(-2/3)/(4m)] -> -1/9; the second tends to (2m^2/(6m))*[-(1-1/3)/(4m)] -> -1/18. The total full weighted g=1 limit is -1/6. All errors vanish by the finite falling-moment identity.

## 4. Mixed-sign correction (the load-bearing residual)

For the first branch write a=U+b, b>=1. Its sign is (-1)^(g+U+b-1), and z=-b, w=H+b. Set c=g+b, delta=2M+1-U=2-j. For each fixed b, Stirling's formula or factorial ratios yield

binom(2U,U+b) Beta(U+c,U+delta) ~ 2^(1-c-delta)/U = 2^(j-1-g-b)/U.

Since H/U->3/2 and the derivative multiplier is 2, the correction term tends to -3 b (-1)^(g+U+b-1) 2^(j-1-g-b). The parity of U=2m+j+1 is fixed. This limit can be summed: consecutive ratios of the positive binomial-beta factor for a>=U are

(2U-a)/(a+1) * (g+a)/(g+a+2M+1).

They are bounded by a constant theta<1 for all sufficiently large m, uniformly over U<=a<2U, since (g+2U)/(g+2U+2M+1)->2/3. The central factor is O(1/m), w=O(m), and |v(t)|=O(1) over this correction. Thus C b theta^b dominates the normalized terms with or without v. Extend the finite sequences by zero and apply dominated convergence. Using sum_{b>=1} b(-1/2)^b=-2/9, the first correction tends to

(2/3)(-1)^(g+U-1) 2^(j-1-g).

The v-weighted correction tends to one fourth of this, since v(-b)->1/4 at each fixed b.

The second correction (active M) vanishes exponentially even with its polynomial weights. Indeed its central binomial-beta factor binom(2M,M) Beta(M+g,2U+1) has m-th root tending to 4 * 4^4 / 5^5 = 1024/3125 <1 by Stirling; the same ratio argument applies, now bounded above by a constant <1 using (g+2M)/(g+2M+2U+1)->1/3. The endpoint E* also decays exponentially: it is B_m times the u-tail beta factor Beta(d-u,2U+1) times an explicitly polynomially bounded LD scalar, with d-u=m+j; its m-th root has the same upper bound. This preserves E instead of setting it to zero in the exact formula.

For g=j, the correction limit is 1/3; for g=j-1, it is -2/3. The combined weighted correction tends to -1/12. Subtract these exact correction limits from the full sums: the asserted V*,Q*,A* limits follow. In particular the mixed-sign correction is order one, and is decisive for the j>=3 sign. Dropping it would give the wrong leading jet.

Finally Z*=O_j(m), and the second square in S is O_j(m^2); r/m->1 and (5m+2j+1)/m->5. The leading constants in section 1 follow directly. By LD's exact P_d=D(q)^2 C with D(q0) nonzero, nonzero second jet gives exact multiplicity two.

## 5. Executed verification (author checks, not the proof)

Python Fraction: the bilateral sum minus mixed correction was compared with the original product-rule derivative at all j=2..8, m=0..12: 91/91 exact triples (V*,Q*,A*) match, including m=0. Reproduction below. Additional exact-rational jet computation at m=100 gave the following rounded readouts (j,V*, Q*/m for j=2 else Q*, A*, normalized S):
2,-0.5047562494699221,1.0233625610566779,-0.0845500043889087,6.756135922814632
3,-0.34251229668735844,0.510896073444935,0.08500212668775772,-3.4446269960445473
4,-0.35259089974796554,0.694460093134963,0.08595708837074598,-4.818146242837567
8,-0.43162340996612075,0.8340383733333909,0.10133063405856277,-7.294128619098796
These are finite author checks, not uniform sign certification.

```python
from fractions import Fraction as F
from math import comb
def jets(d,r):
 u=d-r;m=d-2*r;q=-r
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
 return v,b,a,e
def beta(a,b): return F(1,a*comb(a+b-1,a))
def convolution(U,M,g,u):
 H=U+M+g;J=2*u*(2*u+1)
 full=weighted=correction=weighted_correction=F(0)
 for active,other,mult,first in ((U,M,2,True),(M,U,1,False)):
  for a in range(2*active+1):
   z=active-a;w=H-z;t=z if first else w
   value=mult*(-1)**(g+a-1)*z*w*comb(2*active,a)*beta(g+a,2*other+1)
   v=F(U*U-t*t,J)
   full+=value;weighted+=v*value
   if z<0: correction+=value;weighted_correction+=v*value
 return full-correction,weighted-weighted_correction
count=0
for j in range(2,9):
 for m in range(13):
  r=m+j;d=3*m+2*j;u=2*m+j;U=u+1;M=m+1
  B=comb(2*u+2,u)*comb(2*m+2,m)
  v,b,a,e=jets(d,r)
  vv,av=convolution(U,M,j,u);qq,aq=convolution(U,M,j-1,u)
  assert (vv,qq,av+aq)==(B*v,B*b,B*a)
  count+=1
print(count)
for j in (2,3,4,8):
 m=100;r=m+j;d=3*m+2*j;u=2*m+j
 B=comb(2*u+2,u)*comb(2*m+2,m)
 v,b,a,e=(x*B for x in jets(d,r));z=-r*a+b+v
 S=-3*r*(5*m+2*j+1)**2*(a+e)*b+32*(j-1)*z*z
 print(j,float(v),float(b/(m if j==2 else 1)),float(a),float(S/m**(4 if j==2 else 3)))
```

## 6. Next

Quantify the mixed-sign asymptotics uniformly for growing j (first regime j=o(sqrt(m))) or construct explicit beta ratio error bounds for j=2,3,4 to certify thresholds. Analyze modular exceptional factors separately: real nonzero S does not imply it is a unit at eligible primes. No new positive-budget d interval is claimed. The isolated integer-root obstruction remains open. No novelty across the entire repository or independent scientific admission is asserted.
