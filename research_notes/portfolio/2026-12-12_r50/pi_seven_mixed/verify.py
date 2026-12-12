"""Odd-prime Gourevitch derivatives. Only Python 3.10+ standard library."""
from fractions import Fraction as Q
from math import comb, factorial
from hashlib import sha256
import json


def split(a,p):
    assert a
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return a,e


def modq(x,mod):
    return x.numerator*pow(x.denominator,-1,mod) % mod


def chi(j):
    return (0,1,0,-1)[j % 4]


def beta(j):
    return (-16,8,0,8)[j % 4]


def digest(rows):
    return sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest()


def b(n):
    return Q(comb(2*n,n)**7,2**(20*n))


def A(x,y):
    t = Q(2*y+1,2)
    return t**3*(t*t-4*x*x)**2/64


def B(x,y):
    return y**3*(y*y-x*x)**2


def w(x,y):
    return 168*y**3+76*y*y+14*y+1-16*x*x*(6*y+1)


def original(x,n):
    vals = []
    total,term = Q(0),Q(1)
    for j in range(n+1):
        vals.append((total,term))
        total += term*w(x,x+j)
        term *= A(x,x+j)/B(x,x+j+1)
    return vals


def G(p,x):
    # 1/phi(x,x). Remove one non-unit per numerator and denominator.
    a = Q(1)
    for j in range(x):
        for i in range(p):
            if i != (p-1)//2:
                a /= A(p*x,p*j+i)
            if i < p-1:
                a *= B(p*x,p*j+i+1)
    return a


def original_values(p,x,n):
    left = original(x,n)
    right = original(p*x,p*n)
    g = G(p,x)
    return [(right[p*m][0]-chi(p)*p**3*g*left[m][0]) /
            (p**7*B(x,x+m)*right[p*m][1]) for m in range(1,n+1)]


def length(p,d):
    if p == 3:
        return 9*(d+9)
    n = 1
    while n-(n+3)//(p-1) < d:
        n += 1
    return n


def interpolate(p,d,vals,start):
    # Newton interpolation at consecutive integers, retaining the guard.
    mod = p**d
    guard = split(factorial(len(vals)-1),p)[1]
    y = [modq(x,mod*p**guard) for x in vals]
    out = [0]*len(y)
    basis = [1]
    for j in range(len(out)):
        a,e = split(factorial(j),p)
        q,r = divmod(y[0],p**e)
        assert not r
        u = q*pow(a,-1,mod) % mod
        for k,t in enumerate(basis):
            out[k] = (out[k]+u*t) % mod
        basis = [((basis[k-1] if k else 0) -
                 (j+start)*(basis[k] if k < len(basis) else 0)) % mod
                 for k in range(len(basis)+1)]
        y = [v-u for u,v in zip(y,y[1:])]
    return out


def gamma(p,precision):
    # -20 log(2^(p-1)). All omitted terms have order >= precision.
    t = 1-2**(p-1)
    return 20*sum(Q(t**j,j) for j in range(1,2*precision))


def mixed(p,m,d):
    n = p*m
    a,v = Q(0),Q(0)
    jmax = 0
    while p**(jmax+1) <= 4*m:
        jmax += 1
    g = gamma(p,d+4+2*split(m,p)[1]+2*jmax)/p
    s = Q(0)
    for j in range(1,4*n+1):
        if j % p:
            t = Q(chi(j),j*j)
            v += Q(beta(j),j)
            s -= Q(beta(j),j)*(a+t/2)
            a += t
        else:
            s -= Q(beta(j),j)*a
            s += Q(chi(j),j*j)*(v+g)
    l = Q(1024,n*n)*a
    return l,(Q(1024,p)*s-2*m*l)/(m*m)


def exact_path(n,t):
    # Horizontal product and sum, evaluated at t>n.
    assert t > n
    total,sigma = Q(0),Q(1)
    for j in range(n):
        a,c = 4*j+1,4*j+3
        f = Q(8192*(2*j+1)*(1-2*t),(a-2*t)**2*(c-2*t)**2)
        total += sigma*f
        sigma *= Q((j+1-t)*(a+2*t)*(c+2*t),
                   (j+1+t)*(a-2*t)*(c-2*t))**2
    return total,sigma


def mul(a,b,r):
    out = [Q(0)]*(r+1)
    for j,x in enumerate(a):
        if x:
            for i,y in enumerate(b[:r+1-j]):
                out[i+j] += x*y
    return out


def inv(a,r):
    out = [Q(1)/a[0]]
    for j in range(1,r+1):
        out.append(-sum(a[i]*out[j-i] for i in range(1,min(len(a),j+1)))/a[0])
    return out


