"""Finite Frobenius witnesses for the Gauss cover of a P46 theta divisor."""
from math import factorial
import json


# F_343 with r^3+r^2+1=0, elements encoded x+7y+49z.
Q = 343
R = 7
def code(x, y, z):
    return x%7 + 7*(y%7) + 49*(z%7)


def triple(n):
    return n%7, (n//7)%7, n//49


def field_tables():
    add, mul = [], []
    vec = list(map(triple, range(Q)))
    for x, y, z in vec:
        a, m = [], []
        for u, v, w in vec:
            a.append(code(x+u,y+v,z+w))
            t, s = y*w+z*v, z*w
            # r^3=-r^2-1, r^4=r^2-r+1
            m.append(code(x*u-t+s, x*v+y*u-s, x*w+y*v+z*u-t+s))
        add.append(a)
        mul.append(m)
    neg = [row.index(0) for row in add]
    inv = [0]+[row.index(1) for row in mul[1:]]
    return add, mul, neg, inv


ADD, MUL, NEG, INV = field_tables()
assert all((x**3+x*x+1)%7 for x in range(7))


# Multivariate polynomials in a,b,l, with l denoting lambda.
ZERO = (0, 0, 0)
A, B, L = (1, 0, 0), (0, 1, 0), (0, 0, 1)


def shift(x, y):
    return (x[0]+y[0], x[1]+y[1], x[2]+y[2])


def axpy(f, g, c):
    for k, a in g.items():
        h = ADD[f.get(k, 0)][MUL[c][a]]
        if h:
            f[k] = h
        else:
            f.pop(k, None)
    return f


def times(f, g):
    h = {}
    for k, a in f.items():
        axpy(h, {shift(k,i): x for i,x in g.items()}, a)
    return h


class Poly(dict):
    def __init__(self, a):
        if isinstance(a, int):
            a = {ZERO:a} if a else {}
        super().__init__(a)

    def __add__(self, g):
        return axpy(Poly(self), Poly(g), 1)

    __radd__ = __add__

    def __neg__(self):
        return Poly({i:NEG[x] for i,x in self.items()})

    def __sub__(self, g):
        return self + (-Poly(g))

    def __rsub__(self, g):
        return Poly(g) + (-self)

    def __mul__(self, g):
        return Poly(times(self, Poly(g)))

    __rmul__ = __mul__

    def derivative(self, i):
        out = {}
        for m, a in self.items():
            if m[i]:
                n = list(m)
                n[i] -= 1
                out[tuple(n)] = MUL[a][m[i]%7]
        return Poly(out)


def det3(M):
    a,b,c = M
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def equations(point):
    p0,p1,p2,q = map(Poly, point)
    r = Poly(R)
    aa,bb,ll = (Poly({v:1}) for v in (A,B,L))
    hh = 3*r-6
    cc = 3*r*r-(12 % 7)*r
    assert cc
    k0,k2 = p0*p0*INV[cc[ZERO]],p2*p2
    h0 = 2*p0*p1 + q*q*cc - hh*k0 - 2*cc*aa
    h1 = (p1*p1+2*p0*p2 + q*q*hh - k0 - 2*hh*aa - cc*k2)*INV[2]
    h2 = 2*p1*p2 + q*q - 2*aa - hh*k2
    # Here Y=y/(x-r), Y^2=(X^2+hh*X+cc)/X, and s=p(X)+q*X*Y.
    # p^2 + q^2 X (X^2+hh X+cc) = X h(X)+(X^2+hh X+cc) k(X).
    j0 = q*p0 - ll*(r*r-(12 % 7))*INV[2]
    j1 = q*p1 - ll*r - bb
    j2 = q*p2 - ll*INV[2]
    M = [[h0,h1,j0,bb], [h1,h2,j1,j2], [j0,j1,k0,aa], [bb,j2,aa,k2]]
    minors = []
    schur = []
    for i in range(4):
        for j in range(i,4):
            minor = det3([[M[u][v] for v in range(4) if v != j]
                          for u in range(4) if u != i])
            minors.append(minor)
            if i<2 and j<2:
                schur.append(minor)
    return minors, schur, k0*k2-aa*aa


def lead(f):
    return max(f, key=lambda m:(sum(m),m))


def reduce(f, piv):
    h = {}
    f = dict(f)
    while f:
        m = lead(f)
        if m in piv:
            axpy(f,piv[m],NEG[f[m]])
        else:
            h[m] = f.pop(m)
    return h


def generate(rows, degree=4):
    piv = {}
    for d in range(degree-2):
        for a in range(d+1):
            for b in range(d+1-a):
                key = (a,b,d-a-b)
                for row in rows:
                    f = reduce({shift(k,key): c for k,c in row.items()}, piv)
                    if f:
                        m = lead(f)
                        piv[m] = axpy({}, f, INV[f[m]])
    # New low pivots may reduce earlier rows. Direct reduction handles that.
    powers = {}
    v = {ZERO:1}
    for n in range(9):
        origin = {n:1}
        r = dict(v)
        while r:
            m = lead(r)
            if m not in powers:
                break
            c = NEG[r[m]]
            axpy(r,powers[m][0],c)
            axpy(origin,powers[m][1],c)
        if not r:
            if n != 8:
                raise ValueError("lambda degree",n)
            elim = [origin.get(i,0) for i in range(9)]
            assert elim[-1]==1
            break
        m = lead(r)
        powers[m] = (axpy({}, r, INV[r[m]]), axpy({}, origin, INV[r[m]]))
        v = reduce({shift(k,L):c for k,c in v.items()},piv)
    else:
        raise ValueError("insufficient elimination")
    def in_lambda(k):
        v, w = reduce({k:1},piv), {}
        while v:
            m = lead(v)
            if m not in powers:
                raise ValueError("incomplete basis")
            c = v[m]
            axpy(v,powers[m][0],NEG[c])
            axpy(w,powers[m][1],c)
        return [w.get(i,0) for i in range(8)]
    return elim,in_lambda(A),in_lambda(B)


def trim(p):
    p = list(p)
    while p and p[-1]==0:
        p.pop()
    return p


def divmod_poly(p, f):
    p, f = trim(p),trim(f)
    assert f
    quotient = [0]*max(0,len(p)-len(f)+1)
    while len(p) >= len(f):
        c = MUL[p[-1]][INV[f[-1]]]
        delta = len(p)-len(f)
        quotient[delta] = c
        for i, v in enumerate(f):
            p[i+delta] = ADD[p[i+delta]][NEG[MUL[c][v]]]
        p = trim(p)
    return trim(quotient),p


def pgcd(p, q):
    p, q = trim(p),trim(q)
    while q:
        p, q = q,divmod_poly(p,q)[1]
    a = INV[p[-1]]
    return [MUL[a][v] for v in p]


def mulmod(p, q, f):
    a = [0]*(len(p)+len(q))
    for i, u in enumerate(p):
        for j, v in enumerate(q):
            a[i+j] = ADD[a[i+j]][MUL[u][v]]
    return divmod_poly(a,f)[1]


def exponent(p,n,f):
    v = [1]
    while n:
        if n&1:
            v = mulmod(v,p,f)
        n //= 2
        p = mulmod(p,p,f)
    return v


def sub(p,q):
    a = p+[0]*max(0,len(q)-len(p))
    for i, v in enumerate(q):
        a[i] = ADD[a[i]][NEG[v]]
    return trim(a)


def substitute(P, v, f):
    out = [0]*(len(f)-1)
    for m, c in P.items():
        p = [c]
        for g,n in zip(v,m):
            for _ in range(n):
                p = mulmod(p,g,f)
        for i, x in enumerate(p):
            out[i] = ADD[out[i]][x]
    return trim(out)


def cycles(f, sign):
    n = len(f)-1
    degrees = []
    g = list(f)
    for i in range(1,n+1):
        group = pgcd(g, sub(exponent([0,1],Q**i,g),[0,1]))
        g, rem = divmod_poly(g,group)
        assert not rem and (len(group)-1)%i == 0
        if len(group)>1:
            split = pgcd(group, sub(exponent(sign,(Q**i-1)//2,group),[1]))
            assert (len(split)-1)%i == 0
            degrees.extend([i]*((len(split)-1)//i))
            degrees.extend([-i]*((len(group)-len(split))//i))
        if len(g)==1:
            break
    assert sum(abs(d) for d in degrees)==n
    return degrees


def checked(point):
    minors, schur, det = equations(point)
    f, a, b = generate(minors)
    v = [a,b,[0,1]]
    assert len(f)==9 and f[-1]==1
    assert not any(substitute(p, v, f) for p in minors)
    sep = [MUL[i%7][x] for i,x in enumerate(f)][1:]
    S = substitute(-Poly({L:1})*det,v,f)
    jac = det3([[s.derivative(i) for i in range(3)] for s in schur])
    J = substitute(jac,v,f)
    if any(pgcd(f,p)!=[1] for p in (S,J,sep)):
        raise ValueError("not etale")
    c = cycles(f,S)
    return dict(point=point, f=f, a=a, b=b, sign=S, jacobian=J,
                cycles=c, parity=[(8-len(c))%2, sum(x<0 for x in c)%2])


def witness():
    targets = [
        ([39, 204, 20, 1], [1, 2, -5]),
        ([301, 300, 117, 1], [1, -7]),
        ([38, 235, 278, 1], [1, 7]),
        ([104, 58, 298, 1], [8]),
    ]
    data = []
    for point, expected in targets:
        row = checked(point)
        assert row['cycles'] == expected
        data.append(row)
    assert len({tuple(row['parity']) for row in data}) == 4
    # The seventh power of a [1,-7] element flips seven of the eight pairs.
    # Its S8-conjugates generate the entire kernel, by the explicit binary span.
    span = {0}
    for i in range(8):
        v = 255 ^ (1 << i)
        span |= {x ^ v for x in span}
    assert len(span) == 256
    return dict(field='x+7y+49z encodes x+y*r+z*r^2, r^3+r^2+1=0',
                witnesses=data, kernel_order=len(span), group_order=len(span)*factorial(8))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    print(json.dumps(witness(), indent=2, sort_keys=True))
