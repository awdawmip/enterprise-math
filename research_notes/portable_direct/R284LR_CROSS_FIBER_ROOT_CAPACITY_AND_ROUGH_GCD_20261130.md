# R284LR — Cross-fiber root capacity and rough-GCD separation

2026-11-30. Author proof and exact integer/finite-field author checks; NOT_REVIEWED. Auxiliary arithmetic, no native spatial attribution. Own researcher EM-DIRECT-0C386E / TASK_RESEARCH; Activity RA-B82240E8488EF5A1DA5186C4. Own session recovery r1-20261130-0056-own-recovery-v1 returned the original registration and no RUN, no shared execution authority. LEASED query r1-20261130-0056-owner-leased-v1 SUCCEEDED, as_of 2026-11-29T16:58:08.613719Z, 550 tasks, zero LEASED, Source 75b6d506e03e83b9a18165387de58fa199993f68; independent continuation without claim mutation. Global entries verified at b8b0c57a10e10e3bda74e0d300229b46e79e81c7, global P000 V4, Source V5 and companion worldview and residual contracts consulted, current portable and research method rules. No new scientific pin or re-run of inherited finite integer exclusion.

Frozen inputs:
- LQ db23f65d86c80696a86289ae77b12cb566d69949:research_notes/portable_direct/R284LQ_CRT_PAIR_DENSITY_AND_HEIGHT_ONLY_LIMIT_20261129.md (exact scaled integer carrier, rough labels, density and height-only obstruction).
- LJ 076cf1bae13d18d33261cbb29ffa2528724c6efe:research_notes/portable_direct/R284LJ_CONSTANT_STATE_AFFINE_FIBER_TRANSPORT_20261129.md (common affine X0, moment recurrence and transport, original derivatives).
- Inherit LJ/LQ's exact underlying scientific pins. LK gauge and LO boundary factor are used through the previously reported frontier; the gauge used below is also proved directly from LJ and the full finite sum. No assertion of fresh independent review of those notes.

## 1. Shared-root capacity and exact diagonal observer

Let I_d=[ceil((d+2)/3), floor(d/2)] intersect Z, M_d=|I_d|, Y=2d+2, Q_d=[ceil(4d^2/5),floor(4d^2/3)] intersect Z. For a prime p>Y, LJ gives polynomials S_r(X0) of degree <=2 in a common formal X0; X0(actual) is a unit. Normalize t=X0/X0(actual). By unit transport this is exactly X_r/X_r(actual) for every fiber, and the real observation is at t=1. Write R_{r,p}={t in F_p^*: S_r(t)=0}, including the entire unit group for identically zero S_r. Define C_p(J)=max_{t in F_p^*} #{r in J:t in R_{r,p}}, for J subset I_d; C_p(empty)=0. Root sets retain all fiber labels, not just their marginal counts.

The LQ necessary condition for a surviving q is: for every r in I_d and p>Y with p|q+r, 1 belongs to R_{r,p}. If n is any integer divisible by a rough p, and H is a set of surviving q, then
   |H intersect (n-I_d)| <= C_p(I_d).
More precisely for any budget subset W,
   |H intersect W intersect (n-I_d)| <= C_p((n-W) intersect I_d).
Proof: map q to r=n-q injectively. Each corresponding polynomial vanishes at the SAME unit t=1. The maximum over t is an upper bound even without evaluating which common unit is the true one. This is an exact observer for the specified local common-root necessary conditions, not a replacement for the original polynomial or all future observers. It retains composite n=q+r and distinct fiber labels. Different prime labels do not share a finite field.

If W=[a,b] intersect Z is within Q_d and b-a+1<=M_d, then every n in [b+min I_d,a+max I_d] gives the same diagonal observer across ALL W. For any such n with rough p|n:
   #survivors in W <= C_p(n-W).
In particular if one such capacity is zero, the entire short window is excluded; if capacity <=k, at most k budgets survive there. For a pair q,q+h, n=q+r=(q+h)+(r-h) with both fibers legal; if their unit root sets are disjoint, that prime prevents both budgets from surviving, irrespective of X0. Overlap of root sets is only a necessary condition, not sufficiency. The homogeneous Sylvester resultant alone can vanish from a shared root at infinity if degrees drop, so use affine unit-root intersection or polynomial gcd with zero/constant cases handled explicitly.

