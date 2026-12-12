"""Burnside by orbits of unordered endpoint pairs in every 14-vertex kernel."""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Assertions required")
HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "q30"
REVISION = "937045c3ca2a50f888bf4c720b2bc7073dc9641a"
PINS = {
    "kernels.py": "96f0494381eaf7475b01d0eb5d1ddd9dbbc1f569c17824428efe75340f9dbb1c",
    "kernels.json": "e4e686cf01656ceb7d21a2f8aab373ae82ded0b4741c845491d99a138f6a419e",
    "replay.py": "5b5ffcc658729b9c8c5b4dfe41365f808a0ba586e00bfd52a7fc70ff2e1f0124",
}
for name, value in PINS.items():
    assert sha256((BASE / name).read_bytes()).hexdigest() == value
sys.path.insert(0, str(BASE))
import kernels as K


def profile(graph, permutation):
    """One entry per cycle of the vertex action on nonempty edge bundles."""
    blocks = Counter(graph)
    entries = []
    while blocks:
        first = i, j = next(iter(blocks))
        m = blocks[first]
        assert m in (1, 2) and (i != j or m == 1)
        k = 0
        while True:
            assert blocks.pop((i, j)) == m
            k += 1
            i, j = sorted((permutation[i], permutation[j]))
            if (i, j) == first:
                break
        entries.append(("L" if i == j else "S" if m == 1 else "D", k))
    assert sum(k*(1 + (tag == "D")) for tag, k in entries) == 21
    return tuple(sorted(entries))


def generate():
    data = json.loads((BASE / "kernels.json").read_text())
    kernels = []
    for r in range(2, 15, 2):
        raw, kernels = K.generate(r, kernels, K.unit_steps(r))
        record = data["sectors"][r//2 - 1]
        assert (r, raw, len(kernels)) == (record["r"], record["generated"], record["kernels"])
    actions, checks = K.coverage(14, kernels)
    assert all(json.loads(json.dumps(v)) == record[k] for k, v in checks.items())

    mass = defaultdict(lambda: K.CWM_ZERO)
    digest = sha256()
    for i, ((graph, _, _), perms) in enumerate(zip(kernels, actions)):
        branch = K.cwm_edge(Fraction(1, len(perms)))
        for permutation in perms:
            key = profile(graph, permutation)
            digest.update((json.dumps((i, permutation, key), separators=(",", ":")) + "\n").encode())
            mass[key] = K.cwm_recoalesce(mass[key], branch)
    total = K.CWM_ZERO
    for key in sorted(mass):
        total = K.cwm_recoalesce(total, mass[key])
    assert total.total == len(kernels) and total.count == sum(map(len, actions))
    return {
        "q30_commit": REVISION, "q30_inputs": PINS, "brc_inputs": K.PIN,
        "kernel_digest": checks["ordered_kernel_digest"],
        "kernel_vertex_action_digest": digest.hexdigest(),
        "carrier": "kernel index and vertex automorphism, projected to edge-bundle cycles",
        "positive_cwm": "one branch per action, weight reciprocal of vertex group order",
        "scope": "fixed length assignments for the S, L and D bundle generating functions",
        "total": K.cwm_dict(total), "profiles": len(mass),
        "rows": [[" ".join(f"{tag}{k}" for tag, k in key),
                  mass[key].count, str(mass[key].total), str(mass[key].dominant)]
                 for key in sorted(mass)],
    }


if __name__ == "__main__":
    print(json.dumps(generate(), ensure_ascii=False, indent=2))