def rational_path(n,t,r):
    # First r+1 coefficients of F_n(t*y), sigma_n(t*y).
    total = [Q(0)]*(r+1)
    s = [Q(1)]
    for j in range(n):
        a,c = 4*j+1,4*j+3
        minus = mul([a,-2*t],[c,-2*t],r)
        plus = mul([a,2*t],[c,2*t],r)
        h = inv(minus,r)
        u = mul(s,mul(h,h,r),r)
        f = mul(u,[8192*(2*j+1),-16384*t*(2*j+1)],r)
        total = [a+b for a,b in zip(total,f)]
        u = mul(u,mul(plus,plus,r),r)
        ratio = mul([j+1,-t],inv([j+1,t],r),r)
        s = mul(u,mul(ratio,ratio,r),r)
    return total,s


def multipliers(p,m,r):
    a,s = rational_path(p*m,p,r)
    b0,_ = rational_path(m,1,r)
    v = inv(mul([m*m,2*m,1],s,r),r)
    f = [x/(p*p) for x in mul(a,v,r)]
    g = [-chi(p)*x/(p**4) for x in mul(b0,v,r)]
    h = mul([0,0,1],v,r)
    loss = max([0]+[split(t.denominator,p)[1] for t in g+h if t])
    return f,g,h,loss


def test_paths(p,d,cases,r):
    data = [(m,*multipliers(p,m,r)) for m in cases]
    high = d+max(row[-1] for row in data)
    ell = original_values(p,0,length(p,high))
    central = interpolate(p,high,ell,1)
    unit = interpolate(p,high,[b(j)/b(p*j) for j in range(2*high)],0)
    rows = []
    for m,f,g,h,loss in data:
        raw = original_values(p,m,length(p,d))
        direct = interpolate(p,d,raw,m+1)
        expected = [modq(x+y+z,p**d) for x,y,z in
                    zip(f,mul(g,unit,r),mul(h,central,r))]
        assert expected == direct[:r+1]
        assert expected[:2] == [modq(x,p**d) for x in mixed(p,m,d)]
        for j in range(1,4):
            y = m+j
            f0,s = exact_path(p*m,p*y)
            f1,_ = exact_path(m,y)
            lhs = (m+y)**2*s*raw[j-1]-y*y*ell[y-1]
            rhs = f0/(p*p)-chi(p)*b(y)*f1/(p**4*b(p*y))
            assert lhs == rhs
        rows.append([m,loss,*expected])
    return dict(p=p,d=d,r=r,lambda_precision=high,central=central[:r+1],data=rows)


def short_scalar(p,d):
    # Here 2*d<p. No endpoint b_{pm} has positive order.
    assert length(p,d) == d and 2*d < p
    mod = p**(d+7)
    terms = {}
    t,u,v = 0,1,0
    c = pow(8192,-1,mod)
    for j in range(d*p+1):
        if 1 <= j <= d or (j and j % p == 0):
            assert v == 0
            terms[j] = t,u
        t = (t+u*(168*j**3+76*j*j+14*j+1)*p**v) % mod
        a,h = split(2*j+1,p)
        b0,l = split(j+1,p)
        u = u*pow(a*pow(b0,-1,mod),7,mod)*c % mod
        v += 7*(h-l)
        assert v >= 0
    vals = []
    for m in range(1,d+1):
        q,r = divmod(terms[m*p][0]-chi(p)*p**3*terms[m][0],p**7)
        assert r == 0
        vals.append(q*pow(m**7*terms[m*p][1],-1,p**d) % p**d)
    return interpolate(p,d,vals,1)


def first_screen():
    rows = []
    for p in range(5,1602,2):
        j = 3
        while j*j <= p and p % j:
            j += 2
        if j*j <= p:
            continue
        if p <= 7:
            a = interpolate(p,4,original_values(p,0,length(p,4)),1)
        else:
            a = short_scalar(p,4)
        assert a[2] % p**2 == 0
        rows.append([p,a[2]//p**2 % p])
    assert [p for p,x in rows if not x] == [23,1597]
    return dict(count=len(rows),columns=["p","second_coefficient_div_p2_mod_p"],
                sha256=digest(rows),data=rows)


def branches():
    rows = []
    for p,d,e in ((5,8,2),(7,8,2),(23,8,3),(1597,8,3)):
        a = (interpolate(p,d,original_values(p,0,length(p,d)),1)
             if p < 11 else short_scalar(p,d))
        assert all(t % p**e == 0 for t in a[2:])
        q = [t//p**e for t in a[2:]]
        assert all(t % p == 0 for t in q[2:])
        assert q[0] % p
        roots = []
        if p != 5:
            assert q[1] % p
            x = 0
            for j in range(1,d-e+1):
                mod = p**j
                v = sum(t*pow(x,k,mod) for k,t in enumerate(q)) % mod
                x = (x-v*pow(q[1],-1,mod)) % mod
                assert sum(t*pow(x,k,mod) for k,t in enumerate(q)) % mod == 0
                roots.append(x)
        else:
            assert q[1] % p == 0
        rows.append(dict(p=p,d=d,e=e,a=q[0] % p,b=q[1] % p,roots=roots))
    return rows


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    data = dict(mixed=[test_paths(p,6,[1,2,3],5) for p in (3,5,7,11)],
                screen=first_screen(),roots=branches())
    print(json.dumps(data,sort_keys=True,indent=2))
