# R284MS — Exact prime-power quadratic feasibility and third-resonance classification

2026-12-01. Author proof and exact executed checks; NOT_REVIEWED. Auxiliary signed arithmetic only; no native BRC attribution. Frozen input MR@c9131f7de4c8d51f00672883b8b56d3932f2387a:research_notes/portable_direct/R284MR_UNIT_PIVOT_EXCHANGE_QUADRATIC_SIEVE_20261201.md, retaining its MQ/MP/MO pin chain. Current global entries matched immutable main@4f639da1d1b2c3000424f24a72a8be80a7c30ffd; P000 and ACTIVE worldview unchanged. Existing direct research activity RA-B82240E8488EF5A1DA5186C4, registration request r1-20261124-0256-r284gd-session-v1 observed SUCCEEDED. Current LEASED-filter read r1-20261201-0505-owner-readonly observed WAITING_RESOURCE / SOURCE_LOCK_BUSY during research. No shared claim or state mutation; independent continuation only.

## 1. Exact scalar-free prime-power feasibility
Use MR's legal p,d,h, r0=2d+2-p-h, ceil((d+2)/3)<=r0<=floor(d/2), 0<=h<r0, m0=d-2r0; p>d>=4, p>5. Its full-interval affine reconstruction gives F(W)=a W^2+b W+c modulo p^k. This section applies to any odd prime and any quadratic over Z/p^k Z, not just MR.

Take v=min(v_p(a),v_p(b),v_p(c),k), interpreting zero as valuation >=k. If v=k, every W is a root at this precision. Otherwise divide all coefficients by p^v and let ell=k-v; write the reduced coefficients A,B,C. At least one is a unit. If A is a unit, the substitution Y=2AW+B is bijective modulo p^ell, and F=0 iff Y^2=Delta=B^2-4AC. Write t=min(v_p(Delta),ell). This congruence is soluble iff t=ell, or t<ell is even and Delta/p^t is a nonzero quadratic residue modulo p. Necessity follows from valuations; sufficiency follows by lifting the unit square root by ordinary Hensel since 2Y is a unit for the unit-root problem, then multiplying by p^(t/2). If A is not a unit and B is a unit, there is a simple linear root mod p and it lifts uniquely. If A,B are nonunits, C is a unit and no root exists. Thus the test is necessary and sufficient for the *formal* W equation; an infeasible equation proves v_p(F(actual W))<k without summing any moment. A feasible equation does not assert the actual W is a root. The operations (coefficient reconstruction by MR, content extraction, modular arithmetic and Euler criterion) are polynomial in k log p, independent of h. This only provides a bounded valuation witness, not necessarily v_p(F)=0 or exclusion for full H(pk).

## 2. Third resonance: X4 is absent from the observer
MR's exact Y recursion Y_{i+1}=(m+1)Y_i-(m+2)(X_i-1_{i=0})-X_{i+1} (m=m0-2p) implies coefficient of X4 in Y4 is -1; lower Y do not contain X4. In MR, V,Q have degree-two weights, and the weights for A are ap*wp and ap*zp, both monic degree four. Consequently X4 cancels exactly from A, and hence from F. At j=3 resonance, first three moment pivots are units and X0=(5p W-b3)/a3 with a3 a unit (MR); X1..X3 and Y0..Y3 are affine in X0. Therefore all three readouts V,Q,A are independent of W=X4 modulo p, and depend only on W modulo p^(k-1) for any k>=1. In particular F(W)=c+p b' W+p^2 a' W^2 (coefficients in the p-local ring), so a full digit of scalar precision is unnecessary for this family. This does not remove the need for W when the known field readout vanishes and higher precision matters.

## 3. Explicit field formula for the entire j=3 resonance
Here p=d+3m0+1, so with x=m0, d=-3x-1, r=-2x-1/2, h=r-2x+1 modulo p, lambda=-3. MR's legality gives x>=1, p>=8x-1 (from h=(p-8x+1)/2); when x=1 the r0 lower bound implies p>=11. Thus x, x+2, 4x+1, 2x+-1, 6x-5, 6x+-1 are nonzero modulo p (the listed positive integers are below p), and p>5.
Define P(x) by its descending coefficients:
[3051675648,-7043023872,4082515200,1411021824,-1562942656,-220811776,303184496,28129248,-29690820,-2927220,1518688,120928,-30944,-1320,225].
Then every legal third resonance satisfies
F = -(x+2)^2(4x+1)^2 P(x) / [192 x^2 (2x-1)^2 (2x+1)^3 (6x-5)^2 (6x-1)^2 (6x+1)^2] mod p.
Hence exactly F=0 iff P(x)=0 mod p. This follows by substituting the above d,r,h into MR's moment equations, solving the first three for X1..X3 affine in X0, then imposing the j=3 equation (its left side is zero in the field), using the unit coefficient a3. The resulting readouts, with U=A+E, are:
V=-(x+2)(3x-1)(4x-1)(4x+1)(36x^2-28x-1)/(6(2x-1)(2x+1)(6x-5)(6x-1)(6x+1));
Q=x(x+2)(4x+1)(8x-1)(36x^2-4x-5)/(6(2x-1)(2x+1)^2(6x-1)(6x+1));
U=(x+1)(x+2)(4x+1)(36x^2-16x+1)/(12(2x-1)(2x+1)(6x-1)(6x+1));
Z=-(x+2)(4x+1)(55296x^7-63744x^6+128x^5+12976x^4+816x^3-1096x^2-44x+15)/(96x(2x-1)(2x+1)^2(6x-5)(6x-1)(6x+1)).
Inserting these into F=-3r(3d-4r+1)^2 UQ-32(d-3r+1)Z^2 yields P by expansion. This is an exact no-sum formula even when F is zero, rather than merely a sufficient nonsquare sieve. It does not assert third-resonance zeros absent at unbounded primes.

