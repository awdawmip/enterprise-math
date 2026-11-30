# R284LY — Exact local pole removal, subrough prime-band observer, and singular cofactor lift

2026-11-30. Author proof and executed Python exact integer/valuation checks, NOT_REVIEWED. Auxiliary full residual arithmetic, not native spatial attribution. Own recovered TASK_RESEARCH session MCP-8cd6c4fa26b9459d923ff73ba0082220, EM-DIRECT-0C386E, RA-B82240E8488EF5A1DA5186C4; r1-20261130-0800-recovery-read returned own registration metadata and no RUN, no execution authority. Previous owner inventory r1-20261130-0703-leased-read SUCCEEDED, as_of 2026-11-29T23:25:05.622167Z, 550 tasks, no LEASED rows; source 63ebb44b0c7d74531fdde1fb00db7d1ae52be3ce, changed during read. Fresh read r1-20261130-0800-leased-read submitted; initially QUEUED. No shared task claimed or altered. Global canonical main 36c22837a7fa5a94a2a8bde00c0a5714589779b7 entry blobs matched immutable reads. Source control snapshot 0c4b1ce3e15c266ecd631396a777f300ae1244f8, P000 Source V5, global V4 projection matched canonical blob, ACTIVE worldview, joint relation observer, portable, residual and informed TASK method rules consulted.

Frozen inputs (unchanged): LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md; LJ 076cf1bae13d18d33261cbb29ffa2528724c6efe:research_notes/portable_direct/R284LJ_CONSTANT_STATE_AFFINE_FIBER_TRANSPORT_20261129.md; LX 3f39848b969f801d24182429506cfcc83dfb55a4:research_notes/portable_direct/R284LX_PADIC_COFACTOR_LIST_AND_HIGHER_JET_EXCLUSION_20261130.md. Inherited LG nonzero second jet only when invoking finite valuation; not independently reviewed. No change to original d<=5000 mother certificate. This new observer is outside the previous rough-prime unit-denominator domain, not a repeat of LX. Novelty across entire repository not certified.

## 1. Exact removal of the pole using the joint cofactor

Use LD notation: I=[ceil((d+2)/3),floor(d/2)], d>=4, r in I, u=d-r, m=d-2r, j=3r-d>=2, N=u+d+2. Here u,m refer to the frozen negative fiber; actual prefix parameters are u+x,m+2x for q=-r+x. R_n(i)=product_{a<i}(n-a)/(n+a+3), V,Q,A,E,W,Z,C exactly as LD. Choose a prime

  2u+2 < p <= N.

This is a new fiber-specific band of width r, below LD's local rough bound, and strictly below the common bound 2d+2. For any positive integer k let x=pk, q=pk-r. Define H(x)=((p+x)/x)^2 C(-r+x,d). Then H extends to a rational function with p-integral coefficients and p-unit denominators at x=0. In particular for all k>0,

  H(pk) = ((1+k)/k)^2 C(pk-r,d) in Z_(p),
  H(pk) mod p = S_tail(d,r,p),

where S_tail is independent of k. If S_tail != 0 then

  v_p(C(pk-r,d)) = 2(v_p(k)-v_p(1+k)),

and the budget is excluded. This includes p|k and p|1+k; neither cofactor residue may be silently discarded. The unnormalized residual may have a negative valuation. Its original rational denominators are nonzero for q>0, and p>r gives q>0 here.

Proof: p>2u+2=d+m+2, so M-prefix denominators are all p-units, and U-prefix denominators contain exactly one p at a=p-u-3, because N<2p. This index satisfies a>=u. For the U-prefix numerator only a=u is divisible by p at x=0; for M only a=m. All other numerator factors are units. The scalar denominators 2(u+x),2(u+x)+1,4(m+2x)+2 are units since 4m+2<2u+2<p and u>0.

