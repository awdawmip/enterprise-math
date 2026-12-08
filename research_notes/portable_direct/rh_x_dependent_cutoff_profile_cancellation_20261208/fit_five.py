"""Five-scale consistency test for S(L) = S_inf (1 - C/L).

For every bin_deficit JSON:
  - fit c_i = c0 + b v over the 32 bins (unweighted and mass-weighted),
  - report C = (1-b) L,
  - report S/(x/L^2) and the extrapolated S_inf = S/(1-C/L).

Then fit the five S values against 1/L and 1/L^2 and compare with the
first-principles candidate -0.090224519925528.
"""

import glob
import json
import math
import os

CAND = -0.090224519925528
NOTE = os.path.dirname(os.path.abspath(__file__))


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def fit_line(xs, ys, ws=None):
    if ws is None:
        ws = [1.0] * len(xs)
    sw = sum(ws)
    sx = sum(w * x for w, x in zip(ws, xs)) / sw
    sy = sum(w * y for w, y in zip(ws, ys)) / sw
    sxx = sum(w * (x - sx) ** 2 for w, x in zip(ws, xs))
    sxy = sum(w * (x - sx) * (y - sy) for w, x, y in zip(ws, xs, ys))
    b = sxy / sxx
    a = sy - b * sx
    ss = sum(w * (y - a - b * x) ** 2 for w, x, y in zip(ws, xs, ys))
    dof = max(len(xs) - 2, 1)
    s2 = ss / dof
    sa = math.sqrt(s2 * (1.0 / sw + sx * sx / sxx))
    sb = math.sqrt(s2 / sxx)
    return a, b, sa, sb, s2


def solve3(A, y):
    # Gaussian elimination for a small dense system.
    n = len(y)
    M = [row[:] + [y[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                for k in range(c, n + 1):
                    M[r][k] -= f * M[c][k]
    return [M[i][n] / M[i][i] for i in range(n)]


def polyfit(xs, ys, deg):
    # Scale to t = 20 x so the normal-equation matrix is well conditioned.
    t = [20.0 * x for x in xs]
    A = [[sum(x ** (i + j) for x in t) for j in range(deg + 1)] for i in range(deg + 1)]
    b = [sum(y * x ** i for x, y in zip(t, ys)) for i in range(deg + 1)]
    return solve3(A, b)


rows = []
for path in sorted(glob.glob(os.path.join(NOTE, "bin_deficit_1e*_b32.json")), key=lambda p: int(os.path.basename(p).split("_")[2].split("e")[1].split("_")[0])):
    d = load(path)
    x = d["x"]
    L = d["log_x"]
    bins = d["bins"]
    vs = [(b["v_lo"] + b["v_hi"]) / 2 for b in bins]
    cs = [b["c_i"] for b in bins]
    es = [b["expected"] for b in bins]
    a, bb, sa, sb, s2 = fit_line(vs, cs)
    aw, bw, saw, sbw, s2w = fit_line(vs, cs, es)
    C = (1.0 - bb) * L
    Cw = (1.0 - bw) * L
    rows.append(
        {
            "x": x,
            "L": L,
            "c_mean": d["c_mean"],
            "c0": a,
            "b": bb,
            "C": C,
            "c0_w": aw,
            "b_w": bw,
            "C_w": Cw,
            "S": d["S_over_x_over_L2"],
            "S_model": d["S_model_projection_over_x_over_L2"],
        }
    )

print("scale        L        c_mean    c0       b        C=(1-b)L   c0_w     b_w      C_w      S/(x/L^2)")
for r in rows:
    print(
        f"{r['x']:>10.0e} {r['L']:9.4f} {r['c_mean']:8.4f} {r['c0']:8.4f} "
        f"{r['b']:8.4f} {r['C']:9.3f} {r['c0_w']:8.4f} {r['b_w']:8.4f} {r['C_w']:8.3f} {r['S']:+.6f}"
    )

# joint fit C over all four/eight scales is done elsewhere; here use each
print()
print("C consistency: unweighted C range", min(r["C"] for r in rows), max(r["C"] for r in rows))
Cbar = sum(r["C"] for r in rows) / len(rows)
print(f"mean C = {Cbar:.4f}")
print()
print("S_inf per scale using each scale's own C: S/(1-C/L)")
for r in rows:
    print(f"  {r['x']:>10.0e}  {r['S'] / (1.0 - r['C'] / r['L']):+.6f}")
print("S_inf using common C = mean C")
for r in rows:
    print(f"  {r['x']:>10.0e}  {r['S'] / (1.0 - Cbar / r['L']):+.6f}")

inv = [1.0 / r["L"] for r in rows]
S = [r["S"] for r in rows]
print()
print("S = a + b/L:")
a, b, sa, sb, s2 = fit_line(inv, S)
print(f"  a={a:+.6f} +/- {sa:.6f}   b={b:+.6f} +/- {sb:.6f}   residual variance={s2:.6g}")
print(f"  candidate {CAND:+.6f}; distance {(a - CAND) / sa:+.2f} sigma")
print("S = a + b/L + c/L^2:")
p = polyfit(inv, S, 2)
print(f"  a={p[0]:+.6f}  b={20.0 * p[1]:+.6f}  c={400.0 * p[2]:+.6f}")

# Fit S = Sinf (1 - C/L): linear in (Sinf, Sinf*C)
# S = Sinf - D/L with D = Sinf*C
print()
print("S = Sinf (1 - C/L):  Sinf = a, C = -b/a")
print(f"  Sinf={a:+.6f}  C={-b / a:+.4f}")
print(f"  C=10 with fitted slope held fixed gives Sinf={-b / 10.0:+.6f}")

print("S = a + b/L^2:")
inv2 = [1.0 / r["L"] ** 2 for r in rows]
a2, b2, sa2, sb2, s22 = fit_line(inv2, S)
print(f"  a={a2:+.6f} +/- {sa2:.6f}   b={b2:+.6f} +/- {sb2:.6f}")

Sinf0 = CAND
Cs = [r["L"] * (1.0 - r["S"] / Sinf0) for r in rows]
Cfix = sum(Cs) / len(Cs)
print()
print(f"fixed Sinf = candidate {Sinf0:+.9f}:")
print("  C per scale:", [round(c, 3) for c in Cs])
print(f"  mean C = {Cfix:.4f}")
rms = math.sqrt(sum((r["S"] - Sinf0 * (1.0 - Cfix / r["L"])) ** 2 for r in rows) / len(rows))
print(f"  rms residual = {rms:.6f}  ({abs(rms / Sinf0) * 100:.1f}% of limit)")
