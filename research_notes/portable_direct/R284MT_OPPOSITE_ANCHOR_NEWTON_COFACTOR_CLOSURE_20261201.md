# R284MT — Opposite-anchor Newton cofactor list and closure of MO/MS exceptional labels

2026-12-01. Author proof and exact executed computation; NOT_REVIEWED. Existing direct TASK_RESEARCH activity RA-B82240E8488EF5A1DA5186C4, researcher EM-DIRECT-0C386E; original registration r1-20261124-0256-r284gd-session-v1 read SUCCEEDED. No formal Task or claim binding, no shared ownership mutation. Previous owner read r1-20261201-0505-owner-readonly SUCCEEDED (as_of 2026-11-30T21:16:51.515430Z; 552 tasks, zero LEASED); new request r1-20261201-0610-owner-readonly last read RUNNING. Global canonical main@4542b2536130045a930330eaf69306d2c72f8d9a entry blobs matched. P000 global V4 and Source foundation projection, ACTIVE worldview, current portable and informed method read; no change to science pins. Auxiliary signed arithmetic, not native spatial/BRC attribution. Reuses residual-faithful MB branch split and LY independent original evaluator, MR short-tail observer, MS finite-precision classification.

Frozen input chain: R284MS@8b1d15a13e41d9c663be0d372cf87c3e402358da:research_notes/portable_direct/R284MS_PRIME_POWER_QUADRATIC_SIEVE_RESONANCE_CLASSIFICATION_20261201.md; MR@c9131f7de4c8d51f00672883b8b56d3932f2387a:research_notes/portable_direct/R284MR_UNIT_PIVOT_EXCHANGE_QUADRATIC_SIEVE_20261201.md; MO@da10d300ac747bfebd48a57a7f0ae855e5336f48:research_notes/portable_direct/R284MO_ALL_ORDER_OPPOSITE_TAIL_SPLIT_20261201.md; LY@6d9a455c60662f43b08232e3c07a1ace8ce1da04:research_notes/portable_direct/R284LY_LOCAL_POLE_REMOVAL_AND_SUBROUGH_PRIME_BAND_20261130.md; MB@0eeb9d5de556a13c4e940675accb3057449a71cd:research_notes/portable_direct/R284MB_OPPOSITE_POLE_ANCHOR_AND_STREAMING_JETS_20261130.md. Preserve their original dependencies.

## 1. Finite difference observer at the opposite pole

Use LY/MB: p>d>=4, p>5 prime, r0=2d+2-p-h, ceil((d+2)/3)<=r0<=floor(d/2), 0<=h<r0, u=d-r0, m=d-2r0, L=d-h. q=pk-r0, H(x)=((p+x)/x)^2 C(-r0+x,d), extended by the MB branch cancellation. H has p-integral Taylor coefficients about x=-p with all retained scalar denominators units. MB gives H(-p)=U_d^o(-p)^2 F_h(d) with unit U_d^o(-p). Let e=v_p(F_h(d)) be finite. Define G(z)=H(-p+pz), and for n>=0 define D_n = sum_{j=0}^n (-1)^(n-j) binom(n,j)G(j).

The integral Taylor expansion H(-p+y)=sum b_i y^i gives D_n=sum_{i>=n} p^i b_i n! S(i,n), where S are integer Stirling numbers (finite differences of monomials). Thus p^n divides D_n. For 1<=a<=p, G modulo p^a is a polynomial of degree <=a-1, hence exactly G(z)=sum_{n=0}^{a-1} D_n binom(z,n) mod p^a, for every integer z, including negative z. The factorial denominators are units. This is a residue-faithful compression at the specified observer precision, not an exact encoding of arbitrary future precision.

If e<p, choose a=e+1. Set t=min_{0<=n<=e} v_p(D_n), truncating valuations at a. Since D_0=H(-p), t<=e. The normalized reduction is the nonzero polynomial P(z)=sum_{n=0}^t (D_n/p^t) binom(z,n) mod p. Nonzero follows from linear independence of the binomial basis (degree <=t<p and unit leading coefficients); deg P<=t. Every k with H(pk) divisible by p^(t+1) satisfies P(k+1)=0. Therefore at most t residues k modulo p can remain, and the legal budget interval q in [ceil(4d^2/5),floor(4d^2/3)] gives at most one representative per residue, since its length divided by p is <p. This is an exact coefficient-free list construction from e+1 regularized values. It refines MB's bound e by the actual first nonzero normalized order t and needs no streaming Taylor array. General e>=p is not covered by this unit-binomial implementation; the earlier MB Taylor bound remains. Positive k is used only for original C; regularized H at k=-1,0 is evaluated by the stripped branch formulas, never by dividing by zero. The method uses O(a d) retained-factor steps and O(a^2) finite-difference operations, versus building general Taylor jets; evaluating a candidate needs O(a) ring operations. Inverses are unit inverses; this is a ring-operation count, not a new bit-complexity theorem.