For U-prefix indices i<=u there is no exceptional factor; for u<i<p-u-2 the exceptional numerator is x; for i>=p-u-2 the exceptional ratio is x/(p+x). All other factors are rational functions with p-unit denominators. M-prefix indices l<=m have no exceptional factor; l>m have factor 2x. For every a or b branch at least one prefix exceeds its original cutoff because u+m=d-j<=d-2, and the b index pair sums to d-1. Thus multiplying every branch by (p+x)/x yields only unit-denominator rational functions: if U is in its tail, remove x/(p+x); otherwise cancel an x from at least one numerator and retain p+x. Any branch with an extra M numerator 2x vanishes at x=0 mod p. The same cancellation holds for E (U[d] tail). A uses the same branch terms and a unit scalar denominator. Hence scaled V,Q,A,E and their combinations W,Z are p-integral power series in x, with denominators units for all x in p Z_p. C is homogeneous quadratic in W,Q,Z, so the common scale gives H. Mod p only U-tail/M-left terms survive. This is exact cancellation of a named numerator/denominator pair, preserving original q,r,p,k and the full original residual, not an independence approximation or deletion of composite coordinates.

Explicit S_tail: set U_i=0 for i<p-u-2; otherwise U_i=product_{a<i,a!=u}(u-a) / product_{a<i,u+a+3!=p}(u+a+3) mod p. Set M_l=R_m(l) for 0<=l<=m, 0 otherwise (including l<0). Use LD formulas with these U_i,M_l, q=-r, original u,m. All inverses units. Then S_tail is exactly that resulting C. At p=N prime only U_d survives. Q=A=0 (A weight u+d+2=p); V=(d+1)U_d is a unit. Thus S_tail=32(j-1)(d+1)^2 U_d^2 !=0 mod p because 0<j-1<p, d+1<p, and U_d is a unit. This gives an unconditional moving-boundary prime witness for every such (d,r,p). It does not imply every budget has a boundary witness.

## 2. Higher-order list at the newly regularized pole

H(x) has Taylor coefficients h_i in Z_(p). For any n>=1, H(pk) mod p^n is represented by sum_{i<n} p^i h_i k^i. If S_tail=0 then H(pk)/p mod p is affine in k; obtain alpha,beta from values at k=1,2. If both vanish, H(pk)/p^2 mod p is quadratic, obtained from k=1,2,3 for p>2 (finite differences, invert 2). More generally if e=v_p(H(0))<infinity, t=min_i(i+v_p(h_i))<=e, normalized mod p is nonzero degree <=t. This is the LX argument now valid for the formerly singular denominator band. H(0)=p^2 C''(-r,d)/2 by double structural zero; finite e follows if the inherited LG nonzero jet holds. Unlike LX, the admissible integer k can exceed p, so the bound is on residue classes, not automatically on distinct integers. In the legal budget band k interval length <= (8/15)d^2/p+1 < p for sufficiently large d (p>d+2); indeed (8/15)d^2 < p(p-1) for d>=4. Hence there is at most one admissible representative per residue class for this interval. We retain explicit k, including those >=p.

## 3. Exact executed evidence

Full prime band per fiber for six discrete d, all activated positive k in q=[ceil(4d^2/5),floor(4d^2/3)]:
d, labels, incidences, nonzero mod p, zero labels, zero incidences, p=N labels
30 18 205 205 0 0 1
60 49 1186 1136 2 50 2
120 200 9394 9210 4 184 4
240 645 60850 60638 2 212 7
480 2456 465458 464276 6 1182 11
900 7587 2708435 2705874 7 2561 22
Total 10955 labels, 3245528 incidences, 3241339 nonzero, 21 zero labels, 4189 zero incidences, 47 moving-boundary labels. Incidences are labeled (d,r,p,k), not distinct budget integers. 23869 independent implementation comparisons (endpoints and all special k, 1023 p|k and 1032 p|k+1). Full incidence classification follows proved k-independence, not separate full original-residual evaluations of every incidence.

All zero labels (d,r,p,N-p):
(60,26,83,13),(60,29,73,20),(120,43,181,18),(120,44,193,5),(120,48,157,37),(120,54,149,39),(240,97,313,72),(240,113,269,100),(480,171,653,138),(480,171,719,72),(480,179,613,170),(480,179,691,92),(480,222,587,153),(480,234,521,207),(900,319,1447,36),(900,351,1109,342),(900,370,1123,309),(900,398,1163,241),(900,413,1327,62),(900,438,1249,115),(900,445,971,386).

