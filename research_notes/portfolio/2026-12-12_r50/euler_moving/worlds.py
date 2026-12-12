"""Exact full-world counts for two independently evolving public source copies."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
import runpy

if not __debug__:
    raise RuntimeError("assertions required")
A = runpy.run_path(str(Path(__file__).with_name("check.py")))
X, F, B, K = (A[k] for k in ("X", "F", "B", "K"))
J, delta, step, contact = (A[k] for k in ("J", "delta", "step", "contact"))
T = A["T"]
strict = A["lib"]["assignment"](A["strict"])
N = len(X) ** 2 * 36 ** 2 * 2 * 3
weight = Fraction(1, N)
gates = [K.CWM_ONE]
for _ in range(70):
    gates.append(K.cwm_propagate(gates[-1], K.CWM_ONE))


def forward():
    count = 0
    for t, i in product(T, range(len(X))):
        y = X[i]
        for u in range(t):
            y = step(y, "HUC"[u % 3])
            count += 1
        assert y == X[F[t][i]]
    return count


@lru_cache(None)
def types(t, b, marked):
    # Every origin checked, including the hidden fields; no probabilistic reduction.
    rows = Counter()
    for i, y in enumerate(F[t]):
        j = B[b][y]
        assert F[b][j] == y
        rows[J[i], delta[i] * marked, J[j], delta[j] * marked] += 1
    return rows


@lru_cache(None)
def multiplicity(n):
    if n == 1:
        return K.cwm_edge(weight)
    half = multiplicity(n // 2)
    mass = K.cwm_recoalesce(half, half)
    if n % 2:
        mass = K.cwm_recoalesce(mass, K.cwm_edge(weight))
    assert (mass.count, mass.total, mass.dominant) == (n, n * weight, weight)
    return mass


def choice(mode, j, change, sign):
    x = j * sign % 3
    first = int(x != 0) if mode == 0 else int(sign * change % 3 == 2)
    return first, (x - first) % 3


def execute(mode):
    labels = set()
    totals, calls = Counter(), Counter()
    bins = defaultdict(lambda: K.CWM_ZERO)
    last = 1 if mode == 0 else 2
    for t, u in product(T, repeat=2):
        b = strict[t] if mode == 0 else t % 18
        c = strict[u] if mode < 2 else (u - (t - b)) % 36
        labels.add((b, c))
        rows = Counter()
        for (l, v, lp, vp), n in types(t, b, mode >= 1).items():
            for (r, z, rp, zp), m in types(u, c, mode >= 2).items():
                # Count explicit pairs of state indices inside a complete-world row.
                rows[(l - r) % 3, (v - z) % 3, (lp - rp) % 3, (vp - zp) % 3] += n * m
        assert sum(rows.values()) == len(X) ** 2
        for (j, dv, jp, dvp), n in rows.items():
            for sign in (1, -1):
                first = choice(mode, j, dv, sign)[0]
                late = choice(mode, jp, dvp, sign)[1]
                d = sign * j % 3
                assert late <= last and (first + late == d or (first + late == 3 and d == 0))
                for a in range(3):
                    state = [None, None, a]  # Only the receiver is read by signed_unit_contact.
                    mass = multiplicity(n)
                    mass = contact(state, 2, sign * first, (1, sign), mass, K, calls)
                    mass = K.cwm_propagate(mass, gates[t + u])
                    for e in range(last):
                        mass = contact(state, 2, sign * int(e < late), (1, sign), mass, K, calls)
                    assert state == [None, None, (a + j) % 3] and mass == multiplicity(n)
                    bins[first + late] = K.cwm_recoalesce(bins[first + late], mass)
                    totals["rows"] += 1
                    totals["worlds"] += n
                    totals["old_steps"] += n * (t + u)
                    totals["contacts"] += n * (first + late)
    assert (totals["worlds"], totals["old_steps"]) == (N, 35 * N)
    assert sum(calls.values()) == totals["rows"] * (1 + last)
    assert sum(v.total for v in bins.values()) == 1
    extra = bins[3].total
    assert extra == [0, Fraction(5, 48), Fraction(85, 768)][mode]
    assert len(labels) == [961, 558, 648][mode]
    assert totals["contacts"] == (1 + 3 * extra) * N
    return dict(label_count=len(labels), counts=totals, row_calls=calls, extra=str(extra),
                contact_bins={k: [v.count, str(v.total), str(v.dominant)] for k, v in bins.items()})


if __name__ == "__main__":
    result = dict(input_weight=str(weight), forward_table_steps=forward())
    for mode, name in enumerate(["strict", "one_half", "both_halves"]):
        result[name] = execute(mode)
    print(json.dumps(result, indent=2, sort_keys=True))
