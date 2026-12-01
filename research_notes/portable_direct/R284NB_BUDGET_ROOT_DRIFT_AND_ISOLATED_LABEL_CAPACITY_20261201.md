# R284NB — Budget-coordinate root drift and isolated-label capacity

2026-12-01. Author proof with exact truncated rational series computation; NOT_REVIEWED. Auxiliary classical arithmetic in the frozen MY/MZ observer scope, not native X6 or heartbeat/BRC-Shor attribution. Preserve joint label/budget incidences and all residual obligations. P000 unchanged. Own registration r1-20261124-0256-r284gd-session-v1 verified SUCCEEDED through recovery r1-20261201-1256-own-recovery (own session MCP-8cd6c4fa26b9459d923ff73ba0082220, EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4, no own runs, execution_authorized=false). Owner read r1-20261201-1256-owner-leased-read QUEUED then RUNNING; later receipt read failed BACKEND_IDENTITY_CHECK_UNAVAILABLE, operation_sent=false; no terminal inventory inferred, retain original request. No shared task/claim mutation or formal Result. Global entry blobs matched immutable main@77c84221b7d0572e7f0bf3df20ac447da1d6b538; global P000 V4 canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source P000 V5 and companions and ACTIVE worldview consulted. Independent proof is not a protected execution write.

Frozen sources: NA@bfb89a5514f38cbddaff6370b2384c21fe7c7dc6:research_notes/portable_direct/R284NA_GROWING_GAP_RESULTANTS_AND_SUBQUADRATIC_EXCEPTION_BOUND_20261201.md (blob 195266376e38dbd83c48a90bc7dd3a15d37a07ae); MZ@551ce81d30fecaf26b23b46e13207bd3bce5b81d:research_notes/portable_direct/R284MZ_SHORT_GAP_RESULTANTS_AND_FULL_BAND_5303_20261201.md; MV@2c56eac8b604d22983d3ad059c7e56ec910192b5 and MW@4cc18fbbbe23dfec875a501a85f331aecd4668c6 (supply and CRT capacity, respectively, original scopes). NA is the latest checkpoint of the activity on observed main. Inherit its frozen earlier MY/MP/LY inputs. No repeat of finite scans; contiguous finite certificate remains d<=5303. Main improvement: under the inherited MV pointwise supply and root-band reduction, |E_d|=O(sqrt(d log d)), stronger than NA's O(d^(2/3) log^(1/3)d). No assertion E_d empty.

## 1. Budget specialization of the two formal roots

Keep MZ's exact rational observation f_r(x), transfer t_r(x)=alpha_r x+beta_r, and cleared polynomial R_s(d,r). The identity q=-r mod p converts a label collision at the same prime to divisibility of an integer resultant at the *actual budget*, rather than the specialization r=1 used in NA. To control this integer, put e=1/d, t=-r/d^2, W=e x. Work over the reals at the formal specialization r=-t/e^2, with t in the fixed compact interval [79/100, 135/100], a slightly enlarged budget band. This is not a legal finite-field label. Set y=d/r=-e/t, delta=1/r=-e^2/t, H=h/r=2y+2delta-1, M=m/r=y-2, U=u/r=y-1, Lambda=lambda/r=6-4y-4delta. The six normalized moment pivots Lambda+j delta are bounded away from zero. All other normalized denominators (Y0, A, E, transfer) likewise have nonzero limits at e=0. Define Xtilde_j=e X_j/r^j and Ytilde_j=e Y_j/r^j; Vtilde=e V/r^2, Qtilde=e Q/r^2, Atilde=e A/r^2, Etilde=e E/r^2.

The normalized moment recurrence uses the coefficient polynomial
 (H-z)(M-z)(z+delta)^j-(z-1)(M+z+2delta)z^j
and right-hand side e(M+2delta) for j=0, zero otherwise. The leading pivot is Lambda+j delta. Xtilde_0=W. The exact normalized Y0 and Y recurrence follow from NA after dividing by powers of r. The observation normalized by e^2/r^7 is
 Ftilde=-3(3y-4+delta)^2(Atilde+Etilde)Qtilde
       -32(y-3+delta)[-Atilde+delta(Qtilde+Vtilde)]^2.
