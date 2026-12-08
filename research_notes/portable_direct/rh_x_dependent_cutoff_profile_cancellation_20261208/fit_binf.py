"""Free-limit slope fit with covariance.

Model: c_i = c0_L + b_inf v - C v/L.  The weighted normal matrix is
inverted to get formal errors; because chi2/dof ~ 3 the errors are also
reported scaled by sqrt(chi2/dof).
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


rows = []
data = []
for tag in TAGS:
    with open(os.path.join(NOTE, f"bin_deficit_{tag}_b32.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    rows.append(d)
    L = d["log_x"]
    jper = J * d["per_l"]
    for b in d["bins"]:
        mass = b["omega_mass"]
        ratio = omega1_sq_mass(b["u_lo"], b["u_hi"]) / mass
        sig = L * math.sqrt(ratio / (jper * mass))
        data.append((L, 0.5 * (b["v_lo"] + b["v_hi"]), b["c_i"], sig))

nrow = len(rows)
m = nrow + 2
A = [[0.0] * m for _ in range(m)]
rhs = [0.0] * m
for L, v, c, sig in data:
    cols = [1.0 if abs(L - r["log_x"]) < 1e-9 else 0.0 for r in rows] + [v, -v / L]
    w = 1.0 / sig ** 2
    for i in range(m):
        rhs[i] += w * cols[i] * c
        for j in range(m):
            A[i][j] += w * cols[i] * cols[j]


def solve(M, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(M)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                for k in range(c, n + 1):
                    M[r][k] -= f * M[c][k]
    return [M[i][n] / M[i][i] for i in range(n)]


theta = solve(A, rhs)
chi2 = 0.0
for L, v, c, sig in data:
    pred = sum(t for t, r in zip(theta[:nrow], rows) if abs(L - r["log_x"]) < 1e-9) + theta[nrow] * v - theta[nrow + 1] * v / L
    chi2 += ((c - pred) / sig) ** 2
dof = len(data) - m
print(f"chi2={chi2:.2f} dof={dof} chi2/dof={chi2 / dof:.3f}")
print(f"b_inf={theta[nrow]:.4f}  C={theta[nrow + 1]:.4f}")
print(f"c0={[round(t, 4) for t in theta[:nrow]]}")

# covariance = A^{-1}; solve A x = e_j for each j.
cov = [[0.0] * m for _ in range(m)]
for j in range(m):
    e = [0.0] * m
    e[j] = 1.0
    col = solve(A, e)
    for i in range(m):
        cov[i][j] = col[i]
scale = math.sqrt(max(chi2 / dof, 1.0))
for name, k in (("b_inf", nrow), ("C", nrow + 1)):
    se = math.sqrt(cov[k][k])
    print(f"{name}: formal se={se:.4f}, scaled se={se * scale:.4f}")
corr = cov[nrow][nrow + 1] / math.sqrt(cov[nrow][nrow] * cov[nrow + 1][nrow + 1])
print(f"corr(b_inf,C)={corr:+.3f}")
print(f"b_inf-1 = {theta[nrow] - 1:+.4f} (scaled {(theta[nrow] - 1) / (math.sqrt(cov[nrow][nrow]) * scale):+.2f} sigma)")
