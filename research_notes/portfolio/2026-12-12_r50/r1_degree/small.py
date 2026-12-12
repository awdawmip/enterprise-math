"""Legal real interval and exact grid brackets in the initial range."""
from hashlib import sha256
from math import factorial
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("run without -O")


def scale(d):
    return 2*(d+1)*(d+2)*(2*d+3)*(d*d+2*d+2)


def signs():
    old = Path(__file__).resolve().parents[1]/"r1"/"finite.py"
    if sha256(old.read_bytes()).hexdigest() != "bd4408770fb01117c2b8a50d6f8197cbb9e131c77325d1885da73a7eec58756a":
        raise ValueError("different finite computation")
    cleared = runpy.run_path(str(old))["cleared"]
    out = []
    for d in range(1,81):
        m = 4*d+9
        L = max(64,d*d//4)
        vals = [cleared(L+i,d) for i in range(m+1)]
        coeff = []
        for i in range(m+1):
            coeff.append(vals[0]*(factorial(m)//factorial(i)))
            vals = [y-x for x,y in zip(vals,vals[1:])]
        terms = [coeff[-1]]
        for i in reversed(range(m)):
            terms = [u-i*v for u,v in zip([0]+terms,terms+[0])]
            terms[0] += coeff[i]
        seq = [1 if x > 0 else -1 for x in terms if x]
        changes = sum(x!=y for x,y in zip(seq,seq[1:]))
        assert terms[-1] < 0 and terms[0] != 0
        assert changes == (d>10), (d,seq)
        out.append((d,seq.count(1),seq.count(-1)))
    return out


def signed(n, den, d):
    """Sign at q=n/den by lower and upper fixed-point sums."""
    T = 1 << 192
    u, m = n+d*den, 2*n+d*den
    M = [T]
    for i in range(d):
        M.append(M[-1]*(m-i*den)//(m+(i+3)*den))
    U = T
    V = Q = A = 0
    for k in range(d+1):
        l = d-k
        a = (k+1)*(l+1)*U*M[l]
        b = (k+1)*l*U*M[l-1] if l else 0
        V += a
        Q += b
        A += (u-k*den)*(u+(k+2)*den)*(a+b)
        if l:
            U = U*(u-k*den)//(u+(k+3)*den)
    A //= 2*u*(2*u+den)
    dv = d*T*(d+1)*(d+2)*(d+3)//6
    dq = d*T*d*(d+1)*(d+2)//6
    da = dv + dq + 1
    top, bot = n*(2*d+3)*(m+2*den), 2*(2*u+den)*(4*m+2*den)
    E = T*U*top//bot
    Eup = (T*(U+d)*top+bot-1)//bot
    Z = n*A + den*(Q+V)
    Zup = Z + n*da + den*(dv+dq)
    left = 3*n*(4*n+(3*d+1)*den)**2
    right = 32*(3*n+(d+1)*den)
    if left*(A+E)*Q > right*Zup**2:
        return 1
    if left*(A+da+Eup)*(Q+dq) < right*Z**2:
        return -1
    raise AssertionError((d,n,den,"uncertain"))


def brackets(estimate):
    out = []
    fallbacks = []
    for d in range(11,600):
        den = scale(d)
        left = max(64*den,(d*d*den+3)//4)
        n = max(left,estimate(d))
        if not (signed(n,den,d)>0 and signed(n+1,den,d)<0):
            fallbacks.append(d)
            high = 2*d*d*den
            assert signed(left,den,d)>0 and signed(high,den,d)<0
            while high-left>1:
                k = (left+high)//2
                if signed(k,den,d)>0:
                    left = k
                else:
                    high = k
            n = left
        assert n >= max(64*den,(d*d*den+3)//4)
        out.append(n)
    return out,fallbacks