## 2. Exact executed closure

All 15 MO valuation-two anchor labels and all 7 MS degenerate third-resonance labels were processed, at precision p^5. For each label compute stripped H at k=-1,0,1,2,3, Newton differences, check p^j divisibility of D_j, compare H(-p) with a separately computed MR short-tail F times the stripped endpoint square, then exhaust the exact legal k interval and independently evaluate the original rational-prefix valuations at every legal positive k. All 2,297 direct comparisons matched Newton evaluation modulo p^5. For each label, the root list in z=k+1 was also enumerated over F_p and the bound <=t checked. All MO anchors have e=2; all MS anchors e=1. No legal H zero modulo p^4.

Each row: group, p,d,h; e,t; roots in z modulo p; inclusive k interval; counts of exact valuations (1,2,3).

MO 23 18 7; 2,2; []; 12..19; 0,8,0
MO 269 240 100; 2,2; [101,255]; 172..285; 0,113,1
MO 281 180 16; 2,2; []; 93..153; 0,61,0
MO 293 252 97; 2,2; [132,137]; 174..289; 0,116,0
MO 317 212 29; 2,2; [42,154]; 114..189; 0,75,1
MO 401 305 101; 2,1; [0]; 186..309; 124,0,0
MO 419 398 185; 2,2; []; 303..504; 0,202,0
MO 457 276 4; 2,2; []; 134..222; 0,89,0
MO 457 380 134; 2,2; []; 254..421; 0,168,0
MO 461 284 11; 2,2; []; 141..233; 0,93,0
MO 491 409 162; 2,1; [0]; 273..454; 182,0,0
MO 599 442 105; 2,2; []; 262..435; 0,174,0
MO 617 440 89; 2,2; []; 252..418; 0,167,0
MO 631 478 126; 2,2; []; 290..483; 0,194,0
MO 677 498 90; 2,1; [0]; 294..488; 195,0,0

MS 19 12 2; 1,1; [11]; 7..10; 3,1,0
MS 23 16 4; 1,1; [9]; 10..15; 6,0,0
MS 113 73 5; 1,1; [18]; 38..63; 26,0,0
MS 163 129 38; 1,1; [25]; 83..136; 54,0,0
MS 229 162 27; 1,1; [125]; 92..153; 61,1,0
MS 239 178 40; 1,1; [202]; 107..177; 71,0,0
MS 239 223 100; 1,1; [36]; 167..277; 110,1,0

MO totals: 1963 incidences, v=1:501, v=2:1460, v=3:2. MS totals: 334 incidences, v=1:331, v=2:3, v=3:0. No v>=4. The two MO third-order hits (p,d,h,k,q,H mod p^4,H mod p^5):
(269,240,100,254,68213,1343092521,74648693015) [already known LY/MB];
(317,212,29,153,48421,1752025715,819693194516) [newly resolved in this label set].
These give exact valuations 3, not zeros. Three MO labels have t=1 despite anchor e=2: p=401,491,677, their sole root z=0 outside their legal intervals. The 22 labels are disjoint. Since scaling (1+k)/k is nonzero rational for positive k, H(pk)!=0 implies original C!=0 for all 2297 labeled incidences. This is full legal cofactor closure for these exact labels, not a mother certificate extension or claim of distinct budgets/novelty across the repository.

## 3. Reproduction

Below is a compact reproduction of the executed Python exact arithmetic, using LY section 4 independent(d,r,p,k,a) and MR section 4 setup(p,d,h,k) from their immutable pinned code blocks; extract these into ly.py and mr.py, avoiding module-level scans. The actually executed standalone script independently implemented both original-prefix evaluation and MR direct short-tail recurrence (no imports from repository, other than stdlib); the compact imported form below was not separately run. The stripped evaluation and Newton arithmetic are the same.

