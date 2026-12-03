"""Certified two-continuous-box / positive-hat integral engine.

The Round16 file is hash-checked and imported as a helper module.  Its main
program is never called, and no file is written in the previous directory.
All new numerical arithmetic uses integers and Fraction with outward bounds.
"""
from __future__ import annotations

from fractions import Fraction as F
from math import gcd, prod
from pathlib import Path
import hashlib
import json
import types


PREVIOUS_SOURCE = "enterprise-math@27c758e11b3d34d8da630223b6b36fbc382b5c97"
FROZEN_FILES = {
    "sampling/certify_positive_box_dp.py":
        "f6274d7beb87e8483be28c9fbb239c22f88c89e0415495b4aa7c4dd63500229e",
    "sampling/positive_box_dp_certificate.json":
        "d0cbbca0f7de87cd066884af098ef64bcad6aa0f9c0e1819c09b59ba54772476",
    "sampling/POSITIVE_BOX_DP_AND_UNNORMALIZED_WITNESS.md":
        "6bfbda400ac9cc6352463856837fe043dfb3570cf0493e625e5bf9c3bf17bb95",
}


def floor(q: F) -> int:
    return q.numerator // q.denominator


def ceil(q: F) -> int:
    return -(-q.numerator // q.denominator)


def decimal(q: F, upper: bool, digits: int = 25) -> str:
    integer = ceil(q*10**digits) if upper else floor(q*10**digits)
    sign = "-" if integer < 0 else ""
    a, b = divmod(abs(integer), 10**digits)
    return f"{sign}{a}.{b:0{digits}d}"


def interval_out(iv: tuple[F, F]) -> dict:
    assert iv[0] <= iv[1]
    return {"lower": decimal(iv[0], False), "upper": decimal(iv[1], True)}


class Fixed:
    def __init__(self, bits: int):
        self.bits = bits
        self.unit = 1 << bits
        self.zero = (0, 0)
        self.one = (self.unit, self.unit)

    def from_fraction(self, q: F) -> tuple[int, int]:
        return floor(q*self.unit), ceil(q*self.unit)

    def from_interval(self, iv: tuple[F, F]) -> tuple[int, int]:
        return floor(iv[0]*self.unit), ceil(iv[1]*self.unit)

    def fractions(self, iv: tuple[int, int]) -> tuple[F, F]:
        return F(iv[0], self.unit), F(iv[1], self.unit)

    @staticmethod
    def add(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        return a[0]+b[0], a[1]+b[1]

    @staticmethod
    def sub(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        return a[0]-b[1], a[1]-b[0]

    @staticmethod
    def neg(a: tuple[int, int]) -> tuple[int, int]:
        return -a[1], -a[0]

    def mul(self, a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        values = [x*y for x in a for y in b]
        return min(values)//self.unit, -(-max(values)//self.unit)

    @staticmethod
    def scale(a: tuple[int, int], q: F) -> tuple[int, int]:
        lo, hi = (a if q >= 0 else (a[1], a[0]))
        return (lo*q.numerator//q.denominator,
                -(-(hi*q.numerator)//q.denominator))

    def div(self, a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        assert 0 < b[0] <= b[1]
        lows = [x*self.unit//y for x in a for y in b]
        highs = [-(-(x*self.unit)//y) for x in a for y in b]
        return min(lows), max(highs)


class Context:
    """One shared frozen helper, prime source and log cache per replay."""
    def __init__(self, previous: Path):
        previous = previous.resolve()
        self.bindings = []
        blobs = {}
        for relative, expected in FROZEN_FILES.items():
            blob = (previous/relative).read_bytes()
            actual = hashlib.sha256(blob).hexdigest()
            if actual != expected:
                raise ValueError(f"Frozen predecessor mismatch: {relative}")
            blobs[relative] = blob
            self.bindings.append({
                "path": "previous/round16/"+relative,
                "sha256": expected, "status": "MATCH",
            })
        self.old_certificate = json.loads(blobs["sampling/positive_box_dp_certificate.json"])
        if self.old_certificate["script_sha256"] != FROZEN_FILES["sampling/certify_positive_box_dp.py"]:
            raise ValueError("Round16 certificate-to-helper binding mismatch")
        helper_path = previous/"sampling/certify_positive_box_dp.py"
        helper = types.ModuleType("frozen_round16_positive_box_helpers")
        helper.__file__ = str(helper_path)
        # compile/exec gives normal module import semantics without writing pyc
        # files in the frozen previous tree.  __name__ is not "__main__".
        exec(compile(blobs["sampling/certify_positive_box_dp.py"], str(helper_path), "exec"),
             helper.__dict__)
        self.helper = helper
        self.fp = Fixed(helper.FP_BITS)
        assert self.fp.unit == helper.UNIT and helper.FP_BITS == 96
        self.log_cache: dict[F, tuple[int, int]] = {F(1): (0, 0)}
        self.ratios = [F(4*j*(j+1)+1, 4*j*(j+1)) for j in range(1, 41)]
        self.h = [self.log(r) for r in self.ratios]
        self.prime_sources = None
        self.prefix_tables = []
        self.integrators = []
        self.stats = {
            "new_prime_sieves": 0,
            "complete_integer_source_prefix_upper": 0,
            "source_affine_requests": 0,
            "synthetic_affine_requests": 0,
            "new_prefix_tables": 0,
            "new_prefix_segments": 0,
            "new_prefix_evaluations": 0,
            "integral_queries": 0,
            "two_box_values_used_in_queries": 0,
            "four_term_contributions_used_in_queries": 0,
        }

    def log(self, q: F) -> tuple[int, int]:
        assert q >= 1
        if q not in self.log_cache:
            self.log_cache[q] = self.fp.from_interval(self.helper.log_iv(q))
        return self.log_cache[q]

    def prepare_prime_sources(self, upper: int) -> None:
        assert self.prime_sources is None
        self.prime_sources = self.helper.Sources(upper)
        self.stats["new_prime_sieves"] += 1
        self.stats["complete_integer_source_prefix_upper"] = upper

    def prime_affine(self, quarter: int) -> tuple[int, int, int, int]:
        self.stats["source_affine_requests"] += 1
        return self.prime_sources.affine(quarter)

    def synthetic_affine(self, quarter: int) -> tuple[int, int, int, int]:
        """g(t)=abs(t-1160)-80; kink is an exact quarter-grid endpoint."""
        self.stats["synthetic_affine_requests"] += 1
        A, C = (1080, -1) if quarter < 4*1160 else (-1240, 1)
        return A*self.fp.unit, A*self.fp.unit, C*self.fp.unit, C*self.fp.unit


class AffinePrefix:
    """Phi0 and centered Phi1 over an exact rational physical support."""
    def __init__(self, ctx: Context, a: F, b: F, affine, end_log: tuple[int, int], label: str):
        assert 1 <= a < b and (4*a).denominator == 1
        self.ctx, self.fp, self.a, self.b, self.label = ctx, ctx.fp, a, b, label
        fp = self.fp
        self.q0 = int(4*a)
        self.edges = [a]
        for q in range(self.q0+1, floor(4*b)+1):
            self.edges.append(F(q, 4))
        if self.edges[-1] < b:
            self.edges.append(b)
        self.logs = [ctx.log(t/a) if t != b else end_log for t in self.edges]
        self.coefficients = []
        self.phi0 = [fp.zero]
        self.phi1 = [fp.zero]
        self.H = F(0)
        self.L = F(0)
        self.minimum = None
        for index, (left, right) in enumerate(zip(self.edges, self.edges[1:])):
            q = floor(4*left)
            raw = affine(q)
            A, C = raw[:2], raw[2:]
            self.coefficients.append((A, C))
            self.L = max(self.L, F(abs(C[0]), fp.unit), F(abs(C[1]), fp.unit))
            for t in (left, right):
                value = fp.add(A, fp.scale(C, t))
                self.H = max(self.H, F(abs(value[0]), fp.unit), F(abs(value[1]), fp.unit))
                low = F(value[0], fp.unit)
                self.minimum = low if self.minimum is None else min(self.minimum, low)
            inc0, inc1 = self.increment(index, right, self.logs[index+1])
            self.phi0.append(fp.add(self.phi0[-1], inc0))
            self.phi1.append(fp.add(self.phi1[-1], inc1))
        self.cache = {t: (p0, p1) for t, p0, p1 in zip(self.edges, self.phi0, self.phi1)}
        ctx.stats["new_prefix_tables"] += 1
        ctx.stats["new_prefix_segments"] += len(self.coefficients)
        ctx.prefix_tables.append(self)

    def increment(self, index: int, right: F, lr: tuple[int, int]):
        fp = self.fp
        left, ll = self.edges[index], self.logs[index]
        A, C = self.coefficients[index]
        inc0 = fp.add(fp.mul(A, fp.sub(lr, ll)), fp.scale(C, right-left))
        square_difference = fp.sub(fp.mul(lr, lr), fp.mul(ll, ll))
        linear_difference = fp.sub(fp.scale(fp.sub(lr, fp.one), right),
                                   fp.scale(fp.sub(ll, fp.one), left))
        inc1 = fp.add(fp.scale(fp.mul(A, square_difference), F(1, 2)),
                      fp.mul(C, linear_difference))
        return inc0, inc1

    def at(self, t: F, log_relative: tuple[int, int] | None = None):
        assert self.a <= t <= self.b
        if t in self.cache:
            return self.cache[t]
        index = floor(4*t)-self.q0
        assert self.edges[index] <= t < self.edges[index+1]
        lr = log_relative if log_relative is not None else self.ctx.log(t/self.a)
        inc0, inc1 = self.increment(index, t, lr)
        value = (self.fp.add(self.phi0[index], inc0),
                 self.fp.add(self.phi1[index], inc1))
        self.cache[t] = value
        self.ctx.stats["new_prefix_evaluations"] += 1
        return value

    def report(self) -> dict:
        return {
            "label": self.label,
            "physical_support": [str(self.a), str(self.b)],
            "affine_segments": len(self.coefficients),
            "Phi0_Phi1_boundary_pairs": len(self.edges),
            "additional_cached_prefix_points": len(self.cache)-len(self.edges),
            "local_absolute_value_upper": decimal(self.H, True),
            "local_Lipschitz_upper": decimal(self.L, True),
            "local_function_lower": decimal(self.minimum, False),
            "Phi1_convention": "integral G(t) log(t/a) dt/t, a = support left endpoint",
            "fixed_point_bits": self.fp.bits,
        }


def hat_kernel(q: F, delta: F) -> dict:
    """Exact rational integrated hat weights, cleared to primitive integers."""
    assert q > 0 and delta > 0
    ratio = q/delta
    m = floor(ratio)
    r = ratio-m
    if m == 0:
        weights = [1-r/2, r/2]
    else:
        weights = [delta/(2*q)]
        weights.extend([delta/q]*(m-1))
        weights.extend([
            (delta/q)*(F(1, 2)+r-r*r/2),
            delta*r*r/(2*q),
        ])
    while weights and weights[-1] == 0:
        weights.pop()
    assert all(w >= 0 for w in weights) and sum(weights) == 1
    mean = sum((i*delta*w for i, w in enumerate(weights)), F(0))
    second = sum(((i*delta)**2*w for i, w in enumerate(weights)), F(0))
    variance_error = (delta**3/q)*(F(m, 6)+r*r/2-r**3/3)
    assert mean == q/2
    assert second == q*q/3+variance_error
    assert 0 <= variance_error <= delta*delta/4
    denominator = 1
    for w in weights:
        denominator = denominator*w.denominator//gcd(denominator, w.denominator)
    integers = [int(w*denominator) for w in weights]
    common = denominator
    for v in integers:
        common = gcd(common, v)
    denominator //= common
    integers = [v//common for v in integers]
    assert sum(integers) == denominator
    return {
        "q": q, "delta": delta, "m": m, "r": r,
        "integers": integers, "denominator": denominator,
        "variance_error": variance_error,
        "middle": integers[1] if m >= 2 else 0,
    }


def convolve_hats(kernels: list[dict]) -> tuple[list[int], int, dict]:
    counts = [1]
    denominator = 1
    stats = {"coefficient_updates": 0, "integer_additions": 0,
             "integer_subtractions": 0, "integer_multiplications": 0}
    for kernel in kernels:
        old = counts
        coeff = kernel["integers"]
        m = kernel["m"]
        counts = [0]*(len(old)+len(coeff)-1)
        middle_sum = 0
        for index in range(len(counts)):
            if m >= 2:
                incoming, outgoing = index-1, index-m
                if 0 <= incoming < len(old):
                    middle_sum += old[incoming]
                    stats["integer_additions"] += 1
                if 0 <= outgoing < len(old):
                    middle_sum -= old[outgoing]
                    stats["integer_subtractions"] += 1
                value = kernel["middle"]*middle_sum
                stats["integer_multiplications"] += 1
            else:
                value = 0
            positions = (0, 1) if m == 0 else (0, m, m+1)
            for position in positions:
                source = index-position
                if position < len(coeff) and 0 <= source < len(old):
                    value += coeff[position]*old[source]
                    stats["integer_multiplications"] += 1
                    stats["integer_additions"] += 1
            assert value >= 0
            counts[index] = value
        denominator *= kernel["denominator"]
        stats["coefficient_updates"] += len(counts)
        assert sum(counts) == denominator
    if kernels:
        delta = kernels[0]["delta"]
        expected_mean = sum((k["q"]/2 for k in kernels), F(0))
        expected_variance = sum((k["q"]**2/12+k["variance_error"] for k in kernels), F(0))
        actual_mean = delta*F(sum(i*c for i, c in enumerate(counts)), denominator)
        actual_second = delta*delta*F(sum(i*i*c for i, c in enumerate(counts)), denominator)
        assert actual_mean == expected_mean
        assert actual_second == expected_variance+expected_mean**2
    stats.update({
        "mesh_positions": len(counts),
        "normalizing_integer_bits": denominator.bit_length(),
        "one_dimensional_integer_coefficients": sum(len(k["integers"]) for k in kernels),
        "exact_mass_mean_second_moment": "PASS",
    })
    return counts, denominator, stats


class TwoBoxIntegral:
    """One fixed original positive-box measure; all physical interval queries."""
    def __init__(self, ctx: Context, y: int, J: int, prefix: AffinePrefix,
                 target_width: F, width_bits: int = 44, grid_bits: int | None = None,
                 label: str = ""):
        assert 2 <= J <= len(ctx.h)
        if target_width <= 0:
            raise ValueError("Requested absolute width must be positive.")
        self.ctx, self.fp, self.prefix = ctx, ctx.fp, prefix
        self.y, self.J, self.label = y, J, label
        self.target_width, self.width_bits = target_width, width_bits
        self.a, self.b = F(y), y*prod(ctx.ratios[:J])
        assert prefix.a == self.a and self.b <= prefix.b
        fp = self.fp
        self.h1, self.h2 = ctx.h[:2]
        h1lo, h2lo = F(self.h1[0], fp.unit), F(self.h2[0], fp.unit)
        self.normalizer = fp.mul(self.h1, self.h2)
        self.H = prefix.H
        self.q = [F(floor(F(h[0], fp.unit)*(1 << width_bits)), 1 << width_bits)
                  for h in ctx.h[2:J]]
        assert all(q > 0 for q in self.q)
        self.width_sum = sum((F(h[1], fp.unit)-q for h, q in zip(ctx.h[2:J], self.q)), F(0))
        self.width_error = 2*self.H*self.width_sum/h1lo
        if J > 2 and self.width_error >= F(49, 100)*target_width:
            raise ValueError(
                "Requested absolute width is below the fixed tail-width/log-enclosure "
                "budget; increase width_bits and/or source precision before grid refinement."
            )
        self.grid_bits = 0 if J == 2 else (grid_bits if grid_bits is not None else 4)
        if J > 2 and grid_bits is None:
            while True:
                delta = F(1, 1 << self.grid_bits)
                trial = self.width_error+(J-2)*self.H*delta*delta/(2*h1lo*h2lo)
                if 2*trial <= F(49, 50)*target_width:
                    break
                self.grid_bits += 1
        self.delta = F(1, 1 << self.grid_bits) if J > 2 else F(0)
        self.quantization_error = ((J-2)*self.H*self.delta*self.delta/(2*h1lo*h2lo)
                                   if J > 2 else F(0))
        self.kernels = [hat_kernel(q, self.delta) for q in self.q]
        self.counts, self.denominator, self.operations = convolve_hats(self.kernels)
        assert sum(self.counts) == self.denominator
        self.N = len(self.counts)-1
        if J > 2:
            assert self.N <= sum(ceil(q/self.delta) for q in self.q)
        lo = hi = fp.unit
        if self.N:
            step_lo, step_hi = ctx.helper.exp_step(self.delta)
        max_log_displacement = F(0)
        self.atoms = []
        prefixes = [(F(1), fp.zero, 1)]
        for ratio, h in zip(ctx.ratios[:2], ctx.h[:2]):
            prefixes += [(r*ratio, fp.add(lh, h), -sign) for r, lh, sign in list(prefixes)]
        thresholds_inside = 0
        for index in range(self.N+1):
            t = F(y*lo, fp.unit)
            displacement = F(hi-lo, lo)
            max_log_displacement = max(max_log_displacement, displacement)
            log_t = fp.from_interval((index*self.delta-displacement, index*self.delta))
            current = []
            for ratio, hsum, sign in prefixes:
                threshold = t*ratio
                lz = fp.add(log_t, hsum)
                phi = None
                if self.a <= threshold < self.b:
                    phi = prefix.at(threshold, lz)
                    thresholds_inside += 1
                current.append((threshold, lz, phi, sign))
            self.atoms.append(current)
            if index < self.N:
                lo = lo*step_lo//fp.unit
                hi = -(-(hi*step_hi)//fp.unit)
        self.log_coordinate_error = max_log_displacement
        self.coordinate_error = 2*self.H*max_log_displacement/h1lo
        self.total_error = self.width_error+self.quantization_error+self.coordinate_error
        self.error_fp = ceil(self.total_error*fp.unit)
        self.thresholds_inside = thresholds_inside
        self.queries = 0
        self.two_box_evaluations = 0
        self.term_evaluations = 0
        ctx.integrators.append(self)

    def two_box_value(self, index: int, left: F, right: F, pl, pr):
        fp = self.fp
        total = fp.zero
        used = 0
        for threshold, lz, pz, sign in self.atoms[index]:
            if threshold >= right:
                continue
            lower = pl if threshold <= left else pz
            assert lower is not None
            difference0, difference1 = fp.sub(pr[0], lower[0]), fp.sub(pr[1], lower[1])
            value = fp.sub(difference1, fp.mul(lz, difference0))
            total = fp.add(total, value if sign == 1 else fp.neg(value))
            used += 1
        self.term_evaluations += used
        self.ctx.stats["four_term_contributions_used_in_queries"] += used
        return fp.div(total, self.normalizer)

    def integral(self, left: F, right: F) -> tuple[tuple[F, F], dict]:
        assert self.a <= left < right <= self.b
        pl = self.prefix.at(left)
        pr = self.prefix.at(right)
        low = high = 0
        for index, count in enumerate(self.counts):
            value = self.two_box_value(index, left, right, pl, pr)
            low += count*value[0]
            high += count*value[1]
        qlow, qhigh = low//self.denominator, -(-high//self.denominator)
        iv = (F(qlow-self.error_fp, self.fp.unit), F(qhigh+self.error_fp, self.fp.unit))
        assert iv[0] <= iv[1]
        assert iv[1]-iv[0] <= self.target_width
        self.queries += 1
        self.two_box_evaluations += len(self.counts)
        self.ctx.stats["integral_queries"] += 1
        self.ctx.stats["two_box_values_used_in_queries"] += len(self.counts)
        return iv, {
            "positive_hat_quadrature": interval_out((F(qlow, self.fp.unit), F(qhigh, self.fp.unit))),
            "numerical_prefix_and_source_width_upper": decimal(F(qhigh-qlow, self.fp.unit), True),
            "continuous_integral": interval_out(iv),
            "continuous_interval_width_upper": decimal(iv[1]-iv[0], True),
            "requested_absolute_width": str(self.target_width),
        }

    def report(self) -> dict:
        return {
            "label": self.label, "y": self.y, "J": self.J,
            "physical_support": [str(self.a), str(self.b)],
            "continuous_boxes": 2,
            "tail_boxes_quantized": self.J-2,
            "tail_width_bits": self.width_bits,
            "coordinate_and_prefix_bits": self.fp.bits,
            "delta": str(self.delta),
            "grid_bits": self.grid_bits,
            "rational_tail_widths": [str(q) for q in self.q],
            "positive_hat_DP": self.operations,
            "two_box_thresholds_prepared": 4*len(self.counts),
            "two_box_thresholds_inside_source_support": self.thresholds_inside,
            "root_measure_integral_queries": self.queries,
            "two_box_continuous_values_used": self.two_box_evaluations,
            "four_term_contributions_used": self.term_evaluations,
            "error_payments": {
                "tail_width_error": decimal(self.width_error, True),
                "second_order_quantization_error": decimal(self.quantization_error, True),
                "log_coordinate_error": decimal(self.coordinate_error, True),
                "total_absolute_coupling_error": decimal(self.total_error, True),
                "note": "Numerical source/prefix interval width is additionally retained in each query.",
            },
            "conditional_subinterval_mass_divisions": 0,
        }
