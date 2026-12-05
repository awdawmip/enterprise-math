"""Certificate-only transfer to integer negative energy and deep counts.

Input measures are positive, supported on the stated real intervals, and
have density <= sigma/t.  Their original integral certificates are not
regenerated.  All new work is exact rational geometry of O(M) endpoints.
"""
from __future__ import annotations

from fractions import Fraction as F


def floor(q):
    return q.numerator//q.denominator


def ceil(q):
    return -(-q.numerator//q.denominator)


def rat(q):
    return str(F(q))


def decimal_lower(q, digits=12):
    q = F(q)
    assert q >= 0
    scale = 10**digits
    value = floor(q*scale)
    return f"{value//scale}.{value%scale:0{digits}d}"


def cell_shape(left, right):
    """Exact intersection lengths with integer Voronoi cells, in <=3 runs."""
    left, right = F(left), F(right)
    assert 1 <= left < right
    lo = floor(left-F(1, 2))+1
    hi = ceil(right+F(1, 2))-1
    assert 1 <= lo <= hi
    if lo == hi:
        result = [(lo, hi+1, right-left)]
    else:
        result = [(lo, lo+1, F(lo)+F(1, 2)-left)]
        if lo+1 < hi:
            result.append((lo+1, hi, F(1)))
        result.append((hi, hi+1, right-F(hi)+F(1, 2)))
    assert all(a < b and 0 < v <= 1 for a, b, v in result)
    assert sum((F(b-a)*v for a, b, v in result), F(0)) == right-left
    return result


def shape_inner(first, second):
    return sum((F(max(0, min(b, d)-max(a, c)))*v*w
                for a, b, v in first for c, d, w in second), F(0))


def envelope_runs(shapes, weights):
    events = {}
    for shape, coefficient in zip(shapes, weights):
        assert coefficient >= 0
        if not coefficient:
            continue
        for a, b, value in shape:
            events[a] = events.get(a, F(0))+coefficient*value
            events[b] = events.get(b, F(0))-coefficient*value
    result, active, previous = [], F(0), None
    for coordinate in sorted(events):
        if previous is not None and previous < coordinate and active:
            assert active > 0
            if result and result[-1][1] == previous and result[-1][2] == active:
                result[-1] = (result[-1][0], coordinate, active)
            else:
                result.append((previous, coordinate, active))
        active += events[coordinate]
        assert active >= 0
        previous = coordinate
    assert active == 0
    return result


def capacity_count(runs, sigma, demand):
    """Largest-per-point capacity first; each long integer run is one item."""
    if demand <= 0:
        return 0, []
    capacities = [(sigma*value/(F(lo)-F(1, 2)), lo, hi)
                  for lo, hi, value in runs]
    capacities.sort(key=lambda item: (-item[0], item[1], item[2]))
    remaining, count, trace = demand, 0, []
    for capacity, lo, hi in capacities:
        take = min(hi-lo, ceil(remaining/capacity))
        trace.append({"integer_start": lo, "integer_stop_exclusive": hi,
                      "per_point_capacity_upper": rat(capacity), "used_slots": take})
        count += take
        remaining -= take*capacity
        if remaining <= 0:
            return count, trace
    raise ValueError("Integral, density, height and rounding inputs have incompatible capacity bounds.")


def optimized_positive_weights(gram, rhs, sweeps=4, bits=32):
    """A bounded exact dyadic coordinate search; no optimality assertion."""
    size = len(rhs)
    scale = 1 << bits
    weights = [F(0)]*size
    updates = 0
    for _ in range(sweeps):
        for index in range(size):
            if rhs[index] <= 0:
                continue
            cross = sum((gram[index][j]*weights[j] for j in range(size) if j != index), F(0))
            optimum = max(F(0), (rhs[index]-cross)/gram[index][index])
            weights[index] = F(floor(optimum*scale+F(1, 2)), scale)
            updates += 1
    candidates = [weights]
    for index in range(size):
        if rhs[index] > 0:
            unit = [F(0)]*size
            unit[index] = F(1)
            candidates.append(unit)

    def score(coefficients):
        numerator = sum((a*b for a, b in zip(coefficients, rhs)), F(0))
        denominator = sum((coefficients[i]*coefficients[j]*gram[i][j]
                           for i in range(size) for j in range(size)), F(0))
        return numerator*numerator/denominator if denominator else F(0)

    best = max(candidates, key=score)
    return best, score(best), {
        "dyadic_bits": bits, "fixed_coordinate_sweeps": sweeps,
        "coordinate_updates": updates, "candidate_vectors": len(candidates),
        "optimality_claimed": False,
    }, candidates


def analyze(records, lipschitz, density_sigma, integer_negative_height, thresholds):
    """Every upper integral is for its own positive measure, no normalization."""
    lipschitz, density_sigma = F(lipschitz), F(density_sigma)
    height = F(integer_negative_height)
    assert lipschitz >= 0 and density_sigma > 0 and height >= 0
    prepared = []
    for item in records:
        record = dict(item)
        for field in ("left", "right", "upper", "mass_upper"):
            record[field] = F(record[field])
        assert record["mass_upper"] >= 0
        record["shape"] = cell_shape(record["left"], record["right"])
        prepared.append(record)
    assert prepared
    shapes = [r["shape"] for r in prepared]
    minimum_integer = min(s[0][0] for s in shapes)
    chi = F(2*minimum_integer, 2*minimum_integer-1)
    factor = (density_sigma*chi)**2
    gram = [[factor*shape_inner(a, b) for b in shapes] for a in shapes]
    outputs = []
    for threshold in map(F, thresholds):
        assert threshold >= 0
        rhs = [max(F(0), -r["upper"]-(lipschitz/2+threshold)*r["mass_upper"])
               for r in prepared]
        if not any(rhs):
            outputs.append({"threshold": rat(threshold), "active_certificates": 0,
                            "integer_shifted_negative_energy_lower": "0",
                            "deep_integer_count_lower": 0,
                            "status": "NO_NEGATIVE_BUDGET_CERTIFIED"})
            continue
        if threshold >= height:
            raise ValueError("A positive deep budget conflicts with the declared integer height bound.")
        weights, energy, search, candidates = optimized_positive_weights(gram, rhs)
        runs = envelope_runs(shapes, weights)
        linear = sum((a*b for a, b in zip(weights, rhs)), F(0))
        quadratic = factor*sum((F(hi-lo)*value*value for lo, hi, value in runs), F(0))
        assert energy == linear*linear/quadratic
        count_options = []
        for candidate in candidates:
            candidate_linear = sum((a*b for a, b in zip(candidate, rhs)), F(0))
            if candidate_linear <= 0:
                continue
            candidate_runs = envelope_runs(shapes, candidate)
            demand = candidate_linear/(height-threshold)
            count, capacity = capacity_count(candidate_runs, density_sigma, demand)
            count_options.append((count, candidate, candidate_runs, demand, capacity, candidate_linear))
        count, count_weights, count_runs, demand, capacity, count_linear = max(count_options, key=lambda item: item[0])
        positive_indices = [i for i, a in enumerate(weights) if a]
        outputs.append({
            "threshold": rat(threshold),
            "active_certificates": sum(b > 0 for b in rhs),
            "positive_combination": [{"name": prepared[i]["name"], "weight": rat(weights[i]),
                                      "rounded_integer_excess_rhs": rat(rhs[i])}
                                     for i in positive_indices],
            "linear_rhs": rat(linear), "gram_quadratic_upper": rat(quadratic),
            "integer_shifted_negative_energy_lower": rat(energy),
            "integer_shifted_negative_energy_lower_decimal": decimal_lower(energy),
            "deep_integer_count_lower": count,
            "count_certificate": {
                "positive_combination": [{"name": prepared[i]["name"], "weight": rat(a)}
                                         for i, a in enumerate(count_weights) if a],
                "linear_rhs": rat(count_linear),
                "required_weighted_capacity": rat(demand), "capacity_trace": capacity,
                "integer_envelope_runs": [{"start": lo, "stop_exclusive": hi,
                                           "coefficient": rat(value)} for lo, hi, value in count_runs],
                "candidate_vectors_checked": len(count_options),
            },
            "integer_envelope_runs": [{"start": lo, "stop_exclusive": hi,
                                       "coefficient": rat(value)} for lo, hi, value in runs],
            "integer_support_size": sum(hi-lo for lo, hi, _ in runs),
            "positive_weights_search": search,
            "status": "CERTIFIED_FROM_SAVED_INTEGRALS",
        })
    return {
        "input_certificates": len(prepared),
        "density_upper": "sigma/t", "density_sigma": rat(density_sigma),
        "lipschitz": rat(lipschitz), "integer_negative_height_upper": rat(height),
        "minimum_supported_integer": minimum_integer, "integer_ratio_upper": rat(chi),
        "cell_length_runs": sum(len(s) for s in shapes),
        "gram_entries": len(prepared)**2,
        "original_integer_values_requested": 0,
        "integer_domain_enumerated_by_transfer": 0,
        "source_prefixes_generated": 0,
        "threshold_results": outputs,
    }
