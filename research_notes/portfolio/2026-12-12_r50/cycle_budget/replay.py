"""Frozen external observer tests. Run with python3 -B replay.py."""

from dataclasses import asdict
from hashlib import sha256
from itertools import product
import json

from cycle import (ATOMS, HERE, KERNELS, REV, ZERO, Spec, branch, cmp,
                   cwm_propagate, decide, div, family, flatten, join, local_lines,
                   mass, pairs, terminal, threshold)


def ratio(x):
    return [x.numerator, x.denominator] if x is not None else None


def state(x):
    assert x.dominant.denominator == 1
    return [x.count, mass(x), x.dominant.numerator]


def by_slope(spec):
    """Second selector. Keep minimum CWM intercept at each literal rate."""
    x = ZERO
    for t in (0, 1):
        matrix = None
        for i in range(spec.n):
            nxt = local_lines(spec, i, t)
            if matrix is None:
                matrix = nxt
                continue
            out = {}
            for key, choices in pairs(matrix, nxt).items():
                best = {}
                for aa, bb in choices:
                    for a, b in product(aa, bb):
                        line = join(a, b)
                        slope = mass(line.rate)
                        if slope not in best or mass(line.base) < mass(best[slope].base):
                            best[slope] = line
                out[key] = list(best.values())
            matrix = out
        for row in terminal(matrix, t):
            for line in row:
                need = spec.target(t) - mass(line.base)
                if need > 0:
                    if not line.rate.live:
                        return None
                    cross = div(need, mass(line.rate))
                    if cmp(x, cross) < 0:
                        x = cross
    return x


def inspect(spec, x, record):
    ok = True
    binding = False
    rows = []
    for t in (0, 1):
        line, rhs = decide(spec, t, x, trace=True)
        val = line.value(x)
        full, full_rhs = decide(spec, t, x, full=True)
        # Compare both modes with the unpruned (4) simultaneously below.
        if mass(val) < rhs:
            ok = False
        if mass(val) == rhs and line.rate.live:
            binding = True
        leaves = list(flatten(line.trace))
        assert [item[0] for item in leaves] == list(range(spec.n))
        assert all(item[1] == t and item[3] == leaves[(i+1) % spec.n][2]
                   for i, item in enumerate(leaves))
        assert sum(item[4] for item in leaves) % 2 == t
        rows.append(dict(t=t, shifted_base=state(line.base), rate=state(line.rate),
                         at_x=state(val), rhs=rhs, trace=leaves if record else [],
                         all_cuts_at_x=state(full.value(x)), all_cuts_rhs=full_rhs))
    all_ok = all(row["all_cuts_at_x"][1] >= row["all_cuts_rhs"] for row in rows)
    assert ok == all_ok
    return ok, binding, rows


def check(spec, expected="compute", record=True):
    x, stats = threshold(spec)
    other = by_slope(spec)
    assert (x is None and other is None) or (
        x is not None and other is not None and cmp(x, other) == 0)
    if expected != "compute":
        assert (x is None and expected is None) or (
            x is not None and expected is not None and cmp(x, div(*expected)) == 0)
    at = spec.stop() if x is None else x
    ok, binding, rows = inspect(spec, at, record)
    assert ok == (x is not None)
    assert x is None or not x.numerator or binding
    initial, _, _ = inspect(spec, ZERO, False)
    assert initial == (x is not None and not x.numerator)
    return dict(input=asdict(spec), lambda_min=ratio(x), tested_at=ratio(at),
                initial_ok=initial, pivot_log=stats, certificates=rows)


def verify_core(spec, tables, x, scale):
    """Check (scale*D)-scaled table core by labeled positive projection at x."""
    def scaled(weight):
        return mass(cwm_propagate(branch(weight), branch(scale)))

    assert all(len(bits) == spec.n and set(bits) <= {"0", "1"} for bits in tables)
    core = family(branch(w) for w in tables.values())

    def schedule(a, b):
        return mass(family((cwm_propagate(branch(a), branch(x.denominator)),
                            cwm_propagate(branch(b), branch(x.numerator)))))

    lhs = family((cwm_propagate(core, branch(x.denominator)),
                  branch(scaled(schedule(*spec.delta)))))
    assert mass(lhs) == scaled(schedule(spec.D, 0))
    rows = []
    for i, row in enumerate(spec.P):
        projected = [family(branch(w) for bits, w in tables.items()
                            if (int(bits[i]), int(bits[(i+1) % spec.n])) == atom)
                     for atom in ATOMS]
        missing = family(branch(max(0, mass(q) - scaled(p))) for q, p in zip(projected, row))
        assert schedule(mass(missing), 0) <= scaled(schedule(spec.start[i], spec.speed[i]))
        rows.append(dict(q=[state(q) for q in projected], D_plus=state(missing)))
    return dict(at=ratio(x), denominator=scaled(spec.D), tables=tables, total=state(core), projected=rows)