Conditional short-window corollary: for any fixed epsilon in (0,1/2), L<= (1/2-epsilon) M_d, the intersection interval above contains at least epsilon M_d-O(d/log d)-1 integers with NON-edge rough primes, using LD/LQ's inherited uniform mass T(a)=M_d log d+O(d), one rough prime per a+r, each log p<=2 log d+O(1), and distinct rough primes across fibers. Hence if those eligible primes include even one p with C_p(I_d)<=k, #survivors<=k, improving the height-only O(d/log d) estimate locally. A uniform bound on nonedge capacity across all required primes would give the desired constant upper bound; this is OPEN, and would still not alone exclude a single surviving q. For actual observation t=1 one may use actual multiplicity, stronger than the maximum. Edge p=2d+3 is exceptional: LO's t=4 factor implies C_p(I_d)=M_d for every such prime, not just an occasional degeneracy.

## 2. Direct formal-coordinate reconstruction used for tests

Use LJ's four streams (L,K,g)=(U,M,j),(M,U,j),(U,M,j-1),(M,U,j-1), m=d-2r,j=3r-d,U=2m+j+1,M=m+1. f(a)=(-1)^a binom(2L,a) Beta(g+a,2K+1). For every needed weighted moment, the first stream (L=U) has constant formal boundary and constant full sum. In the second stream (L=M), B(t)=t B_actual, with full sum G=Beta(g,2L+2K+1) constant. The partial sum F(t)=G+t(F_actual-G): this follows from LJ's affine initialization, its moment recurrence and the full finite sum identity. More explicitly, at initialization F-G is the coefficient times B by the signed prefix formula; at every legal transition the full sum transports as G'=lambda G (LK), and F-G is a multiple of B, so the same decomposition persists. For higher moments the LJ telescoping recurrence has nonzero unit leading coefficient and boundary proportional to B; the full sum over 0..2L has zero terminal contribution. Consequently for any of the degree<=4 weight polynomials P, the second stream formal weighted sum is G_P+t(F_P-G_P), where G_P is the full weighted sum and F_P the partial weighted sum. First streams are constant. Use exact factorials mod p for these sums and the endpoint E(t)=t E_actual. S(t)=alpha W(t)Q(t)+beta Z(t)^2. No factorial division by a nonunit; all factorial indices <=Y. This is independent of the LJ state-sweep implementation; direct original product-rule derivatives crosscheck V,Q,A,E at both extreme fibers. The moment identity covers the formal coefficient decomposition, not just agreement at t=1.

## 3. Executed finite-field capacity experiment

Exact Python integer modular arithmetic, complete d=4..120, every prime 2d+2<p<=6d, every legal fiber, excluding empty fiber domains. Root counts via a finite square-residue table and exact inverse; check t=1 against direct evaluation of polynomial. Results:
- 4,934 (d,p) domains; 63,298 fiber-prime observations; 9,826 independent-implementation component-vector comparisons (V,Q,A,E); no identically zero polynomial; 210 actual t=1 zero labels.
- Edge domains 48, capacity equals full fiber count (checked root t=4).
- Nonedge domains 4,886: capacity 0: 52; 1: 3,767; 2: 1,056; 3: 11. No capacity >=4 in this finite domain.
- 57,951 nonedge adjacent fiber pairs, of which 14,631 both have nonempty unit-root sets; 191 have a common formal unit root, but NONE have common actual root t=1.
- Counterexample to uniform capacity <=2: d=67,p=151,t=15, fibers r=23,25,29.
- Example of adjacent formal common root: d=12,p=71,r=5,6, sets {16,48} and {16}; not common actual root.

## 4. Full integer GCD experiment and exact counterexamples

