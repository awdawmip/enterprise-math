"""Outward rational certificates. Scalar type adapted from ../lens_cylinder/verify.py."""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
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


def maximum(a,b):
    a,b = point(a),point(b)
    return I(max(a.lo,b.lo), max(a.hi,b.hi))


def minimum(a,b):
    return -maximum(-point(a),-point(b))


def data(n=6, rho=1):
    r = point(rho)
    R2 = point(Q(2*n,n+1))
    R = sqrt(R2)
    a = R - sqrt(4-r.sq())
    b = sqrt(R2-r.sq())
    c,U = (b+a)/2,(b-a)/2
    A = sqrt(U.sq()+r.sq())
    check(0<c<R and U>point(".60"))
    return R,a,b,c,U,A


def chord(X,Y,w):
    return sqrt(X.sq()+Y.sq()+2*w*X*Y)/2


def weights(rho,alpha,H,bound):
    r,alpha,H,bound = map(point,(rho,alpha,H,bound))
    R,a,b,c,U,A = data(6,r)
    cap = sqrt(point("5.4"))
    check(alpha*H<point(".1"))
    check(3*alpha*cap*H<r)

    @lru_cache(None)
    def parameter(x):
        u = point(x*x)
        P = minimum(u,H)
        E = point(".8")*(1-u)
        F = alpha*((4*P-E)/A - (1/r-1/A)*E*(1-P/H))
        return minimum(cap,F+sqrt(5+F.sq())),P

    g0 = parameter(Q(0))[0]
    check(g0>2 and g0*U/A>1)
    smallest = [None,None]
    leaves = depth = 0
    todo = [(Q(0),Q(1),0)]
    while todo:
        l,h,j = todo.pop()
        g,P = parameter(l)
        G,_ = parameter(h)
        t = g.sq()-1
        beta = 1-G*alpha*(H-P)/r
        check(beta>0)
        # Both choices of the active constraint are covered, even at a switch.
        inner = r*sqrt(t/(t+1-beta.sq()))
        p = maximum(0,U/A-2*h/g)
        edge = chord(A,r/sqrt(1-p.sq()),1-2/g.sq())
        if inner>bound and edge>bound:
            for i,d in enumerate((inner,edge)):
                if smallest[i] is None or smallest[i]>d.lo:
                    smallest[i] = d.lo
            leaves += 1
            depth = max(depth,j)
        else:
            check(j<20)
            y = (l+h)/2
            todo.extend(((l,y,j+1),(y,h,j+1)))
    return {"dyadic_intervals":leaves,"max_bisections":depth,
            "g_min":g0.report(),"K_min":(g0*U/A).report(),
            "inner_lower":point(smallest[0]).report()[0],
            "edge_lower":point(smallest[1]).report()[0]}


def dense():
    R,a,b,c,U,A = data()
    root5,root6 = sqrt(5),sqrt(6)
    out = {}
    for t,M,L,goal in [
            (".285", ".49", "2.1589", "1.0006"),
            (".30", "1", None, "1.00015")]:
        t,M,goal = map(point,(t,M,goal))
        B = sqrt(1+(t-a).sq())
        K = root5*(t-a)/B
        check(1<K and t+point(".5")<b)
        # Lower bound for the length in the other direction for a negative label.
        P = maximum(0,K-2*M)/root5
        W = 1/sqrt(1-P.sq())
        check(t+W<R and (R-t).sq()+W.sq()+2*(R-t)*W*(t-a)/B<4)
        negative = chord(B,1/sqrt(1-P.sq()),point(".6"))
        cross = chord(B,R-t,point(".6"))
        check((R-t).sq()*(1-((t-a)/B).sq())<1 and 2*(R-t).sq()<4)
        if L is not None:
            L = point(L)
            check(4*M.sq()<1<5*M.sq() and 4*M+sqrt(1-4*M.sq())>L)
            p,q = (L-2*M)/root6,L/root6
            X = 1/sqrt(1-p.sq())
            Y = sqrt(R.sq()-t.sq()*(1-q.sq()))-t*q
            # The upper sphere is reached before the cylinder along q.
            check(p>point(".48") and q>point(".88") and R.sq()*(1-q.sq())<1)
            check(R.sq()+(R-t).sq()<4 and t<point(".30"))
            check(p>point("1.5")*t)
            corner = chord(X,Y,point(Q(2,3)))
        else:
            p = point("1.302")/root6
            L = point("1.302")+2/root6
            # Here p is already large enough to use R-t on the ascending ray.
            check((R-t).sq()*(1-p.sq())<1)
            corner = chord(1/sqrt(1-p.sq()),R-t,point(Q(2,3)))
        check(2*L/root5>K)
        check(negative>goal and cross>goal and corner>goal)
        out[t.report(3)[0]] = {"negative":negative.report(),
                               "positive_transition":cross.report(),
                               "positive_corner":corner.report(),"K":K.report()}
    return out


