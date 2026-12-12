"""Finite interval and identity checks for the reciprocal-port cutoffs."""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import comb, factorial, isqrt
from pathlib import Path
import json


def require(ok, where):
    if not ok:
        raise ArithmeticError(where)


def anchors():
    table = {
        "carry_gram/identities.md": "f4cbdc51633e82aed8848edc65860924cf3facfe91cd55780ae4e320e5b09a9a",
        "../../portable_direct/2026-12-02_r2_rhcarry_single_grid_mellin_density_f053bba0.md":
            "bf904f880bf45440f995c9c961f3063d3b35400497c024203f37c00808a0c4c8",
    }
    root = Path(__file__).resolve().parent.parent
    for name, digest in table.items():
        require(sha256((root/name).read_bytes()).hexdigest() == digest, name)
    return table


Q = 10**38


def ceil_div(x, y):
    return -((-x)//y)


def unit_log(x, y):
    require(y <= x <= 2*y, "log reduction")
    a, b = x-y, x+y
    p = a*Q//b
    lo = 0
    for j in range(1, 92, 2):
        lo += 2*p//j
        p = p*a*a//(b*b)
    return lo


L2 = unit_log(2, 1)
require(3*Q < 3**93 and (2*F(9, 8)+1)*46+1 < 160, "log interval")


@lru_cache(maxsize=None)
def lg(x):
    x = F(x)
    require(x > 0, "log domain")
    if x < 1:
        lo, hi = lg(1/x)
        return -hi, -lo
    a, b = x.numerator, x.denominator
    e = a.bit_length()-b.bit_length()
    if a < b << e:
        e -= 1
    v = e*L2+unit_log(a, b << e)
    return F(v, Q), F(v+160*(1+e), Q)


def enclosure(pair, scale=10**12):
    lo, hi = pair
    require(lo <= hi, "inverted interval")
    return [lo*scale//1, ceil_div(hi*scale, 1)]


def multiply(a, b):
    values = [x*y for x in a for y in b]
    return min(values), max(values)


def constants():
    d = F(7, 5)
    left, right = F(1, 3), F(15, 7)
    require(left*d/6 == F(7, 90) and right*d/6 == F(1, 2), "cutoffs")
    require(d*lg(32)[0] > 4, "shape")
    out = {}
    for name, r in (("left", left), ("right", right)):
        lo, hi = lg(r)
        margin = d*(r-1-hi), d*(r-1-lo)
        require(margin[0] > F(53, 100), name)
        out[name] = enclosure(margin)
    rot = d/2*lg(1+F(157, 50)**2/9)[0], d/2*lg(1+F(22, 7)**2/9)[1]
    require(rot[0] > F(51, 100), "oscillatory tail")
    out["Fourier"] = enclosure(rot)
    Llo, Lhi = lg(2)
    c = F(3, 2)-2*Lhi, F(3, 2)-2*Llo
    root = isqrt(2*Q**2)
    require(0 < c[0] < c[1] and 6*c[1] < F(root, Q)-2+2*Llo, "resonance")
    out["c_squared_over_two"] = enclosure((c[0]**2/2, c[1]**2/2))
    # eta(1/2) by Euler transformation, with binomially combined weights.
    M = 80
    total = 0
    for j in range(M):
        w = sum(comb(k, j)*(1 << (M-k-1)) for k in range(j, M))
        total += (-1)**j*w*isqrt(Q**2//(j+1))
    val = F(total, (1 << M)*Q)
    err = F(M, Q)+F(1, 1 << M)
    adj = multiply((F(root, Q), F(root+1, Q)), (val-1-err, val-1+err))
    c2 = adj[0]+2-2*Lhi, adj[1]+2-2*Llo
    require(F(5, 100) < c2[0] <= c2[1] < F(6, 100), "prime squares")
    out["C2"] = enclosure(c2)
    return out


def series(q, z):
    """For q=1 returns (exp(z)-1)/z. Otherwise sum z^j/(q)_(j+1)."""
    q, z = F(q), F(z)
    require(1 <= q <= 16 and 0 < z <= 128, (q, z))
    a, b = q.numerator, q.denominator
    c, d = z.numerator, z.denominator
    lterm, uterm = Q*b//a, ceil_div(Q*b, a)
    lo, hi = lterm, uterm
    for j in range(1, 513):
        num, den = c*b, d*(a+j*b)
        lterm = lterm*num//den
        uterm = ceil_div(uterm*num, den)
        lo += lterm
        hi += uterm
    require(2*z < q+513, "geometric tail")
    return F(lo, Q), F(hi+uterm, Q)


@lru_cache(maxsize=None)
def shape(m):
    q0, q1 = [F(7, 5)*a for a in lg(m)]
    require(4 < q0 <= q1 < 16, m)
    at128 = series(q1, 128)[0], series(q0, 128)[1]
    return q0, q1, at128


def weight(n, m):
    """Bound the clipped gamma weight by normalization at 128."""
    q0, q1, normal = shape(m)
    z = F(6*n, m)
    if z <= q0/3:
        return F(1), F(1)
    if z >= F(15, 7)*q1:
        return F(0), F(0)
    require(q1/3 < z < F(15, 7)*q0, "cutoff uncertainty")
    lo, hi = multiply((q0, q1), lg(z/128))
    lo, hi = 128-z+lo, 128-z+hi
    ex = 1+lo*series(1, lo)[0], 1+hi*series(1, hi)[1]
    raw_lo = series(q1, z)[0]*ex[0]/normal[1]
    raw_hi = series(q0, z)[1]*ex[1]/normal[0]
    # Upper-tail probability at 128 <= 2^q exp(-64) < 2^(-48).
    require(0 < raw_lo <= raw_hi <= 1, ("gamma ratio", n, m))
    return 1-raw_hi, 1-raw_lo*(1-F(1, 1 << 48))


def rows():
    out = {}
    for n in (64, 128, 256):
        def carry(m):
            return 2*n//m-2*(n//m)
        alpha = F(sum(carry(m) for m in range(1, n+1)), n)
        lo = hi = F(0)
        active = primes = 0
        for m in range(32, n+1):
            w = weight(n, m)
            if not w[1]:
                continue
            require(2*n < m*lg(n)[1], "support")
            active += 1
            is_prime = all(m % k for k in range(2, isqrt(m)+1))
            primes += int(is_prime)
            val = tuple(v-1 for v in lg(m)) if is_prime else (F(-1), F(-1))
            c = carry(m)-alpha
            a, b = multiply(multiply(w, val), (c, c))
            # Keep denominators small for the accumulated interval.
            lo += F((a*Q)//1, Q)
            hi += F(ceil_div(b*Q, 1), Q)
        require(hi-lo < F(1, 10**10), ("row width", n))
        out[n] = dict(alpha=str(alpha), active=active, primes=primes,
                      B_times_10_to_10=enclosure((lo, hi), 10**10))
    return out

def at(poly, x):
    return sum(c*x**j for j, c in enumerate(poly))


def primitive(poly, const=F(0)):
    return [const]+[x/(j+1) for j, x in enumerate(poly)]


def waves():
    powers = {}
    half = F(1, 2)
    p, q = [-half], [half]
    for j in range(1, 9):
        a = primitive(p)
        c = primitive(q, at(a, half))
        # c is in the coordinate v-1/2, so add the first half's endpoint.
        shift = -(at(primitive(a), half)+at(primitive(c), half))
        a[0] += shift
        c[0] += shift
        require(at(a, half) == c[0] and at(c, half) == a[0], ("periodic", j))
        require(not (at(primitive(a), half)+at(primitive(c), half)), ("mean", j))
        require([i*u for i, u in enumerate(a)][1:] == p and
                [i*u for i, u in enumerate(c)][1:] == q, "primitive")
        moment = F(0)
        for piece in (a, c):
            for i, x in enumerate(piece):
                for k, y in enumerate(piece):
                    moment += x*y*half**(i+k+1)/(i+k+1)
        base = (1-half**(2*j+1))/(2*j+1)
        coeff = factorial(j)**2*base*moment
        require(moment > 0 and coeff > 0, j)
        if j == 1:
            require(moment == F(1, 192) and coeff == F(7, 4608), "tent")
        powers[j] = dict(period_square=str(moment), term=str(coeff),
                         threshold=str(1-F(1, 2*j+2)))
        p, q = a, c
    return powers


def backgrounds():
    cases = 0
    for n in range(2, 97):
        for h in range(4, 2*n+1):
            y = F(h, 2)
            # Sum minus integral on (y,infinity), for both floor functions.
            def dual(z):
                K = z//y
                return sum((y-y//1)-(F(z, k)-z//k) for k in range(1, K+1))
            def literal(z):
                small = sum(z//m for m in range(h//2+1, z+1))
                integral = sum((F(z, k)-y)
                               for k in range(1, z//y+1))
                return small-integral
            require(literal(n) == dual(n) and literal(2*n) == dual(2*n), ("endpoint", n, h))
            cases += 1
    return cases


def main():
    data = dict(sha256=anchors(), constants_times_10_to_12=constants(),
                windows=rows(), waves=waves(), floor_cutoff_pairs=backgrounds())
    print(json.dumps(data, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
