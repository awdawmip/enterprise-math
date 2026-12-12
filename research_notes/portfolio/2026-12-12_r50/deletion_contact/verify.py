"""Rigorous covering of the continuous contact path and finite-root sample widths."""
from bisect import bisect_right
from fractions import Fraction as Q
from hashlib import sha1
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

from interval import I, S, BITS, chain, equations, integrals, inv, jacobian, knot, mat, up, wrap

if not __debug__:
    raise RuntimeError("Run without -O.")

BASE = Path(__file__).resolve().parents[1] / "deletion" / "verify.py"
source = BASE.read_bytes()
base_sha = sha1(b"blob %d\0" % len(source) + source).hexdigest()
assert base_sha == "6912b1e2f58cecae0cfeb6456d856a896bcf2dce"
spec = spec_from_file_location("contact_observer", BASE)
base = module_from_spec(spec)
spec.loader.exec_module(base)


def point(z):
    return I(z,z)


def enclose(knots,lo,hi,radius):
    """Local contraction at one d or a tiny interval wholly in a proved segment."""
    j = bisect_right(knots,lo,key=lambda knot:knot[0].lo)-1
    start,left = knots[j][:2]
    end,right = knots[j+1][:2]
    assert start.lo<=lo<=hi<=end.lo
    step = end.lo-start.lo
    D = I(lo,hi)
    line = tuple(a+(b-a)*(D-start)/(end-start) for a,b in zip(left,right))
    mid = point(D.mid())
    _,x,f,J = knot([point(t.mid()) for t in line],mid,steps=6)
    X = [z+I(-radius,radius) for z in x]
    assert all((z-c).absmax()<=step//2 for z,c in zip(X,line))
    P = inv(J)
    rows = jacobian(X,D,P)
    for i,(dz,row) in enumerate(zip(mat(P,f),rows)):
        lam = sum((v-int(i==j)).absmax() for j,v in enumerate(row[:3]))
        bound = dz.absmax()+up(lam*radius+(D-mid).absmax()*row[3].absmax(),S)
        assert lam < S and bound < radius
    return X,equations(X,D)[2]


def unit(x):
    """Evaluate C,S for a signed centered area interval, by finite roots only."""
    middle = x.mid()
    c,s = base.U(abs(Q(middle,S)))
    shift = max(middle-x.lo,x.hi-middle)
    def convert(z):
        return I((z[0]*S)//base.SCALE-shift,up(z[1]*S,base.SCALE)+shift)
    return convert(c),convert(s) if middle>=0 else -convert(s)


def digits(interval):
    return base.digits((Q(interval.lo,S),Q(interval.hi,S)))


def sample(knots,target,old):
    lo,hi = 0,S
    for _ in range(96):
        m = (lo+hi)//2
        _,(e,_,_,_) = enclose(knots,m,m,S>>114)
        if e.lo>target*S:
            lo=m
        else:
            assert e.hi<target*S
            hi=m
    assert lo>0 and hi<S and hi-lo==S>>96
    assert enclose(knots,lo,lo,S>>114)[1][0].lo > target*S
    assert enclose(knots,hi,hi,S>>114)[1][0].hi < target*S
    (r,k,h),(e,w,a,b) = enclose(knots,lo,hi,S>>93)
    assert e.lo <= target*S <= e.hi
    c0,s0 = unit(2*a-1)
    c1,s1 = unit(2*b-1)
    R,T = w*c0+(1-w)*c1, w*s0+(1-w)*s1
    assert old[0]*S < T.lo*10**12 and T.hi*10**12 < old[1]*S
    return {name:digits(v) for name,v in {
        "d":I(lo,hi),"r":r,"k":k,"h":h,"weight_low":w,
        "area_low":a,"area_high":b,"R":R,"max_T":T,"diameter":2*T}.items()}


def controls():
    z = wrap(41)/50
    i,_,_,L,*_ = integrals(z)
    assert (z*L).hi*4<7*S
    assert (21*i).hi*14<9*25*S
    assert Q(2)*Q(4,5)*(Q(1,4)+Q(1,2))/(1-Q(1,8)) < Q(125,84)
    assert Q(8,35)/(1-Q(8,35)**2/2) < Q(1,4)
    assert (Q(4,5)*(1-Q(4,5)**2/6))**2 > Q(1,2)
    radial = Q(4,5)**4*Q(5,36)/24
    assert radial < Q(4,5)*Q(4436108230953097435910,10**24)
    return {"radial_width_cap":str(radial),"prior_verifier_blob":base_sha}


if __name__ == "__main__":
    checks=controls()
    knots,summary = chain()
    # d=0 is the previous exact tangent threshold.
    end = enclose(knots,0,0,S>>114)[1][0]
    assert digits(end)==[193031453246521280835626,193031453246521280835627]
    data = {"cover":summary, "checks":checks, "unit":"1e-24", "threshold":digits(end)}
    for t,old in ((Q(1,336),(4748177074,6249375176)), (Q(1,10),(9455534050,10011060989))):
        data[str(t)]=sample(knots,t,old)
    print(json.dumps(data,sort_keys=True,indent=2))
