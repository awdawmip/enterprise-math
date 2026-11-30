# R284MB — Opposite-pole anchor, fixed-d high-jet list capacity and residue-faithful streaming jets

2026-11-30. Author proof and exact executed computation; NOT_REVIEWED. Informed independent TASK_RESEARCH continuation, auxiliary arithmetic only, no native geometry promotion. Own existing session MCP-8cd6c4fa26b9459d923ff73ba0082220 recovered by r1-20261130-1100-recovery-read; researcher EM-DIRECT-0C386E, Activity RA-B82240E8488EF5A1DA5186C4, no run. New owner inventory r1-20261130-1100-leased-read was RUNNING at last observation before saving; no claim or shared ownership mutation. Global snapshot b916e82a401e019d0c3a8c3d891f07eebf57cc2a (both entry blobs matched), ACTIVE worldview, P000 V4 and Source foundation projection, portable protocol and current method consulted; control source 79aae2f81aafc231ec43b366c1cc578e3c34c8ac. Science pins unchanged: MA 4466d2d4d207a9e28c5df5c28a3a57cd06d2dbcd:research_notes/portable_direct/R284MA_POINTWISE_SHORT_TAIL_CAPACITY_AND_SINGULAR_JETS_20261130.md; LZ 2d92c3805412d63635991104d36d6591fad7b2cd:research_notes/portable_direct/R284LZ_SHORT_TAIL_POLYNOMIAL_AND_TRANSPOSED_PRIME_CAPACITY_20261130.md; LY 6d9a455c60662f43b08232e3c07a1ace8ce1da04:research_notes/portable_direct/R284LY_LOCAL_POLE_REMOVAL_AND_SUBROUGH_PRIME_BAND_20261130.md; LD/LJ/LX inherited through MA and LY. No formal task binding. Inherit MA positivity and height at their author-proof scope.

## 1. Exact opposite-pole anchor

Use LY's d,r,p,u=d-r,m=d-2r,h=u+d+2-p,L=d-h=p-u-2, 2u+2<p<=u+d+2, r legal. Let x=q+r. Write U_i^o(x), M_l^o(x) for the two original prefixes with the named exceptional factors removed: U numerator x at a=u and denominator p+x at a=p-u-3; M numerator 2x at a=m. All retained factors are p-units at x in p Z_p, so their products and inverses are integral formal series there. Original U prefix equals U_i^o times 1 (i<=u), x (u<i<L), or x/(p+x) (i>=L); original M prefix equals M_l^o times 1 (l<=m) or 2x (l>m).

Scale each branch by (p+x)/x as LY, before the quadratic residual. For a pair (i,l) with i+l=d or d-1, the exact multiplier of U_i^o M_l^o is:
- i>=L: 1 if l<=m, 2x if l>m.
- u<i<L: p+x if l<=m, 2x(p+x) if l>m.
- i<=u: necessarily l>m since u+m<=d-2; multiplier 2(p+x).

Consequently the vector of regularized V,Q,A,E splits exactly into T(x)+(p+x)B(x), both p-integral, where T keeps i>=L (and E) and B keeps all other branches with the displayed factors. This preserves all signed contributions and distinguishes those absent at the current readout but visible in subsequent jets. The residual is quadratic in this vector with polynomial q-dependent coefficients. Thus H(x)=Q_x(T)+(p+x)Polar_x(T,B)+(p+x)^2 Q_x(B), where Polar is the cross term Q_x(T+B)-Q_x(T)-Q_x(B). At x=-p the bulk disappears exactly; for x=pk with v_p(k+1)>=a-1 it disappears modulo p^a. No deletion of bulk for general higher jets.

At x=-p, actual q=-r-p=-(2d+2-h)=-R, u+x=h-d-2, m+2x=-3d-4+2h. Divide all surviving regularized branch components by U_d^o(-p), a p-unit. For i=d-s, 0<=s<=h, the successive U ratios are (h-s)/(s+1-R). Indeed the original ratio U_(i-1)/U_i=(u+x+i+2)/(u+x-i+1); for i>L no omitted factor is traversed, so the same identity holds for the stripped prefixes. The M ratio is (m+2x-s)/(m+2x+s+3), including the factor 2x when l>m; this is the original M prefix at x=-p, with every denominator a p-unit. The E scalar and A weights at q=-R are precisely the MA auxiliary real rational evaluation. Hence the exact rational identity

    H(-p) = (U_d^o(-p))^2 F_h(d).

This is stronger than LZ's mod-p reduction: the opposite center realizes its auxiliary short-tail evaluation at all orders. B_h(d) is a p-unit by LZ's valid-denominator argument (substitute R congruent r mod p); thus e_p=v_p(H(-p))=v_p(P_h(d)). MA proved P_h(d) nonzero and |P_h(d)|<=(100d)^(4h+11) for d>=100 and 1<=h<=d/100. The anchor is finite without needing the inherited LG second-jet nonvanishing.

