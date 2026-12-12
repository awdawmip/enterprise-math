"""Exact inequalities for the axis-parallel and perturbed cylinder partitions."""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import isqrt
import json

UNIT = 10**22


def check(ok):
    if not ok:
        raise ValueError("failed exact interval test")


def lo_sqrt(x):
    y = x*UNIT*UNIT
    return Q(isqrt(y.numerator//y.denominator), UNIT)


@dataclass(frozen=True)
class I:
    lo: Q
    hi: Q

    def __add__(self, b):
        b = point(b)
        return I(self.lo+b.lo,self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi,-self.lo)

    def __sub__(self,b):
        return self + (-point(b))

    def __rsub__(self,b):
        return point(b) - self

    def __mul__(self,b):
        b = point(b)
        values = [s*t for s in (self.lo,self.hi) for t in (b.lo,b.hi)]
        return I(min(values),max(values))

    __rmul__ = __mul__

    def __truediv__(self,b):
        b = point(b)
        check(b.lo>0)
        return self * I(1/b.hi,1/b.lo)

    def __rtruediv__(self,b):
        return point(b) / self

    def __lt__(self,b):
        return self.hi < point(b).lo

    def __gt__(self,b):
        return self.lo > point(b).hi

    def sq(self):
        low = 0 if self.lo<=0<=self.hi else min(self.lo**2,self.hi**2)
        return I(Q(low),max(self.lo**2,self.hi**2))

    def report(self, digits=12):
        def write(n):
            sign = "-" if n<0 else ""
            u,v = divmod(abs(n),10**digits)
            return f"{sign}{u}.{v:0{digits}d}"
        return [write(self.lo*10**digits//1),write(-((-self.hi)*10**digits//1))]


def point(x):
    return x if isinstance(x,I) else I(Q(x),Q(x))


def sqrt(x):
    x = point(x)
    check(x.lo>=0)
    return I(lo_sqrt(x.lo),lo_sqrt(x.hi)+Q(1,UNIT))


def norm2(v):
    return sum(point(x).sq() for x in v)


R2 = Q(12,7)
R = sqrt(R2)


def constants(rho):
    r = point(rho)
    a = R - sqrt(4-r.sq())
    b = sqrt(R2-r.sq())
    c = (a+b)/2
    u = (b-a)/2
    h = r/sqrt(5)
    return r,a,b,c,u,h


def optima(rho):
    r,a,b,c,u,h = constants(rho)
    x0 = u-h
    x1 = (sqrt(20*u.sq()-4*h.sq())-4*h)/5
    check(0<x1<x0<h)
    d = [sqrt(4*r.sq()+x.sq())/2 for x in (x0,x1)]
    return d,{"c":c.report(),"delta":(x0-x1).report(),"x0":x0.report(),"x1":x1.report()}


def interval_guards():
    z = point
    r,a,b,c,u,h = constants(I(Q(".98"),Q(1)))
    check(z(".43")<h<z(".45") and z(".63")<u<z(".66") and u-h<z(".23"))
    check(b/r>z(".8") and sqrt(4-r.sq())/r>z(".8"))
    check(h<z(".47") and R-b<z(".47") and 2-sqrt(4-r.sq())<z(".47"))
    check(2*z(".23")-z("3.2")*r+z("1.64")*z(".94")<0)
    check(b>z(".23") and sqrt(4-r.sq())>z(".23"))
    speed = r/2*(1/b+1/sqrt(4-r.sq()))
    check(speed<1 and 1/sqrt(5)<z(".5"))
    check((z(".66")+z(".66")/2)/z(".43")<z("2.5"))
    derivative = 2*r-z(".23")*z("2.5")/2
    check(derivative>0)
    return {"U":u.report(),"h":h.report(),"max_abs_U_prime":speed.report()[1],
            "D_squared_derivative_lower":derivative.report()[0]}


def thresholds():
    ans = {}
    for j,(tag,start,end) in enumerate([("single",".9953375838",".9953375839"),
                                       ("free",".9956820540",".9956820541")]):
        a,b = point(start),point(end)
        left = optima(a)[0][j]
        right = optima(b)[0][j]
        check(left<1<right and z98< a<b<1)
        ans[tag]={"rho":[start,end],"D_left":left.report(14),"D_right":right.report(14)}
    return ans


z98 = point(".98")


def near_axis():
    r,a,b,c,u,h = constants(1)
    E = x = point(".03")
    y = point(".63")
    err = sqrt(1+u.sq())/40
    check(err<E and y>h+5*E+x and y>sqrt(1-y.sq())/2+2*E)
    check(2*u-x-2*E>x)
    chk = 4*u.sq()+4-4*y.sq()
    check(chk>4+x.sq())
    D = sqrt(4+x.sq())/2
    check(D>point("1.0001"))
    return {"error_upper":err.report()[1],"distance_lower":D.report()[0]}


def normalized(i,j):
    v = [point(i),point(j)]+[point(-i-j)/4]*4
    check(sum(v).lo==sum(v).hi==0)
    n = sqrt(norm2(v))
    return [z/n for z in v]


def diagonal():
    _,a,b,_,_,_ = constants(1)
    w = [point(i)/1000 for i in [82,-350,67,67,67,67]]
    high = sqrt(R2-norm2(w))
    check(sum(w).lo==sum(w).hi==0 and norm2(w)<1 and high>b)
    table = {1:[(a,normalized(87,14)),(high,w)],
             -1:[(b,normalized(75,35)),(a,normalized(33,-90))]}
    distances = {}
    margins = []
    for sign,pair in table.items():
        for z,v in pair:
            # The three normalized vectors have exact norm one by definition.
            radius2 = norm2(v)
            if v is not w:
                check(radius2.lo<=1<=radius2.hi)
                radius2 = point(1)
            t = z-point(".30")
            length = sqrt(t.sq()+radius2)
            shifted = [t/sqrt(6)+sign*r for r in v]
            for i in range(6):
                for other in (-1,1):
                    if i==0 and other==sign:
                        continue
                    separation = point(2) if i==0 else sqrt(2)
                    gap = sign*shifted[0]-other*shifted[i]-length*separation/100
                    check(gap>0)
                    margins.append(gap.lo)
        (x,u),(y,v) = pair
        dist = sqrt((x-y).sq()+norm2([s-t for s,t in zip(u,v)]))/2
        check(dist>point("1.005"))
        distances[str(sign)] = dist.report()
    check(len(margins)==44)
    return {"distances":distances,"score_guards":len(margins),
            "minimum_gap_lower":point(min(margins)).report()[0]}


def main():
    d,p = optima(1)
    check(point("1.00434929")<d[0]<point("1.00434931"))
    check(point("1.00405497")<d[1]<point("1.00405500"))
    check(all(x<1 for x in optima(z98)[0]))
    report = {"unit_width":{"single":d[0].report(),"free":d[1].report(),**p},
              "thresholds":thresholds(),"uniform":interval_guards(),
              "near_axis":near_axis(),"near_diagonal":diagonal()}
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
