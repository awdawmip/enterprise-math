"""Jacobi certificate on the T5 spectral_decimation_completion interface.

Exact integer design of a polynomial is separated from the required typed
history and signed CWM evaluation. There is no classical reference fallback.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt

if not __debug__:
    raise RuntimeError("certificate assertions must be active")


def exact_div(a, b):
    q, r = divmod(a, b)
    assert not r
    return q


def positive_parameters(k, d):
    if type(k) != int or type(d) != int or k < 1 or d < 0:
        raise ValueError("require integer k >= 1 and d >= 0")


def jacobi_rows(k, d, shift=2):
    """Yield the integral polynomial 6^j j! J_{j,t}, t=k-shift/6."""
    positive_parameters(k, d)
    if type(shift) != int or shift not in (0, 2):
        raise ValueError("shift must be 0 or 2")
    b = 6*k - shift
    u = b + 3
    # W_j = D_j A_j B_j, and T_j = product (u+6i) for i<j.
    W = T = B = 1
    for j in range(d+1):
        coefficients = [(-1)**j * B]
        for i in range(j):
            num = -coefficients[-1] * (j-i) * (6*(j+i) + u)
            coefficients.append(exact_div(num, (i+1)*(b+6*i)))
        yield coefficients, (u+12*j)*T, W*u
        W *= 6*(j+1)*(9+6*j)*(b+6*j)
        T *= u+6*j
        B *= b+6*j


def witness(k, d, z, shift=2):
    """Return integer coefficients and positive denominator for p(1/z)=1.

    The last result is lambda_d(nu_t,1/z)/mass(nu_t), a rational number.
    This design step uses metadata only. Endpoint evaluation checks the
    remainder by multiplying the polynomial on signed CWM ports.
    """
    positive_parameters(k, d)
    if not isinstance(z, F) or not 0 < z <= 1:
        raise ValueError("expected 0 < z <= 1, rational")
    S, R = z.numerator, z.denominator
    b = 6*k - shift
    den = b + 3
    for j in range(d):
        den *= 6*(j+1)*(9+6*j)*(b+6*j)
    powers = [1]
    for _ in range(d):
        powers.append(powers[-1]*S)
    p = [0]*(d+1)
    diagonal = 0
    for j, (row, num, divisor) in enumerate(jacobi_rows(k, d, shift)):
        evaluation = 0
        for i in range(j, -1, -1):
            evaluation = evaluation*R + row[i]*powers[d-i]
        assert evaluation > 0
        factor = exact_div(den, divisor)*num*evaluation
        diagonal += factor*evaluation
        for i, x in enumerate(row):
            p[i] += factor*x
    return [x*powers[d] for x in p], diagonal, F(den*powers[d]**2, diagonal)


def constant_cube(k, d):
    positive_parameters(k, d)
    if k == 1:
        return F(35, 6)
    return F((2*k+4*d+1)*(2*k+4*d-1), (2*k+2*d-1)*(2*k+2*d-2))


def majorant(q, k, d):
    return (d+1)**2*(2*d+1)*k*(k+1)*(q*q//2*(k+2*d+1))**(2*d)


def coefficient_bits(q, k, d, guards):
    if d == 0:
        return None
    square = d*d*majorant(q, k, d) << (2*guards+2)
    return ((square-1).bit_length()+1)//2


def compressed(q, k, d, z, bits):
    """Round r=(1-p)/(1-zx), not p. Return dyadic p, r and their common scale."""
    coeff, den, _ = witness(k, d, z)
    if bits is None:
        return coeff, den, None
    grid = 1 << bits
    r = []
    v = F()
    for i in range(d):
        v = int(i == 0) - F(coeff[i], den) + z*v
        r.append((2*grid*v.numerator + v.denominator)//(2*v.denominator))
    assert z*v == F(coeff[-1], den)
    S, R = z.numerator, z.denominator
    scale = grid*R
    poly = [scale] + [0]*d
    for i, a in enumerate(r):
        poly[i] -= R*a
        poly[i+1] += S*a
    return poly, scale, [R*x for x in r]


def budget(q, k, d, guards):
    """Absolute rounding debit <= 2^-guards times the optimal squared width."""
    positive_parameters(k, d)
    if type(q) != int or q < 2 or q & (q-1):
        raise ValueError("q must be a power of two >= 2")
    if type(guards) != int or guards < 0:
        raise ValueError("guards must be a nonnegative integer")
    n = q.bit_length() - 1
    A = q*q//2
    H = majorant(q, k, d)
    lower = F(4*q*q, H*A**(k+1))
    target = F((12*(n-1)+10) << guards) / lower
    bits = ((target.numerator-1)//target.denominator).bit_length()
    assert (1 << bits) >= target
    return bits, lower


@dataclass(frozen=True)
class JacobiCertificate:
    q: int
    k: int
    degree: int
    guard_bits: int
    working_bits: int
    coefficient_bits: int | None
    moment_count: int
    start_frame: tuple[int, int, int]
    signed_orbit_sha256: str
    mode_square: tuple[F, F]
    phase_square: tuple[F, F]
    interval: tuple[F, F]
    ideal_width_lower: F
    polynomial_width: F
    monomial_width: F
    rounding_allowance: F
    factor_cubed: F
    calls: dict[str, int]


def typed_seed(c):
    """Bind the homogeneous unit-weight response of the three marked tokens."""
    start = (1, -2, 3)
    history, moves = c.source_orbit(start)
    assert len(history) == len(moves) == 12
    arms = []
    for token in range(3):
        letter = [row[token] for row in moves]
        assert sorted(letter) == sorted([1, -1, 2, -2, 3, -3]*2)
        weights = [F(1) for _ in letter]
        arms.append(c.chain(weights[:2]))
        assert c.chain(weights) == c.chain([F(1)]*12)
    assert all(arm == arms[0] for arm in arms)
    pair = c.ZERO
    for arm in arms:
        pair = c.add(pair, arm[1, 1])
    initial = c.scaled(pair, F(4, 3))
    assert c.value(initial) == 8
    return initial, start, sha256(repr(tuple(moves)).encode()).hexdigest()


def scaled_mode(c, q, bits):
    """Directed endpoints checked by v -> v - v^2/(16 r^2) on the carrier."""
    initial, start, mark = typed_seed(c)
    grid = 1 << bits
    lo = hi = int(c.value(initial))*grid
    r = 2
    while r < q:
        def back(v):
            x = c.term(F(v, grid))
            y = c.scaled(c.mul(x, x), F(-1, 16*r*r))
            return c.value(c.add(x, y))

        def root(y, round_up):
            a = 8*r*r*grid
            D = a*a - 16*r*r*grid*y
            s = isqrt(D)
            return a - s - int(not round_up and s*s < D)

        l, h = root(lo, False), root(hi, True)
        assert 0 <= l <= h and h+1 < 8*r*r*grid
        assert back(l) <= F(lo, grid) < back(l+1)
        assert back(h-1) < F(hi, grid) <= back(h)
        lo = max(l, 8*grid)
        hi = min(h, 12*grid)
        assert lo <= hi
        r *= 2
    assert hi - lo <= 3*(q.bit_length()-2)
    return F(lo, grid), F(hi, grid), start, mark


def phase_bounds(c, q, k, d, Y, poly_bits=None):
    """Both residual bounds at the lower scaled root, on signed CWM ports."""
    z = c.scaled(c.term(Y), F(1, 4*q*q))
    v = c.value(z)
    assert 0 < v <= F(1, 2)
    coefficients, den, aux = compressed(q, k, d, v, poly_bits)
    p = [c.term(F(x, den)) for x in coefficients]
    square = c.polynomial_product(p, p)
    assert len(square) == 2*d+1
    if aux is None:
        H = []
        prev = c.ZERO
        for i, x in enumerate(square):
            term = c.add(c.ONE if i == 0 else c.ZERO, x[::-1])
            prev = c.add(term, c.mul(z, prev))
            H.append(prev)
        # The final coefficient is the remainder, which must vanish exactly.
        assert c.value(H[-1]) == 0
    else:
        r = [c.term(F(x, den)) for x in aux]
        residual = c.polynomial_product(r, [c.ONE, z[::-1]])
        assert all(c.value(c.add(x, y)) == int(i == 0)
                   for i, (x, y) in enumerate(zip(p, residual, strict=True)))
        H = c.polynomial_product(r, [c.add(c.ONE, p[0]), *p[1:]]) + [c.ZERO]
    # The signed difference test fixes the positive normalization as well.
    at = c.ZERO
    for x in reversed(p):
        at = c.add(x, c.scaled(at, 1/v))
    assert c.value(at) == 1
    m = c.ONE
    power = c.ONE
    prefix = whole = rho = integrated = c.ZERO
    for i in range(1, k+2*d+1):
        if i > 1:
            m = c.scaled(m, F(2*(i-1)**2, i*(2*i-1)))
        power = c.mul(power, z)
        part = c.mul(power, m)
        whole = c.add(whole, part)
        if i < k:
            prefix = c.add(prefix, part)
        else:
            if i == k:
                zk = power
            rho = c.add(rho, c.mul(square[i-k], m))
            integrated = c.add(integrated, c.mul(H[i-k], m))
    assert c.value(rho) > 0
    b = c.add(c.ONE, z[::-1])
    reciprocal = c.term(1/c.value(b))
    assert c.value(c.mul(b, reciprocal)) == 1
    multiplier = c.mul(z, reciprocal)
    left = c.add(prefix, c.mul(zk, c.add(integrated, rho)))
    delta = c.mul(c.mul(zk, rho), multiplier)
    mono_delta = c.mul(part, multiplier)

    def projection(x):
        return c.value(c.scaled(x, 4*q*q))

    lo = max(projection(left), projection(whole))
    hi = min(projection(c.add(left, delta)), projection(c.add(whole, mono_delta)))
    assert Y <= lo < hi
    return lo, hi, projection(delta), projection(mono_delta)


def endpoint(c, x, bits, up):
    grid = 1 << bits
    y = isqrt((x.numerator*grid**2)//x.denominator)
    def check(v):
        a = c.term(F(v, grid))
        return c.value(c.mul(a, a))
    t = check(y)
    assert t <= x < check(y+1)
    return F(y + int(up and t != x), grid)


def jacobi_certificate(q, k, d, *, carrier, guards=8, compact=False):
    """T5 subtool. The caller supplies the pinned homogeneous history module."""
    c = carrier
    from pathlib import Path
    if sha256(Path(c.__file__).read_bytes()).hexdigest() != (
            '622d15851e86c55b6e5c4ea5e9eefc49c647738fb600e13232894f496ea52572'):
        raise ValueError("expected the frozen 1159 signed history adapter")
    before = c.counts.copy()
    bits, lower = budget(q, k, d, guards)
    yl, yh, start, mark = scaled_mode(c, q, bits)
    poly_bits = coefficient_bits(q, k, d, guards) if compact else None
    l, h, width, mono = phase_bounds(c, q, k, d, yl, poly_bits)
    h = c.value(c.add(c.term(h), c.scaled(c.term(yh-yl), 4)))
    lo, hi = endpoint(c, l, bits, False), endpoint(c, h, bits, True)
    allowance = 4*(yh-yl) + F(10, 1 << bits)
    assert 5*(hi-lo) <= width + allowance
    assert allowance * (1 << guards) <= lower <= width
    return JacobiCertificate(q, k, d, guards, bits, poly_bits, k+2*d, start, mark, (yl, yh),
                             (l, h), (lo, hi), lower, width, mono, allowance,
                             constant_cube(k, d), dict(c.counts-before))