## 2. Fixed-d high-jet list capacity

Expand H(-p+y)=sum b_i y^i in Z_(p)[[y]]. For y=p(k+1), let t_p=min_i(i+v_p(b_i)); t_p<=e_p. The reduction of p^(-t_p)H(-p+p z) is a nonzero polynomial over F_p of degree <=t_p. Every k with H(pk)=0, or H(pk)=0 mod p^(e_p+1), satisfies its root condition at z=k+1. Legal k interval has width <p by LY; each root represents at most one legal k. Thus each label yields <=e_p candidate budgets at depth e_p+1. For fixed d,h, distinct legal p give distinct prime factors of the SAME nonzero P_h(d). In particular
    sum_(legal p) e_p <= log|P_h(d)|/log d <= 8h+22.
Consequently at uniform precision p^(8h+23), the TOTAL number of unresolved labeled (p,k) incidences for fixed d,h is <=8h+22, not that many labels each admitting O(d) cofactor positions. For h=0 every label already excluded at order one (LY). For 1<=H<=d/100 summing h gives <=4H^2+26H unresolved incidences for the entire short-gap observer, hence at most that many distinct activated budgets can lack a nonzero witness among their activated labels. Budgets with no activated short-gap prime remain outside this statement; unbounded witness existence and mother equation exclusion remain open. A valuation-weighted bound rather than a count times max degree is essential. This proves an unbounded capacity result for the inherited MA domain, not a uniform zero-free theorem. It also gives an exact computation of the anchor valuation from a rational expression of h+1 terms, using retained unit normalization.

## 3. Streaming full Taylor jets

Work in (Z/p^a Z)[x]/(x^a), retaining coefficients modulo p^a (safe overprecision). Multiplication or division by a unit-constant linear factor uses an O(a) coefficient recurrence; stripped prefixes U^o and M^o can advance or reverse, since every retained linear factor is a unit. Initialize M_d^o by one forward pass, then stream U_i^o forward and M_(d-i)^o backward, also keeping M_(d-i-1)^o. Apply the exact branch multipliers from section 1 and accumulate V,Q,A,E, then H. Truncated convolution costs O(a^2) ring operations per branch. Time O(d a^2) ring operations plus O(d) unit inversions and O(a) ring-element working memory (not a bit-complexity assertion; ring element width O(a log p)). Once coefficients are prepared, each new integer k costs O(a) ring operations by Horner evaluation at pk. This is a specialization of LJ's constant-state approach to p-adic pole-removed full jets; unlike the mod-p short-tail it retains the early contributions. No claim that an arbitrary high-order jet takes O(h) time.

Executed exact Python arithmetic: scan d=4..2000, h=0..min(8,r-1) reproduced 390127 labels, 240 MA zero labels. Reconstructed order-four jet for those 240 and LY's additional long-gap singular label (240,113,269,100). Evaluated all 74993 legal incidences of these 241 labels using Horner; 264 survived mod p^2, 2 survived mod p^3, none mod p^4. These totals include the extra LY label (114 incidences, all 114 survive p^2, one survives p^3). MA-only totals are unchanged (74879,150,1,0). Checked direct original valuation evaluation at 1927 distinct label/cofactor test points (1,2,3,p,p-1,p+1 and legal endpoints, deduplicated), all identical modulo p^4. Additional full-band checks for d=12,30,60,120,240: 2748 original-evaluator comparisons modulo p^3; all matched. The three singular quadratics in k are (16,0,4) mod 23, (2,191,145) mod 457, (210,254,16) mod 269. The two p^3 hits have p^4 residues 19440758 and 1343092521, respectively. This is author crosschecking, not independent review, and is a new computation path for existing domains, not new mother certificate range.

## 4. Reproduction

The following compact jet core reproduces the locally executed algorithm; use MA section 3's short, primes, independent and bounds helpers (exact immutable pin above) for the scan and direct comparisons. The original local run used the same loops and arithmetic; this compact combined presentation is not represented as a byte-identical source file.