Using LQ's original exact integer carriers J_r (scaled by binomial normalizers and L^8; all scaling factors Y-smooth), compute gcd(|J_r|,|J_s|) and remove every prime power <=Y by repeated gcd with primorial <=Y. This needs no factorization of large J and covers ALL rough primes including those far outside p<=6d. Complete d=4..160, every legal pair with s-r=1,2,3. All divisions in carrier construction asserted exact; zero carriers none.
Gap 1: 1,951 pairs, no nontrivial rough gcd.
Gap 2: 1,801 pairs, exactly 2 nontrivial rough gcds.
Gap 3: 1,657 pairs, exactly 1 nontrivial rough gcd.
Witnesses (d,r,s,rough_gcd):
(138,58,60,467), (141,48,51,379), (149,64,66,6673).
Independent branch modular checks on these three primes give actual zero fibers exactly [58,60], [48,51], [64,66] respectively (full I_d sweep). Their capacities are all 2. Example common composite diagonal for d=149: n=20019=3*6673; q=19955 at r=64, q'=19953 at r=66. Both in Q_d, and p=6673 divides both observation carriers. This is a counterexample to pairwise rough-coprimality for nonadjacent fibers, not an integer root or proof these two budgets survive other labels. The p=6673 witness is outside the smaller-prime experiment, so it demonstrates why that experiment cannot substitute for exact GCD. Adjacent rough-coprimality is a conjecture, supported only on d<=160, not established universally. Even proving it would preclude common labels for adjacent surviving budgets but would not exclude singletons.

## 5. Reproduction code (executed Python, SymPy prime enumeration)

The following contains the actual two experiment algorithms, with the same exact domains. No floating-point decisions. The independent derivative implementation and large-integer gcd both retain original observer scaling, with no claim of independent reviewer.
~~~python
from math import gcd, lcm
from collections import Counter
from sympy import primerange

def sweep(d,p):
    Y=2*d+2; lo=(d+4)//3; hi=d//2
    fac=[1]*(Y+1)
    for i in range(1,Y+1):fac[i]=fac[i-1]*i%p
    inv=[1]*(Y+1);inv[Y]=pow(fac[Y],-1,p)
    for i in range(Y,0,-1):inv[i-1]=inv[i]*i%p
    def branch(L,K,g,first,U):
        J=pow(2*(U-1)*(2*U-1),-1,p)
        v0=v1=a0=a1=0
        for a in range(2*L+1):
            f=fac[2*L]*inv[a]*inv[2*L-a]*fac[g+a-1]*fac[2*K]*inv[g+a+2*K]%p
            w=(-1 if (a+g-1)%2 else 1)*(2 if first else 1)*(L-a)*(K+g+a)*f
            t=L-a if first else K+g+a
            aw=w*(U*U-t*t)*J
            if a<=L: v1+=w;a1+=aw
            v0+=w;a0+=aw
        if first:return (v1%p,0),(a1%p,0)
        return (v0%p,(v1-v0)%p),(a0%p,(a1-a0)%p)
    def add(a,b):return tuple((x+y)%p for x,y in zip(a,b))
    def mul(a,b):return (a[0]*b[0]%p,(a[0]*b[1]+a[1]*b[0])%p,a[1]*b[1]%p)
    def raw(n,h):
        v=[1];a=[0]
        for i in range(d):
            z=pow(n+i+3,-1,p);x=(n-i)*z%p;dx=h*(2*i+3)*z*z%p
            v.append(v[-1]*x%p);a.append((a[-1]*x+v[-2]*dx)%p)
        return v,a
    def direct(r):
        u=d-r;m=d-2*r;j=3*r-d
        v,vd=raw(u,1);w,wd=raw(m,2);V=Q=A=0;J=pow(2*u*(2*u+1),-1,p)
        for k in range(d+1):
            l=d-k; a=(k+1)*(l+1)*(vd[k]*w[l]+v[k]*wd[l]);b=(k+1)*l*(vd[k]*w[l-1]+v[k]*wd[l-1]) if l else 0
            V+=a;Q+=b;A+=(u-k)*(u+k+2)*J*(a+b)
        E=vd[d]*(-r)*(2*d+3)*(m+2)*pow(2*(2*u+1)*(4*m+2),-1,p)
        norm=fac[2*u+2]*inv[u]*inv[u+2]*fac[2*m+2]*inv[m]*inv[m+2]%p
        return tuple(x*norm%p for x in (V,Q,A,E))
    sqrt={}
    for t in range(p):sqrt.setdefault(t*t%p,[]).append(t)
    hist=Counter(); actual=[]; rows=[]; allzero=0; checks=0
    for r in range(lo,hi+1):
        m=d-2*r;j=3*r-d;U=2*m+j+1;M=m+1
        v1,a1=branch(U,M,j,True,U);v2,a2=branch(M,U,j,False,U)
        q1,a3=branch(U,M,j-1,True,U);q2,a4=branch(M,U,j-1,False,U)
        V=add(v1,v2);Q=add(q1,q2);A=add(add(a1,a2),add(a3,a4))
        X=(-1 if M%2 else 1)*fac[2*M]*inv[M]**2*fac[M+j-2]*fac[2*U]*inv[M+j+2*U-1]%p
        E=(0,(-1 if j%2 else 1)*M*(-r)*(2*d+3)*(m+2)*X*pow((M+1)*2*(2*U-1)*(4*m+2),-1,p)%p)
        if (r==lo or r==hi):
            assert tuple(sum(a)%p for a in (V,Q,A,E))==direct(r);checks+=1
        W=add(A,E);Z=add(add(V,Q),tuple(-r*x%p for x in A));alpha=-3*r*(5*m+2*j+1)**2;beta=32*(j-1)
        c,b,a=tuple((alpha*x+beta*y)%p for x,y in zip(mul(W,Q),mul(Z,Z)))
        if a:roots={(s-b)*pow(2*a,-1,p)%p for s in sqrt.get((b*b-4*a*c)%p,[])}-{0}
        elif b:roots={-c*pow(b,-1,p)%p}-{0}
        elif c:roots=set()
        else:roots=set(range(1,p));allzero+=1
        assert ((1 in roots)==((a+b+c)%p==0))
        if 1 in roots:actual.append(r)
        hist.update(roots); rows.append((r,roots))
    return hist,actual,rows,allzero,checks