The transfer normalized by e is Ttilde(e,t,W)=e t_r(W/e). The checker in section 5 gives, coefficientwise in W,
 Ftilde=e^5 * 4(3tW-t-2W)(t^2-13tW+3t+6W)/(27t^5) + O(e^6),
 Ttilde=W+e^2*((4-3t)W+2t)/(6t^2)+O(e^3).
All lower Ftilde coefficients vanish exactly. Remainders are analytic rational functions after the stated division by e^5; regularity on a neighborhood of the compact t interval gives uniform derivative bounds there. The leading quadratic has two distinct simple real roots
 w1(t)=t/(3t-2), w2(t)=t(t+3)/(13t-6).
Their difference is -3t^2(t-2)/((3t-2)(13t-6)), strictly positive throughout the interval. The leading coefficient is bounded away from zero. For sufficiently small e, the exact roots W_i(e,t) of Ftilde/e^5 are real analytic and separated by a uniform positive constant, with W_i(0,t)=w_i(t). This follows either from the analytic quadratic formula with its discriminant uniformly positive or the implicit function theorem. The affine slope of Ttilde is 1+O(e^2)>0 uniformly.

## 2. Unique critical budget and nonzero integer resultants

At a single forward step r -> r+1, t -> t-e^2. Define the exact same-branch defect
 D_i(e,t)=Ttilde(e,t,W_i(e,t))-W_i(e,t-e^2).
Then D_i/e^2 extends analytically to e=0 and its limit is w_i'(t)+((4-3t)w_i(t)+2t)/(6t^2). Direct rational simplification gives
 g1(t)=3(t-2)/(2(3t-2)^2),
 g2(t)=(13t^2+73t-78)/(2(13t-6)^2).
The first is strictly negative on the enlarged interval. The second has one simple zero
 t_*=(sqrt(9385)-73)/26
in the interior of [4/5,4/3], negative to its left and positive to its right. Its derivative at the zero is strictly positive. Uniform convergence with first derivative, and the implicit function theorem near t_*, imply that for all sufficiently small e the exact D_2/e^2 has one zero t_c(e), real analytic near e=0, with t_c(0)=t_*; its sign is negative below and positive above that zero on the enlarged interval. D_1 is strictly negative everywhere. Define q_c(d)=d^2 t_c(1/d). In particular q_c(d)=t_*d^2+O(d). No numerical threshold or exact floor of q_c is asserted.

For any chain of s<=d forward steps starting at r=-Q with Q in the original band enlarged by at most d, t decreases by e^2 at each step and stays in the compact interval for large d. Starting with the exact root on branch i, let the difference between the transported root and branch i at a later step be z_j. Then z_0=0 and z_(j+1)=alpha_(r+j) z_j+D_i(e,t-j e^2), with every alpha positive. If all step defects have one strict sign, the resulting difference has that sign and is nonzero for s>=1. Branch 1 always meets this criterion. Branch 2 meets it if the whole t chain is strictly to one side of t_c(e). There can be no cross-branch meeting: all roots and transfer coefficients are uniformly bounded in W; alpha=1+O(e^2), each defect O(e^2), hence by summing the recurrence |z_s|=O(s e^2 exp(O(s e^2)))=O(1/d) uniformly for s<=d, smaller than the uniform root separation. All denominators of the MZ clearing are nonzero throughout this formal region. Consequently R_s(d,-Q) is a nonzero integer for every integer d sufficiently large and Q with the chain [Q-s,Q] strictly on one side of q_c(d). In particular for 1<=s<=L<=d and q in J_d with |q-q_c(d)|>L+1,
 R_s(d,-q) != 0 and R_s(d,-q-s) != 0.
This establishes simultaneous integer nonvanishing on the actual budget specializations except a narrow real-centered interval of O(L) integers. It is not a modular nonvanishing assertion at every prime.

## 3. Pointwise short-neighbor prime bound

Use MZ's unreduced degree <=108+48s. The bivariate coefficient norm bound log max(1,||R_s||_1)=O((s+1)log(s+2)) follows by exactly the NA matrix argument before setting r=1: shifting r->r+i in any fixed-degree polynomial increases the l1 coefficient norm by at most a fixed constant times (i+2)^D; multiply s affine matrices and then take fixed-degree quadratic substitution and padded determinant. With |q|=O(d^2), s<=d, evaluations at r=-q or -q-s are integers of magnitude at most exp(C(s+1)log d) for an absolute C. When nonzero, each can be divisible by at most O(s+1) different primes p>d. No assumption about independence of primes.

