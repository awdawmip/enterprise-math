"""A polynomial pinning the real root, with integer residual tests."""

if not __debug__:
    raise RuntimeError("run without -O")

K = 32
BITS = 256
T = 1 << BITS


def root(C):
    J = len(C)-1
    def evaluate(u):
        s = 0
        for j,row in enumerate(C):
            s = s*u + (row[0] << (j*BITS))
        return s

    low, high = T, 5*T//4
    assert evaluate(low) > 0 > evaluate(high)
    while high-low > 1:
        mid = (high+low)//2
        if evaluate(mid) > 0:
            low = mid
        else:
            high = mid
    co = [low]
    powtab = [[1]] + [[low**j] for j in range(1,J+1)]
    derivative = [0]+[j*powtab[j-1][0] for j in range(1,J+1)]
    slope = sum((row[0]*derivative[J-j]) << (j*BITS) for j,row in enumerate(C))
    assert slope < 0
    for k in range(1,K+1):
        powtab[0].append(0)
        for m in range(1,J+1):
            powtab[m].append(sum(x*powtab[m-1][k-i] for i,x in enumerate(co)))
        term = sum(sum(w*powtab[J-j][k-t] for t,w in enumerate(row[:k+1])) << (j*BITS)
                   for j,row in enumerate(C))
        nxt = (term+(-slope)//2)//(-slope)
        co.append(nxt)
        for m in range(1,J+1):
            powtab[m][k] += nxt * derivative[m]
    return co


def verify(C, G, co):
    J = len(C)-1
    assert J == 80 and len(co) == K+1
    # Coefficient [h^i] of G T^J times the residual, by Horner.
    residual = [0]*(K+1)
    for j,row in enumerate(C):
        residual = [sum(residual[t]*co[i-t] for t in range(i+1))
                    + ((row[i] if i < len(row) else 0) << (j*BITS))
                    for i in range(K+1)]
    assert max(map(abs,residual))*10**75 <= G*T**J

    def norm(v,q):
        return sum(abs(x)*q**(len(v)-i-1) for i,x in enumerate(v))
    assert 5*norm(co,16) < 7*T*16**K
    total = sum(norm(row,16)*16**(2*J+6-len(row)) for row in C)
    assert total < 9*G*16**(2*J+5)
    assert 9*7**J < 10**13*5**J
    assert norm(co[1:],600) < (co[0]-T)*600**K
    assert 4*norm(co,600) < 5*T*600**K
    assert 10**(46+66)*5**(J+1) < 128**(J+1)
    assert 5000*10**(13+12)*16**(K+1) < 600**(K-6)
    assert 5000*10**12*500000**7 < 10**65
    return dict(alpha0_numerator=co[0], degree=K, denominator=T)


def point(co,d,scale):
    num = 0
    for v in co:
        num = num*d+v
    return num*scale, T*d**(K-2)


def grid(co,scale):
    from hashlib import sha256
    best,at = 10**12,0
    digest = sha256()
    for d in range(600,500001):
        a,b = point(co,d,scale(d))
        n,r = divmod(a,b)
        units = min(r,b-r)*10**12//b
        assert units > 2
        if units < best:
            best,at = units,d
        digest.update((str(n)+"\n").encode())
    return dict(count=500001-600,min_floor_scaled_1e12=best,first_at=at,
                sha256_decimal_lines=digest.hexdigest())