~~~python
def jet(d,r,p,a):
    u,m=d-r,d-2*r; L=p-u-2; mod=p**a
    assert 2*u+2<p<=u+d+2
    def c(z):return [z%mod]+[0]*(a-1)
    def add(A,B):return [(v+w)%mod for v,w in zip(A,B)]
    def scale(A,z):return [v*z%mod for v in A]
    def lin(A,s,b):return [(s*A[i]+(b*A[i-1] if i else 0))%mod for i in range(a)]
    def div(A,s,b):
        z=pow(s,-1,mod);B=[]
        for i,v in enumerate(A):B.append((v-(b*B[-1] if i else 0))*z%mod)
        return B
    def mul(A,B):return [sum(A[j]*B[i-j] for j in range(i+1))%mod for i in range(a)]
    def step(A,n,i,b,rev=False):
        s,t=n-i,n+i+3
        if rev:
            if t!=p:A=lin(A,t,b)
            if s!=0:A=div(A,s,b)
        else:
            if s!=0:A=lin(A,s,b)
            if t!=p:A=div(A,t,b)
        return A
    U=M=c(1)
    for i in range(d):M=step(M,m,i,2)
    V=Q=A=c(0)
    def branch(U,M,i,l):
        T=mul(U,M)
        if i>=L:return lin(T,0,2) if l>m else T
        if i>u:
            T=lin(T,p,1)
            return lin(T,0,2) if l>m else T
        assert l>m
        return lin(T,2*p,2)
    for i in range(d+1):
        l=d-i;prev=step(M,m,l-1,2,True) if l else c(0)
        v=scale(branch(U,M,i,l),(i+1)*(l+1));w=scale(branch(U,prev,i,l-1),(i+1)*l) if l else c(0)
        V=add(V,v);Q=add(Q,w)
        A=add(A,div(div(lin(lin(add(v,w),u-i,1),u+i+2,1),2*u,2),2*u+1,2))
        if l:U=step(U,u,i,1);M=prev
    E=scale(lin(lin(U,-r,1),m+2,2),2*d+3)
    E=scale(div(div(E,2*u+1,2),4*m+2,8),pow(2,-1,mod))
    Z=add(add(lin(A,-r,1),Q),V)
    X=scale(lin(lin(lin(mul(add(A,E),Q),-r,1),3*d-4*r+1,4),3*d-4*r+1,4),3)
    return add(X,scale(lin(mul(Z,Z),d-3*r+1,3),-32))

def ev(co,p,k,a):
    z=0
    for c in reversed(co):z=(z*p*k+c)%p**a
    return z

def reproduce():
    from collections import Counter
    ps=primes(4002);zs=[];labels=0
    for d in range(4,2001):
        for r in range((d+4)//3,d//2+1):
            for h in range(min(8,r-1)+1):
                p=2*d-r+2-h
                if not ps[p]:continue
                labels+=1
                if not short(d,r,p):zs.append((d,r,p,h))
    print('scan',labels,len(zs))
    stats=Counter();hits=[];sing=[]
    for d,r,p,h in zs+[(240,113,269,100)]:
        a=4;co=jet(d,r,p,a);assert co[0]%p==0
        lo,hi=bounds(d,r,p)
        for k in {1,2,3,p,p-1,p+1,lo,hi}:
            assert ev(co,p,k,a)==independent(d,r,p,k,a)
            stats['checks']+=1
        stats['labels']+=1
        if co[0]%p**2==0 and co[1]%p==0:sing.append((d,r,p,h,[(co[0]//p**2)%p,(co[1]//p)%p,co[2]%p]))
        for k in range(lo,hi+1):
            v=ev(co,p,k,a);stats['incidences']+=1
            for j in (2,3,4):stats['p'+str(j)]+=v%p**j==0
            if v%p**3==0:hits.append((d,r,p,h,k,v))
    print('stats',dict(stats),'singular',sing,'p3_hits',hits)
    n=0
    for d in (12,30,60,120,240):
        for r in range((d+4)//3,d//2+1):
            for p in range(2*(d-r)+3,2*d-r+3):
                if not ps[p]:continue
                co=jet(d,r,p,3);assert (co[0]%p==0)==(short(d,r,p)==0)
                for k in (1,p-1,p):
                    assert ev(co,p,k,3)==independent(d,r,p,k,3);n+=1
    print('fullband crosschecks',n)
~~~

Actual stdout:
~~~
scan 390127 240
stats {'checks': 1927, 'labels': 241, 'incidences': 74993, 'p2': 264, 'p3': 2, 'p4': 0} singular [(18, 8, 23, 7, [16, 0, 4]), (276, 93, 457, 4, [2, 191, 145]), (240, 113, 269, 100, [210, 254, 16])] p3_hits [(52, 20, 83, 3, 27, 19440758), (240, 113, 269, 100, 254, 1343092521)]
fullband crosschecks 2748
~~~

## 5. Next

Use the opposite-pole anchor to compute exact e_p without full jets, quantify the union of short-gap witnesses via p | q+2d+2-h, and seek a uniform witness existence theorem or a rigorous complementary observer for uncovered budgets. Explore extension of MA positivity to larger h; the finite d<=5000 mother certificate is unchanged. The same-pole versus opposite-pole valuations and bulk terms should remain separate; no independence or full coverage assumption.
