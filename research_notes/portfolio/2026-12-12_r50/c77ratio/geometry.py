"""C77 inverse charts. Fixed-point enclosures and implicit Hessians with dyadic bounds."""
from math import isqrt
from itertools import product
from functools import lru_cache

if not __debug__:
    raise RuntimeError("run without -O")

PREC = 480
D = 1 << PREC


def ceil(a,b):
    return -((-a)//b)


class I:
    __slots__ = ("l", "h")

    def __init__(self,l,h):
        assert isinstance(l,int) and isinstance(h,int) and l <= h
        self.l, self.h = l,h

    def __add__(self,other):
        b = other if isinstance(other,I) else q(other)
        return I(self.l+b.l,self.h+b.h)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.h,-self.l)

    def __sub__(self,b):
        return self + (-b)

    def __rsub__(self,b):
        return b + (-self)

    def __mul__(self,other):
        if isinstance(other,int):
            a,b = self.l*other,self.h*other
            return I(min(a,b),max(a,b))
        ends = [a*b for a,b in product((self.l,self.h),(other.l,other.h))]
        return I(min(ends)//D,ceil(max(ends),D))

    __rmul__ = __mul__

    def inv(self):
        assert self.l*self.h > 0
        return I(D*D//self.h,ceil(D*D,self.l))

    def __truediv__(self,b):
        if isinstance(b,int) and b > 0:
            return I(self.l//b,ceil(self.h,b))
        return self*(b if isinstance(b,I) else q(b)).inv()

    def __rtruediv__(self,b):
        return self.inv()*b

    def __abs__(self):
        return I(max(0,self.l,-self.h),max(self.h,-self.l))

    def __pow__(self,n):
        assert self.l >= 0 and isinstance(n,int) and n >= 0
        if not n:
            return q(1)
        scale = 1 << ((n-1)*PREC)
        return I(self.l**n//scale,ceil(self.h**n,scale))

    def root4(self):
        assert self.l >= 0
        a,b = self.l << (PREC*3),self.h << (PREC*3)
        l,h = isqrt(isqrt(a)),isqrt(isqrt(b))
        return I(l,h + int(h**4 < b))

    def mag(self):
        return max(-self.l,self.h)

    def center(self):
        m = (self.l+self.h)//2
        return I(m,m)

    def enlarge(self,width):
        return I(self.l-width,self.h+width)

    def bounds(self,places):
        return [self.l*10**places//D,ceil(self.h*10**places,D)]

    def __repr__(self):
        return repr(self.bounds(10))


def q(a,b=1):
    assert b > 0
    return I(D*a//b,ceil(D*a,b))


CENTER = (1030882782778,1176731827093)
BRANCHES = ((674230454447,376140396328),(710190661868,321877115883),
            (720114850000,379089724059),(729517026247,399328629843),
            (740352672702,404363766486),(750000000000,400000000000),
            (829766272209,287952111762))
BASE = tuple(q(v,10**12) for v in CENTER)
T = q(1,32768).root4()
SCALES = (q(2**15,49),q(2**26,49))
MICRO = tuple(b.enlarge(q(1,10**9).h) for b in BASE)


def dot(u,v):
    return sum((a*b for a,b in zip(u,v)),q(0))


def times(A,v):
    return tuple(dot(row,v) for row in A)


def mult(A,B):
    return tuple(tuple(dot(row,col) for col in zip(*B)) for row in A)


def inverse(A):
    (a,b),(c,d) = A
    det = a*d-b*c
    return ((d/det,-b/det),(-c/det,a/det)), det


def monomial(x,y,i,j):
    # value, x,y,xx,xy,yy derivatives of x^(i/4) y^(j/4)
    v = x.root4()**i * y.root4()**j
    a,b = i*v/(4*x), j*v/(4*y)
    return (v,a,b,(i-4)*a/(4*x),j*a/(4*y),(j-4)*b/(4*y))


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(a,t):
    return tuple(x*t for x in a)


def derivative(x,y):
    one = (q(1),) + (q(0),)*5
    common = [monomial(x,y,6,42),
              add(monomial(x,y,9,0),scale(monomial(x,y,0,9),-4))]
    X = monomial(x,y,15,0)
    Y = monomial(x,y,51,9)
    Z = monomial(x,y,66,9)
    values, Jacobian, Hessian = [], [], []
    for t,s in ((q(1),2**25),(T,2**21)):
        factors = common + [add(one,scale(X,-4*t)),
                            add(one,scale(Y,448*(t**4))),
                            add(one,scale(Z,1792*(t**5)))]
        # Add logarithmic derivatives. Signs are fixed on each enclosure.
        val, grad, hes = q(s), [q(0)]*2, [q(0)]*3
        for j,f in enumerate(factors):
            exponent = 1 if j < 3 else -1
            assert f[0].l*f[0].h > 0
            val = val*abs(f[0]) if exponent == 1 else val/abs(f[0])
            g = (f[1]/f[0],f[2]/f[0])
            grad = [w+z*exponent for w,z in zip(grad,g)]
            for i,(a,b) in enumerate(((0,0),(0,1),(1,1))):
                hes[i] += exponent*(f[3+i]/f[0]-g[a]*g[b])
        values.append(val)
        Jacobian.append(tuple(val*v for v in grad))
        H = [val*(f+grad[i]*grad[j])
             for f,(i,j) in zip(hes,((0,0),(0,1),(1,1)))]
        Hessian.append(((H[0],H[1]),(H[1],H[2])))
    return values,Jacobian,Hessian


def chart(p,z,width,seed):
    # B is the actual inverse derivative at the (dyadic) center p.
    value, J, _ = derivative(*p)
    B = inverse(J)[0]
    source = tuple(t.enlarge(width) for t in p)
    assert all((a-b).mag() < q(1,5000).l for a,b in zip(source,seed))
    _,K,H = derivative(*source)
    defect = mult(B,K)
    theta = max(sum((w-int(i==j)).mag() for j,w in enumerate(row))
                for i,row in enumerate(defect))
    residual = max(u.mag() for u in times(B,[a-b for a,b in zip(value,z)]))
    assert theta < D and residual*D + theta*width < D*width
    return source,K,H,theta


def resolve(j,z=BASE,window=False):
    seed = tuple(q(v,10**12) for v in BRANCHES[j])
    p = seed
    for _ in range(10):
        v,J,_ = derivative(*p)
        err = times(inverse(J)[0],[a-b.center() for a,b in zip(v,z)])
        p = tuple((x-e).center() for x,e in zip(p,err))
    width = q(1,10**9).h if window else 1 << (PREC-382)
    return chart(p,z,width,seed)


@lru_cache(None)
def point(j):
    return resolve(j)


@lru_cache(None)
def patch(j):
    return resolve(j,MICRO,True)


def implicit_hessians(J,H):
    A = inverse(J)[0]
    B = [mult(tuple(zip(*A)), mult(h,A)) for h in H]
    return [tuple(-dot(row,[b[r][s] for b in B]) for row in A)
            for r,s in ((0,0),(0,1),(1,1))]
