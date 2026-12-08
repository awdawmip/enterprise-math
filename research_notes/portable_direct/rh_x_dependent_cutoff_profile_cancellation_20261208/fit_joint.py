"""Joint weighted fits of the binned density deficit.

Model: c(u) = c0 + b(L) * v, v = log u, with the heuristic Poisson
error from verify.py. We compare

  (A) per-scale free slopes b
  (B) common slope b (scale independent)
  (C) b(L) = 1 - C/L          (one parameter, C)
  (D) b(L) = 1 - C/L - D/L^2  (two parameters)

and report chi2/dof, AIC and BIC. Numerical evidence only.
"""

import json
import math
import os

J = math.pi ** 2 / 12.0
NOTE = os.path.dirname(os.path.abspath(__file__))
TAGS = ("1e6", "1e7", "1e8", "1e9", "1e10")


def omega1(u):
    if 1.0 < u <= 2.0:
        return 2.0 - 2.0 / u
    if 2.0 < u < 4.0:
        return 4.0 / u - 1.0
    return 0.0


def omega1_sq_mass(a, b, n=2000):
    h = (b - a) / n
    t = 0.0
    for i in range(n + 1):
        u = a + i * h
        w = 0.0 if u <= 1.0 or u >= 4.0 else omega1(u)
        t += (1 if i in (0, n) else (4 if i % 2 else 2)) * w * w
    return t * h / 3.0


def load(tag):
    with open(os.path.join(NOTE, f"bin_deficit_{tag}_b32.json"), encoding="utf-8") as fh:
        return json.load(fh)


ROWS = [load(t) for t in TAGS]
DATA = []  # (L, v, c, sigma)
for row in ROWS:
    L = row["log_x"]
    jper = J * row["per_l"]
    for b in row["bins"]:
        mass = b["omega_mass"]
        ratio = omega1_sq_mass(b["u_lo"], b["u_hi"]) / mass
        sig = L * math.sqrt(ratio / (jper * mass))
        DATA.append((L, 0.5 * (b["v_lo"] + b["v_hi"]), b["c_i"], sig))


def solve(A, rhs):
    m = len(A)
    M = [A[i][:] + [rhs[i]] for i in range(m)]
    for c in range(m):
        p = max(range(c, m), key=lambda i: abs(M[i][c]))
        M[c], M[p] = M[p], M[c]
        for i in range(m):
            if i != c:
                f = M[i][c] / M[c][c]
                for j in range(c, m + 1):
                    M[i][j] -= f * M[c][j]
    return [M[i][m] / M[i][i] for i in range(m)]


def wls(design, shift_v):
    """Fit c - shift_v = design(L, v) . theta by weighted least squares."""
    n = len(DATA)
    m = len(design(ROWS[0]["log_x"], 0.0))
    A = [[0.0] * m for _ in range(m)]
    rhs = [0.0] * m
    for L, v, c, sig in DATA:
        cols = design(L, v)
        w = 1.0 / sig ** 2
        y = c - shift_v * v
        for i in range(m):
            rhs[i] += w * cols[i] * y
            for j in range(m):
                A[i][j] += w * cols[i] * cols[j]
    theta = solve(A, rhs)
    chi2 = 0.0
    for L, v, c, sig in DATA:
        pred = shift_v * v + sum(t * x for t, x in zip(theta, design(L, v)))
        chi2 += ((c - pred) / sig) ** 2
    return theta, chi2, n - m


def idx(L):
    return [1.0 if abs(L - r["log_x"]) < 1e-9 else 0.0 for r in ROWS]


def d_free(L, v):
    return idx(L) + [v if abs(L - r["log_x"]) < 1e-9 else 0.0 for r in ROWS]


def d_common(L, v):
    return idx(L) + [v]


def d_one(L, v):
    return idx(L) + [-v / L]


def d_two(L, v):
    return idx(L) + [-v / L, -v / L ** 2]


def d_inf(L, v):
    return idx(L) + [v, -v / L]


n = len(DATA)
fits = {}
nrows = len(ROWS)
for name, design, shift, k in [
    ("free slopes", d_free, 0.0, 2 * nrows),
    ("common slope", d_common, 0.0, nrows + 1),
    ("b=1-C/L", d_one, 1.0, nrows + 1),
    ("b=b_inf-C/L", d_inf, 0.0, nrows + 2),
    ("b=1-C/L-D/L^2", d_two, 1.0, nrows + 2),
]:
    theta, chi2, dof = wls(design, shift)
    aic = chi2 + 2 * k
    bic = chi2 + k * math.log(n)
    fits[name] = (theta, chi2, dof, aic, bic)
    print(f"{name}: chi2={chi2:.1f} dof={dof} chi2/dof={chi2/dof:.3f} AIC={aic:.1f} BIC={bic:.1f}")
    if name == "free slopes":
        for r, c0, b in zip(ROWS, theta[:nrows], theta[nrows:]):
            print(f"    L={r['log_x']:.4f} c0={c0:.4f} b={b:.4f} (1-b)L={(1-b)*r['log_x']:.3f}")
    elif name == "common slope":
        print(f"    c0={[round(t,4) for t in theta[:nrows]]} b={theta[nrows]:.4f}")
    elif name == "b=1-C/L":
        print(f"    c0={[round(t,4) for t in theta[:nrows]]} C={theta[nrows]:.4f}")
    elif name == "b=b_inf-C/L":
        print(
            f"    c0={[round(t,4) for t in theta[:nrows]]} "
            f"b_inf={theta[nrows]:.4f} C={theta[nrows+1]:.4f}"
        )
    else:
        print(f"    c0={[round(t,4) for t in theta[:nrows]]} C={theta[nrows]:.4f} D={theta[nrows+1]:.4f}")
    print()

print("per-scale free fits with errors:")
tot = 0.0
totdof = 0
for row in ROWS:
    L = row["log_x"]
    jper = J * row["per_l"]
    sw = sx = sy = sxx = sxy = 0.0
    for b in row["bins"]:
        mass = b["omega_mass"]
        ratio = omega1_sq_mass(b["u_lo"], b["u_hi"]) / mass
        sig = L * math.sqrt(ratio / (jper * mass))
        w = 1.0 / sig ** 2
        x = 0.5 * (b["v_lo"] + b["v_hi"])
        y = b["c_i"]
        sw += w
        sx += w * x
        sy += w * y
        sxx += w * x * x
        sxy += w * x * y
    det = sw * sxx - sx * sx
    c0 = (sy * sxx - sx * sxy) / det
    b = (sw * sxy - sx * sy) / det
    sb = math.sqrt(sw / det)
    C = (1.0 - b) * L
    print(
        f"  L={L:.4f} c0={c0:.4f} b={b:.4f}+-{sb:.4f} "
        f"(1-b)L={C:.3f}+-{sb*L:.3f}"
    )
    tot += fits["free slopes"][1]
    totdof += 32 - 2
print(f"  pooled chi2/dof = {tot/totdof:.3f}")
