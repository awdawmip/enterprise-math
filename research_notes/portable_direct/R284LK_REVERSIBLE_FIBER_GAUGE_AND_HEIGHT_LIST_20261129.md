# R284LK — Reversible signed-fiber gauge and bounded-height joint root list

2026-11-29. Author proof and exact rational author checks, NOT_REVIEWED. Auxiliary arithmetic, not native spatial attribution. Own Researcher-ID EM-DIRECT-0C386E, TASK_RESEARCH, session MCP-8cd6c4fa26b9459d923ff73ba0082220, Activity RA-B82240E8488EF5A1DA5186C4. Original registration r1-20261124-0256-r284gd-session-v1 SUCCEEDED; own recovery r1-20261129-1657-own-recovery returned no RUN or protected write authority. LEASED inventory r1-20261129-1657-owner-leased SUCCEEDED, as_of 2026-11-29T08:59:34.029153Z, 550 tasks, empty LEASED filter, snapshot INV-809801d6fc544130d71f2fb8a2e0aeea, Source f7848bce75181396719f582b3d9e3b8e5958d35c; receipt observed 09:00:54Z. No formal task or claim changed. Global bootstrap/manual both blob-matched at immutable main 03c9e3f1a2eb094a4f4a82d3aada73a82bcaa2af. P000 V4 projection matched canonical blob, Source P000 V5, ACTIVE worldview, joint observer preservation, portable protocol, informed research and research method consulted. 

Frozen scientific input: LJ 076cf1bae13d18d33261cbb29ffa2528724c6efe:research_notes/portable_direct/R284LJ_CONSTANT_STATE_AFFINE_FIBER_TRANSPORT_20261129.md; retain its LI/LH/LD pins unchanged. No rerun of inherited d<=5000 sign bridge. 

## 1. Exact diagonal gauge on the two-state signed quotient

For d>=4 and r in I_d, m=d-2r, j=3r-d, U=2m+j+1, M=m+1. Each of the four LJ streams is (L,K,g)=(U,M,j),(M,U,j),(U,M,j-1),(M,U,j-1). Let f(a)=(-1)^a binom(2L,a) Beta(g+a,2K+1), F=sum_{a=0}^L f(a), B=f(L), and let G=sum_{a=0}^{2L} f(a). All rational, with g>=1. Exact binomial summation under the finite beta integral gives
G=Beta(g,s), s=2L+2K+1.
Since B is nonzero in Q, put h=(F-G)/B. This is also the explicit LH signed-prefix coefficient
h=1-H_p(L)/(L+1)_rising_{g-1},
where T=2L+2K+g, P(b)=(2L-b+1)_rising_{g-1}, P(b)=sum c_i (b)_falling_i and H_p(b)=(T-b) sum c_i (b)_falling_i/(T-i).
Indeed LJ's prefix identity applies for all g with g-1<T: F=H_p(2L)/(2K+1)_rising_g+h B, and its constant equals G by applying the same prefix identity to the complete sum. Alternatively h can be computed directly by the displayed quotient with exact sums. The denominator of each f(a) divides a product of integers <=T, and B is a unit in Z localized at primes <=Y=2d+2: its factorial expression has all prime factors <=T<=Y. Thus h and G and B are defined over this localization, and G,B are units there. No expansion cost reduction for arbitrary h is asserted; h can be transported as below.

