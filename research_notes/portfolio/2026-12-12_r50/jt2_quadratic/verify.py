"""JT2 positive branch. Python 3.10+; exact integer and two-coordinate arithmetic."""
import json
from math import comb
from hashlib import sha256


def pair_mul(x, y, mod):
    a, b = x
    c, d = y
    return ((a*c + b*d*((mod+1)//2)) % mod, (a*d + b*c) % mod)


def pair_scale(x, k, mod):
    return (x[0]*k % mod, x[1]*k % mod)


def pair_add(x, y, mod):
    return ((x[0]+y[0]) % mod, (x[1]+y[1]) % mod)


def divide(z, q, mod):
    assert z % q == 0
    return (z//q) % mod


def pair_div(z, q, mod):
    return tuple(divide(a, q, mod) for a in z)


class Term:
    def __init__(self, p, mod, initial=1):
        self.p = p
        self.mod = mod
        self.unit = 1
        self.v = 0
        self.step(initial, 1)

    def step(self, top, bot):
        p, m = self.p, self.mod
        assert top and bot
        while top % p == 0:
            self.v += 1
            top //= p
        while bot % p == 0:
            self.v -= 1
            bot //= p
        assert self.v >= 0
        self.unit = self.unit * top * pow(bot, -1, m) % m

    def value(self, divisor=1):
        p, m = self.p, self.mod
        d = self.v
        while divisor % p == 0:
            d -= 1
            divisor //= p
        assert d >= 0
        return self.unit * pow(p, d, m) * pow(divisor, -1, m) % m


def legendre(n, p, mod):
    # Rodrigues coefficients, from the constant term upward. Return P, P'/t.
    assert n % 2 == 0
    term = Term(p, mod, (-1)**(n//2)*comb(n, n//2))
    term.step(1, pow(2, n, mod))
    val, deriv = 0, 0
    for i in range(n//2, -1, -1):
        q = term.value()
        val = (val + q) % mod
        deriv = (deriv + 2*(n-2*i)*q) % mod
        if i:
            term.step(-i*(2*n-2*i+1), (n-2*i+2)*(n-2*i+1))
    return val, deriv


def primitive(n, p, mod):
    c = Term(p, mod)
    d = Term(p, mod)
    running = total = 0
    for k in range(n+1):
        if k:
            c.step(-(n-k+1)*(n+k), k*k)
            d.step(2*k-1, 4*k)
        running = (running+d.value()) % mod
        total = (total+c.value(2*k+1)*running) % mod
    return total


def originals(N, p, mod):
    c = Term(p, mod)
    d = Term(p, mod)
    w = Term(p, mod)
    xt = (pow(2, -1, mod), -pow(2, -1, mod))
    y = (1, 0)
    b = moment = (0, 0)
    g = h = W = 0
    for j in range(N):
        u = c.value()
        b = pair_add(b, pair_scale(y, u, mod), mod)
        moment = pair_add(moment, pair_scale(y, j*u, mod), mod)
        v = d.value()
        g = (g+v) % mod
        h = (h+(12*j+1)*v) % mod
        W = (W+(6*j+1)*w.value()) % mod
        if j+1 == N:
            break
        c.step((3*j+1)*(3*j+2), 9*(j+1)**2)
        d.step((6*j+1)*(3*j+1), 36*(j+1)**2)
        w.step((2*j+1)*(3*j+1)*(3*j+2), 36*(j+1)**3)
        y = pair_mul(y, xt, mod)
    HB = pair_add(b, pair_mul((6, 12), moment, mod), mod)
    return b, HB, g, h, W


def checked_row(p, a):
    N = p**a
    n = (N-1)//3
    mod, small = p**(a+4), p*p
    left, ld = legendre(n, p, mod)
    right, rd = legendre(2*n, p, mod)
    I = primitive(n, p, small)
    b, H, g, h, W = originals(N, p, mod)
    lo, hi = p**(a//2), p**((a+1)//2)
    assert all(x % hi == 0 for x in (left, right, g, *b))
    assert all(x % lo == 0 for x in (ld, rd, h, *H))
    U = pair_div(pair_scale(b, 3*ld, mod), N, small)
    V = divide((right+2*left)*ld, N, small)
    F = divide(9*left*ld, N, small)
    tail = divide(g*h-W, N*p, small)
    assert (divide(W, N, small) == 1 and g//hi % p and h//lo % p)
    assert U[1] % p == 0 and U[0] % p == V % p
    if a % 2:
        assert U[0] % p == p-1 and F % p == (3+2*I) % p
    else:
        assert U == (V, 0) and F % p == (6-2*I) % p
        assert V % p == (2-2*I*pow(3, -1, p)) % p
        assert (rd+2*ld) % (lo*p) == 0
    return dict(p=p, a=a, U=U, V=V, F=F, primitive=I,
                tail=tail, B_times_H=pair_div(pair_mul(b, H, mod), N, p**3),
                g_times_h=divide(g*h, N, p**3))


def check_layers():
    runs = [(13, 4), (19, 3), (37, 2), (43, 2), (61, 2), (67, 2),
            (109, 2), (139, 2), (373, 1), (1171, 1)]
    rows = []
    for p, height in runs:
        assert p % 24 in (13, 19)
        local = []
        for a in range(1, height+1):
            row = checked_row(p, a)
            if a > 1:
                prev = local[-1]
                assert (row["primitive"] + prev["primitive"]) % p == 0
                assert row["tail"] == prev["tail"]
                assert row["g_times_h"] == prev["g_times_h"]
                u, v = prev["B_times_H"]
                assert row["B_times_H"] == (u, -v % (p**3))
            if a > 2:
                assert all(row[name] == local[-2][name] for name in ("U", "V", "F"))
            local.append(row)
        if p in (13, 1171):
            assert local[0]["tail"] == {13:104, 1171:571448}[p]
        rows.extend(local)
    return rows


def polynomials(p, a):
    n = (p**a-1)//3
    mod = p**(a+1)
    inv = pow(2, -n, mod)
    leg = [0]*(n+1)
    # Coefficients in the original T variable, before evaluation.
    for j in range(n//2+1):
        leg[n-2*j] = (-1)**j*comb(n,j)*comb(2*n-2*j,n)*inv % mod
    sq = [0]*(2*n+1)
    for j in range(0,n+1,2):
        for k in range(0,n+1,2):
            sq[j+k] += leg[j]*leg[k]
    sq = [q % mod for q in sq]
    anti = [0]*(2*n+2)
    for j, q in enumerate(sq):
        r = j+1
        while r % p == 0:
            r //= p
            q = divide(q, p, mod)
        anti[j+1] = q*pow(r, -1, p*p) % (p*p)
    check = sum(c*pow(2, -(j//2), p*p) for j,c in enumerate(anti)) % (p*p)
    assert check == primitive(n, p, p*p)
    return [x % p for x in sq], [x % p for x in anti]


def polynomial_check():
    results = []
    for p, top in [(7, 3), (13, 3), (19, 2), (31, 2), (37, 2), (43, 2)]:
        sq, prev = polynomials(p, 1)
        first = list(prev)
        for a in range(2,top+1):
            now_sq, now = polynomials(p, a)
            rhs = [0]*(p*len(prev)+p+1)
            for j,v in enumerate(prev):
                rhs[p*j] += v
            for j,u in enumerate(sq):
                rhs[p*j+p] -= 3*u
                for k,v in enumerate(first):
                    rhs[p*j+k] += u*v
            assert [x % p for x in rhs] == now + [0]*(len(rhs)-len(now))
            assert now[p] == (-2*sq[0]) % p and now[p]
            results.append(dict(p=p, a=a, checked=len(rhs), degree_p=now[p],
                hash=sha256(bytes(now)).hexdigest()))
            sq, prev = now_sq, now
    return results


def quotient_matrix(p, s, u):
    # s=0 is A, s=+1,-1 are C_t and C_{-t}. The matrix is reduced mod p^4.
    mod = p**4
    zero, one = (0, 0), (1, 0)

    def add(a,b):
        return pair_add(a,b,mod)

    def mul(a,b):
        return pair_mul(a,b,mod)

    def scale(a,k):
        return pair_scale(a,k,mod)

    def sub(a,b):
        return add(a,scale(b,-1))

    def inv(a):
        x,y = a
        return scale((x,-y),pow(x*x-y*y*pow(2,-1,mod),-1,mod))

    def power(a,k):
        r = one
        while k:
            if k % 2:
                r = mul(a,r)
            k //= 2
            a = mul(a,a)
        return r

    shift = u if not s else 2*u
    alpha = pow(6 if not s else 3,-1,mod)
    beta = (1 if not s else 2)*pow(3,-1,mod)
    x = scale((1,-s),pow(2,-1,mod))
    xp = scale((1,s),pow(2,-1,mod))
    vf = (12,0) if not s else (6,12*s)
    vp = (12,0) if not s else (6,-12*s)
    ratio = mul(power(x,p),inv(xp))
    assert ratio[0] % p == 1 and ratio[1] % p == 0
    phi = one
    values = [[],[]]
    for y in range(4):
        f = q = zero
        term = one
        units = 1
        for i in range(p):
            k = p*y+i
            f = add(f,term)
            q = add(q,mul(add(one,scale(vf,k)),term))
            a, b, d = alpha + p*shift+k, beta-p*shift+k, 1+k
            if i < p-1:
                term = scale(mul(term,x),a*b*pow(d,-2,mod))
            if a % p:
                units = units*a % mod
            if b % p:
                units = units*b % mod
            if d % p:
                units = units*pow(d,-2,mod) % mod
        values[0].append(mul(f,phi))
        values[1].append(mul(q,phi))
        phi = scale(mul(phi,ratio),units)
    rows = []
    lead = sub(xp,one)
    a0 = scale(xp, (alpha+shift)*(beta-shift))
    a1 = scale(xp, alpha+beta)
    diff0 = [a0, a1, lead]
    diff1 = [a0, add(a0,a1), add(a1,xp), lead]
    for v in values:
        d1 = [sub(b,a) for a,b in zip(v,v[1:])]
        d2 = [sub(b,a) for a,b in zip(d1,d1[1:])]
        y3 = scale(sub(d2[1],d2[0]),pow(6,-1,mod))
        y2 = sub(scale(d2[0],pow(2,-1,mod)),scale(y3,3))
        y1 = sub(d1[0],add(y2,y3))
        poly = [v[0],y1,y2,y3]
        for diff in (diff1,diff0):
            r = mul(poly[-1],inv(lead))
            poly = [sub(a,mul(b,r)) for a,b in zip(poly,diff)]
            assert poly.pop() == zero
        col1 = mul(poly[1],inv(vp))
        col0 = sub(poly[0],col1)
        assert not col0[1] and not col1[1]
        rows.append([col0[0],col1[0]])
    return rows


def matrix_check():
    out = []
    for p in (13,19,37,43,1171):
        base = quotient_matrix(p,0,0)
        assert base[0][0] == base[1][1] == 0
        assert base[0][1] * base[1][0] % p**4 == p
        assert base[0][1] % p == 0
        for u in (0,1,-1,2,p):
            mat = quotient_matrix(p,0,u)
            for i in range(2):
                for j in range(2):
                    assert (mat[i][j]-base[i][j]) % p**(1+j+(u == p)) == 0
            assert quotient_matrix(p,1,u) == quotient_matrix(p,-1,u) == mat
            out.append(dict(p=p,X=u,rows=mat))
    return out


if __name__ == "__main__":
    data = dict(matrices=matrix_check(),polynomials=polynomial_check(),
                layers=check_layers())
    print(json.dumps(data,sort_keys=True,indent=2))
