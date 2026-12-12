"""Integer and rational witnesses for conditional survival laws and angular thresholds."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from hashlib import sha1
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from math import isqrt
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Run without -O.")

BASE = Path(__file__).resolve().parents[1] / "deletion" / "verify.py"
source = BASE.read_bytes()
base_sha = sha1(b"blob %d\0" % len(source) + source).hexdigest()
assert base_sha == "6912b1e2f58cecae0cfeb6456d856a896bcf2dce"
spec = spec_from_file_location("base_observer", BASE)
base = module_from_spec(spec)
spec.loader.exec_module(base)
WORDS = base.WORDS
V = F(1,6)
FACE = tuple(F(j,48) for j in (11,6,2,12,6,11))
STAR = base.STAR


def mu(p,H,U,A,B):
    end = 1-4*p+2*A+2*U-B
    return B,2*(H-B),2*(A-H),2*(U-H),2*(1-2*p+H-end),end


def coords(dist):
    p = sum(a*j for a,j in zip(dist,(4,3,2,2,1,0)))/4
    H = dist[0]+dist[1]/2
    return p,H,H+dist[3]/2,H+dist[2]/2,dist[0]


def mix(a,b,e):
    return tuple(x+e*(y-x) for x,y in zip(a,b))


def empirical(w):
    """S on the jth interval is the proportion of Y after the jth X."""
    n = len(w)//2
    row = [F(w[j:].count("Y"),n) for j in range(2*n) if w[j] == "X"]
    theta = sum(row)/n
    u = sum((2*j+1)*s for j,s in enumerate(row))/(n*n)
    a = sum(s*s for s in row)/n
    b = sum((2*j+1)*s*s for j,s in enumerate(row))/(n*n)
    return theta,theta**2,u,a,b


def coalescence(n):
    """Repeat either colour name, or both, then forget names."""
    rows = []
    cases = ((None,F(n-1,n)),(0,F(1,2*n)),(1,F(1,2*n)))
    for w in WORDS:
        out = [F(0)]*6
        for (x,px),(y,py) in product(cases,repeat=2):
            z = ""
            for j,c in enumerate(w):
                r = x if c == "X" else y
                z += c if r is None else c*(2*(w[:j].count(c)==r))
            out[WORDS.index(z)] += px*py
        assert sum(out) == 1
        rows.append(out)
    return tuple(zip(*rows))


def check_words():
    total = 0
    for n in range(2,7):
        kernel = coalescence(n)
        assert len(base.words(n,n)) == base.brc.shortest_path_multiplicity((n,n,0,0,0,0))
        for w in base.words(n,n):
            d = base.deletion(w)
            dist = tuple(sum(a*b for a,b in zip(d,row)) for row in kernel)
            state = empirical(w)
            assert coords(dist) == state and mu(*state) == dist
            total += 1
    return total


def affine_face(p,H,r):
    return mu(p,H,p-r/6,H+r*r/12,H-r*p/3+r*r/12)


def check_face():
    r = F(1,2)
    p,H = F(1,2),F(7,24)
    assert affine_face(p,H,r) == FACE
    assert affine_face(F(1,2),F(1,4),F(1)) == (V,)*6
    e = F(1,336)
    inner = mix(FACE,STAR,e)
    p,H,U,A,B = coords(inner)
    delta = A-H-r*(p-U)+r*r/12
    assert delta == e/16
    assert (1+V)/V*24*r*delta == F(1,4)**3
    gap = 2*(V+V*V)*F(1,4)*F(1,24)
    assert gap == F(7,1728)
    # Tangent width in the face, using the pinned finite characters.
    ph = base.ph
    val = ph.sub(ph.scale(base.U(F(1,3))[1], 3), ph.scale(base.U(r)[1], 2))
    w = ph.div(ph.scale(val,2),5)
    assert base.endpoints(w)[1]+gap < F(21728677752503435682740,10**24)
    return {"face": FACE, "width_unit_1e-24": base.show(w), "interior": inner,
            "interior_e": e, "certified_min_width_gap": gap}


def check_upper_coordinates():
    count = 0
    for y,e in product((F(i,60) for i in range(-10,11)), (F(0),F(1,7),F(2,5),F(1))):
        plus = (V-y)/(2*(1-y))
        minus = (V+y)/(2*(1+y))
        mid = (1-V)/(1-y*y)
        assert min(plus,minus,mid) >= 0 and plus+minus+mid == 1
        th = (1+y)/2
        q = (1+e)*(1-y*y)/10
        var = (1+5*e)*(1-y*y)/40
        state = (th,th*th,th-q,th*th+var,th*th+var-q)
        assert mu(*(plus+mid*z for z in state)) == mix(FACE,STAR,e)
        assert state[-1]-state[-2]+2*th*q == y*q
        count += 1
    return count


@dataclass(frozen=True)
class Box:
    lo: F
    hi: F

    def __post_init__(self):
        assert self.lo <= self.hi

    def __neg__(self):
        return Box(-self.hi,-self.lo)

    def __add__(self, other):
        b = box(other)
        return Box(self.lo+b.lo,self.hi+b.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        b = box(other)
        p = [x*y for x,y in product((self.lo,self.hi),(b.lo,b.hi))]
        return Box(min(p),max(p))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = box(other)
        assert b.lo > 0
        return self*Box(F(1)/b.hi,F(1)/b.lo)

    def __rtruediv__(self, other):
        return box(other)/self

    def digits(self):
        return base.digits((self.lo,self.hi))


def box(x):
    return x if isinstance(x, Box) else Box(F(x),F(x))


# I(r)=sum r^j/[(j+1)(j+2)]. The omitted series is bounded geometrically.
PREC = 1 << 176
K = 512


@cache
def I(r):
    assert 0 < r <= F(93,100)
    num, den = r.numerator, r.denominator
    lo = hi = 0
    for j in range(K-1,-1,-1):
        div = (j+1)*(j+2)
        lo = PREC//div+lo*num//den
        hi = -((-PREC)//div)-((-hi*num)//den)
    tail = F(1,(K+1)*(K+2)*(1-r))*r**K
    # Shorten denominators before subsequent rational interval operations.
    extra = -((-tail*PREC)//1)
    return Box(F(lo,PREC), F(hi+extra,PREC))


def endpoint_cover():
    """At k=1, enclose all u and all stationary-law endpoint tests."""
    def u(r):
        return 1/I(r)-1

    assert u(F(84,100)).lo > F(7,25)
    assert u(F(93,100)).hi < F(1,6)
    step = 10000
    count = top = 0
    worst = deficit = F(0)
    for i in range(84*step//100,93*step//100):
        a,b = F(i,step),F(i+1,step)
        lo,hi = u(b).lo,u(a).hi
        if hi < F(1,6) or lo > F(7,25):
            continue
        assert F(7,12)*(1+hi) < a
        R = F(7,6)*(1+hi)*(hi+b-1)/(a*a*lo)
        assert 0 < R < 1
        worst = max(worst,R)
        count += 1
        if hi >= F(7,30):
            gap = 3*lo/(10*(F(14,25)-lo))-((1-lo*lo)/(a*a)-1)
            assert gap > 0
            deficit = gap if not top else min(deficit,gap)
            top += 1
    assert count and top
    return {"r_cells_all": 900, "r_cells_active": count, "e_2_over_5_cells": top,
            "max_R_ceiling_millionths": -((-worst*10**6)//1),
            "variance_margin_floor_millionths": (deficit*10**6)//1}


def tangent(r):
    # Conditional survival h * f_r(t/b) for 0<t<b, zero otherwise.
    i = Box(I(r.lo).lo, I(r.hi).hi)
    j = (2*i-1)/r
    i1 = j/2
    j1 = (j-i+i1)/r
    e = 28*j1/(i*i)-11
    b = (5-e)*i/(12*i1)
    h = 7/(12*b*i)
    k = r/(2*b-r)
    diff = 7*(15+5*e)/288-h*h*b*j
    return {"residual": diff, "e": e, "cutoff": b, "height": h, "k": k, "r": r}


def tangent_threshold():
    a,b = F(789,1000), F(790,1000)
    assert tangent(box(a))["residual"].hi < 0 < tangent(box(b))["residual"].lo
    for _ in range(105):
        r = (a+b)/2
        val = tangent(box(r))["residual"]
        if val.hi < 0:
            a = r
        else:
            assert val.lo > 0
            b = r
    assert tangent(box(a))["residual"].hi < 0 < tangent(box(b))["residual"].lo
    whole = tangent(Box(a,b))
    assert whole["residual"].lo <= 0 <= whole["residual"].hi
    assert 0 < whole["e"].lo < whole["e"].hi < F(2,5)
    assert b < whole["cutoff"].lo <= whole["cutoff"].hi < 1
    assert 0 < whole["height"].lo <= whole["height"].hi < 1
    assert 0 < whole["k"].lo <= whole["k"].hi < 1
    return {"intervals_unit_1e-24": {k:v.digits() for k,v in whole.items() if k!="residual"},
            "sign_bracket_r": (a,b)}


def radial_threshold():
    lo = isqrt(145*PREC**2)
    root = (13-Box(F(lo,PREC),F(lo+1,PREC)))/12
    assert 0 < root.lo < root.hi < F(2,5)
    f = lambda e: 6*e*e-13*e+1
    assert f(root.lo) > 0 > f(root.hi)
    return root.digits()


if __name__ == "__main__":
    print(json.dumps({
        "prior_verifier_blob": base_sha,
        "input_blob_checks": len(base.PINS),
        "balanced_words": check_words(), "word_order": WORDS,
        "face_and_inner_table": check_face(),
        "upper_coordinate_checks": check_upper_coordinates(),
        "k_one_cover": endpoint_cover(), "series_terms": K, "scale_bits": 176,
        "radial_max_threshold_unit_1e-24": radial_threshold(),
        "tangent_threshold": tangent_threshold(),
    },indent=2,sort_keys=True,default=str))
