"""Three continuous boxes plus positive, cubic-exact rational grid rules.

Round17 and Round16 are frozen imports.  This file adds only the third
primitive and a centered positive rule; it does not clone the source engine.
"""
from __future__ import annotations

from fractions import Fraction as F
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
import json
import sys
import types


PREVIOUS_SOURCE = "enterprise-math@ff0bc590165c4e3859a48123c66cb1131a02ab4c"
FROZEN_ROUND17 = {
    "sampling/two_box_hat.py":
        "cc57df0dfcc477c73b92f127e386447c71ab17e266ea6433fe2758e9f45c7633",
    "sampling/certify_two_box_hat_integrals.py":
        "71844b4ac74dcefa3eec87b837acf40bf549351337364955188d818b690c038e",
    "sampling/two_box_hat_certificate.json":
        "f51a70cac880ea4144ac31a360cf910d810ea3558d4423ad7944624be8337ee4",
}


def load_context(previous: Path, round16: Path):
    blobs, bindings = {}, []
    for name, expected in FROZEN_ROUND17.items():
        blob = (previous/name).read_bytes()
        if sha256(blob).hexdigest() != expected:
            raise ValueError("Frozen Round17 mismatch: "+name)
        blobs[name] = blob
        bindings.append({"path": "previous/round17/"+name,
                         "sha256": expected, "status": "MATCH"})
    module = types.ModuleType("frozen_round17_two_box_hat")
    module.__file__ = str(previous/"sampling/two_box_hat.py")
    exec(compile(blobs["sampling/two_box_hat.py"], module.__file__, "exec"),
         module.__dict__)
    ctx = module.Context(round16)
    ctx.r17 = module
    ctx.round17_certificate = json.loads(blobs["sampling/two_box_hat_certificate.json"])
    assert ctx.round17_certificate["engine_sha256"] == FROZEN_ROUND17["sampling/two_box_hat.py"]
    assert ctx.round17_certificate["script_sha256"] == FROZEN_ROUND17["sampling/certify_two_box_hat_integrals.py"]
    ctx.round17_bindings = bindings
    # Reuse only the saved independent J=3 formula.  Neither old main runs.
    reference = types.ModuleType("frozen_round17_reference")
    reference.__file__ = str(previous/"sampling/certify_two_box_hat_integrals.py")
    prior = sys.modules.get("two_box_hat")
    sys.modules["two_box_hat"] = module
    try:
        exec(compile(blobs["sampling/certify_two_box_hat_integrals.py"],
                     reference.__file__, "exec"), reference.__dict__)
    finally:
        if prior is None:
            del sys.modules["two_box_hat"]
        else:
            sys.modules["two_box_hat"] = prior
    ctx.independent_J3 = reference.independent_J3
    ctx.third_prefixes, ctx.third_integrators = [], []
    ctx.third_stats = {
        "Phi2_boundary_values": 0, "Phi2_additional_values": 0,
        "three_box_integral_queries": 0, "three_box_values_used": 0,
        "eight_term_contributions_used": 0,
    }
    return ctx


def sum_fp(fp, items):
    value = fp.zero
    for item in items:
        value = fp.add(value, item)
    return value


class QuadraticPrefix:
    """Reuse Phi0/Phi1; add Phi2 = integral G(t) log(t/a)^2 dt/t."""
    def __init__(self, base):
        self.base, self.ctx, self.fp = base, base.ctx, base.fp
        self.a, self.b, self.H = base.a, base.b, base.H
        self.phi2 = [self.fp.zero]
        for index, right in enumerate(base.edges[1:]):
            self.phi2.append(self.fp.add(self.phi2[-1],
                                        self.increment(index, right, base.logs[index+1])))
        self.cache = dict(zip(base.edges, self.phi2))
        self.ctx.third_stats["Phi2_boundary_values"] += len(base.edges)
        self.ctx.third_prefixes.append(self)

    def increment(self, index, right, lr):
        fp, base = self.fp, self.base
        left, ll = base.edges[index], base.logs[index]
        A, C = base.coefficients[index]
        l2, r2 = fp.mul(ll, ll), fp.mul(lr, lr)
        cubic = fp.sub(fp.mul(r2, lr), fp.mul(l2, ll))
        polyl = fp.add(fp.sub(l2, fp.scale(ll, F(2))), fp.scale(fp.one, F(2)))
        polyr = fp.add(fp.sub(r2, fp.scale(lr, F(2))), fp.scale(fp.one, F(2)))
        return fp.add(fp.scale(fp.mul(A, cubic), F(1, 3)),
                      fp.mul(C, fp.sub(fp.scale(polyr, right), fp.scale(polyl, left))))

    def at(self, t, log_relative=None):
        pair = self.base.at(t, log_relative)
        if t not in self.cache:
            index = self.ctx.r17.floor(4*t)-self.base.q0
            lr = log_relative if log_relative is not None else self.ctx.log(t/self.a)
            self.cache[t] = self.fp.add(self.phi2[index], self.increment(index, t, lr))
            self.ctx.third_stats["Phi2_additional_values"] += 1
        return (*pair, self.cache[t])

    def report(self):
        return {
            **self.base.report(), "Phi2_boundary_values": len(self.phi2),
            "Phi2_additional_cached_values": len(self.cache)-len(self.phi2),
            "Phi2_convention": "integral G(t) log(t/a)^2 dt/t; same original affine data",
        }


