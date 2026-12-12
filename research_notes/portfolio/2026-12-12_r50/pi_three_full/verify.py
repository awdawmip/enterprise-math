"""Gourevitch at p=3, two variables. Python 3.10+, standard library."""
from fractions import Fraction as Q
from hashlib import sha256
from math import comb, factorial, prod
import json


def strip(n):
    assert n
    e = 0
    while n % 3 == 0:
        n //= 3
        e += 1
    return n, e


def modq(x, mod):
    return x.numerator * pow(x.denominator, -1, mod) % mod


def digest(rows):
    return sha256(json.dumps(rows, separators=(',', ':')).encode()).hexdigest()


def weight(x, y):
    return 168*y**3 + 76*y**2 + 14*y + 1 - 16*x*x*(6*y+1)


def sample_grid(n, mod):
    # Integers x,y from 0 to n-1. Remove the two classes of multiples
    # before evaluating any quotient. All remaining denominators are units.
    half = pow(2, -1, mod)
    z = pow(64, -1, mod)

    def a(x, y):
        u = (y + half) % mod
        return u**3 * (u*u-4*x*x)**2 % mod

    def b(x, y):
        return y**3 * (y*y-x*x)**2 % mod

    out = []
    for x in range(n):
        X = 3*x
        phi = 1
        row = []
        for y in range(n):
            Y = 3*y
            c = a(X, Y)
            d = b(X, Y+2)
            inv = pow(b(X, Y+1)*d, -1, mod)
            t = weight(X, Y) + z*c*inv*(
                d*weight(X, Y+1) + z*a(X, Y+1)*weight(X, Y+2))
            v = phi*pow(z, Y, mod)*t + 27*pow(z, y, mod)*weight(x, y)
            row.append(v % mod)
            phi = phi*c*a(X, Y+2)*inv % mod
        out.append(row)
    return out


def interpolate(seq, mod, small, shift):
    # Input samples at j+shift. Newton interpolation, ordinary output.
    out = [0]*len(seq)
    basis = [1]
    for j in range(len(out)):
        a, e = strip(factorial(j))
        q, r = divmod(seq[0], 3**e)
        assert r == 0 and mod % (3**e*small) == 0
        c = q*pow(a, -1, small) % small
        for k, u in enumerate(basis):
            out[k] = (out[k]+u*c) % small
        t = (shift+j) % small
        basis = [((basis[k-1] if k else 0) -
                  (basis[k]*t if k < len(basis) else 0)) % small
                 for k in range(len(basis)+1)]
        seq = [(b-a) % mod for a, b in zip(seq, seq[1:])]
    return out


def interpolant(n, small, guard):
    mid = small*3**guard
    big = mid*3**guard
    grid = sample_grid(n, big)
    rows = [interpolate(v, big, mid, pow(4, -1, mid)) for v in grid]
    return [interpolate(list(row), mid, small, 0) for row in zip(*rows)]


