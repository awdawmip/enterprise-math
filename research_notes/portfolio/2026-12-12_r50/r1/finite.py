"""Exact integer checks for the small degrees and integer brackets."""
from math import prod


def cleared(q, d):
    u, m = q+d, 2*q+d

    def scaled(n):
        a = [prod(range(n+3, n+d+3))]
        for i in range(d):
            z, r = divmod(a[-1]*(n-i), n+i+3)
            assert r == 0
            a.append(z)
        return a

    U, M = scaled(u), scaled(m)
    V = Q = A = 0
    for k in range(d+1):
        l = d-k
        a = (k+1)*(l+1)*U[k]*M[l]
        b = (k+1)*l*U[k]*M[l-1] if l else 0
        V += a
        Q += b
        A += (u-k)*(u+k+2)*(a+b)
    J, L = 2*u*(2*u+1), 4*m+2
    Wn = L*A + u*U[d]*M[0]*q*(2*d+3)*(m+2)
    Qn = J*L*Q
    Zn = L*(q*A + J*(V+Q))
    return 3*q*(4*q+3*d+1)**2*Wn*Qn - 32*(3*q+d+1)*Zn**2


def small():
    brackets = []
    for d in range(1, 81):
        left = max(64, (d*d+3)//4)
        vals = [cleared(left+i, d) for i in range(4*d+10)]
        diff = []
        while vals:
            diff.append(vals[0])
            vals = [b-a for a, b in zip(vals, vals[1:])]
        assert diff[-1] < 0 and diff[0] != 0
        if diff[0] < 0:
            assert all(x <= 0 for x in diff)
            continue
        j = next(i for i, x in enumerate(diff) if x < 0)
        assert all(x <= 0 for x in diff[j:])
        right = left+1
        while cleared(right, d) > 0:
            right *= 2
        while right > left+1:
            mid = (left+right)//2
            if cleared(mid, d) > 0:
                left = mid
            else:
                right = mid
        assert cleared(left, d) > 0 > cleared(right, d)
        brackets.append((d, left))
    return brackets


def signed(q, d):
    # Products are rounded down at scale T. The total prefix loss at
    # index k is at most k, and the loss in each product is at most d*T.
    T = 1 << 80
    u, m = q+d, 2*q+d
    M = [T]
    for i in range(d):
        M.append(M[-1]*(m-i)//(m+i+3))
    U = T
    V = Q = A = 0
    for k in range(d+1):
        l = d-k
        a = (k+1)*(l+1)*U*M[l]
        b = (k+1)*l*U*M[l-1] if l else 0
        V += a
        Q += b
        A += (u-k)*(u+k+2)*(a+b)
        if l:
            U = U*(u-k)//(u+k+3)
    A //= 2*u*(2*u+1)
    Vloss = d*T*(d+1)*(d+2)*(d+3)//6
    Qloss = d*T*d*(d+1)*(d+2)//6
    Aloss = Vloss + Qloss + 1
    num, den = q*(2*d+3)*(m+2), 2*(2*u+1)*(4*m+2)
    E = T*U*num//den
    Ehi = (T*(U+d)*num + den-1)//den
    Z = q*A+Q+V
    Zhi = Z + q*Aloss + Qloss + Vloss
    left, right = 3*q*(4*q+3*d+1)**2, 32*(3*q+d+1)
    if left*(A+E)*Q > right*Zhi**2:
        return 1
    if left*(A+Aloss+Ehi)*(Q+Qloss) < right*Z**2:
        return -1
    raise AssertionError((q, d, "uncertain"))


def adjacent():
    prev2, prev = 6298, 6464
    checks = 0
    endpoints = []
    for d in range(81, 5000):
        q = 2*prev-prev2+2
        side = signed(q, d)
        checks += 1
        while True:
            checks += 1
            if signed(q+side, d) != side:
                break
            q += side
        low = min(q, q+side)
        assert low >= 64 and 4*low >= d*d
        endpoints.append(low)
        prev2, prev = prev, low
    return endpoints, checks


if __name__ == "__main__":
    ans = small()
    print(len(ans), ans[:2], ans[-2:], flush=True)
    brackets, checks = adjacent()
    print(checks, brackets[0], brackets[-1])
