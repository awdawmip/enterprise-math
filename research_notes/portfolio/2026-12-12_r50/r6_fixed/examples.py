"""Finite rational checks for the parabolic identity and the slice construction."""
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("keep assertions enabled")

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "r6_cheb"
E = 400000
START = 10**8


def intervals():
    data = json.loads((SOURCE/"parameters.json").read_bytes())
    grid = 10**data["grid_digits"]
    r,c,d = (data["parameters"][k] for k in ("rho","c","d"))
    assert all(v == u+1 for u,v in (r,c,d))
    q,p,h = json.loads((SOURCE/"relations.json").read_bytes())["charts"]["1060"]["first_reduced"]
    assert gcd(p,q)==1 and q>1000
    return grid,r[0],c[0],2*d[0]+1,q,p,h


def big_example(power):
    G,R,C,D,q,p,h = intervals()
    # d=D/(2G), eta=1/u, M=D*u/G, center=p/q+G/(2D*u^2)
    u = q**power
    assert 18*G<D<20*G and q*q<=u
    assert C*q*u < G*(h*u-q) < (C+1)*q*u
    den = 2*D*q*u**3
    num = p*(2*D*u**3)+G*q*u
    assert R*den < G*(num-2*D*q) < G*(num+2*D*q) < (R+1)*den
    L = START<<((D*u//(G*START)).bit_length()-1)
    assert L*G<=D*u<2*L*G
    width = 8*isqrt(D*u//G)
    m = D*u//G
    low = m if m+width<=2*L else m-width+1
    assert L<=low<low+width<=2*L
    assert max(abs(G*t-D*u) for t in (low,low+width-1))<=width*G
    a = low+(-h*pow(p,-1,q)-low)%q
    z = a+((low+width-1-a)//q)*q
    count = 1+(z-a)//q
    assert count>=16 and a<z
    # Original point equation and completed square at both extremes of
    # the same slope interval. Samples are first, middle and last hits.
    for t in (a,a+(count//2)*q,z):
        j,rem=divmod(p*t+h,q)
        assert not rem
        for ep in (-1,1):
            scale = 2*D*G*u**3
            raw = (G*(num+2*D*q*ep)*t**3
                   +2*D*G*u*u*(h*u-q)*t*t
                   +D*D*u**3*q*t-scale*q*j*t*t)
            square = t*(G*t-D*u)**2*u+2*ep*D*G*t**3
            assert raw==square*q
            assert abs(square)<E*scale
    # Uniform inequality covers all other points by the same width bound.
    assert 128*D*4*G*G+64*D**3 < 8*G**3*E
    return {"eta_denominator_power_of_q":power,"dyadic_exponent":(L//START).bit_length()-1,
            "guaranteed_hits":count,"q_digits":len(str(q))}


def bands(w,Q):
    # Common shift cancels in all separations. Work modulo one.
    assert Q%w==0
    reduced=sorted(F(p,q) for q in range(Q,2*Q,w) for p in range(q) if gcd(p,q)==1)
    A=len(reduced)
    gaps=[b-a for a,b in zip(reduced,reduced[1:]+[reduced[0]+1])]
    assert min(gaps)>=F(w,4*Q*Q)
    bins=[0]*8
    for x in reduced:
        bins[int(8*x)] += 1
    assert min(bins)*16>=A and max(bins)*4<=A
    return {"w":w,"Q":Q,"centers":A,"min_gap":str(min(gaps)),"eighth_counts":bins}


def small():
    d=F(39,4)
    tests=0
    for q in (23,127,701):
        p=21*q+1
        h=99*q+3
        eta=F(1,10**7*q*q)
        rho=F(p,q)+eta*eta/(4*d)+eta**3
        c=F(h,q)-eta
        center=2*d/eta
        assert center.denominator==1
        start=int(center)+(-h-int(center))%q
        n=40
        mlist=[start+i*q for i in range(n)]
        for m in mlist:
            j,rem=divmod(p*m+h,q)
            assert not rem
            e=rho*m+c+d/m-j
            assert m*m*abs(e)<E
            assert rho-F(p,q)-eta**2/(4*d)==e/m-(eta-2*d/m)**2/(4*d)
            tests+=1
    return tests


if __name__=="__main__":
    result={"squared_identity_tests":small(),"common_translations":[bands(w,256) for w in (1,8,64,256)],
            "in_box":[big_example(i) for i in (2,3,4)]}
    print(json.dumps(result,sort_keys=True,indent=2))