def d_coeff(n, k, d, mod):
    # [x^d t^k] D^o(s^(n-6)), divided by 3 if parity switches.
    assert d in (0, 2, 4)
    a = pow(4, -1, mod)
    b = pow(2, -1, mod)
    j = n-6
    r = 7-d
    c1 = (1, -8, 16)[d//2]
    c2 = (1, -2, 1)[d//2]
    if k > r+j:
        return 0
    v = c1-(-1)**(r+j-k)*c2
    if (n-k) % 2:
        assert v % 3 == 0
        v //= 3
    return v*sum(comb(r,i)*comb(j,k-i)*pow(a,r-i,mod)*pow(b,j-k+i,mod)
                 for i in range(max(0,k-j),min(r,k)+1)) % mod


def levels(n):
    loss = [0]*n
    e = [strip(2*i-5)[1] if i >= 6 else 0 for i in range(n)]
    for i in reversed(range(n)):
        loss[i] = e[i]+max([0]+[loss[j]-(j-i) % 2
                               for j in range(max(6,i+1),n)])
    return loss, e


def divide(n=108, prec=14):
    loss, e = levels(n)
    guard = strip(factorial(n-1))[1]
    mod = 3**(prec+max(loss))
    p = interpolant(n, mod, guard)
    for i in range(n):
        scale = 3**(loss[i]-e[i])
        p[i] = [v*scale % mod for v in p[i]]
    out = []
    for j in reversed(range(6, n)):
        a, u = strip(2*j-5)
        assert u == e[j]
        assert d_coeff(j,j,0,mod) == (2*j-5)*pow(2,-1,mod) % mod
        assert d_coeff(j,j,2,mod) == d_coeff(j,j,4,mod) == 0
        inv = 2*pow(a,-1,mod) % mod
        cur = [v*inv % mod for v in p[j]]
        for i, v in enumerate(cur):
            c, r = divmod(v, 3**loss[j])
            assert r == 0
            if c % 3**prec:
                out.append([i,j-6,c % 3**prec])
        for k in range(j):
            exponent = loss[k]-e[k]-loss[j]+(j-k) % 2
            assert exponent >= 0
            for d in (0,2,4):
                a = d_coeff(j,k,d,mod)*3**exponent % mod
                if not a:
                    continue
                while len(p[k]) < len(cur)+d:
                    p[k].append(0)
                for i,v in enumerate(cur):
                    p[k][i+d] = (p[k][i+d]-v*a) % mod
    for k in range(6):
        assert all(v % 3**(prec+loss[k]) == 0 for v in p[k])
    assert all(i % 2 == 0 and c % 3**8 == 0 for i,j,c in out)
    low = {(i,j): c//3**8 % 9 for i,j,c in out if c % 3**10}
    # H/3^8 = (s+3/4)(4+6 x^2) mod 9
    assert low == {(0,0): 3, (0,1): 4, (2,1): 6}
    for i in {v[0] for v in out}:
        assert sum(c*pow(-3*pow(4,-1,3**prec),j,3**prec)
                   for k,j,c in out if k == i) % 3**prec == 0
    return dict(size=n,precision=prec,guard_per_axis=guard,
                loss=max(loss),columns=["x","s","coefficient"],H=sorted(out))


def eval_h(result, x, y):
    mod = 3**result["precision"]
    a = modq(x, mod)
    b = modq(y-Q(1,4), mod)
    return sum(c*pow(a,i,mod)*pow(b,j,mod) for i,j,c in result["H"]) % mod


def unit_factorial(n):
    return prod(j for j in range(1,n+1) if j % 3)


def g_value(x):
    # Integer and positive half-integer inputs. This does not call sample_grid.
    if x < 0:
        return 1/g_value(-x)
    d = unit_factorial
    if x.denominator == 1:
        n = int(x)
        return Q(d(6*n)*d(3*n)**4*d(9*n)**2*2**(40*n), d(18*n)**2)
    k = int(x-Q(1,2))
    return -Q(d(6*k+2)**5, d(3*k+1)**4*d(9*k+4)**2)


def rising(a, n):
    return prod((a+j for j in range(n)), start=Q(1))


def exact_b(x, n):
    # Evaluate b_n(x,x) from all the original rising factorials.
    a = Q(1,2)
    return (rising(a-x,n)**2*rising(a+x,n)**3*rising(a+3*x,n)**2 /
            (64**n*factorial(n)**2*rising(1+x,n)**3*rising(1+2*x,n)**2))


def original(result):
    rows = []
    zeros = 0
    for a in range(21):
        x = Q(a,2)
        G = g_value(x)
        assert modq(G, 3) == 1
        vals = {}
        for t in (x,3*x):
            w = Q(0)
            for j in range(37):
                b = exact_b(t,j)
                vals[t,j] = w,b
                w += b*weight(t,t+j)
        for m in range(1,13):
            y = m+x
            w,b = vals[x,m]
            u,c = vals[3*x,3*m]
            delta = u+27*G*w
            if a % 2 and x < m:
                assert delta == b == c == 0
                zeros += 1
                continue
            B = y**3*(y*y-x*x)**2
            zy = Q(-1,8)**(2*m+a)
            h = zy*delta/(G*b*B)
            l = delta/(3**7*c*B)
            r = l/(3*(y+Q(1,2)))
            assert modq(h,3**result["precision"]) == eval_h(result,x,y)
            assert modq(r,9) == modq(4-3*(x*x+y),9)
            rows.append([a,m,modq(h,3**14),modq(r,9)])
    return dict(nonzero=len(rows),zero=zeros,sha256=digest(rows),
                columns=["2x","M","H","U_mod9"],samples=rows[:3]+rows[-3:])


def order(x):
    return strip(x.numerator)[1]-strip(x.denominator)[1]


def predicted(x,m):
    ans = 8-2*order(factorial(m-1))+2*((m+1)//3)
    for r in range(m):
        a = Q(2*r+1,2)
        ans += 2*order(x-a)
        ans += (3+2*(3*r+1 < m)-2*(2*r+1 < m))*order(x+a)
    ans += order(x+m+Q(1,2))
    for i in range(1,m):
        ans -= (3+2*(2*i < m))*order(x+i)
    return ans


def negative_parameters():
    # x=-M where B*b_M must be cancelled, and x=-M-1/2 where
    # the exact simple zero occurs. None of the summands has a pole.
    def w(t,n):
        return sum(exact_b(t,j)*weight(t,t+j) for j in range(n))

    out = []
    for m in range(1,13):
        x = -Q(m)
        t = w(3*x,3*m)+27*g_value(x)*w(x,m)
        assert t and order(t) == predicted(x,m)
        out.append(order(t))
        x -= Q(1,2)
        assert w(3*x,3*m)+27*g_value(x)*w(x,m) == 0
    return dict(order_at_minus_M=out,exact_zeros=len(out))


def chi4(j):
    return (0,1,0,-1)[j % 4]


def mean(s, k=-3):
    n = 3**s
    mod = n*n
    a = sum(chi4(j)*pow(j,k,mod) for j in range(1,4*n+1) if j % 3)
    assert a % n == 0
    return a//n*pow(4,-1,n) % n


def axis(result):
    prec = result["precision"]-7
    mod = 3**prec
    c = eval_h(result,0,0)
    assert c % 3**7 == 0
    c //= 3**7
    i = mean(prec)
    assert (c+16384*i) % mod == 0 and i % 27 == 12
    coeffs = {}
    for a,j,t in result["H"]:
        coeffs[a] = (coeffs.get(a,0)+t*pow(-4,-j,3**(prec+7))) % 3**(prec+7)
    for j in range(4):
        v = -16384*144**j*mean(prec,-3-2*j) % mod
        assert coeffs.get(2*j,0) == 3**7*v
    assert max(coeffs) <= 6
    rows = []
    for m in range(1,82):
        n = 3*m
        v = strip(m)[1]
        s = sum(Q(chi4(j),j*j) for j in range(1,4*n+1) if j % 3)
        l = modq(1024*s/(n*n),mod)
        h = eval_h(result,m,0)
        assert l*3**7 == h
        assert l % 27 == modq(3*Q(4-3*m*m,2),27)
        assert (l-c) % 3**min(prec,2+2*v) == 0
        if 2+2*v < prec:
            assert strip(l-c)[1] == 2+2*v
        rows.append([m,l])
    return dict(precision=prec,I=i,L00=c,count=len(rows),sha256=digest(rows),
                columns=["m","L_m_0"],samples=rows[:4]+rows[-2:])


def moments():
    prec = 5
    mod = 3**prec
    vals = []
    for k in range(-25,26,2):
        a,v = strip(k)
        b = mean(prec+v,k)
        assert strip(b)[1] == v
        j = b//3**v * pow(a,-1,mod) % mod
        assert (j+1-3*(k-1)) % 9 == 0
        for t,c in vals:
            assert 2+strip(k-t)[1] <= prec
            assert (j-c-3*(k-t)) % (9*3**strip(k-t)[1]) == 0
        vals.append([k,j])
    return dict(precision=prec,columns=["k","I_k_div_k"],values=vals)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    cert = divide()
    data = dict(certificate=cert,original=original(cert),axis=axis(cert),
                endpoints=negative_parameters(),moments=moments())
    print(json.dumps(data,sort_keys=True,indent=2))
