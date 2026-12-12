"""Typed first-mode and outward-rounding checks. No classical target input."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys
from types import ModuleType

from bind import history
from check_kernel import moments, dot, apply, solve
import t5_jacobi as t5

ROOT = Path(__file__).resolve().parent
CASES = [(2, 1, 0), (2, 2, 1), (2, 8, 4), (2, 16, 8),
         (4, 1, 4), (4, 8, 2), (8, 8, 8), (8, 12, 4), (16, 16, 4),
         (64, 16, 8), (1024, 3, 3), (2**20, 3, 3), (2**60, 2, 2)]


def attach(path):
    """Load the pinned T5 module with two import-only extensions in memory."""
    if sha256(path.read_bytes()).hexdigest() != '3e46c9e99ee957d003fd5a4fa7b600a2c6dff643b7d7f0bd9da69ad02630917b':
        raise ValueError("wrong frozen T5 module")
    old = (ROOT.parents[2] / 'portable_direct' / '20261118_fair_queue_6b0fba' /
           'twelfth' / 'wallis_t5.py')
    if sha256(old.read_bytes()).hexdigest() != 'f2614e3723fa44159433a1fdcd80c8cfd98647a8b3479a0d959e98da2cd0e34a':
        raise ValueError("wrong historical extension")
    name = 'w59rg_t5_local'
    pkg = ModuleType(name)
    pkg.__path__ = [str(ROOT), str(old.parent)]
    sys.modules[name] = pkg
    sys.modules[name + '.t5_jacobi'] = t5
    host = ModuleType(name+'.spectral_precision')
    host.__package__ = name
    sys.modules[host.__name__] = host
    mark = 'T = TypeVar("T")'
    text = path.read_text()
    assert text.count(mark) == 1
    text = text.replace(mark, (
        'from .wallis_t5 import (HighOrderSpectralCertificate, '
        'dyadic_annihilation_weights, high_order_spectral_certificate)\n'
        'from .t5_jacobi import JacobiCertificate, jacobi_certificate\n\n' + mark))
    exec(compile(text, '<verified T5 with additional imports>', 'exec'), vars(host))
    assert host.jacobi_certificate is t5.jacobi_certificate
    assert callable(host.high_order_spectral_certificate)
    assert callable(host.dyadic_completion_certificate)
    return host


def principal_check(c, cert):
    """Independent signed continuant on the actual unit token history."""
    q = cert.q
    _, path = c.source_orbit(cert.start_frame)
    arms = [c.chain([F(1) for r in range(q) if path[r % 12][i] != 0]) for i in range(3)]
    assert arms[0] == arms[1] == arms[2]
    checks = 0
    for high, y in enumerate(cert.mode_square):
        m = arms[0]
        diag = c.term(-y/(q*q))
        p, v = c.ZERO, c.ONE
        for j in range(1, q):
            weighted = c.mul(c.add(m[j, j], diag), v)
            cross = c.ZERO if j == 1 else c.mul(p, c.mul(m[j, j-1], m[j-1, j]))
            p, v = v, c.add(weighted, cross[::-1])
            if j < q-1:
                assert c.value(v) > 0
            else:
                assert c.value(v) <= 0 if high else c.value(v) >= 0
            checks += 1
    return checks


def bits(x):
    assert x > 0
    v = x.denominator.bit_length() - x.numerator.bit_length()
    return v - int(x > F(2)**(-v))


def check(cert):
    q, k, d = cert.q, cert.k, cert.degree
    lo, hi = cert.interval
    l, h = cert.phase_square
    assert 0 < lo < hi and lo*lo <= l < h <= hi*hi
    B = cert.working_bits
    assert l < (lo+F(1, 1 << B))**2
    assert h > (hi-F(1, 1 << B))**2
    # Only the ratio in the moment problem is checked in auxiliary arithmetic.
    z = cert.mode_square[0] / (4*q*q)
    v, den, _ = t5.compressed(q, k, d, z, cert.coefficient_bits)
    p = [F(x, den) for x in v]
    m = moments(k, 2*d)
    target = [(1/z)**i for i in range(d+1)]
    opt = 1/dot(solve(m, target), target)
    ratio = cert.polynomial_width / cert.monomial_width
    norm = dot(p, apply(m, p))
    assert norm == ratio * z**(2*d)*m[-1]
    debit = F(1, 2**cert.guard_bits) if cert.coefficient_bits is not None else F()
    assert (norm/opt - debit)**3 <= cert.factor_cubed
    assert cert.rounding_allowance * 2**cert.guard_bits <= cert.ideal_width_lower
    grid = 1 << B
    assert all((a*grid).denominator == 1 for a in (*cert.interval, *cert.mode_square))
    return dict(q=q, k=k, d=d, B=B, coefficient_bits=cert.coefficient_bits,
                polynomial_coeff_peak_bits=max(den.bit_length(), *(a.bit_length() for a in v)),
                phase_grid_endpoints=[int(a*grid) for a in cert.interval],
                first_mode_scaled_grid=[int(a*grid) for a in cert.mode_square],
                certified_width_bits=bits(hi-lo),
                polynomial_squared_width_bits=bits(cert.polynomial_width),
                monomial_squared_width_bits=bits(cert.monomial_width),
                excess_vs_best_floor_1e12=int((norm/opt-1)*10**12), calls=cert.calls)


def run(host):
    c = history()
    results = []
    more = Counter()
    signs = 0
    left = F(0)
    right = F(5)
    starts = set()
    for q, k, d in CASES:
        cert = host.jacobi_certificate(q, k, d, carrier=c, guards=8)
        results.append(check(cert))
        short = host.jacobi_certificate(q, k, d, carrier=c, guards=8, compact=True)
        results.append(check(short))
        assert cert.mode_square == short.mode_square
        assert cert.monomial_width == short.monomial_width
        left = max(left, short.interval[0])
        right = min(right, short.interval[1])
        starts.add((cert.start_frame, cert.signed_orbit_sha256))
        before = c.counts.copy()
        if q <= 16:
            signs += principal_check(c, cert)
        more.update(c.counts-before)
        left = max(left, cert.interval[0])
        right = min(right, cert.interval[1])
    assert left < right
    assert len(starts) == 1
    frame, orbit = starts.pop()
    bad = 0
    for args in ((1, 1, 0), (6, 2, 1), (4, 0, 0), (4, 1, -1), (True, 2, 3)):
        try:
            host.jacobi_certificate(*args, carrier=c)
        except ValueError:
            bad += 1
    assert bad == 5
    return dict(adapter='history of three signed unit-weight tokens',
                start_frame=frame, signed_orbit_sha256=orbit,
                contract='T5_PRECISION_REFINEMENT / precision.spectral_decimation_completion',
                guard_bits=8, principal_signs=signs, invalid_inputs=bad,
                principal_check_calls=dict(more), cases=results)


if __name__ == '__main__':
    if len(sys.argv) > 2:
        raise SystemExit('usage: check_t5.py [frozen_spectral_precision.py]')
    host = attach(Path(sys.argv[1])) if len(sys.argv) == 2 else t5
    print(json.dumps(run(host), indent=2, sort_keys=True))