For a budget q outside the window |q-q_c(d)|<=L+1, let a legal bad label (p,r) with q=-r mod p have any other legal bad label at r+s or r-s, 1<=s<=L. Legal labels at p form one contiguous interval shorter than p. If the full chain has unit pivots, MZ shows p divides R_s(d,-q) for a forward neighbor or R_s(d,-q-s) for a backward neighbor. Sum the above prime-divisor bound over both directions and s<=L: O(L^2) distinct primes. If a pivot is singular anywhere within L of r, then p divides 6(-q+i)-4d-4+j for some integer -L<=i<=L and 0<=j<=5. These linear integers are nonzero and O(d^2) for q in J_d and L<=d, so each has O(1) prime divisors >d; total O(L) distinct primes. Other denominators are units on legal regular chains by MY/MZ. Thus at every such budget, uniformly, the number of incident bad labels having any short bad neighbor is O(L^2). This is a *pointwise* count in the actual budget, not a global pair count over labels. It retains both directions and all singular chains. Unknown higher-order cofactor residuals are not discarded; only the mod-p unit witness stage is analyzed.

## 4. Isolated-label CRT capacity and new sublinear exponent

Define a bad label to be L-isolated when no other bad legal label at its prime has distance <=L. At each p, isolated labels have pairwise distance >=L+1, so at most 1+n_p/(L+1), where n_p is the number of legal labels. Summing over eligible primes p in (d,(5/3)d+O(1)] yields
 K_iso=O(d^2/(L log d)+d/log d).
MV supplies at least c' d/log d legal prime labels at every q for any fixed 0<c'<c and all sufficiently large d. Let E_d be budgets with no mod-p unit-anchor witness. For q in E_d outside the critical window, all its eligible labels are bad. Choose L=floor(kappa sqrt(d/log d)) for a sufficiently small fixed kappa>0: the absolute constant in the O(L^2) pointwise count makes this count <=(c'/2)d/log d. Thus every such q has at least s0=floor((c'/2)d/log d) isolated bad labels. K_iso/s0^2=O(log d/L)=o(1). Apply MW's exact CRT capacity argument to the restricted family of isolated labels and the set of outside-window unresolved budgets (only a lower bound on their supply is needed). Distinct budgets share at most one label because p p'>d^2>diam J_d. It gives
 |E_out| <= K_iso(s0-1)/(s0^2-K_iso)=O(d/L)=O(sqrt(d log d)).
The excluded critical window contains O(L) integers, with no assertion of a witness for them. Adding both parts proves
 |E_d|=O(sqrt(d log d)).
This strengthens NA's O(d^(2/3) log^(1/3)d) on the same mother-objective premises. In fact all potentially difficult near-neighbor chains in the budget specialization are confined to the single narrow critical interval; isolated labels elsewhere support the reduction. This is an author proof conditional only on the inherited MV supply / MZ-MY identities and MW/root-band reduction; independent review not done. No finite threshold, polynomial-time algorithm in bit length, or universal nonzero proof claimed.

## 5. Executed exact rational series calculation

Python 3, SymPy polynomial fraction field QQ(t,W). Work modulo e^7; every inverted denominator has nonzero constant. The following is the exact executed coefficient kernel, with output shortened to the coefficients used by the proof. It has no floating-point arithmetic. The O(e^k) analytic statements follow from regular rational functions, not fitted numerical samples.