~~~python
from ly import independent
from mr import setup
MO=[(23,18,7),(269,240,100),(281,180,16),(293,252,97),(317,212,29),(401,305,101),(419,398,185),(457,276,4),(457,380,134),(461,284,11),(491,409,162),(599,442,105),(617,440,89),(631,478,126),(677,498,90)]
MS=[(19,12,2),(23,16,4),(113,73,5),(163,129,38),(229,162,27),(239,178,40),(239,223,100)]
def val(v,p,a):
    if not v:return a
    n=0
    while v%p==0:v//=p;n+=1
    return n
def strip(p,d,h,k,a,endpoint=False):
    r=2*d+2-p-h;u=d-r;m=d-2*r;L=d-h;x=p*k;Q=p**a
    assert 4<=d<p and p>5 and 3*r>=d+2 and 2*r<=d and 0<=h<r
    def pre(n,b,denpole):
        arr=[1];z=1
        for i in range(d):
            if n-i!=0:z=z*(n+b*x-i)%Q
            if not denpole or n+i+3!=p:z=z*pow(n+b*x+i+3,-1,Q)%Q
            arr.append(z)
        return arr
    U=pre(u,1,True);M=pre(m,2,False)
    if endpoint:return U[d]
    def term(i,l):
        z=U[i]*M[l]
        if i>=L:return z*(2*x if l>m else 1)%Q
        if i>u:return z*(p+x)*(2*x if l>m else 1)%Q
        assert l>m
        return z*2*(p+x)%Q
    V=B=A=0;un=u+x;mn=m+2*x;q=x-r
    for i in range(d+1):
        l=d-i;v=(i+1)*(l+1)*term(i,l);b=(i+1)*l*term(i,l-1) if l else 0
        V+=v;B+=b;A+=(un-i)*(un+i+2)*(v+b)
    A=A*pow(2*un*(2*un+1),-1,Q)%Q
    E=U[d]*q*(2*d+3)*(mn+2)*pow(2*(2*un+1)*(4*mn+2),-1,Q)%Q
    return (3*q*(4*q+3*d+1)**2*(A+E)*B-32*(3*q+d+1)*(q*A+B+V)**2)%Q
def coeff(p,d,h,a):
    Q=p**a;v=[strip(p,d,h,k,a) for k in range(-1,a-1)];co=[]
    for j in range(a):
        co.append(v[0]);v=[(b-a)%Q for a,b in zip(v,v[1:])]
    assert all(c%p**j==0 for j,c in enumerate(co))
    return co
def ev(co,p,k,a):
    Q=p**a;z=k+1;b=1;v=co[0]
    for j,c in enumerate(co[1:],1):
        b=b*(z-j+1)*pow(j,-1,Q)%Q
        v=(v+c*b)%Q
    return v
a=5
for name,labels in [('MO',MO),('MS',MS)]:
    total=[0]*(a+1)
    for p,d,h in labels:
        r=2*d+2-p-h;co=coeff(p,d,h,a)
        F=setup(p,d,h,a)[2]()[-1];H=strip(p,d,h,-1,a,True)**2*F%p**a
        assert H==co[0]
        e=val(H,p,a);t=min(val(c,p,a) for c in co)
        assert t<=e<a
        roots=[z for z in range(p) if ev(co,p,z-1,a)%p**(t+1)==0]
        assert len(roots)<=t
        lo=((4*d*d+4)//5+r+p-1)//p;hi=(4*d*d//3+r)//p
        assert hi-lo<p
        counts=[0]*(a+1);hits=[]
        for k in range(lo,hi+1):
            v=ev(co,p,k,a)
            assert v==independent(d,r,p,k,a)
            n=val(v,p,a);counts[n]+=1
            if n>=3:hits.append((k,n,v))
            assert ((k+1)%p in roots)==(n>t)
        total=[x+y for x,y in zip(total,counts)]
        print(name,p,d,h,e,t,roots,lo,hi,counts,hits)
    print(name,total,sum(total))
~~~

## 4. Next

All 22 MO/MS exceptional label cofactor obligations are now closed in their finite legal intervals. Investigate joint same-budget prime supply; specifically use the refined t rather than anchor e to bound candidate budget sets, and test whether a deterministic moving-boundary witness covers budgets lacking the short-gap observer. The mother integer-root certificate d<=5100 is inherited unchanged; no universal witness theorem, formal Result, independent review, or native spatial promotion asserted.
