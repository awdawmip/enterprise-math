"""Full Regina census of all ten controls. Optional compact replay uses replay.py."""
from collections import Counter
from importlib.metadata import version
from itertools import product
from math import gcd
import json
from arithmetic import complete, killed, direct, signature
from sweep import DIGEST, R, base, stats, solve, orbits, check_group


def archive(counter):
    return [dict(test=k, count=v) for k, v in sorted(counter.items())]


def all_masks():
    result = {}
    for tag, (name, args) in base.CASES.items():
        if name == "fromIsoSig":
            continue
        t = getattr(R.Example3, name)(*args)
        if t.size() > 2:
            continue
        b, d, e = base.build(t)
        parts = orbits(t, b, d, e)
        count = 0
        m = 3*t.size()
        for mask in range(1, 1 << m):
            cols = tuple(i for i in range(m) if mask >> i & 1)
            live = [x["chi"] for x in parts if set(x["columns"]) <= set(cols)]
            torsion, rank, states = solve(b, d, cols)
            check_group(b, d, cols, len(live), gcd(*live), rank, torsion, states)
            count += 1
        result[tag] = count
    return result


def main():
    assert version("regina") == "7.4.1"
    roots, leaves, seen, proofs = Counter(), Counter(), set(), {}
    examples = {}
    for tag in base.CASES:
        examples[tag] = stats(tag, roots, leaves, seen, proofs)
    mods = tuple(range(2, 151))+(180, 360, 720, 1440)
    for torsion, vals, g in seen:
        sig = signature(torsion, vals, g)
        for m in mods:
            assert direct(torsion, vals, g, m) == killed(sig, m)
    result = dict(original_sha256=DIGEST, package=version("regina"),
                  reports=examples, all_rooted=archive(roots), dead_leaf_roots=archive(leaves),
                  complete_rooted=complete(roots), complete_leaf=complete(leaves),
                  distinct_reductions=len(seen), min_modulus=min(mods), modulus_count=len(mods),
                  direct_replays=len(mods)*len(seen), extra_nonempty_masks=all_masks(),
                  certificates=proofs)
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
