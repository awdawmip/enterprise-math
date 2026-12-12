"""Exact checks for count-centered carry shell projections and Laguerre moments.

Only Python's standard library is needed. All certificate comparisons are integer
or rational. Run without -O, which would suppress assertions.
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt
import json

if not __debug__:
    raise RuntimeError("Run without -O")


def log_fraction(x):
    """For 1 <= x <= 2 return 42 terms, with error below 3/3^85."""
    assert 1 <= x <= 2
    y = (x - 1) / (x + 1)
    return 2 * sum(y ** j / j for j in range(1, 84, 2))


def floor_scaled(x, scale):
    return x.numerator * scale // x.denominator


def critical_low():
    """Check eta against zero on the critical line up to height 14."""
    scale = 2**96
    terms, mesh = 72, 256
    log_two = log_fraction(F(2))
    assert 3**85 > 2**128
    assert 3**28 < 2**45
    assert 2 * 2**128 < factorial(17) * 50**17
    phases = []
    vectors = []
    for j in range(terms):
        n = j + 1
        k = n.bit_length() - 1
        log_n = k * log_two + log_fraction(F(n, 2**k))
        # Truncate before taking powers, so large denominator growth is avoided.
        theta = F(-floor_scaled(log_n, scale), mesh * scale)
        assert abs(theta) < F(1, 50)
        phase = []
        for v in (0, 1):
            val = sum((-1)**(h // 2) * theta**h / factorial(h)
                      for h in range(v, 17, 2))
            phase.append(floor_scaled(val, scale))
        phases.append(tuple(phase))
        weight = sum(comb(h, j) << (terms - 1 - h) for h in range(j, terms))
        assert 0 <= weight <= 2**terms
        amplitude = (weight * isqrt(scale**2 // n)) >> terms
        vectors.append(((-1)**j * amplitude, 0))

    worst = None
    for k in range(14 * mesh + 1):
        ar, ai = map(sum, zip(*vectors))
        norm2 = ar * ar + ai * ai
        assert norm2 * 16 > scale**2
        if worst is None or norm2 < worst[0]:
            worst = (norm2, k)
        vectors = [((a * x - b * y) // scale, (a * y + b * x) // scale)
                   for (a, b), (x, y) in zip(vectors, phases)]
    # The induction uses |z|<=2, complex phase error <=6/scale
    # and complex product floor error <=2/scale.
    err = F(terms * (2 + 14 * 14 * mesh), scale)
    assert err < F(1, 2**70)
    assert F(1, 4) - err - F(1, 2**27) - F(85, 2 * mesh) > F(1, 13)
    return {"terms": terms, "points": 14 * mesh + 1,
            "min_height_times_256": worst[1],
            "min_squared_modulus_times_2**192": str(worst[0]),
            "continuous_eta_modulus_lower": "1/13"}


class Poly:
    """A bivariate polynomial over the rationals."""
    def __init__(self, d):
        self.d = {ij: F(a) for ij, a in d.items() if a}

    def __add__(self, other):
        d = self.d.copy()
        for ij, a in as_poly(other).d.items():
            d[ij] = d.get(ij, 0) + a
        return Poly(d)

    __radd__ = __add__

    def __neg__(self):
        return Poly({ij: -a for ij, a in self.d.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        q = as_poly(other)
        d = {}
        for (i, j), a in self.d.items():
            for (k, ell), b in q.d.items():
                ij = i + k, j + ell
                d[ij] = d.get(ij, 0) + a * b
        return Poly(d)

    __rmul__ = __mul__

    def __pow__(self, n):
        if n < 0:
            raise ValueError("negative power")
        p = as_poly(1)
        for _ in range(n):
            p = p * self
        return p


def as_poly(x):
    return x if isinstance(x, Poly) else Poly({(0, 0): x})


def bernstein_controls(p):
    n = max(i for i, _ in p.d)
    m = max(j for _, j in p.d)
    return [[sum(a * F(comb(i, k), comb(n, k)) * F(comb(j, ell), comb(m, ell))
                 for (k, ell), a in p.d.items() if k <= i and ell <= j)
             for j in range(m + 1)] for i in range(n + 1)]


def split(row):
    left, right = [], []
    while row:
        left.append(row[0])
        right.append(row[-1])
        row = [(x + y) / 2 for x, y in zip(row, row[1:])]
    return left, right[::-1]


def boxes(table):
    for half in zip(*(split(row) for row in table)):
        for quadrant in zip(*(split(col) for col in zip(*half))):
            yield list(zip(*quadrant))


def positive(p):
    controls = bernstein_controls(p)
    sizes = {}
    stack = [(0, controls)]
    while stack:
        depth, table = stack.pop()
        if min(map(min, table)) > 0:
            sizes[depth] = sizes.get(depth, 0) + 1
        else:
            assert depth < 12, "positivity certificate did not close"
            stack.extend((depth + 1, tile) for tile in boxes(table))
    assert sum(F(n, 4**d) for d, n in sizes.items()) == 1
    return {"degrees": [len(controls) - 1, len(controls[0]) - 1],
            "positive_boxes_by_depth": sizes}


def sign_certificate():
    """Check H + |D|/14 < -1/60 at the four rounded constants."""
    s = 10**12
    p = F(isqrt(2 * s**2), s)
    r = F(isqrt(2 * s**2 // 3), s)
    L = F(floor_scaled(log_fraction(F(2)), s), s)
    B = F(floor_scaled(log_fraction(F(4, 3)), s), s)
    assert F(1, 60) - F(1000, s) > F(1, 61)
    g = 2 * L - 1
    b = 1 - g
    d = 1 + g
    K = g * g / 3 + b * b / 6
    u = 2 * Poly({(1, 0): 1}) - 1
    v = 2 * Poly({(0, 1): 1}) - 1
    U = 1 + u**2
    V = 1 + v**2
    tests = {}
    for sign_x in (-1, 1):
        x, i = sign_x * (1 - u**2), sign_x * 2 * u
        assert not (x**2 + i**2 - U**2).d
        for sign_y in (-1, 1):
            y, j = sign_y * (1 - v**2), sign_y * 2 * v
            assert not (y**2 + j**2 - V**2).d
            # X=(x+i*sqrt(-1))/U and Y=(y+j*sqrt(-1))/V.
            H = ((-g * L - r**2 * B - K) * U * V + p * g * L * x * V
                 + r * d * B * y * U - r * p * B * (x * y - i * j))
            # C = (-1/60 - H_original) U V.
            C = -F(1, 60) * U * V - H
            a0, a1 = p * x - d * U, p * i
            b0 = -g * U * V + r * y * U - (b * p / 2) * x * V
            b1 = r * j * U - (b * p / 2) * i * V
            # D_original U^2 V, with 1/sqrt(2) evaluated as sqrt(2)/2.
            re = (a0 * b0 - a1 * b1 + 2 * b * r**2 * U**2 * V
                  - b * r * p * U * (x * y + i * j))
            im = a0 * b1 + a1 * b0 - b * r * p * U * (i * y - x * j)
            tests[f"{sign_x},{sign_y}"] = {
                "first": positive(C),
                "second": positive(196 * (C * U)**2 - re**2 - im**2)}
    return {"rounded_constants_times_10**12": {
                k: int(z * s) for k, z in zip(("p", "r", "L", "B"), (p, r, L, B))},
            "four_patches": tests}


def carry_rows():
    """Independent verification over the formal basis 1, log 2, log 3, ..."""
    count, coordinates = 0, 0
    for n in range(1, 193):
        N = 1 << (n.bit_length() - 1)
        t = 2 * n // 3
        bits = [2 * n // m - 2 * (n // m) for m in range(1, n + 1)]
        A = sum(bits)
        assert set(bits) <= {0, 1}
        assert sum(n * k - A for k in bits) == 0
        primes = [p for p in range(2, 2 * n + 1)
                  if all(p % j for j in range(2, isqrt(p) + 1))]
        for p in [1] + primes:
            powers = []
            if p > 1:
                q = p
                while q <= 2 * n:
                    powers.append(q)
                    q *= p

            def E(x):
                if p == 1:
                    return -x
                return sum(q <= x for q in powers)

            # Coefficients of (Lambda(m)-1) on the chosen basis element.
            items = [(m, -1) for m in range(1, n + 1)] if p == 1 else [
                (q, 1) for q in powers if q <= n]
            upper = sum((n * bits[m-1] - A) * u for m, u in items if m > N)
            lower = sum((n * bits[m-1] - A) * u for m, u in items if m <= N)
            assert upper == n * (E(max(t, N)) - E(N)) - A * (E(n) - E(N))
            binom = comb(2 * n, n)
            R = -(A + n) if p == 1 else 0
            if p != 1:
                while binom % p == 0:
                    R += 1
                    binom //= p
            assert upper + lower == (n - A) * E(n) - n * E(2 * n) + n * R
            coordinates += 1
        count += 1
    return {"rows": count, "coordinates": coordinates}


def laguerre():
    """Finite symbolic identities in the monomial basis."""
    def coef(m, k):
        return F((-2)**k * comb(m, k), factorial(k))

    def derivative(a):
        return [k * a[k] for k in range(1, len(a))] + [F(0)]

    L = log_fraction(F(2))
    H = sum(F(1, n) for n in range(1, 1001))
    assert H - (9*L + log_fraction(F(1000, 512))) < F(578, 1000)
    assert F(223, 71) > F(314, 100)
    assert 3*L + log_fraction(F(157, 100)) > F(253, 100)
    assert F(1415, 1000)**2 > 2
    assert F(1415, 1000) + 2 - 2*L < F(203, 100)
    assert F(203, 100) * F(48, 1000) < F(1, 10)
    assert (2 * F(774, 1000))**2 < F(1599, 1000) * F(1226, 1000)**2
    tests = 0
    for m in range(33):
        pol = [coef(m, k) for k in range(m + 1)]
        anti = [F(0)] * (m + 1)
        cur = pol
        for j in range(m + 1):
            anti = [a + 2**(j + 1) * b for a, b in zip(anti, cur)]
            cur = derivative(cur)
        assert [a / 2 - b for a, b in zip(anti, derivative(anti))] == pol
        for s in (F(3, 2), F(3), F(7, 8)):
            value = sum(a * factorial(j) / s**(j+1) for j, a in enumerate(pol))
            assert value == (s-2)**m / s**(m+1)
        weighted = sum(a * b * factorial(i + j) * F(4, 9)**(i+j+1)
                       for i, a in enumerate(pol) for j, b in enumerate(pol))
        expected = F(4, 9) * sum(F(comb(m, k) * 8**k, 9**m)**2
                                 for k in range(m+1))
        assert weighted == expected
        tests += 5
    assert F(20, 1)**3 * F(5, 2)**3 < 2**17
    return {"orders": 33, "identities": tests}


def first_moment():
    """A rigorous two-sided enclosure of the untruncated order-zero moment."""
    X = 2**18
    Q = 2**72

    def log_small(num, den):
        # Lower bound times Q for log(num/den) on [1,2].
        assert den <= num <= 2 * den
        a, b = num - den, num + den
        t = Q * a // b
        answer = 0
        for j in range(1, 84, 2):
            answer += (2 * t) // j
            t = (t * a**2) // b**2
        return answer

    log_two = log_small(2, 1)
    assert 10 * (log_two + 140) < 7 * Q
    size = 2 * X
    psi = [0] * size
    log_fac = [0] * size
    divisor_sum = [0] * size
    base = 1
    for p in range(1, size):
        for k in range(p, size, p):
            divisor_sum[k] += 1
        if p == 1 or log_fac[p]:
            continue
        j = p.bit_length() - 1
        lp = j * log_two + log_small(p, 1 << j)
        q = p
        while q < size:
            psi[q] = lp
            for k in range(q, size, q):
                log_fac[k] += lp
            q *= p
    for n in range(1, size):
        if n < 30:
            if psi[n]:
                # Recover the base by a separate factor test at small n.
                base *= next(p for p in range(2, n + 1) if n % p == 0)
            assert base**2 * 3**(3*n) < 8**(3*n)
        psi[n] += psi[n-1]
        log_fac[n] += log_fac[n-1]
        divisor_sum[n] += divisor_sum[n-1]

    value = 0
    prev = Q
    for n in range(1, X):
        A = divisor_sum[2*n] - 2 * divisor_sum[n] - n
        assert 0 <= A <= n
        nJ = n * (log_fac[2*n] - 2 * log_fac[n] - psi[2*n]) + (n-A) * psi[n]
        end = isqrt(Q**2 // (n + 1))
        value += 2 * (prev - end) * nJ // n**2
        prev = end
    z = F(value, Q**2)
    # |Jhat/n-J/n| <= (4*19+3) * (19*140) / Q.
    err = F(2 * 79 * 19 * 140 + 3 * X, Q) + F(X, Q**2)
    assert err < F(1, 10**15)
    trunc = F(3, isqrt(X))
    assert (z - err - trunc) > F(1, 2000)
    assert (z + err + trunc) < F(1, 80)
    assert F(6365411, 10**9) < z - err < z + err < F(6365412, 10**9)
    return {"last_n": X - 1, "scale": str(Q), "scaled_integer_sum": str(value),
            "prefix_open_interval": ["0.006365411", "0.006365412"],
            "infinite_open_interval": ["1/2000", "1/80"]}


if __name__ == "__main__":
    checks = {"critical_low": critical_low(),
              "cross": sign_certificate(),
              "carry": carry_rows(),
              "laguerre": laguerre(),
              "moment0": first_moment()}
    print(json.dumps(checks, indent=2, sort_keys=True))
