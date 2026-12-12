"""Rational bounds for constants in the sampling limits. No carrier generation."""
from fractions import Fraction as F
from functools import lru_cache
import json

if not __debug__:
    raise RuntimeError("keep assertions enabled")

GRID=10**15
UNIT=10**85
TRIALS=[
    (894961104260000,430727299294458,2254154933985964,4939039326265542),
    (894961104280000,430727299296458,2254154933913443,4939039326383542),
]


def up(x,y):
    assert y>0
    return -((-x)//y)


def integral(x):
    """Outward enclosure of UNIT times the integral from 0 to x/GRID."""
    assert 0<=x<=12*GRID
    a=x*x
    b=2*GRID*GRID
    def truncated(n):
        # Horner form of x sum_j (-x^2/2)^j / (j! (2j+1)).
        lo=hi=0
        for j in range(n,-1,-1):
            lo,hi=(UNIT//(2*j+1)-up(a*hi,b*(j+1)),
                   up(UNIT,2*j+1)-a*lo//(b*(j+1)))
        assert lo<=hi
        return x*lo//GRID, up(x*hi,GRID)
    return truncated(511)[0],truncated(512)[1]


LEFT,RIGHT=integral(12*GRID)
# Tail <= exp(-72)/12 < 2^-72/12.
RIGHT+=up(UNIT,12*2**72)
assert UNIT<LEFT<RIGHT<2*UNIT


@lru_cache(None)
def cdf(x):
    if x<0:
        lo,hi=cdf(-x)
        return 1-hi,1-lo
    a,b=integral(x)
    return F(1,2)+F(a,2*RIGHT),F(1,2)+F(b,2*LEFT)


def diff(a,b):
    return (a[0]-b[1],a[1]-b[0])


def certificate(row,side):
    gap,x,y,z=row
    assert x<gap+y<4*gap+z
    probs=[cdf(x),diff(cdf(y),cdf(x-gap)),diff(cdf(z),cdf(y-3*gap)),cdf(6*gap-z)]
    margins=[]
    for p,q in probs:
        assert p<=q
        sl=(p-F(2,3))*10**17
        su=(q-F(2,3))*10**17
        lo,hi=sl//1,-((-su)//1)
        assert lo>0 if side else hi<0
        margins.append([lo,hi])
    return {"gap_and_relative_cutoffs":row,"above":bool(side),
            "success_minus_two_thirds_grid_17":margins}


def bounds(lo,hi):
    return [lo*GRID//1,-((-hi*GRID)//1)]


def constants():
    z,w=430727299295458,967421566101702
    for x,p in ((z,F(2,3)),(w,F(5,6))):
        assert cdf(x-1)[1]<p<cdf(x)[0]
    cert=[certificate(row,j) for j,row in enumerate(TRIALS)]
    lo,hi=[F(3*row[0],2*GRID)**2 for row in TRIALS]
    return {"grid":GRID,"normal_quantile_two_thirds":[z-1,z],"normal_quantile_five_sixths":[w-1,w],
            "trials":cert,"six_way_factor":bounds(lo,hi),
            "six_way_one_coordinate":bounds(lo*F(45,64),hi*F(45,64)),
            "six_way_joint":bounds(lo*F(9,140),hi*F(9,140))}


if __name__=="__main__":
    print(json.dumps(constants(),indent=2,sort_keys=True))