Higher normalized levels: 20 nonconstant affine labels, one singular affine label. All 4189 initial exceptional incidences filtered by affine residue, with 123 surviving modulo p^2; all 123 evaluated directly modulo p^3. Only one survived p^3: d=240,r=113,p=269,k=254,q=68213. This is a genuine singular first-lift label (alpha=beta=0), not a failure of LX's theorem. For this label direct normalized evaluations H(pk)/p^2 mod p at k=1,2,3 are [211,244,40], yielding 210+254k+16k^2 mod 269, roots 100,254. Only k=254 lies in [172,285]. Direct normalized H(269*254) mod 269^4 = 1343092521 !=0 (mod 269^5 = 74648693015). Thus all 3245528 eligible incidences excluded by normalized orders at most four. This is finite coverage, not uniform nonzero or full new mother proof.

Crucially, the two previously uncovered d=30 budgets in the LQ rough observer have new witnesses: q=888,r=14,p=41,k=22,S_tail=23; q=975,r=12,p=47,k=21,S_tail=30. Both checked via independent original rational valuation evaluation. These close the two old rough-label gaps when the new observer is added, not a new proof that original rough supply holds at d=30.

## 4. Reproduction code

The following is the executed Python arithmetic core and reproduction of the scan (output condensed to totals and singular hit). Python pow(a,-1,m) implements exact modular inverse. No float. Original run source SHA256 eafab3501cf3677dc274f524b3156709d06397e9a8925a846eabb3586734ccd3 and stdout SHA256 77aa5c15251cbad6da99920bf7cf50e49828c7d6cd354746de555804ec8f3000 identify local originals; code below is a compact equivalent reproduction, not claimed byte-identical to the original stdout script.

~~~python
from math import isqrt
from collections import Counter

