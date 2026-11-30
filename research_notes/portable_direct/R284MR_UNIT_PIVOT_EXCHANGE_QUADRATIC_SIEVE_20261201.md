# R284MR — Unit-pivot exchange and scalar-free quadratic nonzero sieve

2026-12-01. Author proof and exact executed checks; NOT_REVIEWED. Auxiliary signed arithmetic, not native spatial/BRC computation. Frozen input: 5fbb96565c8d56341b8622c9bcae43882e1329b9:research_notes/portable_direct/R284MQ_PRIME_POWER_BLOCK_SCALAR_EVALUATION_20261201.md; ba4cdbca901758143bda7add1524780ae37385b1:research_notes/portable_direct/R284MP_MOMENT_TELESCOPING_RESONANCE_REPAIR_20261201.md; da10d300ac747bfebd48a57a7f0ae855e5336f48:research_notes/portable_direct/R284MO_ALL_ORDER_OPPOSITE_TAIL_SPLIT_20261201.md. Retain their scientific pin chain. Global entries checked at immutable main 68826875f3a2b50f234b7c9e97d12195e4fac512; P000, ACTIVE worldview and joint observer preservation retained. Own registration r1-20261124-0256-r284gd-session-v1 SUCCEEDED, EM-DIRECT-0C386E / TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4. Owner inventory r1-20261201-0405-owner-readonly SUCCEEDED, as_of 2026-11-30T20:07:35.812445Z, Source a082a45ed69e910d3985cd071a73c005ba6d2dfc, 552 tasks, none LEASED. No shared task/claim mutation. Reuse MP signed joint-moment identities and MQ polynomial product composition; no new BRC execution or general algorithm novelty claimed.

## 1. Full-interval unit pivot exchange

For prime p>d>=4, p>5, r0=2d+2-p-h, ceil((d+2)/3)<=r0<=floor(d/2), 0<=h<r0, set m0=d-2r0, r=r0+p, m=m0-2p, u=d-r. Use exactly MP/MO sequences and readouts. Let X_i=sum_{s=0}^h s^i R_s M_s, Y_i=sum_{s=0}^h s^i R_s M_{s-1}, with M_{-1}=0 and 0^0=1. Work in Z/p^k Z, k>=1.

For the full interval the MP boundary ports simplify to alpha_0=r(m+2), alpha_i=0 (i>0), beta=-h(m+2), epsilon=1, including h=0. The minus sign in beta follows from -(1-r)(m+2)b_1, with b_1=h/(1-r) if h>=1. Let lambda=r-h-2m-2, C_T=hm+r(m+2). Write P_j(s)=(h-s)(m-s)(s+1)^j-(s-r)(m+s+2)s^j=sum_i c_ji s^i. The four equations are
 (lambda+j) X_{j+1} = alpha_j - sum_{i<=j} c_ji X_i  (j=0..3).
The remaining MP identities are
 Y_0=((lambda(m+2)-C_T)X_0+alpha_0+beta-lambda(m+2))/(2(m+1)(r-m-1)),
 Y_{i+1}=(m+1)Y_i-(m+2)(X_i-1_{i=0})-X_{i+1}.
All their denominators except at most one moment pivot are p-units by MP.

If no moment pivot resonates, use W=X_0 as the sole scalar. If a pivot j resonates, MP proves j=1 or 3 and lambda+j=5p. Express X_0,...,X_j as affine functions of X_0 using the preceding unit pivots. Denote the resulting right side at pivot j by a_j X_0+b_j. Both a_j,b_j are computable with a fixed number of ring operations, without moment summation. In the residue field substitute h=r-2m-2+j in P_i and the preceding equations. Expansion and factorization give
 a_1=-2(r-m)(m+1)(2m+1)(r-m+1),
 a_3=-(2/3)m(r-m)(m+1)(2m-1)(2m+1)(r-m+1)(r-m+2)(r-m+3).
These are congruences modulo p, not asserted as exact rational expressions off the resonant hyperplane. They can be checked by coefficient propagation: start slope l_0=1; for i<j use l_{i+1}=-sum_{v<=i}c_iv*l_v/(i-j); then a_j=-sum_{v<=j} c_jv*l_v. All divisors i-j are nonzero mod p. The factors are units: 0<=m0<=(d-4)/3, 2<=r0-m0=3r0-d<=r0<=d/2, r0-m0+3<p for p>=7, and 2m0+1<p. On j=3, h=r0-2m0+1 and h<r0 force m0>=1, hence m0 and 2m0-1 are units. For j=1 no m0 factor occurs. Thus a_j is a p-unit at every k.