For a legal adjacent step m>=2, let (l,k)=(1,2) or (2,1), L'=L-l, K'=K-k, g'=g+3. Define x=g+L, y=2K+1. Then
lambda= (g)_rising_3 (g+s-1)_falling_3 / (s-1)_falling_6,
mu=(-1)^l (L)_falling_l^2 (x)_rising_k (x+y-1)_falling_k / [(2L)_falling_{2l}(y-1)_falling_{2k}].
The exact LJ linear state map in (F,B) coordinates is
T_r = [[lambda, h' mu-lambda h],[0,mu]],
and det T_r=lambda mu, a unit at every modulus with prime factors >Y. In the coordinates (F-h B,B) it is exactly diag(lambda,mu). This is a statement about the full two-dimensional formal quotient, not merely an equality along one evaluated trajectory.

Proof: B' depends only on B by LJ's endpoint backward ratio, so T_r is triangular. Direct factorial cancellation gives B'/B=mu and G'/G=lambda (s'=s-6; x'=x+k,y'=y-2k). To identify the first column, apply the exact same LJ moment recurrence to the full interval 0<=a<=2L: the terminal boundary flux is zero because f(2L+1)=0. Hence the formal LJ state (G,0) recovers all full moments. Its first-kind degree-six transport is the full new sum because new binomial factors vanish above 2L'; its second-kind reciprocal moment reduction also holds with zero terminal flux. Endpoint corrections vanish when B=0. Thus T_r(G,0)=(G',0), yielding first coefficient lambda. The actual state (F,B) is sent to (F',B'), and F=G+hB, F'=G'+h'B'. Subtract the first column contribution; since B !=0 this determines the second column exactly as h' mu-lambda h. All identities descend to rough moduli because LJ's cancelled formula and the explicit factors are units there; every denominator and numerator factor in lambda and mu has absolute value in [1,Y] for the legal step. In particular det is nonzero over Q and invertible over prime powers and composite rough moduli. The inverse is explicit: B=B'/mu, F=(F'-(h' mu-lambda h)B)/lambda. h'= (T_r[0,1]+lambda h)/mu permits constant ring-operation gauge propagation from the first fixed gap. Each stream label remains intact.

Consequence: all four labeled LJ two-state maps are reversible on their stated quotient (8 scalar state coordinates in the direct sum). There is no nontrivial rank-loss mechanism within this quotient over a single common rough modulus. The invariants (F-hB)/G and B divided by its initial-boundary transport product are constant under each stream's transition. This does NOT assert completeness for arbitrary original branch observers, or absence of further cross-stream relations. The result prevents interpreting invertible transport itself as an arithmetic obstruction. It supplies backward exact transfer and gauge-normalized arithmetic observations.

## 2. Bounded-height joint quadratic list lemma

Let P be distinct primes. At every p let Q_p(T) be a nonzero polynomial modulo p of degree <=k (k>=1), and let candidate rationals u/v be reduced, v>0, p not dividing v, max(|u|,v)<=H. Assume Q_p(u/v)=0 for every p in P. If product_{p in P} p > (2H^2)^{binom(k+1,2)}, there are at most k such rationals.

Proof: assume k+1 distinct rationals u_i/v_i. For each p, at most k roots are possible in F_p, so at least one pair agrees modulo p. Therefore p divides one of the nonzero cross determinants u_i v_j-u_j v_i. The product of the distinct primes divides the product of all pair determinants (integer, nonzero). Each determinant has absolute value <=2H^2. Contradiction. This preserves prime labels; it is not an assumption of probabilistic independence. If a polynomial is identically zero at p, discard that constraint only for this lemma and retain its label as unresolved. Degree 0 nonzero makes the list empty. A stronger special case: if the product of primes having a nonzero degree-one constraint exceeds 2H^2, there is at most one solution, independent of other constraints.

For R284 use LJ's Q_p(T)=A_r T^2+B_r T+C_r reduced at each labeled p dividing q+r with p>Y. On the root localization window 4d^2/5<=q<=4d^2/3, for d>=4, (2d+2)^2>4d^2/3+d/2, hence each rough part is either 1 or a single prime of exponent one. Distinct r labels cannot share any such prime since |r-r'|<Y. The initial X0=(-1)^M binom(2M,M) Beta(x0,y0) with x0=M+j-1,y0=2U+1 at initial j=2,3,4 has height at most H_d= max(4^M,x0*2^(x0+y0-1)) <= Y*2^Y by Beta(x0,y0)=1/[x0 binom(x0+y0-1,x0)]. Its reduced denominator has no primes >Y. Thus all candidate rationals of height <=H_d satisfying nonzero labeled quadratics are at most two if the good-prime product exceeds (2H_d^2)^3. LD's inherited total rough log mass is |I_d| log d+O(d); it would suffice to show the mass of identically-zero coefficient rows is o(d log d), or directly that the good log mass exceeds 3 log(2H_d^2). This condition is NOT established here. Even when it holds, a list of size <=2 is not an empty list and does not itself exclude the actual X0. Additional arithmetic exclusion or a constructive list algorithm with a check of X0 is required. This is a deterministic joint height constraint and precise next target, not an unbounded integer-root proof.

## 3. Actual author checks

Python Fraction, d=4..100, every legal transition r->r+1 with m>=2, four labeled streams. Tested both basis columns of LJ transport, off-diagonal identity, actual state transport, direct factorial ratios, determinant. 2884 stream transitions, 14420 assertion groups passed (five groups per transition). Exact Q arithmetic, not independent review. Reproduction below. No finite positive-budget range extension.

```python
from fractions import Fraction as F
from math import factorial as fac, comb, prod

def beta(a,b): return F(fac(a-1)*fac(b-1),fac(a+b-1))
def rf(x,k): return prod(range(x,x+k))
def ff(x,k): return prod(range(x-k+1,x+1))
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def ev(p,a): return sum(c*a**i for i,c in enumerate(p))
def f(L,K,g,a): return (-1)**a*comb(2*L,a)*beta(g+a,2*K+1)
def state(L,K,g): return sum((f(L,K,g,a) for a in range(L+1)),F(0)),f(L,K,g,L)
def full(L,K,g): return beta(g,2*K+2*L+1)
def transfer(L,K,g,l,k,s,B):
    c=g+2*K+1; mom=[s]; v=[1]
    for i in range(6):
        P=mul([-2*L*g,g-2*L,1],v); P[i+1]-=c-1; P[i+2]-=1
        assert P[i+2]==0 and P[i+1]==i-2*L-2*K
        mom.append((-L*(L+g)*(L+1)**i*B-sum(a*b for a,b in zip(P[:i+1],mom)))/(i-2*L-2*K)); v=mul(v,[1,1])
    N=[1]
    for i in range(2*l): N=mul(N,[2*L-i,-1])
    for i in range(3): N=mul(N,[g+i,1])
    H=ff(2*L,2*l)*ff(2*K,2*k)
    if k==2:
        N=mul(N,[g+2*K,1]); total=sum(a*b for a,b in zip(N,mom))
    else:
        v=N[:]; Q=[0]*(len(v)-1)
        for i in range(len(v)-1,0,-1): Q[i-1]=v[i]; v[i-1]-=c*v[i]
        hc=-ff(c+2*L-1,3)*ff(c-g-1,2)
        assert hc*(c+2*L)*(c-g)==v[0]
        total=sum(a*b for a,b in zip(Q,mom))+hc*((2*L+c-g)*s-F(L*(L+g),L+c)*B)
    total/=H
    def ratio(a): return F(ev(N,a),H*(a+c if k==1 else 1))
    val=B
    for a in range(L,L-l,-1):
        total-=val*ratio(a)
        val*=F(a*(a+c-1),(a-1-2*L)*(a-1+g))
    return total,val*ratio(L-l)
def check():
    checks=0; streams=0
    for d in range(4,101):
        for r in range((d+4)//3,d//2+1):
            m=d-2*r; j=3*r-d
            if m<2: continue
            U=2*m+j+1; M=m+1
            for L,K,l,k in [(U,M,1,2),(M,U,2,1)]:
                for g in [j,j-1]:
                    L2=L-l; K2=K-k; g2=g+3; s=2*L+2*K+1; x=g+L; y=2*K+1
                    lam=F(rf(g,3)*ff(g+s-1,3),ff(s-1,6))
                    mu=F((-1)**l*ff(L,l)**2*rf(x,k)*ff(x+y-1,k),ff(2*L,2*l)*ff(y-1,2*k))
                    p0,p1=transfer(L,K,g,l,k,F(1),F(0)); q0,q1=transfer(L,K,g,l,k,F(0),F(1))
                    old=state(L,K,g); new=state(L2,K2,g2)
                    h=(old[0]-full(L,K,g))/old[1]; h2=(new[0]-full(L2,K2,g2))/new[1]
                    assert (p0,p1,q1)==(lam,0,mu)
                    assert q0==h2*mu-lam*h
                    assert transfer(L,K,g,l,k,*old)==new
                    assert lam==full(L2,K2,g2)/full(L,K,g) and mu==new[1]/old[1]
                    assert p0*q1-p1*q0==lam*mu
                    streams+=1; checks+=5
    print({'d_range':[4,100],'transitions_four_streams':streams,'exact_assertion_groups':checks})
if __name__=='__main__': check()
```
Executed output: {'d_range': [4, 100], 'transitions_four_streams': 2884, 'exact_assertion_groups': 14420}.

## 4. Next
Investigate the nonzero-row condition directly: for p>Y the two scalar coefficients of W*Q* and (Z*)^2 in LD are units. If Q* and Z* are linearly independent as affine polynomials over F_p, then S cannot be identically zero (evaluate at the projective zero of Q*). Thus a controlled resultant for these two affine forms, or a direct primitive-coefficient certificate, can establish good-prime mass. Test that property at the actual frozen candidate labels; preserve possible identically-zero rows as counterexamples. Continue with a constructive height-list exclusion, not a claim that CRT or invertibility alone contradicts integer roots. Inherited d<=5000 range unchanged; no new review or formal Result.