def primes(n):
    a=bytearray([1])*(n+1);a[:2]=bytes(2)
    for i in range(2,isqrt(n)+1):
        if a[i]:a[i*i:n+1:i]=bytes((n-i*i)//i+1)
    return a

def coeff(d,r,p):
    u,m=d-r,d-2*r; assert 2*u+2<p<=u+d+2
    z=1; U=[0]
    for i in range(d):
        if u-i:z=z*(u-i)%p
        if u+i+3!=p:z=z*pow(u+i+3,-1,p)%p
        U.append(z if i>=p-u-3 else 0)
    M=[1];z=1
    for i in range(m):
        z=z*(m-i)*pow(m+i+3,-1,p)%p;M.append(z)
    V=Q=A=0;den=pow(2*u*(2*u+1),-1,p)
    for i in range(p-u-2,d+1):
        l=d-i
        a=(i+1)*(l+1)*U[i]*M[l] if l<=m else 0
        b=(i+1)*l*U[i]*M[l-1] if 1<=l<=m+1 else 0
        V+=a;Q+=b;A+=(u-i)*(u+i+2)*den*(a+b)
    E=U[d]*(-r)*(2*d+3)*(m+2)*pow(2*(2*u+1)*(4*m+2),-1,p)
    Z=-r*A+Q+V
    return (-3*r*(3*d-4*r+1)**2*(A+E)*Q-32*(d-3*r+1)*Z*Z)%p

def independent(d,r,p,k,a=1):
    q=p*k-r;u,m=q+d,2*q+d;mod=p**a
    def unit(x):
        assert x!=0
        v=0
        while x%p==0:x//=p;v+=1
        return v,x%mod
    def pref(n):
        v=0;z=1;a=[(0,1)]
        for i in range(d):
            h,x=unit(n-i);j,y=unit(n+i+3);v+=h-j
            z=z*x*pow(y,-1,mod)%mod;a.append((v,z))
        return a
    U,M=pref(u),pref(m);V=Q=A=0
    den=pow(2*u*(2*u+1),-1,mod)
    vk,uk=unit(k);vs,us=unit(1+k);sv,su=vs-vk,us*pow(uk,-1,mod)%mod
    exp=a
    def scaled(a,b=(0,1)):
        v=a[0]+b[0]+sv;assert v>=0
        return a[1]*b[1]*su*p**v%mod if v<exp else 0
    for i in range(d+1):
        l=d-i;a=(i+1)*(l+1)*scaled(U[i],M[l]);b=(i+1)*l*scaled(U[i],M[l-1]) if l else 0
        V+=a;Q+=b;A+=(u-i)*(u+i+2)*den*(a+b)
    E=scaled(U[d])*(u-d)*(2*d+3)*(m+2)*pow(2*(2*u+1)*(4*m+2),-1,mod)
    return (3*q*(4*q+3*d+1)**2*(A+E)*Q-32*(3*q+d+1)*(q*A+Q+V)**2)%mod

def bounds(d,r,p):
    return ((4*d*d+4)//5+r+p-1)//p,(4*d*d//3+r)//p

def scan(ds):
    ps=primes(2*max(ds)+2);counts=Counter();zero=[];checks=0;special=Counter()
    for d in ds:
        S=Counter()
        for r in range((d+4)//3,d//2+1):
            u=d-r;N=u+d+2
            for p in range(2*u+3,N+1):
                if not ps[p]:continue
                a,b=bounds(d,r,p)
                if a>b:continue
                c=coeff(d,r,p);S['labels']+=1;S['incidences']+=b-a+1
                if not c:S['zero_labels']+=1;S['zero_incidences']+=b-a+1;zero.append((d,r,p,N-p))
                else:S['nonzero_incidences']+=b-a+1
                if p==N:
                    assert c!=0
                    S['boundary']+=1
                ks={a,b}
                for k in range(a,b+1):
                    if k%p==0 or (k+1)%p==0:
                        ks.add(k);special['p|k' if k%p==0 else 'p|k+1']+=1
                for k in ks:
                    assert independent(d,r,p,k)==c
                    checks+=1
        counts.update(S);print(d,dict(S))
    print('total',dict(counts),'checks',checks,'special',dict(special),'zero',zero)
    lift=Counter();hits=[]
    for d,r,p,h in zero:
        a,b=bounds(d,r,p)
        x,y=independent(d,r,p,1,2),independent(d,r,p,2,2);assert x%p==y%p==0
        beta=((y-x)//p)%p;alpha=(x//p-beta)%p
        lift['singular_labels' if beta==alpha==0 else 'nonconstant_labels' if beta else 'constant_nonzero_labels']+=1
        for k in range(a,b+1):
            if (alpha+beta*k)%p:continue
            assert independent(d,r,p,k,2)==0
            z=independent(d,r,p,k,3);lift['p2_hits']+=1;lift['p3_hits']+=z==0
            if z==0:hits.append((d,r,p,k,p*k-r,independent(d,r,p,k,4)))
    print('lift',dict(lift),'p3 hits and p4 residues',hits)
    for q,r,p in [(888,14,41),(975,12,47)]:
        d=30;k=(q+r)//p;assert q+r==p*k
        c=coeff(d,r,p);assert independent(d,r,p,k)==c!=0
        print('old gap witness',d,q,r,p,k,c)
scan([30,60,120,240,480,900])
p=269;d=240;r=113
v=[independent(d,r,p,k,3)//p**2 for k in (1,2,3)]
c=(v[2]-2*v[1]+v[0])*pow(2,-1,p)%p;b=(v[1]-v[0]-3*c)%p;a=(v[0]-b-c)%p
print(v,a,b,c,[k for k in range(p) if (a+b*k+c*k*k)%p==0])
print([independent(d,r,p,254,j) for j in (3,4,5)])
~~~

## 5. Next

Investigate the new short-tail coordinate h=N-p. When h is fixed, only h+1 U-tail terms survive; derive closed rational coefficients (including the E endpoint) and prove or refute uniform nonzero for successive h. Move toward an unconditional combined witness using both the new subrough band and prior rough band, rather than assuming the new interval always contains a prime divisor. The singular label (240,113,269) demonstrates that first lift simplicity is not universal in the enlarged band. Preserve the exact polynomial and exceptional residues. Unbounded pointwise integer root exclusion remains open.
