"""Boundary-layer diagnostic for the centre-domain triple density.

The leading continuum model allows alpha_i -> 0, i.e. p_i -> 1, while the
actual primes start at 2.  If the density deficit c(u)/L is a small-prime
boundary effect, then restricting to p1 > y (the smallest prime) and using
the SAME restriction in the continuum model should remove it.

For a = log y / (L+v), the restricted leading integral is

  K(a) = (1/6) int_{min alpha_i > a, max alpha_i < 1/2}
             dalpha1 dalpha2 / (alpha1 alpha2 alpha3),

computed here as a one-dimensional integral over alpha1 with the inner
alpha2 integral in closed form.  The predicted binned mass is

  E(y, bin) = X int_{v_lo}^{v_hi} Omega1(e^v)/(L+v) K(a_y(v)) dv.

We report R = M0_restricted / E for a ladder of thresholds y.
"""

import argparse
import json
import math

A0 = 1.25 * math.log(2.0) - 0.5
J = math.pi ** 2 / 12.0


def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def omega1(u):
    if 1.0 < u <= 2.0:
        return 2.0 - 2.0 / u
    if 2.0 < u < 4.0:
        return 4.0 / u - 1.0
    return 0.0


def K_of_a(a, n=4000):
    """Restricted leading integral via 1D Simpson over alpha1.

    Domain: alpha1 in (a, min(1/2,1-2a)); alpha2 in
    (max(a,1/2-alpha1), min(1/2,1-a-alpha1)).
    Inner integral: [log(alpha2/(1-alpha1-alpha2))]/(1-alpha1).
    At a=0 we return J exactly; the endpoint alpha1=1/2 is log-singular.
    """
    if a <= 0.0:
        return math.pi ** 2 / 12.0
    lo, hi = a, min(0.5, 1.0 - 2.0 * a)
    if hi <= lo:
        return 0.0
    h = (hi - lo) / n

    def inner(x):
        l2 = max(a, 0.5 - x)
        h2 = min(0.5, 1.0 - a - x)
        if h2 <= l2:
            return 0.0
        return math.log(h2 / (1.0 - x - h2)) - math.log(l2 / (1.0 - x - l2))

    total = 0.0
    for i in range(n + 1):
        x = lo + i * h
        w = 1 if i in (0, n) else (4 if i % 2 else 2)
        total += w * inner(x) / (x * (1.0 - x))
    return total * h / 3.0 / 6.0


def scan(x, nbins, thresholds, ps=None):
    L = math.log(x)
    limit = 2 * math.isqrt(x) + 2
    if ps is None:
        ps = primes_upto(limit)
    logs = [math.log(p) for p in ps]
    per_l = x / L
    l4 = math.log(4.0)
    edges = [l4 * k / nbins for k in range(nbins + 1)]
    ncat = len(thresholds)
    m0 = [[0.0] * nbins for _ in range(ncat)]
    counts = [[0] * nbins for _ in range(ncat)]

    for i, p1 in enumerate(ps):
        if p1 * p1 * p1 >= 4 * x:
            break
        # largest threshold strictly below p1
        cat = -1
        for t_i, y in enumerate(thresholds):
            if y < p1:
                cat = t_i
            else:
                break
        if cat < 0:
            continue
        l1 = logs[i]
        for j in range(i + 1, len(ps)):
            p2 = ps[j]
            if p1 * p2 * p2 >= 4 * x:
                break
            l12 = l1 + logs[j]
            for k in range(j + 1, len(ps)):
                p3 = ps[k]
                n = p1 * p2 * p3
                if n >= 4 * x:
                    break
                if n < x:
                    continue
                if p3 * p3 >= n:
                    continue
                v = l12 + logs[k] - L
                b = int(v / l4 * nbins)
                b = 0 if b < 0 else (nbins - 1 if b >= nbins else b)
                counts[cat][b] += 1
                m0[cat][b] += omega1(n / x)

    # restricted masses: M0 for p1 > y_i = suffix sum over categories
    rest_m0 = [[0.0] * nbins for _ in range(ncat)]
    rest_cnt = [[0] * nbins for _ in range(ncat)]
    for i in range(ncat):
        for b in range(nbins):
            rest_m0[i][b] = sum(m0[c][b] for c in range(i, ncat))
            rest_cnt[i][b] = sum(counts[c][b] for c in range(i, ncat))

    # cache K(a) on a grid fine enough for linear interpolation
    amax = 0.4
    grid_n = 800
    grid = [amax * i / grid_n for i in range(grid_n + 1)]
    kgrid = [K_of_a(a) for a in grid]

    def K_interp(a):
        if a <= 0:
            return kgrid[0]
        if a >= amax:
            return kgrid[-1]
        t = a / amax * grid_n
        i = int(t)
        f = t - i
        return kgrid[i] * (1 - f) + kgrid[i + 1] * f

    # predicted masses per threshold and bin
    pred = [[0.0] * nbins for _ in range(ncat)]
    for i, y in enumerate(thresholds):
        ly = math.log(y) if y > 1 else 0.0
        for b in range(nbins):
            a0v = edges[b]
            a1v = edges[b + 1]
            m = 24
            h = (a1v - a0v) / m
            tot = 0.0
            for q in range(m + 1):
                v = a0v + q * h
                u = math.exp(v)
                aa = ly / (L + v) if y > 1 else 0.0
                # du = u dv: the density is per unit u, so the v-integral
                # carries the Jacobian e^v.
                val = omega1(u) * u / (L + v) * K_interp(aa)
                tot += (1 if q in (0, m) else (4 if q % 2 else 2)) * val
            # density d nu/du = X/(L+v) K(a(u)) du, so mass = X * integral
            pred[i][b] = x * tot * h / 3.0

    return {
        "x": x,
        "log_x": L,
        "nbins": nbins,
        "thresholds": thresholds,
        "J": J,
        "K_zero": kgrid[0],
        "total_M0": sum(sum(row) for row in m0),
        "total_pred": sum(sum(row) for row in pred),
        "bins": [
            {
                "v_lo": edges[b],
                "v_hi": edges[b + 1],
                "u_lo": math.exp(edges[b]),
                "u_hi": math.exp(edges[b + 1]),
                "M0_restricted": [rest_m0[i][b] for i in range(ncat)],
                "count_restricted": [rest_cnt[i][b] for i in range(ncat)],
                "pred_restricted": [pred[i][b] for i in range(ncat)],
                "ratio_restricted": [
                    rest_m0[i][b] / pred[i][b] if pred[i][b] > 0 else float("nan")
                    for i in range(ncat)
                ],
            }
            for b in range(nbins)
        ],
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("x", type=int)
    ap.add_argument("--nbins", type=int, default=16)
    ap.add_argument("--thresholds", default="1,2,3,5,7,11,31,101,317")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    th = [int(t) for t in args.thresholds.split(",")]
    res = scan(args.x, args.nbins, th)
    out = args.out or f"boundary_{args.x}.json"
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, indent=2)
        fh.write("\n")
    print(f"x={args.x} K(0)={res['K_zero']:.8f} J={J:.8f}")
    print(f"  total M0={res['total_M0']:.1f} pred={res['total_pred']:.1f}")
    print("   threshold   M0 total        pred total      ratio")
    for i, y in enumerate(th):
        m = sum(b["M0_restricted"][i] for b in res["bins"])
        p = sum(b["pred_restricted"][i] for b in res["bins"])
        print(f"   {y:9d} {m:14.1f} {p:14.1f} {m/p:10.5f}")
