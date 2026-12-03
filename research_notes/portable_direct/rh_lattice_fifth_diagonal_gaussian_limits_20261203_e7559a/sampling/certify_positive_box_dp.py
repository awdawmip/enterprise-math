#!/usr/bin/env python3
"""Exact finite checks for positive box DP and unnormalized witness bisection.

All source weights are those of the ordinary-prime original G.  The negative
witness exercise is explicitly synthetic.  Arithmetic is integer/Fraction;
logarithms and exponentials have finite series with rigorous tails.  No old
certificate is regenerated, and no zero data or RH assumption is used.
"""
from __future__ import annotations

import argparse
from bisect import bisect_left
from fractions import Fraction as F
import hashlib
from itertools import product
import json
from math import factorial, isqrt, prod
from pathlib import Path


FP_BITS = 96
UNIT = 1 << FP_BITS
LOG_TERMS = 40
COUNTERS = {"log_series_calls": 0, "exp_series_calls": 0}


def ceil(q: F) -> int:
    return -(-q.numerator // q.denominator)


def dec(q: F, upper: bool, digits: int = 25) -> str:
    z = q * 10**digits
    n = ceil(z) if upper else z.numerator // z.denominator
    sign = "-" if n < 0 else ""
    n = abs(n)
    a, b = divmod(n, 10**digits)
    return f"{sign}{a}.{b:0{digits}d}"


def out(iv: tuple[F, F]) -> dict:
    assert iv[0] <= iv[1]
    return {"lower": dec(iv[0], False), "upper": dec(iv[1], True)}


def add(x: tuple[F, F], y: tuple[F, F]) -> tuple[F, F]:
    return x[0]+y[0], x[1]+y[1]


def scale(x: tuple[F, F], q: F) -> tuple[F, F]:
    return (q*x[0], q*x[1]) if q >= 0 else (q*x[1], q*x[0])


def mul(x: tuple[F, F], y: tuple[F, F]) -> tuple[F, F]:
    values = [a*b for a in x for b in y]
    return min(values), max(values)


def divide(x: tuple[F, F], y: tuple[F, F]) -> tuple[F, F]:
    assert 0 < y[0] <= y[1]
    values = [a/b for a in x for b in y]
    return min(values), max(values)


def raw_log(q: F, terms: int = LOG_TERMS) -> tuple[F, F]:
    """For q >= 1; callers reduce large q for practical convergence."""
    assert q >= 1
    COUNTERS["log_series_calls"] += 1
    z = (q-1)/(q+1)
    z2, term, total = z*z, z, F(0)
    for j in range(terms):
        total += term/(2*j+1)
        term *= z2
    lo = 2*total
    tail = 2*term/((2*terms+1)*(1-z2))
    return lo, lo+tail


LOG2: tuple[F, F] | None = None


def log_iv(q: F, terms: int = LOG_TERMS) -> tuple[F, F]:
    global LOG2
    assert q >= 1
    power = 0
    reduced = q
    while reduced >= 2:
        reduced /= 2
        power += 1
    base = raw_log(reduced, terms)
    if power:
        if terms == LOG_TERMS:
            if LOG2 is None:
                LOG2 = raw_log(F(2))
            log2 = LOG2
        else:
            log2 = raw_log(F(2), terms)
        return add(base, scale(log2, F(power)))
    return base


def fixed(iv: tuple[F, F]) -> tuple[int, int]:
    return (iv[0]*UNIT).numerator // (iv[0]*UNIT).denominator, ceil(iv[1]*UNIT)


def exp_step(delta: F, degree: int = 12) -> tuple[int, int]:
    COUNTERS["exp_series_calls"] += 1
    assert 0 < delta < 1
    lower = sum((delta**j/factorial(j) for j in range(degree+1)), F(0))
    first = delta**(degree+1)/factorial(degree+1)
    tail = first/(1-delta/(degree+2))
    return fixed((lower, lower+tail))


def box_counts(sizes: list[int]) -> tuple[list[int], dict]:
    counts = [1]
    updates = adds = subs = 0
    for m in sizes:
        assert m >= 1
        previous = counts
        counts = [0]*(len(previous)+m-1)
        rolling = 0
        for s in range(len(counts)):
            if s < len(previous):
                rolling += previous[s]
                adds += 1
            if m <= s < m+len(previous):
                rolling -= previous[s-m]
                subs += 1
            counts[s] = rolling
            assert rolling >= 0
        updates += len(counts)
    denominator = prod(sizes)
    N = len(counts)-1
    assert sum(counts) == denominator
    assert counts == counts[::-1]
    first = sum(s*c for s, c in enumerate(counts))
    second = sum(s*s*c for s, c in enumerate(counts))
    assert 2*first == denominator*N
    assert F(second, denominator)-F(N*N, 4) == sum((F(m*m-1, 12) for m in sizes), F(0))
    return counts, {
        "coefficient_updates": updates,
        "integer_additions": adds,
        "integer_subtractions": subs,
        "mesh_positions": N+1,
        "normalizing_integer_bits": denominator.bit_length(),
        "exact_mass_symmetry_first_second_moments": "PASS",
    }


class Sources:
    def __init__(self, upper: int):
        self.upper = upper
        prime = bytearray(b"\1")*(upper+1)
        prime[0:2] = b"\0\0"
        for p in range(2, isqrt(upper)+1):
            if prime[p]:
                prime[p*p:upper+1:p] = b"\0"*((upper-p*p)//p+1)
        self.primes = [p for p in range(2, upper+1) if prime[p]]
        self.Blo = [0]
        self.Bhi = [0]
        self.Clo = [0]
        self.Chi = [0]
        for n in range(1, upper+1):
            if prime[n]:
                ll, lh = fixed(log_iv(F(n)))
                bl, bh = UNIT-lh, UNIT-ll
            else:
                bl = bh = UNIT
            self.Blo.append(self.Blo[-1]+bl)
            self.Bhi.append(self.Bhi[-1]+bh)
            self.Clo.append(self.Clo[-1]+bl//n)
            self.Chi.append(self.Chi[-1]-(-bh//n))

    def affine(self, quarter: int) -> tuple[int, int, int, int]:
        i, j, n = quarter//4, quarter//2, quarter
        assert 0 <= i <= j <= n <= self.upper
        al = 3*self.Blo[j]-self.Bhi[n]-2*self.Bhi[i]
        ah = 3*self.Bhi[j]-self.Blo[n]-2*self.Blo[i]
        cl = 2*self.Clo[i]-6*self.Chi[j]+4*self.Clo[n]
        ch = 2*self.Chi[i]-6*self.Clo[j]+4*self.Chi[n]
        return al, ah, cl, ch


class PositiveBox:
    def __init__(self, y: int, J: int, grid_bits: int, sources: Sources, h: list[tuple[F, F]]):
        self.y, self.J, self.grid_bits = y, J, grid_bits
        self.delta = F(1, 1 << grid_bits)
        self.ratios = [F(4*j*(j+1)+1, 4*j*(j+1)) for j in range(1, J+1)]
        self.R = prod(self.ratios)
        self.a, self.b = F(y), y*self.R
        self.h1 = h[0]
        self.sizes = []
        for low, high in h[:J]:
            # A finite lower enclosure; no exact log-versus-grid equality test.
            hlo = F((low*UNIT).numerator//(low*UNIT).denominator, UNIT)
            assert 0 <= hlo <= low <= high <= hlo+self.delta
            self.sizes.append(1+(hlo/self.delta).numerator//(hlo/self.delta).denominator)
        self.counts, self.operations = box_counts(self.sizes)
        self.denominator = prod(self.sizes)
        self.N = len(self.counts)-1
        assert self.delta*self.N <= sum((v[0] for v in h[:J]), F(0)) < F(1, 4)
        self.eta = 2*J*self.delta
        step_lo, step_hi = exp_step(self.delta)
        lo = hi = UNIT
        max_width = 0
        self.nodes = []  # exact rational physical nodes: integer / UNIT
        self.mass = [0]
        self.moment = [0]
        for s, count in enumerate(self.counts):
            node = y*lo
            assert self.a <= F(node, UNIT) <= self.b
            self.nodes.append(node)
            self.mass.append(self.mass[-1]+count)
            self.moment.append(self.moment[-1]+count*node)
            max_width = max(max_width, hi-lo)
            if s < self.N:
                lo = lo*step_lo//UNIT
                hi = -(-(hi*step_hi)//UNIT)
        assert all(a < b for a, b in zip(self.nodes, self.nodes[1:]))
        self.tau = F(y*max_width, UNIT)
        self.omega = self.b*self.eta+self.tau
        self.affines = {}
        L = H = F(0)
        minimum = None
        for q in range((4*self.a).numerator//(4*self.a).denominator,
                       (4*self.b).numerator//(4*self.b).denominator+1):
            A = sources.affine(q)
            self.affines[q] = A
            al, ah, cl, ch = A
            L = max(L, F(abs(cl), UNIT), F(abs(ch), UNIT))
            left, right = max(self.a, F(q, 4)), min(self.b, F(q+1, 4))
            if left <= right:
                for t in (left, right):
                    gl, gh = F(al, UNIT)+F(cl, UNIT)*t, F(ah, UNIT)+F(ch, UNIT)*t
                    H = max(H, abs(gl), abs(gh))
                    minimum = gl if minimum is None else min(minimum, gl)
        self.L, self.H, self.G_min = L, H, minimum
        self.D = 1/(self.a*self.h1[0])
        self.root_error = L*self.omega
        self.truncated_error = (L+4*H*self.D)*self.omega
        assert self.G_min is not None and self.G_min > 0

    def quadrature(self, a: F, b: F) -> tuple[tuple[F, F], int]:
        assert self.a <= a < b <= self.b
        start = bisect_left(self.nodes, a*UNIT)
        stop = bisect_left(self.nodes, b*UNIT)
        if b == self.b:
            assert stop == len(self.nodes)
        lo = hi = 0
        occupied = 0
        s = start
        while s < stop:
            q = 4*self.nodes[s]//UNIT
            end = min(stop, bisect_left(self.nodes, F((q+1)*UNIT, 4)))
            assert s < end
            al, ah, cl, ch = self.affines[q]
            mass = self.mass[end]-self.mass[s]
            moment = self.moment[end]-self.moment[s]
            lo += al*mass*UNIT+cl*moment
            hi += ah*mass*UNIT+ch*moment
            occupied += 1
            s = end
        denominator = self.denominator*UNIT*UNIT
        return (F(lo, denominator), F(hi, denominator)), occupied

    def integral(self, a: F, b: F) -> tuple[tuple[F, F], dict]:
        q, occupied = self.quadrature(a, b)
        error = self.root_error if (a, b) == (self.a, self.b) else self.truncated_error
        return (q[0]-error, q[1]+error), {
            "discrete_positive_quadrature": out(q),
            "certified_absolute_error_upper": dec(error, True),
            "occupied_original_affine_pieces": occupied,
        }


def analytic_low_box(box: PositiveBox, a: F, b: F) -> tuple[F, F]:
    """Independent original continuous formula, used ONLY for J=1 or 2."""
    assert box.J in (1, 2)
    cuts = {a, b}
    for q in range(ceil(4*a), ceil(4*b)):
        t = F(q, 4)
        if a < t < b:
            cuts.add(t)
    subset_points = [(F(box.y), 1)]
    for r in box.ratios:
        subset_points += [(t*r, -sign) for t, sign in list(subset_points)]
    for t, sign in subset_points:
        if a < t < b:
            cuts.add(t)
    edges = sorted(cuts)
    total = (F(0), F(0))
    for left, right in zip(edges, edges[1:]):
        q = (4*left).numerator//(4*left).denominator
        al, ah, cl, ch = box.affines[q]
        A, C = (F(al, UNIT), F(ah, UNIT)), (F(cl, UNIT), F(ch, UNIT))
        for t, sign in subset_points:
            if t > left:
                continue
            if box.J == 1:
                term = add(mul(A, log_iv(right/left)), scale(C, right-left))
            else:
                ll, lr = log_iv(left/t), log_iv(right/t)
                # ∫ (A+Cx) log(x/t) dx/x, with both logarithms >= 0.
                square_diff = add(scale(mul(lr, lr), F(1, 2)), scale(mul(ll, ll), F(-1, 2)))
                linear = add(scale(add(lr, (F(-1), F(-1))), right),
                             scale(add(ll, (F(-1), F(-1))), -left))
                term = add(mul(A, square_diff), mul(C, linear))
            total = add(total, scale(term, F(sign)))
    normalizer = (F(1), F(1))
    for r in box.ratios:
        normalizer = mul(normalizer, log_iv(r))
    return divide(total, normalizer)


def one_case(y: int, J: int, grid_bits: int, sources: Sources, h: list[tuple[F, F]]) -> dict:
    box = PositiveBox(y, J, grid_bits, sources, h)
    width = box.b-box.a
    query_ranges = [
        ("full", box.a, box.b),
        ("left_half", box.a, box.a+width/2),
        ("middle_half", box.a+width/4, box.a+3*width/4),
        ("right_eighth", box.b-width/8, box.b),
    ]
    results = []
    for label, a, b in query_ranges:
        iv, details = box.integral(a, b)
        item = {"label": label, "physical_interval": [str(a), str(b)],
                "continuous_box_integral": out(iv), **details}
        if J <= 2:
            reference = analytic_low_box(box, a, b)
            assert iv[0] <= reference[0] <= reference[1] <= iv[1]
            item["independent_continuous_formula"] = out(reference)
            item["reference_inclusion"] = "PASS"
        results.append(item)
    return {
        "input_kind": "ACTUAL_ORDINARY_PRIME_ORIGINAL_G",
        "y": y, "J": J, "delta": str(box.delta), "R_J": str(box.R),
        "physical_support": [str(box.a), str(box.b)],
        "discrete_box_sizes": box.sizes,
        "subset_formula_cardinality_not_enumerated_for_this_DP": str(2**J),
        "positive_convolution": box.operations,
        "coordinate_fixed_point_bits": FP_BITS,
        "coordinate_absolute_error_upper": dec(box.tau, True),
        "coupling_physical_distance_upper": dec(box.omega, True),
        "certified_local_Lipschitz_upper": dec(box.L, True),
        "certified_local_absolute_value_upper": dec(box.H, True),
        "certified_local_G_strict_lower": dec(box.G_min, False),
        "probability_density_upper": dec(box.D, True),
        "original_affine_pieces_available": len(box.affines),
        "integral_queries": results,
        "status": "PASS",
    }


def synthetic_integral(a: F, b: F, terms: int) -> tuple[F, F]:
    """g(t)=abs(t-1087)-96, unnormalized by subinterval mass."""
    assert F(1024) <= a < b <= F(1152)
    cuts = sorted({a, b} | ({F(1087)} if a < 1087 < b else set()))
    total = (F(0), F(0))
    for left, right in zip(cuts, cuts[1:]):
        A, C = (F(991), F(-1)) if right <= 1087 else (F(-1183), F(1))
        total = add(total, add(scale(log_iv(right/left, terms), A),
                               (C*(right-left), C*(right-left))))
    return divide(total, log_iv(F(9, 8), terms))


def synthetic_query(a: F, b: F, epsilon: F) -> tuple[tuple[F, F], int]:
    terms = 1
    while True:
        iv = synthetic_integral(a, b, terms)
        if iv[1]-iv[0] <= epsilon:
            return iv, terms
        terms *= 2


def witness_check() -> dict:
    a, b, B, L, C = F(1024), F(1152), F(48), F(1), F(3)
    assert B >= 8*L*C
    root, root_terms = synthetic_query(a, b, B/4)
    assert root[1] <= -B
    depth = 0
    while (b-a)/2**depth > B/(8*L*C):
        depth += 1
    original_width = b-a
    trace = []
    scaled_upper = -B
    for level in range(1, depth+1):
        epsilon = B/(8*(depth+1)*2**level)
        mid = (a+b)/2
        left, lt = synthetic_query(a, mid, epsilon)
        right, rt = synthetic_query(mid, b, epsilon)
        choose_left = left[1] <= right[1]
        chosen = left if choose_left else right
        scaled_upper += 2**level*epsilon
        assert 2**level*chosen[1] <= scaled_upper
        trace.append({
            "level": level,
            "parent_interval": [str(a), str(b)],
            "absolute_width_requested": str(epsilon),
            "left_root_measure_integral": out(left),
            "right_root_measure_integral": out(right),
            "log_terms_left_right": [lt, rt],
            "chosen": "left" if choose_left else "right",
            "scaled_integral_propagated_upper": str(scaled_upper),
        })
        if choose_left:
            b = mid
        else:
            a = mid
    midpoint = (a+b)/2
    n = (midpoint+F(1, 2)).numerator//(midpoint+F(1, 2)).denominator
    value = F(abs(n-1087)-96)
    assert b-a <= B/(8*L*C)
    assert value < -B/(2*C)
    epsilon_min = B/(8*(depth+1)*2**depth)
    assert epsilon_min > B*B/(128*L*C*original_width*(depth+1))
    return {
        "input_kind": "SYNTHETIC_PIECEWISE_AFFINE_NOT_PRIME_G",
        "function": "g(t)=abs(t-1087)-96",
        "root_box_ratio": "9/8",
        "root_interval": ["1024", "1152"],
        "B_L_C": [str(B), str(L), str(C)],
        "root_integral": out(root), "root_log_terms": root_terms,
        "depth": depth, "signed_integral_queries": 2*depth,
        "smallest_requested_absolute_width": str(epsilon_min),
        "conditional_mass_divisions": 0,
        "trace": trace,
        "final_interval": [str(a), str(b)],
        "integer_witness": n, "exact_g_at_witness": str(value),
        "required_strict_upper": str(-B/(2*C)),
        "status": "PASS",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("positive_box_dp_certificate.json"))
    args = parser.parse_args()
    small_sizes = [1, 2, 3, 5]
    small, small_ops = box_counts(small_sizes)
    enumerated = [0]*len(small)
    for indices in product(*(range(m) for m in small_sizes)):
        enumerated[sum(indices)] += 1
    assert enumerated == small

    specifications = [(16, 1, 14), (16, 2, 14), (512, 40, 18)]
    ratios = [F(4*j*(j+1)+1, 4*j*(j+1)) for j in range(1, 41)]
    h = [log_iv(r) for r in ratios]
    assert h[0][0] > F(1, 9)
    assert sum((v[1] for v in h), F(0)) < F(1, 4)
    source_upper = max(ceil(4*y*prod(ratios[:J])) for y, J, _ in specifications)
    sources = Sources(source_upper)
    cases = [one_case(y, J, bits, sources, h) for y, J, bits in specifications]
    witness = witness_check()
    prime_blob = (",".join(map(str, sources.primes))+"\n").encode()
    result = {
        "schema": "EM_POSITIVE_BOX_INTEGER_DP_UNNORMALIZED_WITNESS_V1",
        "status": "PASS",
        "scientific_predecessor": "enterprise-math@c613a8406ae602098475ec5e7b92d95db848271c",
        "arithmetic": "Python int and Fraction; finite logarithm and exponential series; outward rounding",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "small_discrete_crosscheck": {
            "box_sizes": small_sizes, "enumerated_tuples": prod(small_sizes),
            "integer_counts": small, "operations": small_ops, "status": "PASS",
        },
        "actual_prime_G_box_cases": cases,
        "unnormalized_witness": witness,
        "costs": {
            "new_prime_sieves": 1,
            "complete_integer_source_prefix_upper": source_upper,
            "ordinary_prime_source_count": len(sources.primes),
            "ordered_prime_list_sha256": hashlib.sha256(prime_blob).hexdigest(),
            "box_logarithm_inputs": 40,
            "finite_log_series_evaluations_including_independent_checks": COUNTERS["log_series_calls"],
            "finite_exp_series_evaluations": COUNTERS["exp_series_calls"],
            "DP_coefficient_updates": sum(c["positive_convolution"]["coefficient_updates"] for c in cases),
            "internal_rational_coordinate_positions": sum(c["positive_convolution"]["mesh_positions"] for c in cases),
            "actual_G_integral_queries": sum(len(c["integral_queries"]) for c in cases),
            "actual_G_external_point_oracle_queries": 0,
            "actual_G_affine_data_used": True,
            "independent_low_box_continuous_integrals": 8,
            "high_box_subset_terms_generated": 0,
            "old_certificate_generations": 0,
            "zeta_zero_queries": 0,
        },
        "scope": "Finite positive-box evaluation for the original ordinary-prime G and a separately labeled synthetic negative-witness test; no unbounded sign or exception estimate is asserted by these computations",
        "formal_status": "Author proof and exact finite check; not independent Review or formal Result",
    }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({
        "status": result["status"], "source_upper": source_upper,
        "prime_count": len(sources.primes),
        "high_box_J": cases[-1]["J"],
        "high_box_mesh_positions": cases[-1]["positive_convolution"]["mesh_positions"],
        "high_box_integral": cases[-1]["integral_queries"][0]["continuous_box_integral"],
        "synthetic_witness": witness["integer_witness"],
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
