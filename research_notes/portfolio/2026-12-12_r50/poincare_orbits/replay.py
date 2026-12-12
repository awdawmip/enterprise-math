"""Check the small certificates and combine the stored counts, using only the standard library."""
from collections import Counter
from math import gcd
from pathlib import Path
import json

from arithmetic import complete, direct, killed, signature
from group import reduce_certificate, mul

if not __debug__:
    raise RuntimeError("Use Python without -O.")


def run(rec):
    reports = rec["reports"]
    proofs = rec["certificates"]
    assert set(proofs) == {"101220001", "121220001", "16", "9", "5", "-60"}
    summary = {}
    for label, cert in proofs.items():
        diag, values = reduce_certificate(cert)
        assert diag == cert["nonzero_diagonal"] and values == cert["transformed_euler"]
        r = len(diag)
        tests = []
        for row in values:
            g = gcd(*row[r:])
            torsion = tuple(x for x in diag if x > 1)
            w = tuple(y for x, y in zip(diag, row) if x > 1)
            sig = signature(torsion, w, g)
            tests.append(sig)
            for m in list(range(2, 151))+[180, 360, 720, 1440]:
                assert killed(sig, m) == direct(diag, row[:r], g, m)
        if label in ("101220001", "121220001"):
            v = (-1, 0, 2, 2, -2, 2, 4, 6, 3)
            assert diag == [1]*8 and cert["word"] == label and cert["tag"] == "Weeks-B"
            assert not any(y[0] for y in mul(cert["matrix"], [[x] for x in v]))
            readouts = [abs(y[0]) for y in mul(cert["euler"], [[x] for x in v])]
            assert Counter(readouts) == {0: 9, 4: 13, 6: 2, 8: 6, 10: 2, 12: 3, 16: 1}
            assert complete(tests) == dict(required_one_of=[60], forbidden_divisors_of=[])
        else:
            assert tests == [(int(label),)]
            if label == "-60":
                assert r == len(cert["right_basis"])
        summary[label] = dict(control=cert["tag"], leaf=cert["word"], roots=len(tests))
    roots = Counter()
    leaves = Counter()
    count = 0
    for tag, ex in reports.items():
        n, c = ex["n"], ex["counts"]
        assert c["rooted"] == 4*n*c["leaves"] and c["leaves"] == 3**n
        local, dead = Counter(), Counter()
        for z in ex["representatives"]:
            s = tuple(z["sig"])
            assert 0 <= z["among_dead_leaves"] <= z["count"]
            local[s] += z["count"]
            dead[s] += z["among_dead_leaves"]
        local[()] += c["rooted"]-sum(local.values())
        assert local[()] >= 0 and sum(dead.values()) == 4*n*c["exact_dead"]
        assert complete(local) == ex["rooted_criterion"]
        assert complete(s for s in dead if dead[s]) == ex["whole_criterion"]
        roots.update(local)
        leaves.update(dead)
        count += c["leaves"]
    for k, tab in (("all_rooted", roots), ("dead_leaf_roots", leaves)):
        assert Counter({tuple(x["test"]): x["count"] for x in rec[k]}) == tab
    assert complete(roots) == rec["complete_rooted"] == dict(
        required_one_of=[720], forbidden_divisors_of=[])
    assert complete(s for s in leaves if leaves[s]) == rec["complete_leaf"] == dict(
        required_one_of=[60], forbidden_divisors_of=[60])
    assert len(reports) == 10 and count == 59334 and sum(roots.values()) == 2130936
    return dict(proofs=summary, controls=len(reports), leaves=count, roots=sum(roots.values()),
                complete_rooted=rec["complete_rooted"], complete_leaf=rec["complete_leaf"])


if __name__ == "__main__":
    raw = json.loads(Path(__file__).with_name("verification.json").read_text())
    print(json.dumps(run(raw), sort_keys=True, indent=2))
