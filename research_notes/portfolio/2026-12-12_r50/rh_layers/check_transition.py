"""Exact formal and rational checks of the shifted critical derivative."""
from fractions import Fraction as F
from math import factorial, prod
import json

from constants import pi_and_log2


def require(ok):
    if not ok:
        raise ArithmeticError("transition check failed")


def exponential(n, u):
    # Coefficients of exp(w log((1+2uw)/(1-2uw))) in w^2.
    exponent = [0] + [F(2, 2*k-1)*(2*u)**(2*k-1) for k in range(1, n+1)]
    values = [F(1)]
    for j in range(1, n+1):
        values.append(sum(k*exponent[k]*values[j-k] for k in range(1, j+1))/j)
    return values


def binomial(n, u, sign):
    # Direct expansion of (1+sign*2uw)^(sign*w).
    out = [F(0)]*(2*n+1)
    out[0] = 1
    term = [F(1)]
    for k in range(1, 2*n+1):
        nxt = [F(0)]*len(out)
        for i, val in enumerate(term):
            if not val or i+1 >= len(nxt):
                continue
            nxt[i+1] += val*(1-k)*sign*2*u/k
            if i+2 < len(nxt):
                nxt[i+2] += val*2*u/k
        term = nxt
        out = [a+b for a, b in zip(out, term)]
    return out


def compare(n):
    scales = [F(1, 12345), F(5, 73), F(1, 3), -F(3, 2)]
    for u in scales:
        a = binomial(n, u, 1)
        b = binomial(n, u, -1)
        c = exponential(n, u)
        for k in range(2*n+1):
            target = c[k//2] if k % 2 == 0 else 0
            require(sum(a[j]*b[k-j] for j in range(k+1)) == target)
    return len(scales)*(2*n+1)


def rounded(y, up=False, digits=32):
    scale = 10**digits
    a = y.numerator * scale
    b = y.denominator
    return F(-((-a)//b) if up else a//b, scale)


def enclose(a, j, p, P):
    # Divide [w^j]D_* by (-1)^((j-1)/2) pi^(j-1)/j!.
    require(j % 2 == 1 and j > 2)
    values = exponential(j//2, F(a*a, j*j))
    lo = hi = F(0)
    lower = upper = F(1)
    for k, c in enumerate(values):
        require(c > 0)
        if k:
            factor = (j-2*k+1)*(j-2*k+2)
            lower *= factor/(P*P)
            upper *= factor/(p*p)
        small = rounded(c*lower)
        large = rounded(c*upper, True)
        if k % 2:
            lo -= large
            hi -= small
        else:
            lo += small
            hi += large
    return lo, hi


def decay(a, p, P):
    # Alternating series tail decreases from index 10 onwards here.
    require(4*a*a/p**2 < 10)
    def partial(x, n):
        return sum((-x)**i / factorial(i) for i in range(n+1))
    return partial(4*a*a/p**2, 95), partial(4*a*a/P**2, 96)


def interval(z):
    a, b = z
    d = 10**15
    l, u = int(rounded(a, digits=15)*d), int(rounded(b, True, digits=15)*d)
    require(l <= u and u-l <= 2 and (l > 0 or u < 0))
    return [l, u]


def finite_multiplier(j):
    # Bound the difference of the falling-factorial multiplier from 1.
    for k in range(j+2):
        val = F(prod(range(j+2-2*k, j+2)), j**(2*k)) if 2*k <= j+1 else F(0)
        require(abs(val-1) <= F(4*k*k, j))
        require(val >= 0)
    return j+2


def main():
    (p, P), _ = pi_and_log2()
    data = {"formal_product_checks": compare(27),
            "factorial_checks": sum(finite_multiplier(j) for j in range(2, 129)),
            "scale": 10**15, "cases": []}
    for a in (1, 2, 3):
        samples = []
        target = interval(decay(a, p, P))
        for j in (15, 31, 63, 127, 255):
            block = interval(enclose(a, j, p, P))
            samples.append({"j": j, "ratio": block})
        if a == 3:
            # Positivity of the limiting multiplier is not a finite sign rule.
            require(samples[0]["ratio"][1] < 0 < samples[1]["ratio"][0])
        data["cases"].append({"a": a, "input": "b/L = a^2/j^2", "limit": target,
                              "samples": samples})
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