def experiment():
    cap=Counter();bound=Counter();adj=actual_adj=0;domains=fibers=checks=zero=actual_count=0; examples=[]; maxcap=[]; edge=0; informative_pairs=0; pairs=0
    for d in range(4,121):
        for p in primerange(2*d+3,6*d+1):
            h,act,rows,z,ch=sweep(d,p)
            if not rows:continue
            domains+=1;fibers+=len(rows);checks+=ch;zero+=z;actual_count+=len(act)
            k=max(h.values(),default=0); (bound if p==2*d+3 else cap)[k]+=1
            if p==2*d+3:
                assert h[4]==len(rows);edge+=1
            else:
                if k>=4: maxcap.append((d,p,k,len(rows),[t for t,v in h.items() if v==k][:6]))
                for (r,a),(s,b) in zip(rows,rows[1:]):
                    pairs+=1
                    if a and b:informative_pairs+=1
                    if a&b:
                        adj+=1
                        if len(examples)<12:examples.append((d,p,r,sorted(a),sorted(b)))
                    if 1 in a&b:actual_adj+=1
    print(dict(domains=domains,fibers=fibers,checks=checks,allzero=zero,actual_count=actual_count,edge_domains=edge,edge_capacity=dict(sorted(bound.items())),nonedge_capacity=dict(sorted(cap.items())),nonedge_adjacent_pairs=pairs,both_nonempty=informative_pairs,common_root_adjacent=adj,actual_common_adjacent=actual_adj,examples=examples,capacity_ge4=maxcap[:25],capacity_ge4_count=len(maxcap)))

