"""Finite interval continuation of the two-contact path, using only Python integers."""
from functools import lru_cache
from hashlib import sha256

if not __debug__:
    raise RuntimeError("Run without -O.")

BITS=144
S=1<<BITS
def up(a,b):
    return -((-a)//b)

def wrap(a):
    if isinstance(a,I):
        return a
    assert type(a) is int
    return I(a*S,a*S)

class I:
    __slots__=("lo","hi")
    def __init__(self,a,b):
        assert a<=b
        self.lo,self.hi=a,b
    def __neg__(self):
        return I(-self.hi,-self.lo)
    def __add__(self,x):
        x=wrap(x)
        return I(self.lo+x.lo,self.hi+x.hi)
    __radd__=__add__
    def __sub__(self,x):
        x=wrap(x)
        return I(self.lo-x.hi,self.hi-x.lo)
    def __rsub__(self,x):
        return wrap(x)-self
    def __mul__(self,x):
        x=wrap(x)
        a,b,c,d=self.lo,self.hi,x.lo,x.hi
        v=(a*c,a*d,b*c,b*d)
        return I(min(v)>>BITS,-((-max(v))>>BITS))
    __rmul__=__mul__
    def __truediv__(self,x):
        x=wrap(x)
        a,b,c,d=self.lo,self.hi,x.lo,x.hi
        assert c>0
        return I((a<<BITS)//(d if a>=0 else c),up(b<<BITS,c if b>=0 else d))
    def __rtruediv__(self,x):
        return wrap(x)/self
    def mid(self):
        return (self.lo+self.hi)//2
    def absmax(self):
        return max(abs(self.lo),abs(self.hi))
    def __repr__(self):
        return f"[{self.lo},{self.hi}]/{S}"

def coefficients(l):
    j=l+1
    return (S//(j*(j+1)),(2*S)//((j+1)*(j+2)),(2*j*S)//((j+1)*(j+2)*(j+3)),
            S//j,S//(j+1),S//(j+2),
            j*S//((j+1)*(j+2)),j*S//((j+2)*(j+3)),
            j*(j+1)*S//((j+2)*(j+3)*(j+4)))

COEFF=list(zip(*(coefficients(i) for i in range(512))))

@lru_cache(maxsize=256)
def series(z):
    assert abs(z)<=up(41*S,50)
    j=8
    while pow(abs(z),j)>(1<<(BITS*(j-1))):
        j*=2
    assert j<=512
    out=[]
    # At large positive arguments obtain the other eight integrals from L_0.
    for row in (COEFF[3:4] if z>=S//8 else COEFF):
        a=0
        for v in row[j-1::-1]:
            a=v+((a*z)>>BITS)
        out.append(I(a-17,a+17))
    if len(out)>1:
        return out
    (L,)=out
    x=I(z,z)
    L1=(L-1)/x
    L2=(L1-wrap(1)/2)/x
    i=L-L1
    j=2*(L1-L2)
    k=(3*j/2-i)/x
    H11=(L1-i)/x
    H12=(H11-j/2)/x
    H22=(H12-k)/x
    return i,j,k,L,L1,L2,H11,H12,H22

def integrals(z):
    return tuple(I(l.lo,h.hi) for l,h in zip(series(z.lo),series(z.hi)))

def model(r,k,h,d,first):
    """Conditional (theta,U,A,B), followed by partials in order (r,k,h,d)."""
    if first:
        b=d
        H=r*d
        t=wrap(0)
    else:
        cut=h/r
        b=I(min(S,cut.lo),min(S,cut.hi))
        H=h
        tail=(h-r)/(1-k)
        t=I(max(0,tail.lo),max(0,tail.hi))
    c=H-t
    i,j,l,z0,z1,z2,z11,z12,z22=integrals(k*b)
    b2=b*b
    T=b*(t+c*i)
    U=b2*(t+c*j)
    A=b*(t*t+2*t*c*i+c*c*j)
    B=b2*(t*t+2*t*c*j+2*c*c*l)
    z00=b*z0
    z10=b2*z1
    z20=b*b2*z2
    z01=b*(t*z0+c*z1)
    z_11=b2*(t*z1+c*z11)
    z21=b*b2*(t*z2+c*z12)
    w12=b2*(t*t*z1+2*t*c*z11+c*c*z12)
    w22=b*b2*(t*t*z2+2*t*c*z12+c*c*z22)
    def deriv(a,b,c):
        return (a+d*c,b,wrap(0),r*c) if first else (a,b,c,wrap(0))
    JT=deriv(-z10,z_11,z00)
    JU=deriv(-2*z20,2*z21,2*z10)
    JA=deriv(-2*z_11,2*w12,2*z01)
    JB=deriv(-4*z21,4*w22,4*z_11)
    return (T,U,A,B),(JT,JU,JA,JB)

def equations(x,d):
    """Three residuals, their 3 by 4 derivative, and (e,w,theta0,theta1)."""
    r,k,h=x
    a,da=model(r,k,h,d,True)
    b,db=model(r,k,h,d,False)
    v=wrap(1)/6
    m=1-2*a[0]
    w=v/(m*m+v)
    dw=(4*v*m)/((m*m+v)*(m*m+v))
    t=(1+v/m)/2
    dt=v/(m*m)
    u,A,B=(w*(s-z)+z for s,z in zip(a[1:],b[1:]))
    f=(b[0]-t,A+5*u/4-wrap(5)/6,B-A-u+wrap(1)/2)
    J=[]
    for i in range(4):
        du,dA,dB=(w*(da[l][i]-db[l][i])+db[l][i]+dw*da[0][i]*(a[l]-b[l]) for l in (1,2,3))
        J.append((db[0][i]-dt*da[0][i],dA+5*du/4,dB-dA-du))
    return f,tuple(zip(*J)),(5-12*u,w,a[0],b[0])

def inv(J):
    """Rational preconditioner. Its accuracy is checked separately."""
    a,b,c,d,e,f,g,h,i=(z.mid() for row in J for z in row[:3])
    adj=((e*i-f*h,c*h-b*i,b*f-c*e),
         (f*g-d*i,a*i-c*g,c*d-a*f),
         (d*h-e*g,b*g-a*h,a*e-b*d))
    det=a*adj[0][0]+b*adj[1][0]+c*adj[2][0]
    return tuple(tuple(I(z,z) for z in ((x*S*S)//det for x in row)) for row in adj)

def mat(M,v):
    x,y,z=v
    return tuple(a*x+b*y+c*z for a,b,c in M)

def approx(x,d,steps=3):
    for _ in range(steps):
        f,J,_=equations(x,d)
        delta=mat(inv(J),f)
        x=tuple(I(z,z) for z in (t.mid()-dz.mid() for t,dz in zip(x,delta)))
    return x

def jacobian(x,d,P):
    """Enclose P J using dA=2h dtheta - r dU + (k/2) dB."""
    r,k,h=x
    a,da=model(r,k,h,d,True)
    b,db=model(r,k,h,d,False)
    v=wrap(1)/6
    m=1-2*a[0]
    w=v/(m*m+v)
    dw=(4*v*m)/((m*m+v)*(m*m+v))
    assert 6*m.lo>S
    dt=v/(m*m)
    out=[]
    for alpha,beta,gamma in P:
        R=beta-gamma
        BU=beta*5/4-gamma
        z=BU-r*R
        p=gamma+k*R/2
        t=(R*(a[2]-b[2])+BU*(a[1]-b[1])+gamma*(a[3]-b[3]))*dw
        ca=-alpha*dt+2*w*(r*d)*R+t
        cb=alpha+2*(1-w)*h*R
        J=[]
        for i in range(4):
            J.append(ca*da[0][i]+cb*db[0][i]+z*(w*da[1][i]+(1-w)*db[1][i])+p*(w*da[3][i]+(1-w)*db[3][i]))
        out.append(J)
    return out

def check_segment(L,R):
    d,x,f0,J0=L
    e,y,f1,J1=R
    w=e.hi-d.lo
    rad=w//2
    T=I(d.lo,e.hi)
    X=tuple(I(min(a.lo,b.lo)-rad,max(a.hi,b.hi)+rad) for a,b in zip(x,y))
    r,k,h=X
    assert 49*S < 100*r.lo and 25*r.hi<21*S
    assert -S<100*k.lo and 50*k.hi<41*S and k.hi<r.lo
    assert h.hi<S and h.lo>(r*T).hi
    P=inv(J0)
    rows=jacobian(X,T,P)
    lam=[sum((v-int(i==j)).absmax() for j,v in enumerate(row[:3])) for i,row in enumerate(rows)]
    slope=[sum(v*(b-a) for v,a,b in zip(row,x,y))+row[3]*I(w,w) for row in rows]
    residual=[max(s.absmax(),t.absmax()) for s,t in zip(mat(P,f0),mat(P,f1))]
    weights=[up(v.absmax(),2)+t+up(l*rad,S) for v,t,l in zip(slope,residual,lam)]
    assert max(lam)<S and max(weights)<rad,(T,max(lam),max(weights),rad)
    return up(max(lam)*10**6,S),up(max(weights)*10**6,rad)


def knot(x,d,steps=1):
    y=approx(x,d,steps)
    f,J,t=equations(y,d)
    return d,y,f,J


# All d knots are multiples of 2^-13.
GRID=8192
PARTS=((2048,4),(3072,2),(6656,1),(8192,2))

def chain():
    """Prove existence and uniqueness in overlapping endpoint boxes."""
    start=tuple(I(z,z) for z in (83*S//100,81*S//100,81*S//100))
    L=knot(start,wrap(0),8)
    knots=[L]
    old=L[1]
    at=0
    previous=8
    summary=[]
    digest=sha256()
    for stop,step in PARTS:
        assert (stop-at)%step==0
        a=b=0
        rad=step*S//(2*GRID)
        if at==0:
            r,k,h=X=tuple(z+I(-rad,rad) for z in L[1])
            assert h.hi<r.lo and k.lo>0
            eps=equations(X,wrap(0))[2][0]
            assert eps.lo>0 and 5*eps.hi<2*S
        for j in range(at+step,stop+1,step):
            d=I(j*S//GRID,j*S//GRID)
            estimate=[]
            for now,last in zip(L[1],old):
                z=now.mid()+((now.mid()-last.mid())*step)//previous
                estimate.append(I(z,z))
            R=knot(estimate,d,2 if j<=16 else 1)
            l,w=check_segment(L,R)
            a,b=max(a,l),max(b,w)
            digest.update((" ".join(map(str,[j,*[t.mid() for t in R[1]],l,w]))+"\n").encode())
            old,L,previous=L[1],R,step
            knots.append(L)
        summary.append({"from":at,"through":stop,"step":step,
                        "max_lipschitz_ppm":a,"max_image_radius_ppm":b})
        at=stop
    assert L[0].lo==S
    endpoint=(wrap(1)/2,wrap(0),wrap(11)/12)
    assert all((u-v).absmax()<rad for u,v in zip(endpoint,L[1]))
    return knots,{"grid_denominator":GRID,"segments":len(knots)-1,"segments_sha256":digest.hexdigest(),
                  "parts":summary,"interval_bits":BITS}