Choose W=X_{j+1} instead of X_0. Recover X_0=((lambda+j)W-b_j)/a_j, then the preceding X_i, W, and subsequent moments by unit division. This is an exact bijective parametrization of the moment-equation solution line at every prime-power precision; Y_i and the declared V,Q,A are recovered by MP. In particular on the resonant residue field X_0=-b_j/a_j is known without any sum, although the higher W is still generally needed. The actual joint readout is preserved for this full interval; no assertion of preservation of arbitrary history/other observers is made. This replaces MP's extra digit or extra moment by a single *different* moment at the target precision.

## 2. Scalar-free discriminant sieve and complexity

Given p,d,h,k, the affine reconstruction expresses V,Q,A as affine functions of W. Since F=-3r(3d-4r+1)^2(A+E)Q-32(d-3r+1)(-rA+Q+V)^2, it has degree <=2 in W, including all degenerations. Compute gamma=F(0), beta_q=(F(1)-F(-1))/2, alpha_q=F(1)-beta_q-gamma, where F(w) means the reconstructed polynomial, not a new physical label. These three evaluations need only fixed-size ring operations. At k=1, if alpha_q !=0 and Delta=beta_q^2-4 alpha_q gamma is a nonsquare mod p, F cannot vanish for any W. A nonzero constant also excludes; a nonzero linear polynomial, square/zero discriminant, or identically zero polynomial does not exclude by this test. Euler criterion gives a certified nonsquare test in O(log p) ring multiplications, no h-length recurrence. This is a sufficient nonzero certificate, not an equivalence for the actual W.

For the labels not excluded, MQ's weighted extension calculates W=X_e where e=0,2,4 as required: replace lower-left entry C(s) of the step numerator matrix by C(s)*s^e, retaining lower-right C(s) and upper-left A(s). Accumulate sum s^e*t_s for 0<=s<h and add h^e*t_h; use 0^0=1. The maximum polynomial degree per step is 6, so the same product/remainder tree proof gives soft-O((sqrt(h)+1) k log p) bit complexity. No p-adic extra digit is needed anywhere in this full-interval route, no division by nonunit transition, no need to separately normalize the tail. All coefficients are exact ring residues; the original full sum still includes long-tail terms. This weighted block extension is proved here from MQ; the newly executed code tests reconstruction and quadratic sieve, not a separately benchmarked weighted block implementation.

## 3. Executed evidence

All legal labels at primes 7..251: 28,589. Quadratic/linear/nonzero constant/identically zero: 27,671 / 168 / 743 / 7. Excluded without scalar evaluation: 14,144, of which 1,115 among 1,504 resonant labels (j=1:759; j=3:745). The sieve alone is the exact computation for primes 103..251; full direct comparison was performed only over primes 7..101 at k=1,2,3,5 and 15 MO valuation-two labels at k=3. 8,535 exact comparisons of all ten moments, V,Q,A,F and quadratic value; 33 field zeros in the smaller domain, none falsely excluded; all 15 anomalies have F divisible by p^2 but nonzero modulo p^3. Zero mismatches in the corrected executed script. An initial JS trial used the opposite beta boundary sign and failed at (7,4,1); corrected as above, and independently ran the Python code below. No error concealed or converted into a theorem.

## 4. Reproduction (Python 3.8+)

~~~python
from math import comb,isqrt