```python
from sympy.polys.fields import field
from sympy import QQ
from math import comb
K,t,W=field('t,W',QQ)
N=6
class A:
 def __init__(self,x=0): self.c=x.c[:] if isinstance(x,A) else ([K(x)]+[K.zero]*N if not isinstance(x,list) else x+[K.zero]*(N+1-len(x)))
 def __add__(self,b):
  b=A(b); return A([a+b for a,b in zip(self.c,b.c)])
 __radd__=__add__
 def __neg__(self):return A([-a for a in self.c])
 def __sub__(self,b):return self+-A(b)
 def __rsub__(self,b):return A(b)+-self
 def __mul__(self,b):
  b=A(b);return A([sum((self.c[j]*b.c[i-j] for j in range(i+1) if self.c[j] and b.c[i-j]),K.zero) for i in range(N+1)])
 __rmul__=__mul__
 def inv(self):
  c=self.c; assert c[0]; v=[1/c[0]]
  for i in range(1,N+1):v.append(-sum((c[j]*v[i-j] for j in range(1,i+1) if c[j] and v[i-j]),K.zero)/c[0])
  return A(v)
 def __truediv__(self,b):return self*A(b).inv()
 def __pow__(self,n):
  a=A(1)
  for i in range(n):a=a*self
  return a
 def show(self,label,n=5):
  print(label,[(i,str(v)) for i,v in enumerate(self.c[:n+1]) if v],flush=True)
e=A([K.zero,K.one]); y=e*A(-1/t); de=e*e*A(-1/t)
H=2*y+2*de-1; M=y-2; U=y-1; La=6-4*y-4*de
X=[A(W)]
def mul(a,b):
 v=[A() for _ in range(len(a)+len(b)-1)]
 for i,c in enumerate(a):
  for j,f in enumerate(b):v[i+j]=v[i+j]+c*f
 return v
def dot(a,b):return sum((x*y for x,y in zip(a,b)),A())
for j in range(6):
 c=mul(mul([H,-1],[M,-1]),[comb(j,i)*de**(j-i) for i in range(j+1)])
 c2=[A()]*j+mul([-1,1],[M+2*de,1]); c=[a-b for a,b in zip(c,c2)]
 X.append(((e*(M+2*de) if j==0 else A())-dot(c[:j+1],X))/(La+j*de))
Y=[((La*(M+2*de)-(H*M+M+2*de))*X[0]+(1-H-La)*(M+2*de)*e)/(2*(M+de)*(1-M-de))]
for j in range(4):Y.append((M+de)*Y[j]-(M+2*de)*(X[j]-(e if j==0 else A()))-X[j+1])
w=mul([y+de,-1],[de,1]);q=mul([y+de,-1],[0,1]); aw=mul([-1,1],[H,-1]);V=dot(w,X); Q=dot(q,Y); B=(dot(mul(w,aw),X)+dot(mul(q,aw),Y))/(2*U*(2*U+de));E=-e*de*(2*y+3*de)*(M+2*de)/(2*(2*U+de)*(4*M+2*de));Z=-B+de*(Q+V)
F=-3*(3*y-4+de)**2*(B+E)*Q-32*(y-3+de)*Z*Z
F.show('F',6)
P=[A(1)]
for f in ([H,-1],[1,-1],[M,-1],[M-de,-1],[M+de,1],[M+2*de,1]): P=mul(P,f)
T=dot(P,X)/(H*M*(M-de)*(M+de)*(M+2*de));T.show('T',4)
```

Executed output, load-bearing terms:
```
F [(5, '(12*t**3*W - 4*t**3 - 156*t**2*W**2 + 80*t**2*W - 12*t**2 + 176*t*W**2 - 48*t*W - 48*W**2)/(27*t**5)'), (6, '(-72*t**4 + 8856*t**3*W**2 - 3240*t**3*W + 96*t**3 - 11961*t**2*W**2 + 3654*t**2*W - 353*t**2 + 6924*t*W**2 - 1412*t*W - 1412*W**2)/(486*t**6)')]
T [(0, 'W'), (2, '(-3*t*W + 2*t + 4*W)/(6*t**2)'), (3, '(15*t**2 + 39*t*W - 28*t - 56*W)/(36*t**3)'), (4, '(261*t**2*W - 756*t**2 - 2046*t*W + 704*t + 1408*W)/(432*t**4)')]
```
Separate exact SymPy factor/solve/differentiate returned the leading factorization, the two w_i and the two g_i displayed in sections 1–2. No finite band scan. The exact series is algebraic evidence; the compactness, monotone transport, integer divisor bounds and CRT argument are human proofs.

## 6. Next

Explore whether the critical window is actually excluded by complementary coarse-prime or MT higher-order cofactor observations; study whether the isolated-label capacity can be iterated using the same-budget correlations or larger gaps with a more efficient divisor estimate. Retain all actual budget identities and residuals; no independent acceptance or formal completion asserted.
