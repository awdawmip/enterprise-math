#!/usr/bin/env python3
"""Exact variable-ratio kernel checks and outward bias constants."""
import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from math import isqrt
from pathlib import Path
import sys
sys.dont_write_bytecode = True


def locate(root, name):
    found = list(root.rglob(name))
    if len(found) != 1:
        raise ValueError((name, len(found)))
    return found[0]


def omega(a, x, t):
    if x < t <= a*x:
        return a/(a-1)*(1-x/t)
    if a*x < t < a*a*x:
        return (a*a*x/t-1)/(a-1)
    return F(0)


def primitive_mellin(A, B, s, x):
    return A*x**(1-s)/(1-s)-B*x**(-s)/s


def exact_checks(inputs):
    counts = {"rational_geometries": 0, "full_road_source_pulses": 0,
              "past_and_boundary_cancellations": 0, "mellin_moments": 0,
              "nonnegative_kernel_probes": 0, "square_coefficient_integrals": 0}
    geometries = sorted({F(j, d) for d in range(1, 5) for j in range(1, 17)})
    for a in map(F, inputs["geometry_ratios"]):
        for x in geometries:
            counts["rational_geometries"] += 1
            limit = (a*a*x).__ceil__()+2
            for m in range(1, limit+1):
                hinge = lambda y: max(y/F(m)-1, F(0))
                value = ((a+1)*hinge(a*x)-a*hinge(x)-hinge(a*a*x))/(a-1)
                assert value == -omega(a, x, F(m))
                counts["full_road_source_pulses"] += 1
                if m <= x or m >= a*a*x:
                    assert value == 0
                    counts["past_and_boundary_cancellations"] += 1
            for t in [x, a*x, a*a*x, (x+a*x)/2, (a*x+a*a*x)/2]:
                assert 0 <= omega(a, x, t) <= 1
                counts["nonnegative_kernel_probes"] += 1
        for m in range(1, 13):
            m = F(m)
            for s in inputs["mellin_exponents"]:
                left = primitive_mellin(a*a/((a-1)*m), -1/(a-1), s, m/a)
                left -= primitive_mellin(a*a/((a-1)*m), -1/(a-1), s, m/(a*a))
                right = primitive_mellin(-a/((a-1)*m), a/(a-1), s, m)
                right -= primitive_mellin(-a/((a-1)*m), a/(a-1), s, m/a)
                target = m**(-s)*a*(a**s-1)*(a**(s-1)-1)/((a-1)*s*(s-1))
                assert left+right == target
                counts["mellin_moments"] += 1
    for root in [F(5,4), F(3,2), F(7,4), F(2), F(3), F(4), F(5)]:
        a = root*root
        first = a/(a-1)*(root+1/root-2)
        second = ((-a*a/a-a)-(-a*a/root-root))/(a-1)
        target = 2*root*(root-1)/(root+1)
        assert first+second == target
        counts["square_coefficient_integrals"] += 1
    return counts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--previous", type=Path, required=True)
    parser.add_argument("--inputs", type=Path, default=Path(__file__).with_name("kernel_ratio_inputs.json"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("kernel_ratio_certificate.json"))
    args = parser.parse_args()
    inputs = json.loads(args.inputs.read_text())
    helper = locate(args.previous, "certify_fast_harmonic_energy.py")
    constants_path = locate(args.previous, "log_energy_constants_certificate.json")
    bias_path = args.previous/"prime_bias_constants_certificate.json"
    spec = importlib.util.spec_from_file_location("ratio_interval_primitives", helper)
    iv = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(iv)
    old = json.loads(constants_path.read_text())["constants"]
    old_bias = json.loads(bias_path.read_text())["constants"]
    cstar, log4pi = iv.decode(old["C_star"]), iv.decode(old["log_4pi"])
    gamma = iv.sub(iv.add(cstar, log4pi), iv.qmul(iv.ONE, 2))
    log2, log3 = iv.decode(old["log_2"]), iv.decode(old_bias["log3"])
    H = iv.add(gamma, log4pi)
    log2pi = iv.sub(log4pi, log2)
    normalized_log_cache = {F(1):iv.ZERO, F(2):log2,
                            F(3,2):iv.sub(log3,log2)}
    logarithm_cache = {}
    new_series = []
    root_calls = set()

    def logq(value):
        value = F(value)
        if value not in logarithm_cache:
            scaled, exponent = value, 0
            while scaled < 1:
                scaled *= 2
                exponent -= 1
            while scaled > 2:
                scaled /= 2
                exponent += 1
            if scaled not in normalized_log_cache:
                normalized_log_cache[scaled] = iv.log_unit(scaled.numerator, scaled.denominator)
                new_series.append(str(scaled))
            logarithm_cache[value] = iv.add(
                iv.qmul(log2, exponent), normalized_log_cache[scaled])
        return logarithm_cache[value]

    def sqrtq(value):
        value = F(value)
        root_calls.add(value)
        n = isqrt(value.numerator*iv.S*iv.S//value.denominator)
        if n*n*value.denominator == value.numerator*iv.S*iv.S:
            return n, n
        return n, n+1

    def divide_positive(v, w):
        assert w[0] > 0
        candidates = [F(a*iv.S,b) for a in v for b in w]
        return min(candidates).__floor__(), max(candidates).__ceil__()

    # The only source classification is this small, exact integer prefix.
    prime_factors = {}
    for n in range(2, 26):
        factors, rest = [], n
        d = 2
        while d*d <= rest:
            if rest % d == 0:
                factors.append(d)
                while rest % d == 0:
                    rest //= d
            d += 1
        if rest > 1:
            factors.append(rest)
        if len(factors) == 1:
            prime_factors[n] = factors[0]

    def constants(a):
        root = sqrtq(a)
        source = iv.total(iv.qmul(logq(p), a/F(n)-1)
                          for n,p in prime_factors.items() if n <= a)
        road = iv.add(iv.qmul(iv.sub(iv.add(iv.ONE,gamma),logq(a)),a),source)
        tail = iv.total([iv.ONE,logq(a),
                         iv.qmul(logq(a-1),(a-1)/2),
                         iv.qmul(logq(a+1),-(a+1)/2)])
        mass = iv.qmul(iv.mul(root,iv.sub(iv.qmul(cstar,a+1),
                       iv.qmul(iv.add(iv.sub(road,log2pi),tail),2))),1/(a-1))
        square = divide_positive(iv.qmul(iv.mul(root,iv.sub(root,iv.ONE)),2),
                                 iv.add(root,iv.ONE))
        delta = iv.sub(square,mass)
        u = (a-1)/(a+1)
        if a <= 2:
            bracket = iv.total([iv.neg(H),iv.qmul(logq(a),2),iv.neg(logq(a-1)),
                               iv.qmul(logq(a+1),(a+1)/(a-1)),
                               iv.qmul(log2,-2/(a-1))])
            second_mass = iv.mul(root,bracket)
            assert iv.overlap(mass,second_mass)
            B = iv.total([H,logq(u),iv.qmul(logq(1+u),-2),
                          iv.qmul(logq(1-u),1+1/u),
                          divide_positive(iv.rat(2*u),iv.add(iv.ONE,sqrtq(1-u*u)))])
            assert iv.overlap(delta,iv.mul(root,B))
        tail_coefficient = 2*a*(a+1)/(a-1)
        low_tail_coefficient = iv.qmul(root,2*a/(a-1))
        return {"a":str(a),"source_span":str(a*a),
                "square_coefficient":iv.record(square),
                "spectral_mass":iv.record(mass),"strict_margin":iv.record(delta),
                "margin_per_right_endpoint_sqrt":iv.record(iv.qmul(delta,1/a)),
                "unverified_zero_tail_coefficient":str(tail_coefficient),
                "margin_to_zero_tail_coefficient":iv.record(iv.qmul(delta,1/tail_coefficient)),
                "low_spectrum_tail_adjustment_coefficient":iv.record(low_tail_coefficient),
                "source_endpoint_reduction_vs_a2":str(1-a*a/4),
                "q_star_at_a":iv.record(road),"trivial_zero_tail_at_a":iv.record(tail)}

    rows = [constants(F(a)) for a in inputs["parameters"]]
    lower, upper = F(inputs["threshold_lower"]), F(inputs["threshold_upper"])
    lo, hi = constants(lower), constants(upper)
    assert iv.decode(lo["strict_margin"])[1] < 0
    assert iv.decode(hi["strict_margin"])[0] > 0
    by_a = {row["a"]:row for row in rows}
    assert iv.decode(by_a["3/2"]["strict_margin"])[1] < 0
    assert all(iv.decode(row["strict_margin"])[0] > 0
               for row in rows if F(row["a"]) > F(3,2))
    assert iv.overlap(iv.decode(by_a["2"]["strict_margin"]),
                      iv.decode(old_bias["strict_positive_margin"]))
    rough_at_2 = iv.sub(iv.sub(iv.qmul(iv.ONE,34),iv.qmul(sqrtq(2),24)),cstar)
    assert rough_at_2[0] > 0
    span_bracket = (lower*lower, upper*upper)
    threshold = {"a_lower":str(lower),"a_upper":str(upper),
                 "source_span_lower":str(span_bracket[0]),"source_span_upper":str(span_bracket[1]),
                 "lower_margin":lo["strict_margin"],"upper_margin":hi["strict_margin"],
                 "source_span_decimal_enclosure":iv.record((iv.rat(span_bracket[0])[0],
                                                          iv.rat(span_bracket[1])[1])),
                 "proof":"The analytic derivative of delta(a)/sqrt(a) is strictly positive for 1<a<=2."}
    out = {"schema":"EM_VARIABLE_RATIO_KERNEL_CERTIFICATE_V1","date":"2026-11-30","status":"PASS",
           "inputs":inputs,
           "dependencies":[{"path_in_previous":str(p.relative_to(args.previous)),
                            "sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
                           for p in [helper,constants_path,bias_path]],
           "geometric_checks":exact_checks(inputs),"rows":rows,"threshold":threshold,
           "uniform_a_at_least_2_crude_margin_test":iv.record(rough_at_2),
           "costs":{"source_integer_classifications":24,"source_prime_powers":len(prime_factors),
                    "largest_source_integer":25,"new_prime_sieves":0,"new_zero_evaluations":0,
                    "new_thickness_exponentials":0,"old_certificate_program_main_executions":0,
                    "helper_initialization_logarithm_arguments":[2],
                    "new_finite_atanh_series_arguments_after_initialization":new_series,
                    "new_finite_atanh_series_count_including_initialization":1+len(new_series),
                    "distinct_integer_square_root_arguments":list(map(str,sorted(root_calls))),
                    "finite_full_road_values_from_source_formula":len(rows)+2},
           "arithmetic":"Fraction identities and 80-digit outward integer intervals; no floating-point sign decisions",
           "scope":"Threshold for the explicit absolute-spectrum gap on 1<a<=2; every fixed a above it gives an RH-equivalent eventual sign criterion. Integer-ratio comparisons are certified examples, not a global optimum. Infinite sign estimates use analytic arguments."}
    args.output.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status":"PASS","geometric_checks":out["geometric_checks"],"costs":out["costs"]},ensure_ascii=False))
    print("threshold",inputs["threshold_lower"],inputs["threshold_upper"])
    for row in rows:
        print(row["a"],row["strict_margin"]["lower"],row["margin_to_zero_tail_coefficient"]["lower"])


if __name__ == "__main__":
    main()