def prime(p): return p>=2 and all(p%i for i in range(2,isqrt(p)+1))
def setup(p,d,h,k):
 r0=2*d+2-p-h; r=r0+p; m=d-2*r;u=d-r;q=p**k
 assert p>5 and 4<=d<p and 3*r0>=d+2 and 2*r0<=d and 0<=h<r0
 div=lambda a,b:a*pow(b,-1,q)%q
 lam=r-h-2*m-2;ct=h*m+r*(m+2);alpha=r*(m+2);beta=-h*(m+2)
 j0=next((j for j in range(4) if (lam+j)%p==0),None)
 def poly(j):
  c=[0]*(j+3)
  for i in range(j+1):
   z=comb(j,i);c[i]+=z*h*m;c[i+1]-=z*(h+m);c[i+2]+=z
  c[j]+=r*(m+2);c[j+1]-=m+2-r;c[j+2]-=1
  return c
 polys=[poly(j) for j in range(4)]
 def rhs(j,X):return ((alpha if j==0 else 0)-sum(a*b for a,b in zip(polys[j],X)))%q
 def pre(x):
  X=[x]
  for j in range(j0):X.append(div(rhs(j,X),lam+j))
  return X
 if j0 is not None:
  bb=rhs(j0,pre(0));aa=(rhs(j0,pre(1))-bb)%q
  f=-2*(r-m)*(m+1)*(2*m+1)*(r-m+1) if j0==1 else div(-2*m*(r-m)*(m+1)*(2*m-1)*(2*m+1)*(r-m+1)*(r-m+2)*(r-m+3),3)
  assert (aa-f)%p==0 and aa%p!=0
 def obs(V,Q,A):
  E=div(-r*(2*d+3)*(m+2),2*(2*u+1)*(4*m+2))
  return (-3*r*(3*d-4*r+1)**2*(A+E)*Q-32*(d-3*r+1)*(-r*A+Q+V)**2)%q
 def reconstruct(w):
  X=[w%q] if j0 is None else pre(div((lam+j0)*w-bb,aa))+[w%q]
  for j in range(len(X)-1,4): X.append(div(rhs(j,X),lam+j))
  Y=[div((lam*(m+2)-ct)*X[0]+alpha+beta-lam*(m+2),2*(m+1)*(r-m-1))]
  for j in range(4):Y.append(((m+1)*Y[j]-(m+2)*(X[j]-(j==0))-X[j+1])%q)
  def dot(a,b):return sum(x*y for x,y in zip(a,b))%q
  def mul(a,b):
   c=[0]*(len(a)+len(b)-1)
   for i,x in enumerate(a):
    for j,y in enumerate(b):c[i+j]+=x*y
   return c
  wp=[d+1,d,-1];zp=[0,d+1,-1];ap=[-r*(u+d+2),u+d+2+r,-1]
  V=dot(wp,X);Q=dot(zp,Y);A=div(dot(mul(ap,wp),X)+dot(mul(ap,zp),Y),2*u*(2*u+1))
  return X,Y,V,Q,A,obs(V,Q,A)
 def direct():
  X=[0]*5;Y=[0]*5;R=M=1;prev=V=Q=A=0
  for s in range(h+1):
   t=R*M%q;b=R*prev%q;av=(d-s+1)*(s+1)*t;bv=(d-s+1)*s*b
   V=(V+av)%q;Q=(Q+bv)%q;A=(A+(s-r)*(u+d-s+2)*(av+bv))%q
   for j in range(5): X[j]=(X[j]+s**j*t)%q;Y[j]=(Y[j]+s**j*b)%q
   if s<h:prev,M=M,div(M*(m-s),m+s+3);R=div(R*(h-s),s+1-r)
  A=div(A,2*u*(2*u+1))
  return X,Y,V,Q,A,obs(V,Q,A)
 def coeff():
  c=reconstruct(0)[-1];f1=reconstruct(1)[-1];f2=reconstruct(-1)[-1];b=div(f1-f2,2);return (f1-b-c)%q,b,c
 return j0,reconstruct,direct,coeff

def run():
 labels=checks=fieldzeros=excluded=excluded_res=0;deg=[0]*4;res=[0]*4;anomaly=0
 def check(p,d,h,k):
  nonlocal checks
  j,R,D,C=setup(p,d,h,k);actual=D();w=actual[0][0 if j is None else j+1];assert R(w)==actual,(p,d,h,k);a,b,c=C();assert (a*w*w+b*w+c)%p**k==actual[-1];checks+=1;return actual[-1]
 for p in range(7,252):
  if not prime(p):continue
  for d in range(4,p):
   for r in range((d+4)//3,d//2+1):
    h=2*d+2-p-r
    if not 0<=h<r:continue
    labels+=1;j,_,_,C=setup(p,d,h,1);a,b,c=C();no=False
    if j is not None:res[j]+=1
    if a:deg[2]+=1;no=pow((b*b-4*a*c)%p,(p-1)//2,p)==p-1
    elif b:deg[1]+=1
    elif c:deg[0]+=1;no=True
    else:deg[3]+=1
    if no:excluded+=1;excluded_res+=j is not None
    if p<=101:
     for k in (1,2,3,5):
      F=check(p,d,h,k)
      if k==1 and F==0:fieldzeros+=1;assert not no
 for p,d,h in [(23,18,7),(269,240,100),(281,180,16),(293,252,97),(317,212,29),(401,305,101),(419,398,185),(457,276,4),(457,380,134),(461,284,11),(491,409,162),(599,442,105),(617,440,89),(631,478,126),(677,498,90)]:
  F=check(p,d,h,3);assert F%p**2==0 and F!=0;anomaly+=1
 print(dict(labels=labels,checks=checks,fieldzeros=fieldzeros,excluded=excluded,excluded_res=excluded_res,deg=deg,res=res,anomaly=anomaly))
if __name__=='__main__':run()
~~~

Actual output: {'labels': 28589, 'checks': 8535, 'fieldzeros': 33, 'excluded': 14144, 'excluded_res': 1115, 'deg': [743, 168, 27671, 7], 'res': [0, 759, 0, 745], 'anomaly': 15}.

## 5. Frontier

Implement weighted block endpoint integration with this unit-pivot exchange, investigate the seven identically-zero quadratic labels and joint discriminants at neighboring h or different primes for a common budget. The quadratic filter is a sufficient short-tail nonzero witness, not exclusion of every remaining candidate or a proof for full H(pk). The MO 15 high-valuation cofactor conditions and same-budget unbounded witness remain open; mother finite certification remains d<=5100 as inherited. No formal Result or independent review claimed.