## 4. Executed evidence and reproduction
Python exact modular arithmetic: all 28,589 MR legal labels at primes 7..251 evaluated to p^4 and passed through exact formal feasibility for each k=1..4. First infeasible precision counts (none,1,2,3,4): [13972,14144,176,290,7]. Thus 473 additional labels have certified finite valuation upper bounds without scalar computation; 14,617 total by k=4. The seven MR identically zero field quadratics are all j=3, with all three readout slopes zero, and coefficient valuations (2,1,1) at precision 4: (p,d,h,m0)=(19,12,2,2),(23,16,4,2),(113,73,5,13),(163,129,38,11),(229,162,27,22),(239,178,40,20),(239,223,100,5). None of these seven is excluded by formal feasibility at k<=4. The formula in section 3 matched all 745 legal j=3 labels, with exactly these seven field zeros. Independently brute-tested the feasibility rule over every coefficient triple at (p,k)=(3,1),(3,2),(3,3),(5,1),(5,2),(7,1),(11,1): 37,863 triples, all agreed with direct enumeration of W.

Reproduce using MR's setup, which returns (j,reconstruct,direct,coeff) and prime function; extract its pinned Python block into mr.py, then run:
~~~python
from mr import setup,prime
from functools import reduce
def val(x,p,k):
    if not x:return k
    v=0
    while x%p==0:v+=1;x//=p
    return v
def possible(a,b,c,p,k):
    q=p**k;a,b,c=a%q,b%q,c%q
    v=min(val(x,p,k) for x in (a,b,c));k-=v
    if not k:return True
    a,b,c=(x//p**v for x in (a,b,c))
    if a%p:
        D=(b*b-4*a*c)%p**k;t=val(D,p,k)
        return t==k or (t%2==0 and pow(D//p**t%p,(p-1)//2,p)==1)
    return b%p!=0 or c%p==0
P=[3051675648,-7043023872,4082515200,1411021824,-1562942656,-220811776,303184496,28129248,-29690820,-2927220,1518688,120928,-30944,-1320,225]
counts=[0]*5;z=[];j3=0
for p in range(7,252):
    if not prime(p):continue
    for d in range(4,p):
        for r in range((d+4)//3,d//2+1):
            h=2*d+2-p-r
            if not 0<=h<r:continue
            j,R,_,C=setup(p,d,h,4);a,b,c=C()
            counts[next((k for k in range(1,5) if not possible(a,b,c,p,k)),0)]+=1
            x=d-2*r
            if j==3:
                j3+=1;v=reduce(lambda y,t:(y*x+t)%p,P,0)
                den=192*x*x*(2*x-1)**2*(2*x+1)**3*(6*x-5)**2*(6*x-1)**2*(6*x+1)**2
                assert a%p==b%p==0 and c%p==-(x+2)**2*(4*x+1)**2*v*pow(den,-1,p)%p
                if not v:z.append((p,d,h,x))
assert counts==[13972,14144,176,290,7] and j3==745 and len(z)==7
n=0
for p,k in [(3,1),(3,2),(3,3),(5,1),(5,2),(7,1),(11,1)]:
    q=p**k
    for a in range(q):
        for b in range(q):
            for c in range(q):
                assert possible(a,b,c,p,k)==any((a*w*w+b*w+c)%q==0 for w in range(q))
                n+=1
assert n==37863
print(counts,j3,z,n)
~~~
Executed equivalent independent implementation locally: MR affine equations copied into standalone Python; symbolic formula generated by SymPy rational substitution, and independently compared at each j=3 label. No claim that the exact combined reproduction block above was executed against imported MR module; the equivalent standalone code and separate brute check were executed.

## 5. Next
Use the explicit third-resonance polynomial to classify the remaining lift of its actual scalar W, or use other observations on the same budget. Evaluate the actual cofactor H(pk) for MO's 15 valuation-two labels; a valuation upper bound alone does not resolve the cofactor condition. Mother d<=5100 finite certification unchanged; same-budget unbounded witness remains open. No formal Result, claim or independent review asserted.