def sparse():
    R,a,b,c,U,A = data()
    out = []
    for m,lim,eps,goal in [
            (3,"0",".05","1.000008"),(4,"0",".13","1.00013"),
            (3,".045",".0001","1.00000000003"),
            (4,".108",".0001","1.00000000006"),
            (5,".153",".0001","1.00000000023")]:
        M,d,goal = map(point,(lim,eps,goal))
        h = 1/sqrt(m)
        H = h+d
        max_s = H+2*M*U
        cost = 2*M*h + M*d + M.sq()*U/4
        V = 2*U-cost
        check(d/(1+M)<U-M*h and cost<U and M<U and max_s<1)
        length = d/((1+M)*2*(6-m))
        first = sqrt(4+length.sq())/2
        second = sqrt(V.sq()*(1-M.sq())+(sqrt(1-H.sq())+sqrt(1-max_s.sq())).sq())/2
        check(first>goal and second>goal)
        out.append({"m":m,"limit":lim,"epsilon":eps,
                    "active_I":first.report(15),"active_J":second.report(15)})
    return out


def switch():
    R,a,b,c,U,A = data()
    result = {}
    for t,D in [("0.12",b-point(".12")),("0.30",point(".30")-a)]:
        check(minimum(b-point(t),point(t)-a)>point(".5"))
        bound = chord(sqrt(1+D.sq()),point(1),point(".6"))
        check(bound>1)
        result[t] = bound.report()
    K = sqrt(5)*U/A
    low,high = (K-sqrt(2-K.sq()))/2,(K+sqrt(2-K.sq()))/2
    check(0<low<high<1)
    result["middle_excluded_endpoints"] = [low.report(),high.report()]
    return result


def general():
    R,a,b,c,U,A = data(7)
    def val(t,x=None):
        g = sqrt(1+point(t))
        K = g*U/A
        check(K>1)
        L = point(1) if x is None else 1/sqrt(1-((K-2*point(x))/g).sq())
        D = chord(A,L,1-2/g.sq())
        check(D>1)
        return D.report()
    K = sqrt(6)*U/A
    check(2*point(".55")<K<2*point(".77"))
    small = val(5,".55")
    large = val(5,".77")
    q = point(".008")
    high,low = point("5.095"),point("4.88")
    check(point(".55").sq()+3*point(".49").sq()>1)
    check(1-point(".55").sq()>point(".77").sq())
    check((1-point(".55").sq())/(1-point(".49").sq())<point(".98").sq())
    check(point(".016")*A/sqrt(1+high)<q<point(".02")/sqrt(1+low))
    check(2+3*point("1.016").sq()>high and 2+3*point(".98").sq()>low)
    check(sqrt(1+low)*U/A>2*point(".49"))
    k8 = sqrt(7)*data(8)[4]/data(8)[5]
    check(k8>sqrt(2))
    return {"n7_unweighted_outer_branches":[small,large],
            "n7_high":val(high),"n7_low":val(low,".49"),
            "n8_K":k8.report()}


def main():
    obj = {"weight_unit":weights("1",".11",".27",".983"),
           "weight_wide":weights("1.030",".135",".225","1.0001"),
           "dense":dense(),"sparse":sparse(),"necessary":switch(),
           "higher_dimensions":general()}
    print(json.dumps(obj,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