def run():
    eq, neq, one = (2, 0, 0, 2), (0, 2, 2, 0), (0, 0, 0, 4)
    z = (0,) * 4
    prior = (eq, one, eq, neq)
    path = (neq, one, one, one)
    overlap = ((9, 7, 3, 13), (13, 3, 3, 13), (13, 3, 3, 13), (3, 17, 9, 3))
    inputs = {
        "prior_slope_two": (Spec(4, prior, (0, 0, 0, 2), (0, 4, 0, 0)), (3, 4)),
        "near_cuts_pass": (Spec(4, path, (2, 0, 4, 0), (4, 0, 0, 0)), (1, 2)),
        "fixed_obstruction": (Spec(4, path, (2, 0, 0, 0), (0, 0, 4, 0)), None),
        "overlap_sharp": (Spec(32, overlap, z, z, (0, 32)), (1, 4)),
        "both_budgets": (Spec(32, overlap, z, (3, 2, 0, 4), (1, 8)), "compute"),
        "no_change": (Spec(4, (eq,) * 4, z, z), (0, 1)),
        "empty_core": (Spec(4, path, z, z, (4, 0)), (0, 1)),
        "odd_long": (Spec(32, (overlap + ((16, 0, 0, 16),)) * 7,
                          (0, 1, 3, 0, 1) * 7, (1, 5, 2, 7, 3) * 7, (0, 2)), "compute"),
    }
    cases = {name: check(*item) for name, item in inputs.items()}
    cores = {
        "prior_slope_two": ({"0000": 1, "1111": 1, "0011": 1, "1100": 1}, (3, 4), 1),
        "near_cuts_pass": ({"1111": 4}, (1, 2), 1),
        "overlap_sharp": ({"1000": 3, "0111": 3, "1100": 3, "0011": 3,
                           "1110": 3, "0001": 3, "1111": 3, "0000": 3}, (1, 4), 1),
        "both_budgets": ({"1000": 72, "0111": 83, "1100": 65, "0011": 40,
                          "1110": 51, "0001": 40, "1111": 60, "0000": 60}, (7, 17), 17),
    }
    for name, (tables, x, scale) in cores.items():
        assert cmp(div(*x), div(*cases[name]["lambda_min"])) == 0
        cases[name]["positive_witness"] = verify_core(inputs[name][0], tables, div(*x), scale)

    # All three-edge point laws. The closed-form assertions are proved in examples.md.
    counts = [0] * 4
    for atoms in product(ATOMS, repeat=3):
        targets = tuple(tuple(int(atom == pair) for atom in ATOMS) for pair in atoms)
        bad = sum(atoms[i-1][1] != atoms[i][0] for i in range(3))
        counts[bad] += 1
        check(Spec(1, targets, (0,)*3, (1,)*3),
              [(0, 1), (1, 2), (1, 2), (2, 3)][bad], False)
        check(Spec(1, targets, (0,)*3, (0,)*3, (0, 1)),
              (int(bad != 0), 1), False)

    return dict(
        exact_source_revision=dict(repository_revision=REV, kernels_sha256=KERNELS,
                                   scripts_sha256={name: sha256((HERE / name).read_bytes()).hexdigest()
                                                   for name in ("cycle.py", "replay.py")}),
        entrypoint="python3 -B replay.py",
        input_carrier="Synthetic D-scaled P[00,01,10,11], (start,speed), delta. No phase or native cells.",
        branch_identity_and_provenance=(
            "Frozen input and deterministic trace (i,t,left,right,s,z,k). "
            "Each supported leaf is an edge, atom or budget port, and replica index. "
            "The CWM columns are count,total,dominant. See algorithm.md."),
        observer_and_future_operation_scope=(
            "Affinely weighted positive path masses under disjoint segment concatenation, "
            "fixed boundary and XOR, lower envelope, closed-cycle feasibility and one active trace."),
        operation_semantics=(
            "BRC cwm_edge, cwm_from_positive_weights, cwm_propagate, cwm_recoalesce, "
            "typed minimum selector and structural DIV nodes. No materialized quotient."),
        output_and_residual_certificate=dict(
            cases=cases, all_triangle_point_laws_by_conflict_count=counts,
            triangle_schedules=["unit reference rates", "unit overlap-deficit rate"],
            checks="Slope selector and full lifted cuts on boundary and zero. All assertions passed.",
            arithmetic="Exact finite positive inputs. No truncated branch mass or rounded roots.",
            native_status="MISSING_COMPONENT", residual_attribution="UNKNOWN"),
    )


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2, sort_keys=True))
