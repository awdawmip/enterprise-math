#!/usr/bin/env python3
"""Reuse saved G and log2 intervals for the new quarter-power grid.

The small outward integer operations below retain the archived interval
primitive formulas without importing its logarithm-generating initialization.
"""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

S = 10**80
ZERO = (0, 0)


def ceildiv(a, b):
    return -((-a)//b)


def rat(x):
    x = F(x)
    return x.numerator*S//x.denominator, ceildiv(x.numerator*S, x.denominator)


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def qmul(x, p, q=1):
    if p < 0:
        lo, hi = qmul(x, -p, q)
        return -hi, -lo
    return x[0]*p//q, ceildiv(x[1]*p, q)


def mul(x, y):
    products = [a*b for a in x for b in y]
    return min(products)//S, ceildiv(max(products), S)


def square(x):
    low = 0 if x[0] <= 0 <= x[1] else min(x[0]**2, x[1]**2)
    return low//S, ceildiv(max(x[0]**2, x[1]**2), S)


def total(values):
    lo = hi = 0
    for a,b in values:
        lo += a
        hi += b
    return lo, hi


def overlap(x, y):
    return max(x[0], y[0]) <= min(x[1], y[1])


def decode(row):
    factor = 10**(80-row["denominator_power_of_10"])
    return tuple(int(v)*factor for v in row["integer_bounds"])


def decimal(v, upper=False):
    factor = 10**45
    z = ceildiv(v, factor) if upper else v//factor
    sign = "-" if z < 0 else ""
    z = abs(z)
    return f"{sign}{z//10**35}.{z%10**35:035d}"


def record(v):
    return {"lower": decimal(v[0]), "upper": decimal(v[1], True),
            "integer_bounds": list(map(str,v)), "denominator_power_of_10": 80}


def locate(root, name):
    found = list(root.rglob(name))
    if len(found) != 1:
        raise ValueError((name,len(found)))
    return found[0]


def algebra_checks(inputs):
    counts = {"exact_integer_green_sums": 0,
              "exact_half_integer_green_sums": 0,
              "exact_odd_quarter_green_sums": 0,
              "single_source_jump_aggregation": 0,
              "source_jump_nonzero_contributions": 0,
              "exact_fourth_degree_integer_sums": 0}
    for gap in range(1, inputs["green_gap_max"]+1):
        for n in range(gap+1):
            green = lambda t: F(min(F(n),t)*(gap-max(F(n),t)),gap)
            target = F(n*(gap-n),2)
            assert sum((green(F(t)) for t in range(1,gap)),F(0)) == target
            counts["exact_integer_green_sums"] += 1
            assert sum((green(F(2*t+1,2)) for t in range(gap)),F(0)) == target
            counts["exact_half_integer_green_sums"] += 1
            assert sum((green(F(2*t+1,4)) for t in range(2*gap)),F(0)) == 2*target
            counts["exact_odd_quarter_green_sums"] += 1
    for j in range(8, inputs["source_jump_quarter_max"]+1):
        direct = {}
        for n in range(1,j+1):
            coefficient = F(0)
            if j == n:
                coefficient += F(4,n)
            if j == 2*n:
                coefficient -= F(6,n)
            if j == 4*n:
                coefficient += F(2,n)
            if coefficient:
                direct[n] = coefficient
                counts["source_jump_nonzero_contributions"] += 1
        expected = {j:F(4,j)}
        if j%2 == 0:
            expected[j//2] = F(-12,j)
        if j%4 == 0:
            expected[j//4] = F(8,j)
        assert direct == expected
        counts["single_source_jump_aggregation"] += 1
    for r in range(1, inputs["fourth_moment_gap_max"]+1):
        assert sum(t*t*(r-t)*(r-t) for t in range(1,r)) == (r**5-r)//30
        assert (r**5-r)%30 == 0
        counts["exact_fourth_degree_integer_sums"] += 1
    return counts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--previous",type=Path,required=True)
    parser.add_argument("--inputs",type=Path,
                        default=Path(__file__).with_name("quarter_power_grid_inputs.json"))
    parser.add_argument("--output",type=Path,
                        default=Path(__file__).with_name("quarter_power_grid_certificate.json"))
    args = parser.parse_args()
    inputs = json.loads(args.inputs.read_text())
    observations = args.previous/"prime_trapezoid/prime_trapezoid_certificate.json"
    constants = locate(args.previous,"log_energy_constants_certificate.json")
    prior = json.loads(observations.read_text())
    log2 = decode(json.loads(constants.read_text())["constants"]["log_2"])
    rows = []
    centers = set()
    counts = algebra_checks(inputs)
    counts.update({"integer_hat_first_moments":0,"integer_hat_second_moments":0,
                   "closed_hat_partitions":0,"old_node_subset_checks":0})
    old_appearances = 0
    for k in range(inputs["first_dyadic_k"],inputs["last_dyadic_k"]+1):
        x = 1<<k
        r = 1<<(3*k//4)
        nodes = list(range(x,2*x+1,r))
        old_row = next(row for row in prior["rows"] if row["X"]==x)
        old_values = {row["n"]:decode(row["G"]) for row in old_row["nodes"]}
        old_appearances += len(old_values)
        g = [old_values[n] for n in nodes]
        assert all(v[0]>0 for v in g)
        counts["old_node_subset_checks"] += len(nodes)
        centers.update(nodes)
        mu = [ZERO for n in nodes]
        for i,(left,right) in enumerate(zip(nodes,nodes[1:])):
            for n in range(left,right):
                wl,wr = F(right-n,r),F(n-left,r)
                assert wl+wr == 1
                assert wl*left+wr*right == n
                assert wl*left*left+wr*right*right == n*n+(n-left)*(right-n)
                counts["closed_hat_partitions"] += 1
                counts["integer_hat_first_moments"] += 1
                counts["integer_hat_second_moments"] += 1
                mu[i] = add(mu[i],rat(wl/(n*n)))
                mu[i+1] = add(mu[i+1],rat(wr/(n*n)))
        mu[-1] = add(mu[-1],rat(F(1,4*x*x)))
        counts["closed_hat_partitions"] += 1
        counts["integer_hat_first_moments"] += 1
        counts["integer_hat_second_moments"] += 1
        assert overlap(total(mu),total(rat(F(1,n*n)) for n in range(x,2*x+1)))
        assert overlap(total(qmul(w,n) for w,n in zip(mu,nodes)),
                       total(rat(F(1,n)) for n in range(x,2*x+1)))
        aplus = total(mul(w,square(v)) for w,v in zip(mu,g))
        cminus = add(rat(1),qmul(log2,3*(k+2),2))
        cplus = add(rat(1),qmul(log2,2*(k+2)))
        minus_fee = qmul(square(cminus),r**4-1,30*x**3)
        plus_fee = qmul(square(cplus),r**4-1,30*x**3)
        rows.append({"k":k,"X":x,"r":r,"M":x//r,"node_count":len(nodes),
                     "old_square_root_grid_node_count":len(old_values),
                     "positive_node_energy":record(aplus),
                     "negative_node_energy":record(ZERO),
                     "negative_residual_square_upper":record(minus_fee),
                     "positive_residual_square_upper":record(plus_fee),
                     "nodes":[{"n":n,"G":record(v),"mu":record(w)}
                              for n,v,w in zip(nodes,g,mu)]})
    output = {
        "schema":"EM_QUARTER_POWER_SINGLE_KERNEL_GRID_V1",
        "date":"2026-11-30","status":"PASS","inputs":inputs,
        "dependencies":[{"path_in_previous":str(p.relative_to(args.previous)),
                         "sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
                        for p in [observations,constants]],
        "arithmetic":"Exact Fraction geometric identities; 80-digit outward integer interval operations on saved G and log2 inputs",
        "counts":counts,
        "observations":{"closed_windows":len(rows),
                        "old_node_appearances":old_appearances,
                        "new_grid_node_appearances":sum(row["node_count"] for row in rows),
                        "distinct_reused_G_centers":len(centers),
                        "additional_G_evaluations":0,
                        "additional_sieves":0,"additional_logarithm_calls":0,
                        "additional_thickness_exponentials":0,
                        "old_certificate_program_main_executions":0},
        "rows":rows,
        "scope":"Finite budgets on a subset of archived same-kernel nodes. The unbounded quarter-power-grid RH equivalences are proved in QUARTER_POWER_SINGLE_KERNEL_GRID.md. Original source acquisition cost remains in the prior certificate.",
    }
    args.output.write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"counts":counts,"observations":output["observations"]},ensure_ascii=False))
    for row in rows:
        print(row["X"],row["r"],row["node_count"],
              row["positive_node_energy"]["lower"],row["positive_node_energy"]["upper"])


if __name__ == "__main__":
    main()