def carriers(d):
    Y=2*d+2;fac=[1];lc=[1]
    for i in range(1,Y+1):fac.append(fac[-1]*i);lc.append(lcm(lc[-1],i))
    def C(n,k):return fac[n]//fac[k]//fac[n-k]
    def ex(x,y):
        q,r=divmod(x,y);assert r==0;return q
    for r in range((d+4)//3,d//2+1):
        u=d-r;m=d-2*r;j=3*r-d;L=lc[2*d-r+2];L2=L*L;L3=L2*L
        def arr(n,h):
            v=[];a=[];H=0
            for k in range(d+1):
                if k<=n:
                    v.append(C(2*n+2,n-k));a.append(h*v[-1]*H)
                    if k<n:H+=ex(L2,n-k)-ex(L2,n+k+3)
                else:
                    i=k-n;v.append(0);a.append(h*(-1 if i%2==0 else 1)*ex(L2,i*C(2*n+i+2,i)))
            return v,a
        R,Rd=arr(u,1);M,Md=arr(m,2);V=Q=W=0
        for k in range(d+1):
            t=d-k;a=(k+1)*(t+1)*(Rd[k]*M[t]+R[k]*Md[t]);b=(k+1)*t*(Rd[k]*M[t-1]+R[k]*Md[t-1]) if t else 0
            V+=a;Q+=b;W+=(u-k)*(u+k+2)*ex(L2,2*u*(2*u+1))*(a+b)
        ep=Rd[d]*M[0]*(-r)*(2*d+3)*(m+2)*ex(L3,2*(2*u+1)*(4*m+2))
        Z=-r*W+(V+Q)*L2
        J=-3*r*(5*m+2*j+1)**2*(W*L+ep)*Q*L+32*(j-1)*Z*Z
        yield r,J

def gcd_experiment():
    tally=Counter();nontriv=[];zeros=[]
    for d in range(4,161):
        rows=list(carriers(d));P=1
        for p in primerange(2,2*d+3):P*=p
        for r,J in rows:
            if not J:zeros.append((d,r))
        for h in [1,2,3]:
            for (r,J),(s,K) in zip(rows,rows[h:]):
                if not J or not K:continue
                G=gcd(J,K);tally[h]+=1
                while (g:=gcd(G,P))>1:G//=g
                if G>1:nontriv.append((d,r,s,G))
    print(dict(pairs=dict(tally),zero_carriers=zeros,nontrivial_rough_gcd=nontriv))

if __name__=='__main__':
    experiment()
    gcd_experiment()
    for d,r,s,p in [(138,58,60,467),(141,48,51,379),(149,64,66,6673)]:
        h,a,rows,z,c=sweep(d,p)
        print('actual gcd witness',d,r,s,p,'actual',a,'cap',max(h.values()))
    h,a,rows,z,c=sweep(67,151)
    print('capacity3',67,151,15,[r for r,roots in rows if 15 in roots])
~~~

Actual output of main capacity experiment:
~~~text
{'domains': 4934, 'fibers': 63298, 'checks': 9826, 'allzero': 0, 'actual_count': 210, 'edge_domains': 48, 'edge_capacity': {1: 3, 2: 4, 3: 2, 4: 3, 5: 3, 6: 2, 7: 3, 8: 3, 9: 2, 10: 1, 11: 3, 12: 3, 13: 1, 14: 3, 15: 2, 16: 3, 17: 1, 18: 2, 19: 3, 20: 1}, 'nonedge_capacity': {0: 52, 1: 3767, 2: 1056, 3: 11}, 'nonedge_adjacent_pairs': 57951, 'both_nonempty': 14631, 'common_root_adjacent': 191, 'actual_common_adjacent': 0, 'examples': [(12, 71, 5, [16, 48], [16]), (16, 67, 7, [41, 45], [41, 66]), (18, 43, 7, [6, 29], [6, 14]), (26, 67, 10, [21, 32], [21, 45]), (26, 73, 12, [34, 59], [49, 59]), (26, 149, 11, [5, 32], [5, 8]), (27, 107, 10, [24, 66], [19, 66]), (27, 139, 10, [39, 125], [125, 131]), (28, 101, 12, [11, 76], [7, 11]), (29, 79, 13, [6, 10], [6, 41]), (30, 97, 12, [75, 76], [69, 75]), (31, 89, 14, [6, 51], [6, 85])], 'capacity_ge4': [], 'capacity_ge4_count': 0}
{'pairs': {1: 1951, 2: 1801, 3: 1657}, 'zero_carriers': [], 'nontrivial_rough_gcd': [(138, 58, 60, 467), (141, 48, 51, 379), (149, 64, 66, 6673)]}
capacity3 67 151 15 [23, 25, 29]
actual gcd witness 138 58 60 467 actual [58, 60] cap 2 q 15353
actual gcd witness 141 48 51 379 actual [48, 51] cap 2 q 16249
actual gcd witness 149 64 66 6673 actual [64, 66] cap 2 q 19955
~~~

## 6. Frontier

Proved diagonal capacity bound on short windows with LD rough-prime supply; no unconditional uniform bound on capacity or actual adjacent rough-coprimality. Next use LJ's coefficient transport and the gcd of neighboring degree<=2 polynomials, with edge factor explicitly removed, to study actual adjacent gcd and low-capacity prime existence in the shared diagonal. The three nonadjacent counterexamples forbid assuming all rough gcds trivial. A shared modulus is useful only for distinct budgets with the same composite diagonal, not different primes in a single budget; singleton exclusion still open. Preserve previous d<=5000 certification without replay. 
