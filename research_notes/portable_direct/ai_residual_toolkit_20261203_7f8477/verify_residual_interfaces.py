#!/usr/bin/env python3
"""Small exact checks of proposed residual interfaces, using rational arithmetic.

This verifies the listed finite examples. It is not an independent formal review
of the general lemmas, nor a validation of their applicability to any RH proof.
"""

from fractions import Fraction as F
from pathlib import Path
import json


CHECKS = 0


def check(condition, description):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(description)


def matvec(matrix, vector):
    return [sum((a * b for a, b in zip(row, vector)), F(0)) for row in matrix]


def dot(left, right):
    return sum((a * b for a, b in zip(left, right)), F(0))


def add(left, right):
    return [a + b for a, b in zip(left, right)]


def scale(factor, vector):
    return [factor * value for value in vector]


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    return value


def weighted_stability():
    matrix = [[F(1, 4), F(1)], [F(1, 4), F(1, 4)]]
    h, q, b = [F(2), F(1)], F(3, 4), F(1, 100)
    forcing = scale(b, h)
    observation = [F(1, 2), F(1)]
    wh = matvec(matrix, h)
    check(wh == scale(q, h), "weighted contraction equality")
    max_row_sum = max(sum(row) for row in matrix)
    check(max_row_sum == F(5, 4), "ordinary row-sum norm exceeds one")
    error = [F(0), F(0)]
    rows = []
    for t in range(9):
        amplitude = b * sum((q ** j for j in range(t)), F(0))
        predicted = scale(amplitude, h)
        check(error == predicted, f"weighted recurrence at t={t}")
        check(dot(observation, error) == amplitude * dot(observation, h),
              f"observation formula at t={t}")
        rows.append({"t": t, "error": error[:],
                     "observation_error": dot(observation, error)})
        error = add(matvec(matrix, error), forcing)
    check(rows[4]["error"] == [F(7, 128), F(7, 256)], "fourth state")
    check(rows[4]["observation_error"] == F(7, 128), "fourth observation")
    return {"W": matrix, "h": h, "q": q, "forcing": forcing,
            "c": observation, "Wh": wh, "max_row_sum": max_row_sum,
            "a": F(0), "b": b, "rows": rows,
            "limiting_error": scale(b / (1 - q), h),
            "limiting_observation_error": b * dot(observation, h) / (1 - q)}


def nonuniform_stability():
    b = F(1, 100)
    cases = []
    for size in [1, 4, 100, 10000]:
        q = 1 - F(1, size)
        check(F(0) <= q < 1, f"individual stability for N={size}")
        error = F(0)
        sample_rows = []
        for t in range(9):
            exact_formula = size * b * (1 - q ** t)
            check(error == exact_formula, f"scalar recurrence N={size}, t={t}")
            if t in [0, 1, 2, 4, 8]:
                sample_rows.append({"t": t, "error": error})
            error = q * error + b
        limiting_error = b / (1 - q)
        check(limiting_error == size * b, f"steady forcing amplification N={size}")
        cases.append({"N": size, "W_N": q, "forcing": b,
                      "steady_amplification": F(size),
                      "limiting_error": limiting_error, "rows": sample_rows})
    return {"formula": "e_t = N*b*(1-(1-1/N)^t)",
            "failure": "Each N is stable, but fixed nonzero forcing has amplification N.",
            "cases": cases}


def lp_residual_payment():
    matrix = [[F(2), F(1)], [F(1), F(2)]]
    rhs, objective = [F(3), F(3)], [F(1), F(1)]
    approximate_dual = [F(333, 1000), F(333, 1000)]
    transpose = list(map(list, zip(*matrix)))
    defect = [a - b for a, b in zip(objective, matvec(transpose, approximate_dual))]
    raw_bound = dot(rhs, approximate_dual)
    coordinate_upper_bounds = [F(3, 2), F(3, 2)]
    payment = dot(coordinate_upper_bounds, defect)
    paid_bound = raw_bound + payment
    exact_dual = [F(1, 3), F(1, 3)]
    feasible_primal = [F(1), F(1)]
    check(defect == [F(1, 1000), F(1, 1000)], "LP dual defect")
    check(raw_bound == F(999, 500), "raw value equals 1.998")
    check(paid_bound == F(2001, 1000), "paid bound equals 2.001")
    check(matvec(transpose, exact_dual) == objective, "exact dual equality")
    check(all(a <= b for a, b in zip(matvec(matrix, feasible_primal), rhs)),
          "matching primal point is feasible")
    check(dot(objective, feasible_primal) == dot(rhs, exact_dual) == F(2),
          "matching exact primal and dual values")
    check(raw_bound < dot(objective, feasible_primal), "unpaid value would be false")
    return {"A": matrix, "b": rhs, "c": objective,
            "approximate_dual": approximate_dual, "dual_defect": defect,
            "coordinate_upper_bounds": coordinate_upper_bounds,
            "unpaid_value_invalid_as_upper_bound": raw_bound,
            "residual_payment": payment, "paid_upper_bound": paid_bound,
            "exact_dual": exact_dual, "matching_primal": feasible_primal,
            "exact_optimum": F(2)}