def cubic_kernel(q: F, delta: F) -> dict:
    """Positive centered Simpson panels and a second-moment-exact residual."""
    assert q > 0 and delta > 0
    m = int(q//(4*delta))
    A, ell = 2*m*delta, q/2-2*m*delta
    radius = 2*m+(2 if ell else 0)
    weights = [F(0)]*(2*radius+1)
    for panel in range(-m, m):
        for index, coefficient in ((2*panel, F(1, 6)),
                                   (2*panel+1, F(2, 3)),
                                   (2*panel+2, F(1, 6))):
            weights[index+radius] += 2*delta*coefficient/q
    s = F(0)
    if ell:
        s = (A*ell+ell*ell/3)/(4*delta*(A+delta))
        assert 0 < s < F(1, 2)
        for sign in (-1, 1):
            weights[sign*2*m+radius] += ell*(1-s)/q
            weights[sign*(2*m+2)+radius] += ell*s/q
    assert all(w >= 0 for w in weights)
    assert weights == weights[::-1] and sum(weights) == 1
    assert sum(((i-radius)**2*delta**2*w for i, w in enumerate(weights)), F(0)) == q*q/12
    denominator = 1
    for w in weights:
        denominator = denominator*w.denominator//gcd(denominator, w.denominator)
    integers = [int(w*denominator) for w in weights]
    common = denominator
    for value in integers:
        common = gcd(common, value)
    denominator //= common
    integers = [value//common for value in integers]
    assert sum(integers) == denominator
    d2 = A*ell*(delta-ell/3)/(A+delta)
    error_coefficient = (2*A/q)*F(7, 72)*delta**3
    if ell:
        error_coefficient += (2*ell/q)*(A*d2/4+(8*delta**3*s+ell**3/4)/6)
    assert 0 < error_coefficient <= F(151, 72)*delta**3
    return {"q": q, "delta": delta, "m": m, "A": A, "ell": ell, "s": s,
            "radius": radius, "integers": integers, "denominator": denominator,
            "error_coefficient": error_coefficient}


def convolve_cubic(kernels):
    """Two parity prefix sums implement every constant Simpson interior."""
    counts, denominator, radius = [1], 1, 0
    stats = {"coefficient_updates": 0, "integer_additions": 0,
             "integer_subtractions": 0, "integer_multiplications": 0}
    for kernel in kernels:
        old, coeff = counts, kernel["integers"]
        m, R = kernel["m"], kernel["radius"]
        partial = [0]*(len(old)+2)
        for i, value in enumerate(old):
            partial[i+2] = partial[i]+value
            stats["integer_additions"] += 1

        def range2(lo, hi):
            if lo < 0:
                lo %= 2
            if hi >= len(old):
                hi = len(old)-1-((len(old)-1-hi) % 2)
            if lo > hi:
                return 0
            assert 0 <= lo <= hi < len(old) and (hi-lo) % 2 == 0
            stats["integer_subtractions"] += 1
            return partial[hi+2]-partial[lo]

        counts = [0]*(len(old)+len(coeff)-1)
        for index in range(len(counts)):
            value = 0
            if m:
                for lower, upper in ((R-2*m+2, R+2*m-2),
                                     (R-2*m+1, R+2*m-1)):
                    if lower <= upper:
                        subtotal = range2(index-upper, index-lower)
                        value += coeff[lower]*subtotal
                        stats["integer_multiplications"] += 1
                        stats["integer_additions"] += 1
                positions = {R-2*m, R+2*m}
                if kernel["ell"]:
                    positions.update((0, 2*R))
            else:
                positions = {0, R, 2*R}
            for position in sorted(positions):
                source = index-position
                if 0 <= source < len(old) and coeff[position]:
                    value += coeff[position]*old[source]
                    stats["integer_multiplications"] += 1
                    stats["integer_additions"] += 1
            assert value >= 0
            counts[index] = value
        radius += R
        denominator *= kernel["denominator"]
        stats["coefficient_updates"] += len(counts)
        assert sum(counts) == denominator and counts == counts[::-1]
    assert len(counts) == 2*radius+1
    if kernels:
        delta = kernels[0]["delta"]
        second = F(sum((i-radius)**2*c for i, c in enumerate(counts)), denominator)*delta**2
        assert second == sum((k["q"]**2/12 for k in kernels), F(0))
    stats.update({
        "mesh_positions": len(counts), "positive_positions": sum(c > 0 for c in counts),
        "normalizing_integer_bits": denominator.bit_length(),
        "one_dimensional_integer_coefficients": sum(len(k["integers"]) for k in kernels),
        "exact_mass_symmetry_mean_second_third_moments": "PASS",
        "counting_scope": "Only coefficient recurrence and parity-prefix arithmetic; excludes normalization products, gcd, weight construction, mass/moment checks, prefixes and interval arithmetic.",
    })
    return counts, denominator, radius, stats


def exp_fixed(ctx, argument):
    """Use the frozen finite series after exact halving, then square."""
    fp = ctx.fp
    if argument == 0:
        return fp.one
    value, halves = abs(argument), 0
    while value >= F(1, 2):
        value /= 2
        halves += 1
    bound = ctx.helper.exp_step(value)
    for _ in range(halves):
        bound = fp.mul(bound, bound)
    return fp.div(fp.one, bound) if argument < 0 else bound


class ThreeBoxIntegral:
    def __init__(self, ctx, y, J, prefix, target_width, width_bits=44,
                 grid_bits=None, label=""):
        assert 3 <= J <= len(ctx.h)
        if target_width <= 0:
            raise ValueError("Requested absolute width must be positive.")
        self.ctx, self.fp, self.prefix = ctx, ctx.fp, prefix
        self.y, self.J, self.label = y, J, label
        self.target_width, self.width_bits = target_width, width_bits
        self.a, self.b = F(y), y*prod(ctx.ratios[:J])
        assert prefix.a == self.a and self.b <= prefix.b
        fp, old = self.fp, ctx.r17
        self.H = prefix.H
        hlo = [F(h[0], fp.unit) for h in ctx.h[:3]]
        self.normalizer = fp.scale(fp.mul(fp.mul(ctx.h[0], ctx.h[1]), ctx.h[2]), F(2))
        self.K3 = 8*self.H/prod(hlo)
        self.K1 = 2*self.H/hlo[0]
        self.q = [F(old.floor(F(h[0], fp.unit)*(1 << width_bits)), 1 << width_bits)
                  for h in ctx.h[3:J]]
        assert all(q > 0 for q in self.q)
        self.width_sum = sum((F(h[1], fp.unit)-q for h, q in zip(ctx.h[3:J], self.q)), F(0))
        self.width_error = self.K1*self.width_sum
        if J > 3 and self.width_error >= F(49, 100)*target_width:
            raise ValueError("Requested width is below the fixed tail-width/log-enclosure budget; increase width_bits and/or source precision.")
        self.grid_bits = 0 if J == 3 else (grid_bits if grid_bits is not None else 4)
        self.kernels = []
        self.grid_trials = []
        if J > 3:
            while True:
                delta = F(1, 1 << self.grid_bits)
                self.kernels = [cubic_kernel(q, delta) for q in self.q]
                error = self.K3*sum((k["error_coefficient"] for k in self.kernels), F(0))
                self.grid_trials.append(self.grid_bits)
                if grid_bits is not None or 2*(self.width_error+error) <= F(49, 50)*target_width:
                    break
                self.grid_bits += 1
        self.delta = F(1, 1 << self.grid_bits) if J > 3 else F(0)
        self.quantization_error = self.K3*sum((k["error_coefficient"] for k in self.kernels), F(0))
        self.counts, self.denominator, self.radius, self.operations = convolve_cubic(self.kernels)
        self.phase = sum(self.q, F(0))/2
        first_log = self.phase-self.radius*self.delta
        lo, hi = exp_fixed(ctx, first_log)
        step = ctx.helper.exp_step(self.delta) if self.radius else fp.one
        shifts = [(F(1), fp.zero, 1)]
        for ratio, h in zip(ctx.ratios[:3], ctx.h[:3]):
            shifts += [(r*ratio, fp.add(lh, h), -sign) for r, lh, sign in list(shifts)]
        self.atoms = {}
        displacement_max, inside, below = F(0), 0, 0
        for index, count in enumerate(self.counts):
            if count:
                t = F(y*lo, fp.unit)
                displacement = F(hi-lo, lo)
                displacement_max = max(displacement_max, displacement)
                ideal = first_log+index*self.delta
                log_t = fp.from_interval((ideal-displacement, ideal))
                current = []
                for ratio, hsum, sign in shifts:
                    threshold, lz = t*ratio, fp.add(log_t, hsum)
                    phi = None
                    if self.a <= threshold < self.b:
                        phi = prefix.at(threshold, lz)
                        inside += 1
                    elif threshold < self.a:
                        below += 1
                    current.append((threshold, lz, phi, sign))
                self.atoms[index] = current
            if index < len(self.counts)-1:
                lo = lo*step[0]//fp.unit
                hi = -(-(hi*step[1])//fp.unit)
        self.coordinate_error = self.K1*displacement_max
        self.total_error = self.width_error+self.quantization_error+self.coordinate_error
        self.error_fp = old.ceil(self.total_error*fp.unit)
        self.thresholds_inside, self.thresholds_below = inside, below
        self.queries, self.value_evaluations, self.term_evaluations = 0, 0, 0
        ctx.third_integrators.append(self)

    def value(self, index, left, right, pl, pr):
        fp = self.fp
        total, used = fp.zero, 0
        for threshold, lz, pz, sign in self.atoms[index]:
            if threshold >= right:
                continue
            lower = pl if threshold <= left else pz
            assert lower is not None
            d0, d1, d2 = [fp.sub(pr[j], lower[j]) for j in range(3)]
            term = fp.add(fp.sub(d2, fp.scale(fp.mul(lz, d1), F(2))),
                          fp.mul(fp.mul(lz, lz), d0))
            total = fp.add(total, term if sign == 1 else fp.neg(term))
            used += 1
        self.term_evaluations += used
        self.ctx.third_stats["eight_term_contributions_used"] += used
        return fp.div(total, self.normalizer)

    def integral(self, left, right):
        assert self.a <= left < right <= self.b
        pl, pr = self.prefix.at(left), self.prefix.at(right)
        low = high = 0
        for index, count in enumerate(self.counts):
            if count:
                value = self.value(index, left, right, pl, pr)
                low += count*value[0]
                high += count*value[1]
        qlow, qhigh = low//self.denominator, -(-high//self.denominator)
        iv = F(qlow-self.error_fp, self.fp.unit), F(qhigh+self.error_fp, self.fp.unit)
        assert iv[1]-iv[0] <= self.target_width
        self.queries += 1
        self.value_evaluations += len(self.atoms)
        self.ctx.third_stats["three_box_integral_queries"] += 1
        self.ctx.third_stats["three_box_values_used"] += len(self.atoms)
        return iv, {
            "positive_cubic_quadrature": self.ctx.r17.interval_out((F(qlow, self.fp.unit), F(qhigh, self.fp.unit))),
            "numerical_prefix_and_source_width_upper": self.ctx.r17.decimal(F(qhigh-qlow, self.fp.unit), True),
            "continuous_integral": self.ctx.r17.interval_out(iv),
            "continuous_interval_width_upper": self.ctx.r17.decimal(iv[1]-iv[0], True),
            "requested_absolute_width": str(self.target_width),
        }

    def report(self):
        old = self.ctx.r17
        return {
            "label": self.label, "y": self.y, "J": self.J,
            "physical_support": [str(self.a), str(self.b)],
            "continuous_boxes": 3, "tail_boxes_quantized": self.J-3,
            "tail_width_bits": self.width_bits, "coordinate_and_prefix_bits": self.fp.bits,
            "delta": str(self.delta), "grid_bits": self.grid_bits,
            "grid_bits_tried": self.grid_trials,
            "kernel_builds_including_grid_search": len(self.q)*len(self.grid_trials),
            "rational_tail_widths": list(map(str, self.q)),
            "center_shift": str(self.phase), "centered_grid_radius": self.radius,
            "positive_cubic_DP": self.operations,
            "third_derivative_bound": old.decimal(self.K3, True),
            "three_box_thresholds_prepared": 8*len(self.atoms),
            "thresholds_inside_source_support": self.thresholds_inside,
            "thresholds_below_source_support_clamped": self.thresholds_below,
            "root_measure_integral_queries": self.queries,
            "three_box_values_used": self.value_evaluations,
            "eight_term_contributions_used": self.term_evaluations,
            "error_payments": {
                "tail_width_error": old.decimal(self.width_error, True),
                "third_order_quantization_error": old.decimal(self.quantization_error, True),
                "log_coordinate_error": old.decimal(self.coordinate_error, True),
                "total_absolute_coupling_error": old.decimal(self.total_error, True),
                "numerical_source_prefix_width": "Retained separately in every integral interval.",
            },
            "conditional_subinterval_mass_divisions": 0,
        }
