"""Finite arithmetic and rational checks for the fixed-window odd-layer proof."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import comb, factorial, gcd, isqrt
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent


def check(condition):
    if not condition:
        raise ArithmeticError("failed finite check")


def sources():
    entries = json.loads((HERE / "sources.json").read_bytes())["files"]
    for entry in entries:
        ref = entry["commit"] + ":" + entry["path"]
        data = subprocess.check_output(["git", "show", ref], cwd=HERE)
        if sha256(data).hexdigest() != entry["sha256"]:
            raise ValueError(ref)


class Bound:
    def __init__(self, lo, hi=None):
        self.lo, self.hi = Q(lo), Q(lo if hi is None else hi)
        check(self.lo <= self.hi)

    def __add__(self, other):
        other = bound(other)
        return Bound(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Bound(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -bound(other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = bound(other)
        ends = [x * y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Bound(min(ends), max(ends))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = bound(other)
        check(other.lo > 0)
        return self * Bound(1 / other.hi, 1 / other.lo)

    def __rtruediv__(self, other):
        return bound(other) / self

    def __pow__(self, n):
        answer = Bound(1)
        for _ in range(n):
            answer = answer * self
        return answer

    def endpoints(self, digits=32):
        unit = 10**digits

        def fixed(n):
            x = str(abs(n)).zfill(digits + 1)
            return ("-" if n < 0 else "") + x[:-digits] + "." + x[-digits:]

        lo = (self.lo * unit) // 1
        hi = -((-self.hi * unit) // 1)
        check(hi - lo <= 2)
        return [fixed(lo), fixed(hi)]


def bound(x):
    return x if isinstance(x, Bound) else Bound(x)


def primitives():
    # Atanh(1/3). Successive ratios are below 1/9.
    u = [Q(2, (2 * k + 1) * 3**(2 * k + 1)) for k in range(83)]
    s = Bound(sum(u[:-1]), sum(u[:-1]) + u[-1] * Q(9, 8))
    # zeta(2) = 3 sum_{k>=1} 1/(k^2 binom(2k,k)), ratio below 1/4.
    v = [Q(3, k * k * comb(2 * k, k)) for k in range(1, 135)]
    zeta = Bound(sum(v[:-1]), sum(v[:-1]) + v[-1] * Q(4, 3))
    return s, zeta


def moment(pieces, k):
    # Return coefficients in Q[s], for the k-th log moment.
    answer = [Q(0)] * (k + 1)
    for a, b, terms in pieces:
        for e, weight in ((a, -1), (b, 1)):
            for n, c in terms.items():
                if n == -1:
                    if len(answer) == k + 1:
                        answer.append(Q(0))
                    answer[k + 1] += Q(c * weight * e**(k + 1), k + 1)
                    continue
                for h in range(k + 1):
                    r = k - h
                    q = Q(c * weight * (-1)**h * factorial(k) * e**r, factorial(r))
                    answer[r] += q * Q(2)**(e * (n + 1)) / (n + 1)**(h + 1)
    return answer


def window():
    omega = [(0, 1, {0: 2, -1: -2}), (1, 2, {-1: 4, 0: -1})]
    chi = [(-1, 0, {0: 5, 1: -24, 2: 36, 3: -16}),
           (0, 1, {0: -4, 1: 12, 2: -9, 3: 2})]
    check([moment(omega, k) for k in range(3)] ==
          [[0, 2], [0, -2, 5], [0, 4, -10, Q(26, 3)]])
    check([moment(chi, k) for k in range(3)] ==
          [[Q(3, 4)], [Q(-7, 16), Q(3, 4)], [Q(-35, 96), Q(9, 8), Q(-3, 4)]])


def constants():
    s, zeta = primitives()
    variance = 2*s - Q(3, 2)*s**2 - Q(119, 192)
    sigma2 = 1 - Q(23, 12)*s**2
    base = zeta**2 * s**2 * variance
    check(variance.lo > 0 and sigma2.lo > 0)
    groups = {"A5": -3*zeta/10, "odd_ge_5": 1/zeta-1}
    b = -1/zeta
    for j in range(3, 16, 2):
        if j > 3:
            b -= (-6*zeta)**((j-1)//2)/factorial(j)/zeta
        groups["prime_even_odd_5_to_" + str(j) if j > 3 else "prime_even"] = b
    result = {}
    for name, ratio in groups.items():
        residual = (1 + ratio)**2
        check(-2 < ratio.lo and ratio.hi < 0)
        check(0 < residual.lo and residual.hi < 1)
        result[name] = {
            "B_relative_to_A3": ratio.endpoints(),
            "double_cross": (2*ratio*base).endpoints(),
            "joint": (residual*base).endpoints(),
            "joint_relative_to_A3_energy": residual.endpoints()
        }
    return {
        "M_star": base.endpoints(),
        "groups": result,
        "double_cross_prime_all_odd_composites": (Q(3, 2)*s**2*sigma2).endpoints(),
        "kernel_log_variance": sigma2.endpoints(),
        "window_centered_second_moment": variance.endpoints()
    }


def finite_arithmetic(x=4096, r=29, w=6):
    # Auxiliary finite algebra. These parameters are not an asymptotic sample.
    nmax = 4*x
    primes = [i for i in range(2, nmax + 1)
              if all(i % j for j in range(2, isqrt(i) + 1))]
    mu, phi = [1]*(nmax+1), list(range(nmax + 1))
    nu = [0]*(nmax+1)
    for p in primes:
        for i in range(p, nmax+1, p):
            mu[i] *= -1
            phi[i] -= phi[i]//p
        for i in range(p*p, nmax+1, p*p):
            mu[i] = 0
        q = p
        while q <= nmax:
            for i in range(q, nmax+1, q):
                nu[i] += 1
            q *= p

    def h(y, d):
        return sum(Q(mu[i]**2, phi[i]) for i in range(1, y+1) if gcd(d, i) == 1)

    lam = {d: Q(mu[d]*d, phi[d])*h(r//d, d) for d in range(1, r+1)}
    check(sum(a/d for d, a in lam.items() if gcd(d, w) == 1) == Q(w, phi[w]))
    check(sum(abs(a)/d for d, a in lam.items()) <= h(r, 1)**2)
    omega = {n: Q(2*n-2*x, n) if n <= 2*x else Q(4*x-n, n)
             for n in range(x+1, nmax)}
    layers, counts = {}, {}
    repeated, edge = 0, 0
    for n, weight in omega.items():
        if gcd(n, w) == 1:
            j = nu[n]
            layers[j] = layers.get(j, 0) + weight*sum(a for d, a in lam.items() if n % d == 0)
            counts[j] = counts.get(j, 0)+1
            repeated += int(mu[n] == 0)
            edge += int(n % r == 0)
    totals = []
    for sign in (1, -1):
        direct = sum(sign**j * value for j, value in layers.items())
        reordered = Q(0)
        for d, a in lam.items():
            if gcd(d, w) != 1:
                continue
            for q in range(1, w+1):
                if w % q:
                    continue
                inner = sum(sign**nu[j] * omega[d*q*j]
                            for j in range(1 + x//(d*q), 1 + (nmax-1)//(d*q)))
                reordered += a * sign**(nu[d]+nu[q]) * mu[q] * inner
        check(direct == reordered)
        totals.append(direct)
    check((totals[0] - totals[1])/2 == sum(t for j, t in layers.items() if j % 2))
    check((totals[0] + totals[1])/2 == sum(t for j, t in layers.items() if not j % 2))
    check(repeated > 0 and edge > 0 and 5 in counts)
    return {"X": x, "R": r, "W": w, "rough_layer_counts": counts,
            "rough_repeated": repeated, "rough_multiples_of_R": edge,
            "signed_reorderings_verified": 2}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-sources", action="store_true")
    args = parser.parse_args()
    if args.verify_sources:
        sources()
    window()
    answer = {"constants_outward": constants(), "finite": finite_arithmetic(),
              "moments_checked_in_Q_log2": 6}
    print(json.dumps(answer, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
