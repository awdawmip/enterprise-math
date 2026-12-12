"""Finite checks for the 11/4 Weil window. Python 3.9+, standard library only.

Outputs a reproducible certificate summary. All comparisons and weights use
integers or fractions. No data for individual zeta zeros are needed.
"""

from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import isqrt
from pathlib import Path
import argparse
import json

S = 10**24
L, A = F(11, 4), F(14, 5)
R = F(37, 2)
H, T, B = 3 * 10**12, 700_000_000, 1_900_000_000
N, M = 50_000_000_000, 5_400_000_000
a = F(1, 10**12)
p, q, K = F(12, 10**7), F(1, 6_000_000), F(1, 8)
D = 4096


def require(test, msg):
    if not test:
        raise ArithmeticError(msg)


def atanh_log(num, den):
    """Return integers bounding S log(num/den) for 1 <= num/den <= 2."""
    require(den <= num <= 2*den and den > 0, "log scaling")
    # z=(num-den)/(num+den) is between 0 and 1/3. Sum the 28 odd
    # powers termwise downwards. Remainder < 1/S by the geometric tail.
    j = 28
    require(9*S < 4*(2*j+1)*3**(2*j+1), "log tail")
    x, y = num-den, num+den
    lo = sum(2*S*x**k // (k*y**k) for k in range(1, 2*j, 2))
    return lo, lo+j+1


@lru_cache(maxsize=None)
def log_bounds(num, den=1):
    """Outward bounds as rational numbers for log(num/den) when num>=den."""
    require(num >= den > 0, "positive log argument")
    k = 0
    while num >= 2*den:
        den *= 2
        k += 1
    lo, hi = atanh_log(num, den)
    one, two = atanh_log(2, 1)
    return F(lo+k*one, S), F(hi+k*two, S)


def shift_table():
    """All prime powers with displacement below 2A, with upper weights."""
    require(log_bounds(270)[1] < 2*A < log_bounds(271)[0], "support")
    out = []
    for prime in range(2, 271):
        if any(prime % r == 0 for r in range(2, isqrt(prime)+1)):
            continue
        n = prime
        while n <= 270:
            lo, hi = log_bounds(n)
            k = int(D*lo/(2*A))
            require(0 <= k < D and (k+1)*2*A > D*hi, "shift cell")
            # S log(prime)/sqrt(n) rounded upwards using a lower sqrt.
            sqrt_lo = isqrt(n*S*S)
            weight = log_bounds(prime)[1]*S*S/sqrt_lo
            u = -(-weight.numerator // weight.denominator)
            require(F(u, S)**2*n >= log_bounds(prime)[1]**2, "weight")
            out.append((n, k, u))
            n *= prime
    return sorted(out)


def weighted_rows(w, shifts):
    """Return bounds on S times the unnormalized Schur row sums."""
    after = [max(x, y) for x, y in zip(w, w[1:])] + [w[-1]]
    before = [w[0]] + after[:-1]
    rows = [0]*D
    for _, k, u in shifts:
        for i in range(D-k):
            rows[i] += u*after[i+k]
            rows[i+k] += u*before[i]
    return rows


def find_weight(shifts):
    """A search heuristic. Only the inequalities checked below are used."""
    w = [10**8]*D
    for _ in range(25):
        rows = weighted_rows(w, shifts)
        w = [(R.numerator*S*x + R.denominator*y)//(2*S*R.numerator)
             for x, y in zip(w, rows)]
    return w


def audit_weight(w, shifts):
    """Check every cell using direct shifted indices, independent of search."""
    require(len(w) == D and all(type(x) is int and x > 0 for x in w), "positive weight")

    def at(j):
        return w[j] if 0 <= j < D else 0

    upper = 0
    for i in range(D):
        row = sum(u*(max(at(i+k), at(i+k+1)) + max(at(i-k), at(i-k-1)))
                  for _, k, u in shifts)
        require(R.denominator*row < R.numerator*S*w[i], "Schur row " + str(i))
        upper = max(upper, -(-10**9*row // (S*w[i])))
    return upper


def check_parameters():
    require(H == 3*10**12 and T >= 4 and B > T and 1 <= 2*M < N, "heights")
    require(L + N*a == A, "filter support")
    require(log_bounds(7*T, 44)[0] - F(1, T) - R > F(1, 50), "archimedean floor")
    require(R + 7 < 26, "low-frequency loss")
    # sin(x)/x lies in [1-x^2/6, 1-x^2/6+x^4/120] for 0<=x<=1.
    b = a*B
    require(0 < a*T < b < 1, "sinc range")
    require((a*T)**2/3 < q, "low band")
    require(1-(1-b*b/6+b**4/120)**2 > p and p < F(1, 2), "high band")
    # For y=a/2, cosh(y) <= 1/(1-y^2). This also bounds sinh(y)/y.
    c = 1/(1-(a/2)**2)
    require(c*c-1 <= a*a < q and N*a*a < F(1, 2), "imaginary-axis pole")
    require(c*c/(a*H)**2 < K < 1, "zero tail")
    # Natural logs, with the common binomial coefficient removed.
    require(log_bounds(6_000_000)[0] > F(156, 10), "low multiplier log")
    require(log_bounds(10**7, 12)[1] < F(13634, 1000), "high multiplier log")
    require(log_bounds(8)[0] > 2 and log_bounds(9, 8)[1] < F(1, 8), "tail logs")
    require(M*F(156, 10) >= 84_240_000_000, "low exponent")
    cost = M*F(13634, 1000)+2*p*(N-M)+2*L*B
    require(cost == 84_073_707_040, "high exponent")
    # With success probability M/N, M is the mode. Its mass is >= 1/(N+1).
    require(log_bounds(N, M)[0] > F(2225, 1000), "mode first log")
    require(log_bounds(N, N-M)[0] > F(1142, 10_000), "mode second log")
    require(log_bounds(N+1)[1] < 25, "mode penalty")
    gain = M*F(2225, 1000)+(N-M)*F(1142, 10_000)-25
    require(gain == 17_108_319_975, "binomial exponent")
    require(2*(N-M)-F(M, 8) > 88_000_000_000, "zero exponent")
    # exp(L)<exp(3)<27 and 2L exp(L)<150. Factor 4 for h(i/2).
    require(L < 3 and 2*L*27 < 150, "growth")
    require(26+2*150*4+150*9*H**2*M < 10**40, "all error constants")
    require(84_240_000_000-cost == 166_292_960, "exponent gap")
    require(10**40*200 < 2**200 and 200 < 166_292_960, "absorb errors")
    require(200 < 2**8 and cost - gain + 8 < 67_000_000_000, "lower bound")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rebuild", action="store_true",
                    help="regenerate the Schur weight and compare it bytewise")
    args = ap.parse_args()
    check_parameters()
    shifts = shift_table()
    raw = Path(__file__).with_name("weight.txt").read_bytes()
    w = list(map(int, raw.split()))
    upper = audit_weight(w, shifts)
    if args.rebuild:
        require(raw == serialize(find_weight(shifts)), "rebuild")
    print(json.dumps(dict(cells=D, prime_powers=len(shifts),
                          schur_row_upper_in_billionths=upper,
                          weight_sha256=sha256(raw).hexdigest(),
                          window_radius=str(L), filter_radius=str(A),
                          verified_height_input=H,
                          high_frequency_floor="1/50",
                          final_log_lower_bound=-67_000_000_000),
                     sort_keys=True, indent=2))


def serialize(w):
    return ("".join(str(x)+"\n" for x in w)).encode("ascii")


if __name__ == "__main__":
    main()
