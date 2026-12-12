"""Python 3.10+ metadata proof checks. Never read BRC payload or change a Task."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Run without -O.")
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))

import fibers
import inverse
import late
import strict
import symmetry
from stage import Plan, build, preflight, split_count


def read(path, sha):
    data = (ROOT / path).read_bytes()
    assert sha256(data).hexdigest() == sha
    return data


def t6():
    name = "src/enterprise_math/composition_safe_collapse.py"
    read(name, "a5031cbd860dbb9195e02fa872dc1abbc10e2b27f47a397125749b8078474529")
    spec = spec_from_file_location("finite_quotient", ROOT / name)
    tool = module_from_spec(spec)
    spec.loader.exec_module(tool)
    return tool


def transposition(i, n=8):
    p = list(range(n))
    p[i], p[i + 1] = p[i + 1], p[i]
    return tuple(p)


def verify_group_bound(plan, split):
    # Conjugate permutations have identical cycle counts. Test one example
    # per cycle type, representing all permutations of 8 columns.
    from stage import cycles
    types = {}
    for p in permutations(range(plan.a)):
        if p != tuple(range(plan.a)):
            types[tuple(sorted(cycles(p)))] = p
    result = {}
    for i, j in split:
        counts = [split_count(p, i, j) for p in types.values()]
        ref = split_count(transposition(0), i, j)
        assert max(counts) == ref
        result[f"{i},{j}"] = [min(counts), max(counts)]
    # Actual direct joins with relative shifts and equal-orbit diagonals.
    for p in types.values():
        sy = {key: p for key in split}
        proof, _, terms = build(plan, sy)
        assert proof["total"] <= 4049
        seen = set()
        for family, masks in terms:
            if family != "AA":
                continue
            labelled = fibers.orientations(family, masks, sy)
            assert seen.isdisjoint(labelled)
            seen.update(labelled)
        assert len(seen) == inverse.upto(16)
    return dict(nontrivial_cycle_types=len(types), split_min_max=result)


def main():
    old = json.loads(read(
        "research_notes/BRC_SHOR_ALLOCATION_QUOTIENT_S11_46C44DD0_20260930_RESULT.json",
        "164cb990c3f06297bfff53ec31e44c95fa32566e08244a3ddcc224ddc0792984"))
    new = json.loads(read(
        "research_notes/BRC_SHOR_EFFECT_CERT_S12_6B33B2CEAEBC_20260930_RESULT.json",
        "3df88e6c61fe9b91e1e725e5ed38dbfa177ce2075f492037ae2b268eac260344"))
    assert new["quota"]["rescue_profile_plus_join_plus_fold_units"] == 4096
    a = Plan(8, 4)
    conditional = {(1, 2): transposition(0), (1, 3): transposition(2),
                   (2, 2): transposition(4)}
    assert symmetry.identify()[0] == conditional
    checks = {
        "13_exact": (Plan(8, 9, full=True), {}, 7620),
        "19_exact": (Plan(8, 4, full=True), {}, 3213),
        "24_exact": (Plan(8, 0, full=True), {}, 2333),
        "19_all": (a, {}, 4733),
        "19_all_hidden_A": (Plan(7, 4, 1), {}, 3015),
        "19_all_hidden_B": (Plan(8, 3, 0, 1), {}, 4237),
        "19_all_conditional": (a, conditional, 4049),
        "19_all_mixed_cycles": (a, {(1, 2): (1, 2, 0, 4, 5, 6, 7, 3),
                                    (1, 3): (1, 2, 3, 4, 5, 0, 7, 6),
                                    (2, 2): (1, 2, 3, 0, 5, 6, 7, 4)}, None),
        "small_charged_hidden": (Plan(3, 2, 3, 2, full=True),
                                 {(1, 2): transposition(1, 3)}, None),
        "small_empty": (Plan(0, 0, 1, 0, full=True, k=0), {}, None),
    }
    quotient = t6()
    gate = {}
    for tag, (plan, sy, bound) in checks.items():
        row = fibers.compare(plan, sy, quotient)
        if bound is not None:
            assert row["certificate"]["total"] == bound
        row['separable_fee'] = strict.audit(plan, sy, quotient)
        gate[tag] = row
    omit = {}
    for split in conditional:
        partial = {ij: p for ij, p in conditional.items() if ij != split}
        bound = preflight(a, partial)["total"]
        assert bound > 4096
        omit[str(split)] = bound
    relative = verify_group_bound(a, conditional)
    # 720 small metadata fixtures, both orientations and quota conventions.
    fixtures, raw, folded = 0, 0, 0
    for aa in range(4):
        for bb in range(3):
            for ha in range(3):
                for hb in range(2):
                    for full in (False, True):
                        for k in range(5):
                            plan = Plan(aa, bb, ha, hb, full, k)
                            sy = {ij: transposition(0, aa)
                                  for ij in plan.splits("AA") if aa >= 2}
                            row = fibers.compare(plan, sy, quotient)
                            assert row["tested"]
                            assert strict.audit(plan, sy, quotient)["raw"] == row["raw"]
                            fixtures += 1
                            raw += row["raw"]
                            folded += row["externally_checked_fibers"]
    return dict(static=symmetry.audit(), aggregate=inverse.check(new), late=late.run(old), gate=gate,
                omit_one_split=omit, cyclic=relative,
                small=dict(fixtures=fixtures, labeled=raw, fibers=folded),
                negative=fibers.boundary(a, conditional, quotient))


if __name__ == "__main__":
    output = (json.dumps(main(), sort_keys=True, indent=2) + "\n").encode()
    if sys.argv[1:] == ["--emit"]:
        sys.stdout.buffer.write(output)
    elif sys.argv[1:]:
        raise SystemExit("usage: python3 -BI replay.py [--emit]")
    elif (HERE / "checked.json").read_bytes() == output:
        print("OK", sha256(output).hexdigest())
    else:
        raise SystemExit("checked.json differs")
