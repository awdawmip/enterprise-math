"""Exact cardinality frontier of every multiplicity k>=3 on real windows.

The input box, primitive line, and absence of rival short lines are verified
by window.py, relations.py and here. No floating-point arithmetic is used.
"""
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from relations import E, START, F, parameters, solve, strip

G, R, C, D = parameters()
DATA = json.loads((HERE/"relations.json").read_bytes())
CHART = DATA["charts"]["1060"]
Q, P, H = CHART["first_reduced"]
RESIDUE = -H*pow(P, -1, Q) % Q
UNIT = D*Q*Q
BUDGET = G*E
assert Q > 1000*E and 2*Q < 10**1060 and D > 9*G

# Every possible rival with denominator <=3Q/2 is checked again here.
check = solve(strip(G,R,C,1060,0), 3*Q//2, CHART["V"])
assert check["all"] == check["reduced"] == 1
assert tuple(check["first_reduced"]) == (Q,P,H)


def middle(r):
    return (r+1)//2


def slack(z, r, i):
    """Sign of E*S(a,b,z)-d_lo*(b-a)*(z-b), with positive factors cleared."""
    a = z-r*Q
    b = a+i*Q
    assert 0<i<r and z<2*a
    numerator = (r-i)*(b*z)**2+r*(a*z)**2+i*(a*b)**2
    return BUDGET*numerator-UNIT*i*(r-i)*r*a*b*z


def edge(k):
    """First feasible last integer z on this line. Window starts must exceed z/2."""
    r = k-1
    assert r>=2
    i = middle(r)
    z0 = (UNIT*i*(r-i))//(2*BUDGET)+1
    begin = z0+(RESIDUE-z0)%Q
    lo, hi = -1, 2*r
    assert slack(begin+lo*Q,r,i)<0<=slack(begin+hi*Q,r,i)
    while lo+1<hi:
        j = (lo+hi)//2
        if slack(begin+j*Q,r,i)>=0:
            hi = j
        else:
            lo = j
    return begin+hi*Q


def maximum(L):
    """Maximum over the box, with L supplied as an exact rational number."""
    assert L>=10**1060
    X = 4*BUDGET*L/UNIT if isinstance(L,F) else F(4*BUDGET*L,UNIT)
    t = (X.numerator-1)//X.denominator
    r = isqrt(4*t+3)
    if r<2:
        return 2
    end = -((-2*L.numerator)//L.denominator)-1
    z = end-(end-RESIDUE)%Q
    return r+int(slack(z,r,middle(r))>=0)


def verify_points(k, z):
    """Check witnesses against the original interval, not only the reduced inequality."""
    a = z-(k-1)*Q
    d = F(D,G)
    rho = F(P,Q)+d/(a*z)-F(E*(a+z),a*a*z*z)
    c = F(H,Q)-d*F(a+z,a*z)+F(E*(a*a+a*z+z*z),a*a*z*z)
    assert R<G*rho<R+1 and C<G*c<C+1
    for i in range(k):
        m = a+i*Q
        j, r = divmod(P*m+H,Q)
        assert not r
        e = (rho*m+c+d/m-j)*m*m
        assert abs(e)<=E
        if i in (0,k-1):
            assert e==E
        else:
            assert e<E


def examples():
    samples = []
    for k in (3,4,5,6,19,10**4,10**24,10**128):
        z = edge(k)
        assert maximum(F(z,2)) == k-1
        assert maximum(F(z,2)+F(1,101)) == k
        j = (z//(2*START)).bit_length()
        L = START<<j
        assert maximum(L//2) < k <= maximum(L)
        if k<=19:
            verify_points(k, z)
            r = k-1
            assert middle(r) == min(range(1,r),key=lambda i:slack(z,r,i))
            assert middle(r) == min(range(1,r),key=lambda i:slack(z-Q,r,i))
        sample = {"k":k,"first_doubling_exponent":j,"maximum_in_first_window":maximum(L),
                  "threshold_twice_sha256":sha256(str(z).encode()).hexdigest(),
                  "threshold_twice_digits":len(str(z)),"threshold_twice_leading":str(z)[:20]}
        samples.append(sample)
    assert START<<samples[0]["first_doubling_exponent"] == DATA["first_triple"]["start"]
    return {"all_up_to_three_halves":check["all"],"small_full_witnesses":[3,4,5,6,19],
            "first_triple_twice_threshold":edge(3),"examples":samples}


if __name__ == "__main__":
    if len(sys.argv)==1:
        print(json.dumps(examples(),sort_keys=True,indent=2))
    elif len(sys.argv)==3 and sys.argv[1]=="--edge":
        print(F(edge(int(sys.argv[2])),2))
    elif len(sys.argv)==3 and sys.argv[1]=="--count":
        print(maximum(F(sys.argv[2])))
    else:
        raise SystemExit("usage: many.py [--edge k | --count L]")
