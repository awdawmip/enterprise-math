#!/usr/bin/env python3
"""Complete real-parameter single-kernel sign and source-error certification.

Only new observations are generated. Archived interval primitives are imported,
including their charged log2 initialization; no archived program main runs.
"""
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
    matches = list(root.rglob(name))
    if len(matches) != 1:
        raise ValueError((name, len(matches)))
    return matches[0]


def minimum_square(a, b, left, right, scale):
    """Exact min ((a+b*x)/scale)^2/x for a positive affine function."""
    assert a+b*left > 0 and a+b*right > 0
    if b*left-a >= 0:
        point, kind = left, "left"
    elif b*right-a <= 0:
        point, kind = right, "right"
    else:
        assert a > 0 and b > 0
        point, kind = F(a, b), "interior"
        assert left < point < right
    return F((a+b*point)**2, scale*scale*point), point, kind


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--previous", type=Path, required=True)
    parser.add_argument("--inputs", type=Path,
                        default=Path(__file__).with_name("continuous_sign_inputs.json"))
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("continuous_sign_certificate.json"))
    args = parser.parse_args()
    inputs = json.loads(args.inputs.read_text())
    first, last = inputs["first_quarter"], inputs["last_quarter"]
    assert 4 <= first < last and last % 4 == 0
    helper = locate(args.previous, "certify_fast_harmonic_energy.py")
    spec = importlib.util.spec_from_file_location("continuous_intervals", helper)
    iv = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(iv)
    scale = iv.S

    flags = bytearray(b"\x01")*(last+1)
    flags[0:2] = b"\x00\x00"
    for p in range(2, isqrt(last)+1):
        if flags[p]:
            for n in range(p*p, last+1, p):
                flags[n] = 0
    primes = [n for n in range(2, last+1) if flags[n]]
    logs = {p: iv.LOG_TWO if p == 2 else iv.log_int(p) for p in primes}
    background0, background1 = [iv.ZERO], [iv.ZERO]
    deficit0, deficit1 = [iv.ZERO], [iv.ZERO]
    events = [iv.ZERO]*(last+1)
    event_terms = 0
    for n in range(1, last+1):
        b = iv.sub(iv.ONE, logs.get(n, iv.ZERO))
        background0.append((n*scale, n*scale))
        background1.append(iv.add(background1[-1], iv.qmul(iv.ONE, 1, n)))
        deficit0.append(iv.add(deficit0[-1], b))
        deficit1.append(iv.add(deficit1[-1], iv.qmul(b, 1, n)))
        for j, numerator in [(n, 4), (2*n, -6), (4*n, 2)]:
            if j <= last:
                events[j] = iv.add(events[j], iv.qmul(b, numerator, n))
                event_terms += 1

    def coefficients(j, prefix0, prefix1):
        left, middle = j//4, j//2
        a = iv.total([iv.qmul(prefix0[middle], 3),
                      iv.qmul(prefix0[left], -2), iv.neg(prefix0[j])])
        b = iv.total([iv.qmul(prefix1[left], 2),
                      iv.qmul(prefix1[middle], -6), iv.qmul(prefix1[j], 4)])
        return a, b

    def value(a, b, x):
        return iv.add(a, iv.qmul(b, x))

    def sqrt_interval(v):
        assert v[0] >= 0
        lo = isqrt(v[0]*scale)
        hi = isqrt(v[1]*scale)
        if hi*hi < v[1]*scale:
            hi += 1
        return lo, hi

    def ratio(a, b):
        assert a[0] > 0 and b[0] > 0
        return iv.rat(F(a[0], b[1]))[0], iv.rat(F(a[1], b[0]))[1]

    def safe_decimal(v, places):
        unit = 10**places
        numerator = v[0]*unit//scale
        if F(numerator, unit) >= F(v[0], scale):
            numerator -= 1
        assert numerator > 0
        return F(numerator, unit)

    values, masses, ab, ratios = {}, {}, {}, {}
    slope, running = iv.ZERO, iv.ZERO
    sweep_checks = 0
    all_vertex_digest = hashlib.sha256()
    for j in range(1, last+1):
        # At x=j/4 the previous segment finishes, then the slope jumps.
        if j > 1:
            running = iv.add(running, iv.qmul(slope, 1, 4))
        slope = iv.add(slope, events[j])
        if j < first:
            continue
        a, b = coefficients(j, deficit0, deficit1)
        az, bz = coefficients(j, background0, background1)
        x = F(j, 4)
        g, z = value(a, b, x), value(az, bz, x)
        assert iv.overlap(g, running), j
        assert iv.overlap(b, slope), j
        assert g[0] > 0 and z[0] > 0, (j, g, z)
        sweep_checks += 1
        values[j], masses[j], ab[j], ratios[j] = g, z, (a, b), ratio(g, z)
        all_vertex_digest.update(
            json.dumps([j, list(g), list(z), list(a), list(b)],
                       separators=(",", ":")).encode()+b"\n"
        )

    minima, classes = {}, {"left": 0, "right": 0, "interior": 0}
    envelope_classes_agree = 0
    segment_digest = hashlib.sha256()
    for j in range(first, last):
        left, right = F(j, 4), F(j+1, 4)
        a, b = ab[j]
        # The same closed affine piece must include the next knot.
        assert iv.overlap(value(a, b, right), values[j+1]), j
        low = minimum_square(a[0], b[0], left, right, scale)
        high = minimum_square(a[1], b[1], left, right, scale)
        assert low[0] <= high[0]
        minima[j] = (low, high)
        classes[low[2]] += 1
        envelope_classes_agree += low[2] == high[2]
        segment_digest.update(
            json.dumps([j, str(low[0]), str(high[0]), str(low[1]),
                        str(high[1]), low[2], high[2]],
                       separators=(",", ":")).encode()+b"\n"
        )

    global_square_low = min(v[0][0] for v in minima.values())
    global_square_high = min(v[1][0] for v in minima.values())
    global_square = iv.rat(global_square_low)[0], iv.rat(global_square_high)[1]
    global_normalized = sqrt_interval(global_square)
    winners = [j for j, v in minima.items() if v[0][0] <= global_square_high]

    def normalized_segment_record(j):
        a, b = ab[j]
        low, high = minima[j]
        dl = iv.sub(iv.qmul(b, j, 4), a)
        dr = iv.sub(iv.qmul(b, j+1, 4), a)
        if dl[0] >= 0:
            actual_kind = "left"
            actual_location = iv.rat(F(j, 4))
        elif dr[1] <= 0:
            actual_kind = "right"
            actual_location = iv.rat(F(j+1, 4))
        else:
            assert dl[1] < 0 < dr[0] and a[0] > 0 and b[0] > 0
            actual_kind = "interior"
            actual_location = ratio(a, b)
        return {
            "segment_quarters": [j, j+1],
            "A": iv.record(a), "B": iv.record(b),
            "minimum_kind": actual_kind,
            "minimizer": iv.record(actual_location),
            "normalized_square_minimum": iv.record(
                (iv.rat(low[0])[0], iv.rat(high[0])[1])),
        }

    winner_records = [normalized_segment_record(j) for j in winners]
    interior_records = [normalized_segment_record(j) for j,v in minima.items()
                        if v[0][2] == "interior"]
    restricted_first = max(first, 8)
    restricted_minima = {j:v for j,v in minima.items() if j >= restricted_first}
    restricted_square_low = min(v[0][0] for v in restricted_minima.values())
    restricted_square_high = min(v[1][0] for v in restricted_minima.values())
    restricted_square = (iv.rat(restricted_square_low)[0],
                         iv.rat(restricted_square_high)[1])
    restricted_winners = [j for j,v in restricted_minima.items()
                          if v[0][0] <= restricted_square_high]
    restricted_result = {
        "real_interval": [str(F(restricted_first,4)), str(F(last,4))],
        "minimum_G_over_sqrt_x": iv.record(sqrt_interval(restricted_square)),
        "minimizer_segments": [normalized_segment_record(j) for j in restricted_winners],
    }

    ratio_min = min(v[0] for v in ratios.values()), min(v[1] for v in ratios.values())
    ratio_winners = [j for j,v in ratios.items() if v[0] <= ratio_min[1]]
    g_min = min(v[0] for v in values.values()), min(v[1] for v in values.values())
    g_winners = [j for j,v in values.items() if v[0] <= g_min[1]]
    normalized_safe = safe_decimal(global_normalized, inputs["normalized_safe_decimal_places"])
    ratio_safe = safe_decimal(ratio_min, inputs["source_error_safe_decimal_places"])
    direct_checks = 0
    direct_terms = 0
    check_quarters = sorted(set(
        [first, first+1, first+2, first+3, 8, 13, 31, 253, last]
        + [j for w in winners for j in (w, w+1)]
        + ratio_winners + g_winners
    ))
    for j in check_quarters:
        if not first <= j <= last:
            continue
        x = F(j, 4)
        direct = iv.ZERO
        for n in range(j//4+1, j+1):
            if n <= 2*x:
                coefficient = 2-2*x/n
            else:
                coefficient = 4*x/n-1
            assert coefficient >= 0
            direct = iv.add(direct, iv.qmul(iv.sub(iv.ONE, logs.get(n, iv.ZERO)),
                                          coefficient))
            direct_terms += 1
        assert iv.overlap(direct, values[j]), j
        direct_checks += 1

    # Consume the archived integer observations only after all new values and
    # continuous minima are complete. These checks do not choose the extrema.
    old_path = args.previous/"prime_trapezoid/prime_trapezoid_certificate.json"
    old = json.loads(old_path.read_text())
    old_checks = 0
    for row in old["rows"]:
        for node in row["nodes"]:
            assert iv.overlap(values[4*node["n"]], iv.decode(node["G"]))
            old_checks += 1

    # The low-end finite-height bridge needs only prime squares. Their bases
    # are <=4000, so the already generated prime/log table supplies every term.
    bridge_input = inputs["square_bridge"]
    bridge_left, bridge_right = F(bridge_input["lower"]), F(bridge_input["upper"])
    bridge_primes = [p for p in primes if p*p > bridge_left and p*p < 4*bridge_right]
    assert 4*bridge_right <= last*last
    assert all(n in logs for n in range(2, isqrt(int(4*bridge_right))+1) if flags[n])
    bridge_events = {}
    for p in bridge_primes:
        q = p*p
        for point, da, db in [(F(q,4), -1, 4),
                              (F(q,2), 3, -6), (F(q), -2, 2)]:
            if point > bridge_right:
                continue
            prior_a, prior_b = bridge_events.get(point, (iv.ZERO, iv.ZERO))
            bridge_events[point] = (
                iv.add(prior_a, iv.qmul(logs[p], da)),
                iv.add(prior_b, iv.qmul(logs[p], db, q)),
            )
    knots = sorted({bridge_left, bridge_right} |
                   {p for p in bridge_events if bridge_left < p < bridge_right})
    bridge_a, bridge_b = iv.ZERO, iv.ZERO
    for point, (da, db) in bridge_events.items():
        if point <= bridge_left:
            bridge_a, bridge_b = iv.add(bridge_a, da), iv.add(bridge_b, db)
    bridge_minima = []
    bridge_classes = {"left": 0, "right": 0, "interior": 0}
    bridge_digest = hashlib.sha256()
    for index, (left, right) in enumerate(zip(knots, knots[1:])):
        if index:
            da, db = bridge_events[left]
            bridge_a, bridge_b = iv.add(bridge_a, da), iv.add(bridge_b, db)
        low = minimum_square(bridge_a[0], bridge_b[0], left, right, scale)
        high = minimum_square(bridge_a[1], bridge_b[1], left, right, scale)
        assert low[0] <= high[0]
        bridge_minima.append((left, right, bridge_a, bridge_b, low, high))
        bridge_classes[low[2]] += 1
        bridge_digest.update(json.dumps(
            [str(left), str(right), list(bridge_a), list(bridge_b),
             str(low[0]), str(high[0])], separators=(",", ":")).encode()+b"\n")
    bridge_low = min(row[4][0] for row in bridge_minima)
    bridge_high = min(row[5][0] for row in bridge_minima)
    bridge_norm = sqrt_interval((iv.rat(bridge_low)[0], iv.rat(bridge_high)[1]))
    required_bridge = F(bridge_input["required_lower_numerator"],
                        bridge_input["required_lower_denominator"])
    assert F(bridge_norm[0], scale) > required_bridge
    bridge_winners = [row for row in bridge_minima if row[4][0] <= bridge_high]
    bridge_winner_records = []
    bridge_direct_checks = 0
    for left, right, a, b, low, high in bridge_winners:
        dl, dr = iv.sub(iv.qmul(b, left), a), iv.sub(iv.qmul(b, right), a)
        if dl[0] >= 0:
            kind, location = "left", iv.rat(left)
        elif dr[1] <= 0:
            kind, location = "right", iv.rat(right)
        else:
            assert dl[1] < 0 < dr[0] and a[0] > 0 and b[0] > 0
            kind, location = "interior", ratio(a, b)
        for point in [left, right]:
            direct = iv.ZERO
            for p in bridge_primes:
                q = p*p
                if point < q <= 2*point:
                    weight = 2-2*point/q
                elif 2*point < q < 4*point:
                    weight = 4*point/q-1
                else:
                    weight = F(0)
                direct = iv.add(direct, iv.qmul(logs[p], weight))
            assert iv.overlap(direct, value(a, b, point))
            bridge_direct_checks += 1
        bridge_winner_records.append({
            "left": str(left), "right": str(right), "A": iv.record(a),
            "B": iv.record(b), "minimum_kind": kind,
            "minimizer": iv.record(location),
            "normalized_minimum": iv.record(sqrt_interval(
                (iv.rat(low[0])[0], iv.rat(high[0])[1]))),
        })
    bridge = {
        "real_interval": [str(bridge_left), str(bridge_right)],
        "minimum_Q2_over_sqrt_x": iv.record(bridge_norm),
        "safe_lower_bound": str(required_bridge),
        "minimizer_segments": bridge_winner_records,
        "active_prime_bases": len(bridge_primes),
        "largest_needed_prime_base_bound": isqrt(int(4*bridge_right)),
        "largest_active_prime": max(bridge_primes),
        "closed_knots": len(knots), "closed_affine_segments": len(bridge_minima),
        "normalized_lower_envelope_minimum_types": bridge_classes,
        "direct_kernel_endpoint_checks": bridge_direct_checks,
        "complete_segment_digest_sha256": bridge_digest.hexdigest(),
        "additional_sieves": 0, "additional_logarithm_calls": 0,
        "additional_full_road_queries": 0,
        "scope": "Unconditional finite prime-square lower bound. Its transfer to G uses the separately proved finite-height spectral theorem.",
    }

    rows = []
    k = 0
    while 8*(1 << k) <= last:
        x = 1 << k
        if 4*x >= first:
            chosen = [minima[j] for j in range(4*x, 8*x)]
            square_min = (
                iv.rat(min(z[0][0] for z in chosen))[0],
                iv.rat(min(z[1][0] for z in chosen))[1],
            )
            rmin = (min(ratios[j][0] for j in range(4*x, 8*x+1)),
                    min(ratios[j][1] for j in range(4*x, 8*x+1)))
            rows.append({"X": x, "Y": 2*x,
                         "minimum_G_over_sqrt_x": iv.record(sqrt_interval(square_min)),
                         "minimum_G_over_Z": iv.record(rmin)})
        k += 1

    output = {
        "schema": "EM_CONTINUOUS_SINGLE_KERNEL_SIGN_V1",
        "date": "2026-11-30",
        "status": "PASS",
        "inputs": inputs,
        "dependency": {"path_in_previous": str(helper.relative_to(args.previous)),
                       "sha256": hashlib.sha256(helper.read_bytes()).hexdigest()},
        "archived_comparison_input": {
            "path_in_previous": str(old_path.relative_to(args.previous)),
            "sha256": hashlib.sha256(old_path.read_bytes()).hexdigest(),
            "read_after_new_values_and_extrema_generated": True,
        },
        "arithmetic": "80-digit outward integer intervals; exact Fraction extrema; integer square roots",
        "real_interval": [str(F(first,4)), str(F(last,4))],
        "global_minimum_G": iv.record(g_min),
        "global_minimum_G_quarter_locations": g_winners,
        "global_minimum_G_over_sqrt_x": iv.record(global_normalized),
        "global_minimum_G_squared_over_x": iv.record(global_square),
        "global_normalized_minimizer_segments": winner_records,
        "restriction_from_2": restricted_result,
        "interior_normalized_stationary_segments": interior_records,
        "safe_normalized_lower_bound": str(normalized_safe),
        "sharp_uniform_source_error_threshold": iv.record(ratio_min),
        "source_threshold_quarter_locations": ratio_winners,
        "safe_uniform_source_error": str(ratio_safe),
        "source_threshold_values": [
            {"quarter": j, "G": iv.record(values[j]), "Z": iv.record(masses[j]),
             "G_over_Z": iv.record(ratios[j])} for j in ratio_winners],
        "prime_square_bridge": bridge,
        "dyadic_windows": rows,
        "counts": {
            "quarter_knots": len(values), "closed_affine_segments": len(minima),
            "strict_positive_knots": sum(v[0]>0 for v in values.values()),
            "undecided_knots": sum(v[0]<=0<v[1] for v in values.values()),
            "slope_event_contributions": event_terms,
            "independent_sweep_value_and_slope_checks": sweep_checks,
            "shared_boundary_checks": len(minima),
            "normalized_lower_envelope_minimum_types": classes,
            "lower_upper_minimum_types_agree": envelope_classes_agree,
            "direct_kernel_checks": direct_checks,
            "direct_kernel_coefficients": direct_terms,
            "complete_dyadic_windows": len(rows),
            "archived_integer_node_interval_overlap_checks": old_checks,
            "new_sieves": 1, "largest_sieve_integer": last,
            "prime_log_intervals": len(primes),
            "helper_initialization_logarithm_arguments": [2],
            "new_log_int_calls": len(primes)-1,
            "finite_atanh_series_count": len(primes),
            "helper_initialization_harmonic_prefix_terms": 256,
            "helper_initialization_Bernoulli_max_order": 48,
            "new_full_road_point_queries": 0,
            "new_thickness_exponentials": 0,
            "old_certificate_program_main_executions": 0,
        },
        "full_coverage_digests": {
            "ordered_vertex_intervals_sha256": all_vertex_digest.hexdigest(),
            "ordered_exact_segment_extrema_sha256": segment_digest.hexdigest(),
            "note": "Deterministic aggregate fingerprints supplement, not replace, the complete loop and exact arithmetic proof.",
        },
        "scope": "Unconditional complete finite real interval. Source-error threshold is sharp for arbitrary independent absolute source errors on integers2..32768, not a necessity claim for the actual matched family. Unbounded final positivity remains open.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({k: output[k] for k in [
        "real_interval", "global_minimum_G_over_sqrt_x",
        "global_normalized_minimizer_segments", "restriction_from_2",
        "interior_normalized_stationary_segments", "safe_normalized_lower_bound",
        "sharp_uniform_source_error_threshold", "source_threshold_quarter_locations",
        "safe_uniform_source_error", "prime_square_bridge", "counts"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
