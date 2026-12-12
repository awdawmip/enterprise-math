"""Rank-seven coefficient bounds, finite checks and the prime 1601.
Python 3.10+, standard library only.
"""
from hashlib import sha256
from math import comb, factorial
import json


def split(a, p):
    assert a
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return a, e


def bound(p, k):
    return k-(k+3)//(p-1)


def digest(rows):
    return sha256(json.dumps(rows, separators=(',', ':')).encode()).hexdigest()


def primes(end):
    for p in range(5, end+1, 2):
        j = 3
        while j*j <= p and p % j:
            j += 2
        if j*j > p:
            yield p


def grid(p, d):
    # Take only enough M to recover ell (mod p^d), using the proved bound.
    n = 1
    while bound(p, n) < d:
        n += 1
    guard = split(factorial(n-1), p)[1]
    t = 0
    while p**(t+1) <= 2*n:
        t += 1
    precision = d+guard+7+14*t
    mod = p**precision
    z = pow(8192, -1, mod)
    u, v, s = 1, 0, 0
    records = {}
    for j in range(p*n+1):
        if 1 <= j <= n or (j and j % p == 0):
            records[j] = s, u, v
        w = 168*j**3+76*j*j+14*j+1
        s = (s+w*u*pow(p, v, mod)) % mod
        a, i = split(2*j+1, p)
        b, l = split(j+1, p)
        u = u*pow(a*pow(b, -1, mod), 7, mod)*z % mod
        v += 7*(i-l)
        assert v >= 0
    vals = []
    small = p**(d+guard)
    for m in range(1,n+1):
        a, k = split(m,p)
        s, u, v = records[p*m]
        assert v == records[m][2] <= 7*t and k <= t
        delta = (s-(-1)**((p-1)//2)*p**3*records[m][0]) % mod
        r, l = divmod(delta,p**(7+7*k+v))
        assert l == 0
        vals.append(r*pow(a**7*u,-1,small) % small)
    return vals


def interpolate(p, d, y):
    mod = p**d
    basis = [1]
    out = [0]*len(y)
    for j in range(len(out)):
        a,e = split(factorial(j),p)
        q,r = divmod(y[0],p**e)
        assert r == 0
        k = q*pow(a,-1,mod) % mod
        for i,u in enumerate(basis):
            out[i] = (out[i]+u*k) % mod
        basis = [((basis[i-1] if i else 0) -
                  (j+1)*(basis[i] if i < len(basis) else 0)) % mod
                 for i in range(len(basis)+1)]
        y = [b-a for a,b in zip(y,y[1:])]
    assert all(not u or split(u,p)[1] >= bound(p,i) for i,u in enumerate(out))
    return out


def screen():
    rows = []
    for p in primes(1601):
        if p < 7:
            continue
        a = interpolate(p,3,grid(p,3))
        assert a[1] % p == 0
        rows.append([p,a[1]//p % p])
    hits = [p for p,c in rows if not c]
    assert hits == [1601]
    return dict(count=len(rows),zeros=hits,sha256=digest(rows),
                columns=["prime","c_p"],values=rows)


def times(a, b, d, p):
    out = [0]*(d+1)
    for i,u in enumerate(a):
        if not u:
            continue
        for j,v in enumerate(b[:d+1-i]):
            out[i+j] += u*v
    return [t % p for t in out]


def omega(p, b, d):
    # y=t, x^2=b t^2. Formula (8), rescaled, below degree p-1.
    assert d <= p-2
    out = [1]+[0]*d
    log = [0]*(d+1)
    log[1] = 20*((pow(2,p-1,p*p)-1)//p) % p
    for n in range(3,d+1,2):
        h = sum(pow(j,1-n,p*p) for j in range(1,p)) % (p*p)
        assert h % p == 0

        def group(a):
            return 3+4*sum(comb(n,2*r)*(b*a*a)**r for r in range(n//2+1))

        log[n] = (h//p)*pow(n*(n-1),-1,p)*((2**n-1)*group(2)-group(1)) % p
    for n in range(1,d+1):
        out[n] = sum(j*log[j]*out[n-j] for j in range(1,n+1))*pow(n,-1,p) % p
    return out


def kernel(j, b, h, p):
    # (j+t)^3 ((j+t)^2-h^2 b t^2)^2
    a = [j**3,3*j*j,3*j,1]
    c = [j*j,2*j,1-b*h*h]
    return times(a,times(c,c,4,p),7,p)


def micro(p, b, d):
    z, h = pow(64,-1,p), pow(2,-1,p)
    vals = [1]+[0]*d
    out = [0]*(d+1)
    for i in range(p):
        w = [168*i**3+76*i*i+14*i+1,504*i*i+152*i+14,
             504*i+76-16*b*(6*i+1),168-96*b]
        a = times(vals,w,d,p)
        out = [(u+v) % p for u,v in zip(out,a)]
        if i == p-1:
            break
        top = kernel((i+h) % p,b,2,p)
        bot = kernel(i+1,b,1,p)
        r = times(vals,top,d,p)
        u = pow(bot[0],-1,p)
        for k in range(d+1):
            vals[k] = (z*r[k]-sum(vals[k-j]*bot[j]
                       for j in range(1,min(k+1,8))))*u % p
    return out


def predicted(p, b, top):
    z = pow(64,-1,p)
    det = (z*(1-4*b)**2-(1-b)**2) % p
    s = micro(p,b,7+top)
    v = omega(p,b,4+top)
    chi = (-1)**((p-1)//2)
    a = [(s[7+k]-chi*(168-96*b)*v[4+k]) % p for k in range(top+1)]
    if not det:
        assert not any(a)
        return None
    return [t*pow(det,-1,p) % p for t in a]


def examples():
    rows = []
    for p,d in ((5,470),(7,290),(11,108),(13,15),(17,13),(19,15),
                (23,19),(29,25),(1093,8),(3511,8)):
        vals = grid(p,d)
        a = interpolate(p,d,vals)
        top = min(p-6,d-1)
        if p >= 7:
            direction = 1 if p == 7 else 0
            if p == 7:
                assert predicted(p,0,top) is None
            result = predicted(p,direction,top)
            assert result == [a[i]//p**i % p for i in range(top+1)]
            if p <= 29:
                assert predicted(p,3*pow(4,-1,p) % p,top) is None
                assert predicted(p,7*pow(4,-1,p) % p,top) is None
        q = (pow(2,p-1,p*p)-1)//p
        if q == 0:
            assert p in (1093,3511)
            assert all(v % p**j == 0 for j,v in enumerate(a))
        hits = []
        r = 1
        while p**r-4 < len(a):
            k = p**r-4
            e = bound(p,k)
            c = a[k]//p**e % p
            assert c == ((-1)**(r+(p-1)//2)*1024*q) % p
            hits.append([r,k,e,c])
            r += 1
        rows.append(dict(p=p,precision=d,points=len(a),q_mod_p=q,
                         sha256=digest(a),tests=hits,low_through=top if p>=7 else None))
    return dict(test_columns=["r","degree","bound","scaled_coefficient_mod_p"],
                records=rows)


def exceptional():
    p,d = 1601,10
    vals = grid(p,d)
    a = interpolate(p,d,vals)
    v = predicted(p,0,2)
    u = predicted(p,1,2)
    assert v == [1587,0,306] and u == [1587,0,832]
    assert a[0] % p == v[0]
    assert a[1] % p**2 == a[2] % p**2 == 0
    assert [a[i]//p**2 % p for i in (1,2)] == [793,306]
    # Horizontal identity, L(1,0) mod p^3.
    mod = p**5
    s = sum((0,1,0,-1)[j % 4]*pow(j,-2,mod)
            for j in range(1,4*p+1) if j % p) % mod
    assert s % p**2 == 0
    horizontal = 1024*(s//p**2) % p**3
    assert (horizontal-a[0]) % p**3 == 526*p**2
    assert (u[2]-v[2]) % p == 526
    assert 526*pow(306,-1,p) % p == 211
    assert pow(-211,(p-1)//2,p) == p-1
    # Lift the zero of (ell(y)-ell(0))/(p^2 y) to p^(d-2).
    c = [x//p**2 for x in a[1:]]
    root = 0
    roots = []
    for j in range(1,d-1):
        m = p**j
        f = sum(t*pow(root,i,m) for i,t in enumerate(c)) % m
        root = (root-f*pow(306,-1,m)) % m
        assert sum(t*pow(root,i,m) for i,t in enumerate(c)) % m == 0
        roots.append(root)
    assert roots[0] == 1499
    return dict(p=p,precision=d,values=vals,coefficients=a,horizontal=horizontal,
                zeros=roots,directions=[v,u])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    print(json.dumps(dict(screen=screen(),powers=examples(),exception=exceptional()),
                     sort_keys=True,indent=2))
