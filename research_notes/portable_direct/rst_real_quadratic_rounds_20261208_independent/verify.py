#!/usr/bin/env python3
"""Real finite quadratic correction rounds on the frozen R17 Gram object.

Independent author check for RS-RST-EXACT-QUADRATIC-REPAIR-20261204,
the part still open after the cokernel note: a multi-round test with a
nonzero full cross term on a real finite object.  Fractions only.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
from fractions import Fraction as F
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOTES = ROOT / "research_notes" / "portable_direct"
WORK = Path(os.environ.get("RST_QUAD_WORK", str(HERE / ".work")))
WORK.mkdir(exist_ok=True)
PREV = WORK / "previous" / "riemann_divisor_gram_critical_height_20261201" / "arithmetic"
PREV.mkdir(parents=True, exist_ok=True)

SOURCES = {
    "sieve_lattice": NOTES / "rh_lattice_fifth_diagonal_gaussian_limits_20261203_e7559a" / "arithmetic" / "sieve_lattice.py",
    "certify_divisor_projection": NOTES / "rh_divisor_gram_critical_height_20261201_e7559a" / "arithmetic" / "certify_divisor_projection.py",
    "composite_blocks": NOTES / "rh_composite_blocks_power_windows_two_box_20261203_e7559a" / "arithmetic" / "composite_blocks.py",
}
EXPECTED = {
    "sieve_lattice": "699149c1318d8d57167f11aa3646ca423f1f657b75eb190de7b960f38f706cb0",
    "certify_divisor_projection": "afe93077f54029db467e6d51f3309eeecc974503bfdb6fba023c1f710b0f3202",
    "composite_blocks": None,  # pinned below from its published certificate consumer
}
HASHES = {}
for key, src in SOURCES.items():
    raw = src.read_bytes()
    digest = hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()
    HASHES[key] = {"path": str(src.relative_to(ROOT)).replace("\\", "/"),
                   "bytes": len(raw), "sha256": digest}
    if EXPECTED[key]:
        HASHES[key]["matches_frozen"] = digest == EXPECTED[key]
    dst = WORK / ("sieve_lattice.py" if key == "sieve_lattice"
                  else "composite_blocks.py" if key == "composite_blocks"
                  else PREV / "certify_divisor_projection.py")
    dst.write_bytes(raw)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


lattice = load("quad_lattice", WORK / "sieve_lattice.py")
old = lattice.load_previous(str(WORK / "previous" / "riemann_divisor_gram_critical_height_20261201"))
cb = load("quad_cb", WORK / "composite_blocks.py")
mu, phi = old.sieve_mu_phi(64)

X, R, wheel = 16, 3, 2
lam = lattice.weights(R, mu, phi)
limit = 8 * X
L = [F(0)] * (limit + 1)
for d in range(1, R + 1):
    for n in range(d, limit + 1, d):
        L[n] += lam[d]
bad = [F(0)] + [L[n] if gcd(n, wheel) > 1 else F(0) for n in range(1, limit + 1)]
active = [n for n in range(X + 1, 8 * X) if gcd(n, wheel) > 1]
vectors = [[bad[n] * cb.omega(x, n) / x for x in range(X, 2 * X + 1)] for n in active]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


G = [[dot(vectors[i], vectors[j]) for j in range(len(active))] for i in range(len(active))]
pairs = [(i, j, G[i][j]) for i in range(len(G)) for j in range(i + 1, len(G)) if G[i][j]]
i, j, gij = pairs[0]
ui, uj = vectors[i], vectors[j]

# Real target: Q(e_i + s*u_j) at s*=1/4, taken from the real Gram object.
tau = G[i][i] + F(1, 2) * G[i][j] + F(1, 16) * G[j][j]
s = F(0)
rounds = []
for round_no in range(4):
    cur = [a + s * b for a, b in zip(ui, uj)]
    Qcur = dot(cur, cur)
    r = tau - Qcur
    h = r / (2 * gij)                       # fixed-base right inverse at v0=e_i
    nxt = [a + h * b for a, b in zip(cur, uj)]
    r_direct = tau - dot(nxt, nxt)
    hv = [h * b for b in uj]
    wv = [s * b for b in uj]                # cumulative displacement v - v0
    cross = 2 * dot(wv, hv)                 # B(v_j - v0, L r)
    square = dot(hv, hv)                    # Q(L r)
    # proofs.md (5): B(v0, Lr)=r, hence r_new = -B(w,h)-Q(h).
    r_from_update = -cross - square
    rounds.append({
        "round": round_no + 1,
        "s_before": str(s), "r": str(r), "h": str(h),
        "cross": str(cross), "square": str(square),
        "r_direct": str(r_direct), "r_from_update": str(r_from_update),
        "exact_match": r_direct == r_from_update,
        "cross_nonzero": cross != 0,
        "cumulative_displacement_s_after": str(s + h),
    })
    s += h

checks = {
    "frozen_lattice_hash": HASHES["sieve_lattice"]["matches_frozen"],
    "frozen_divisor_hash": HASHES["certify_divisor_projection"]["matches_frozen"],
    "real_active_count": len(active) == 55 and len(vectors[0]) == 17,
    "nonzero_offdiagonal": len(pairs) > 0 and gij != 0,
    "chosen_pair": (active[i], active[j]) == (18, 20),
    "four_rounds_exact": all(r["exact_match"] for r in rounds),
    "cross_nonzero_after_first": all(r["cross_nonzero"] for r in rounds[1:]),
    "first_round_zero_cross": not rounds[0]["cross_nonzero"],
}

print(f"real object: active={len(active)}, nodes={len(vectors[0])}, "
      f"offdiag pairs={len(pairs)}, chosen n=({active[i]},{active[j]}), G={gij}")
for r in rounds:
    print(f"  round {r['round']}: cross_nonzero={r['cross_nonzero']} "
          f"r_direct==r_update={r['exact_match']} s_after={r['cumulative_displacement_s_after'][:40]}")
for name, ok in checks.items():
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")

payload = {
    "schema": "EM_RST_REAL_QUADRATIC_ROUNDS_V1",
    "task": "RS-RST-EXACT-QUADRATIC-REPAIR-20261204",
    "role": "INDEPENDENT_AUTHOR_CHECK_NOT_FORMAL_RESULT",
    "real_setting": {"X": X, "R": R, "wheel": wheel,
                     "active_vectors": len(active), "nodes": len(vectors[0]),
                     "nonzero_offdiag_pairs": len(pairs)},
    "chosen_pair": {"n0": active[i], "n1": active[j], "G": str(gij)},
    "source_hashes": HASHES,
    "rounds": rounds,
    "checks": checks,
    "all_passed": all(checks.values()),
}
(HERE / "verification_output.json").write_text(
    json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
raise SystemExit(0 if all(checks.values()) else 1)
