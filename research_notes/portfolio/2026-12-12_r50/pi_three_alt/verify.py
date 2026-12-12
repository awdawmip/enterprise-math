"""Rank-seven p=3. Deterministic finite witnesses, using only Python 3.10+."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import comb, gcd, lcm
import json
import sys


def strip(n):
    assert n
    e = 0
    while n % 3 == 0:
        n //= 3
        e += 1
    return n,e


def modq(x,m):
    return x.numerator*pow(x.denominator,-1,m) % m


def digest(data):
    return sha256(json.dumps(data,separators=(',',':')).encode()).hexdigest()


def kernel_row(r):
    # b^o_n(x_m) uses base one. Take m=3r+1 and indices 3j only.
    m = 3*r+1
    a = 2*m+1
    b = [Q(1)]
    for j in range(m):
        top = (2*j+1-a)**2*(2*j+1+a)**3*(2*j+1+3*a)**2
        bot = 16*(j+1)**2*(2*j+2+a)**3*(j+1+a)**2
        b.append(b[-1]*top/bot)
    b = b[::3]
    assert len(b) == r+1
    d = lcm(*(x.denominator for x in b))
    ints = [int(x*d) for x in b]
    h = gcd(*ints)
    primitive = [x//h for x in ints]
    moments = [sum(w*j**k for j,w in enumerate(primitive)) for k in range(12)]
    return [3**max(0,k-6)*(2*r+1)**(k-j)*moments[j]
            for k in range(12) for j in range(k+1)]


def inverse(mat):
    # Used to *find* a small modular witness, not in the proof check.
    n = len(mat)
    rows = [[Q(x) for x in row]+[Q(i == j) for j in range(n)]
            for i,row in enumerate(mat)]
    for j in range(n):
        i = next(i for i in range(j,n) if rows[i][j])
        rows[j],rows[i] = rows[i],rows[j]
        c = rows[j][j]
        rows[j] = [x/c for x in rows[j]]
        for i in range(n):
            if i != j:
                c = rows[i][j]
                rows[i] = [x-c*y for x,y in zip(rows[i],rows[j])]
    return [row[n:] for row in rows]


def kernel_witness():
    order = list(range(23))+[24,25]
    a = [kernel_row(r) for r in range(25)]
    u = inverse([[row[j] % 3**7 for j in order] for row in a])
    b = [[modq(3**6*x,3**7) for x in row] for row in u[:21]]
    check_kernel(a,b)
    return b


def check_kernel(a,b):
    assert len(a) == 25 and all(len(row)==78 for row in a)
    assert len(b) == 21 and all(len(row)==25 for row in b)
    for i,row in enumerate(b):
        for j,col in enumerate(zip(*a)):
            t = sum(x*y for x,y in zip(row,col))
            if j < 21:
                assert t % 3**7 == 3**6*(i == j)
            else:
                assert t % 3**6 == 0


def beta(n):
    return sum(strip(2*j+7)[1] for j in range(n-6,-1,-2))


def coeffs(m,mod):
    # c_j=(binom(2j,j)/4^j)^7 as a p-unit and a separate valuation.
    out = []
    u,v = 1,0
    for j in range(3*m):
        out.append((u,v))
        a,i = strip(2*j+1)
        b,h = strip(2*j+2)
        u = u*pow(a*pow(b,-1,mod),7,mod) % mod
        v += 7*(i-h)
    return out


def samples(m,mod):
    # Rows 0..5 interpolate T[(Y+1/4)^k], row 6 interpolates g^o.
    data = coeffs(m,mod)
    shift,z = pow(4,-1,mod),pow(64,-1,mod)
    def w(j):
        return pow(z,j,mod)*(168*j**3+76*j*j+14*j+1) % mod

    vals = [[] for _ in range(7)]
    for s in range(m):
        x = [0]*6+[27*w(s)]
        a,v = data[s]
        for i in range(3):
            j = 3*s+i
            b,h = data[j]
            assert h >= v
            t = b*pow(a,-1,mod)*pow(3,h-v,mod) % mod
            for k in range(6):
                x[k] += t*pow(j+shift,k,mod)
            x[6] += t*w(j)
        for row,y in zip(vals,x):
            row.append(y % mod)
    return vals


def interpolate(vals,mod,small):
    # Newton basis in t=Y+1/4. Input precision includes v_3((m-1)!).
    out = [0]*len(vals)
    basis = [1]
    shift = pow(4,-1,small)
    factorial = 1
    for j in range(len(out)):
        if j:
            factorial *= j
        a,e = strip(factorial)
        q,r = divmod(vals[0],3**e)
        assert r == 0 and mod % (small*3**e) == 0
        u = q*pow(a,-1,small) % small
        for k,b in enumerate(basis):
            out[k] = (out[k]+u*b) % small
        basis = [((basis[k-1] if k else 0)
                  -(basis[k]*(j+shift) if k<len(basis) else 0)) % small
                 for k in range(len(basis)+1)]
        vals = [(y-x) % mod for x,y in zip(vals,vals[1:])]
    return out


def divisor_rows(m,mod):
    # D_0[(Y-1/4)^j]=(t+1/4)^7(t+1/2)^j-(t-1/4)^7(t-1/2)^j.
    a,b = pow(4,-1,mod),pow(2,-1,mod)
    first = [comb(7,i)*pow(a,7-i,mod) % mod for i in range(8)]
    rows = {}
    for n in range(6,m):
        j = n-6
        second = [comb(j,i)*pow(b,j-i,mod) % mod for i in range(j+1)]
        c = [0]*(n+1)
        for k in range(n,-1,-2):
            c[k] = 2*sum(first[r]*second[k-r] for r in range(8)
                         if 0 <= k-r <= j) % mod
        assert c[n] == (2*j+7)*b % mod
        rows[n] = c
    return rows


def divide(poly,rows,mod,prec,check_quotient):
    # Keep each parity subproblem scaled by 3^loss. This avoids any
    # claim that intermediate divisions are integral.
    out = [0]*(len(poly)-6)
    for parity in (0,1):
        loss = 0
        for n in reversed(range(6+parity,len(poly),2)):
            a,e = strip(2*n-5)
            loss += e
            assert mod % 3**(prec+loss) == 0
            c = 2*poly[n]*pow(a,-1,mod) % mod
            if check_quotient:
                q,r = divmod(c,3**loss)
                assert r == 0
                out[n-6] = q % 3**prec
            for k in range(n-2,-1,-2):
                poly[k] = (3**e*poly[k]-c*rows[n][k]) % mod
        for k in range(parity,6,2):
            q,r = divmod(poly[k],3**loss)
            assert r == 0
            poly[k] = q % 3**prec
    return poly[:6],out


def determinant(mat):
    if len(mat) == 1:
        return mat[0][0]
    return sum((-1)**j*x*determinant([u[:j]+u[j+1:] for u in mat[1:]])
               for j,x in enumerate(mat[0]))


def project():
    m,prec = 128,24
    loss = max(beta(n) for n in range(m))
    small = 3**(prec+loss)
    guard = sum(strip(j)[1] for j in range(1,m))
    mod = small*3**guard
    rows = divisor_rows(m,small)
    columns = []
    for k,values in enumerate(samples(m,mod)):
        poly = interpolate(values,mod,small)
        rem,quot = divide(poly,rows,small,prec,k == 6)
        if k < 6:
            columns.append(rem)
        else:
            assert rem == [0]*6
    matrix = [list(r) for r in zip(*columns)]
    char = [1]
    for k in range(1,7):
        val = sum(determinant([[matrix[i][j] for i in ix] for j in ix])
                  for ix in combinations(range(6),k))
        char.append((-1)**k*val % 3**prec)
    expected = [1,0,-651,0,474579,0,-3**18]
    assert char == [t % 3**prec for t in expected]
    assert all(x % 3**8 == 0 for x in quot)
    assert [x//3**8 % 3 for x in quot] == [0,1]+[0]*(m-8)
    root = 1
    def eval_h(x):
        t = (x-pow(4,-1,3**prec)) % 3**prec
        return sum(c*pow(t,j,3**prec) for j,c in enumerate(quot)) % 3**prec
    for r in range(1,prec-8):
        candidates = [root+i*3**r for i in range(3)]
        hits = [x for x in candidates if eval_h(x) % 3**(r+9) == 0]
        assert len(hits) == 1
        root = hits[0]
    return dict(size=m,precision=prec,loss=loss,guard=guard,
                matrix=matrix,char_lift=expected,quotient_nonzero=[[j,c] for j,c in enumerate(quot) if c],
                root_modulus=3**(prec-8),root=root,constant_h=eval_h(0))


def test_original(projection):
    # Test the predicted order and all 24 digits of h, independently of
    # the interpolation data. The modulus also covers the 7-fold carries.
    exponents = range(1,11)
    cases = sorted(set(range(1,101)) |
                   {3**k for k in exponents} |
                   {(3**k-1)//2 for k in exponents} |
                   {3**k-1 for k in exponents})
    endpoints = set(cases) | {3*j for j in cases}
    high = 0
    while 3**(high+1) <= 6*max(cases)+1:
        high += 1
    prec = projection["precision"]
    mod = 3**(prec+15*high)
    hmod = 3**prec
    u,v,total = 1,0,0
    records = {}
    for j in range(3*max(cases)+1):
        if j in endpoints:
            records[j] = total,u,v
        a,i = strip(2*j+1)
        b,k = strip(j+1)
        total = (total+(168*j**3+76*j*j+14*j+1)*u*3**v) % mod
        u = u*pow(a*pow(b,-1,mod),7,mod)*pow(8192,-1,mod) % mod
        v += 7*(i-k)
        assert v >= 0
    out = []
    for m in cases:
        s,u,v = records[m]
        delta = (records[3*m][0]+27*s) % mod
        t,k = strip(m)
        _,ell = strip(2*m+1)
        order = 8+7*k+v+ell
        assert delta != 0 and strip(delta)[1] == order
        assert v == records[3*m][2]
        divided,r = divmod(delta,3**(7*k+v))
        assert r == 0
        got = divided*pow(t**7*u*pow(64,m,hmod),-1,hmod) % hmod
        x = (m-pow(4,-1,hmod)) % hmod
        want = sum(c*pow(x,j,hmod) for j,c in projection["quotient_nonzero"]) % hmod
        assert got == want
        if m <= 100:
            term = lambda j: comb(2*j,j)**7*pow(2,-20*j,mod) % mod
            assert sum((168*j**3+76*j*j+14*j+1)*term(j)*(1+27*(j<m))
                       for j in range(3*m)) % mod == delta
            assert v == 7*strip(comb(2*m,m))[1]
        out.append([m,k,v,ell,order,got])
    return dict(count=len(out),columns=["M","v_M","v_c","v_2M_plus_1","order","h_M"],
                sha256=digest(out),samples=out[:6]+out[-6:])


def main():
    b = kernel_witness()
    if sys.argv[1:] == ["--witness"]:
        print("[")
        for i,row in enumerate(b):
            print("  "+json.dumps(row)+("," if i+1<len(b) else ""))
        print("]")
        return
    if sys.argv[1:]:
        raise ValueError("use no arguments or --witness")
    z = project()
    assert 2*z["root"]+1 == z["root_modulus"]
    result = dict(witness_sha256=digest(b),projection=z,original=test_original(z))
    print(json.dumps(result,sort_keys=True,indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    main()