def square_root_radii_polynomial():
    center, approximate_inverse, radius = F(7, 5), F(5, 14), F(1, 50)
    residual = center * center - 2
    y0 = abs(approximate_inverse * residual)
    z1 = abs(1 - approximate_inverse * 2 * center)
    z2 = 2 * abs(approximate_inverse)
    polynomial = y0 + (z1 - 1) * radius + z2 * radius * radius / 2
    derivative = z1 - 1 + z2 * radius
    check(y0 == F(1, 70), "radii Y0")
    check(z1 == 0 and z2 == F(5, 7), "radii derivative constants")
    check(polynomial == -F(39, 7000), "radii polynomial exact value")
    check(derivative == -F(69, 70), "radii derivative exact value")
    check(polynomial < 0 and derivative < 0, "radii certificate signs")
    return {"F": "u^2 - 2", "T": "u - (5/14)*(u^2-2)",
            "center": center, "A": approximate_inverse, "radius": radius,
            "raw_residual": residual, "Y0": y0, "Z1": z1, "Z2": z2,
            "p_at_radius": polynomial, "p_prime_at_radius": derivative,
            "certified_root_interval": [center - radius, center + radius]}


def fixed_base_quadratic_correction():
    target, base, value = F(101, 100), F(1), F(1)
    rows = []
    for round_number in range(1, 4):
        residual = target - value * value
        correction = residual / 2
        displacement = value - base
        new_value = value + correction
        new_residual = target - new_value * new_value
        cross_term = -2 * displacement * correction
        square_term = -correction * correction
        check(2 * correction == residual, f"fixed-base inverse, round {round_number}")
        check(new_residual == cross_term + square_term,
              f"quadratic cross-term identity, round {round_number}")
        rows.append({"round": round_number, "v_before": value,
                     "displacement_from_fixed_base": displacement,
                     "residual_before": residual, "correction_Lr": correction,
                     "cross_term": cross_term, "quadratic_term": square_term,
                     "v_after": new_value, "residual_after": new_residual,
                     "incorrect_square_only_prediction": square_term,
                     "square_only_prediction_is_correct": new_residual == square_term})
        value = new_value
    check(rows[0]["residual_after"] == -F(1, 40000), "first quadratic residual")
    check(rows[0]["square_only_prediction_is_correct"], "first step has zero cross term")
    check(rows[1]["cross_term"] == F(1, 8000000), "second step cross term")
    check(rows[1]["quadratic_term"] == -F(1, 6400000000), "second step square term")
    check(rows[1]["residual_after"] == F(799, 6400000000), "second exact residual")
    check(not rows[1]["square_only_prediction_is_correct"], "second step refutes square-only update")
    return {"Q": "v^2", "target": target, "fixed_base": base,
            "L": "s -> s/2", "residual_convention": "r = target - Q(v)",
            "exact_identity": "r_new = -2*(v-v0)*L(r) - L(r)^2 = -(v-1)*r-r^2/4",
            "rows": rows}


def main():
    results = {
        "status": "all finite exact checks passed",
        "arithmetic": "Python standard-library fractions.Fraction; no floating-point proof steps",
        "scope": "Author derivations and finite rational examples; not independently formally reviewed.",
        "weighted_stability": weighted_stability(),
        "nonuniform_stability": nonuniform_stability(),
        "lp_residual_payment": lp_residual_payment(),
        "sqrt2_radii_polynomial": square_root_radii_polynomial(),
        "fixed_base_quadratic_correction": fixed_base_quadratic_correction(),
    }
    results["exact_checks"] = CHECKS
    output = Path(__file__).resolve().parent / "exact_examples.json"
    output.write_text(json.dumps(encode(results), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": results["status"], "exact_checks": CHECKS,
                      "output": str(output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
