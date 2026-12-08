#!/usr/bin/env python3
"""Binned density deficit for the centre-domain triples.

For u = n/x in (1,4) and weight Omega_1(u), the centre-density model is

    d nu / du = (J x / L) * (1 - c(u)/L + ...),   J = pi^2/12.

The Omega_1-weighted total deficit only measures the mean of c(u),
which cancels in the S-integral because int Omega_1 (log u - 2A_0) du = 0.
This script measures c(u) bin by bin, hence the u-dependence directly.

Outputs JSON with, per bin: count, analytic Omega_1 mass, moments, c_i,
and the measured S contribution.
"""

import argparse
import json
import math

A0 = 1.25 * math.log(2.0) - 0.5
J = math.pi ** 2 / 12.0


def primes_upto(n: int):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def omega1(u: float) -> float:
    if 1.0 < u <= 2.0:
        return 2.0 - 2.0 / u
    if 2.0 < u < 4.0:
        return 4.0 / u - 1.0
    return 0.0


def F_omega(u: float) -> float:
    """Antiderivative of Omega_1 on [1,4], F(1)=0."""
    if u <= 1.0:
        return 0.0
    if u <= 2.0:
        return 2.0 * u - 2.0 * math.log(u) - 2.0
    f2 = 2.0 - 2.0 * math.log(2.0)
    return f2 + (4.0 * math.log(u) - u) - (4.0 * math.log(2.0) - 2.0)


def G_log_omega(u: float) -> float:
    """Antiderivative of Omega_1(u) log u on [1,4], G(1)=0."""
    if u <= 1.0:
        return 0.0
    lu = math.log(u)
    if u <= 2.0:
        # int (2 - 2/u) log u du = 2u log u - 2u - (log u)^2
        return 2.0 * u * lu - 2.0 * u - lu * lu + 2.0
    g2 = 2.0 * 2.0 * math.log(2.0) - 4.0 - math.log(2.0) ** 2 + 2.0
    # int (4/u - 1) log u du = 2(log u)^2 - u log u + u
    return g2 + (2.0 * lu * lu - u * lu + u) - (2.0 * math.log(2.0) ** 2 - 2.0 * math.log(2.0) + 2.0)


def scan(x: int, nbins: int):
    L = math.log(x)
    limit = 2 * math.isqrt(x) + 2
    ps = primes_upto(limit)
    logs = [math.log(p) for p in ps]
    per_l = x / L
    l4 = math.log(4.0)
    edges = [l4 * k / nbins for k in range(nbins + 1)]
    counts = [0] * nbins
    s_bin = [0.0] * nbins
    m0_bin = [0.0] * nbins
    m1_bin = [0.0] * nbins

    for i, p1 in enumerate(ps):
        if p1 * p1 * p1 >= 4 * x:
            break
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
                if b < 0:
                    b = 0
                elif b >= nbins:
                    b = nbins - 1
                w = omega1(n / x)
                counts[b] += 1
                s_bin[b] += (v - 2.0 * A0) * w
                m0_bin[b] += w
                m1_bin[b] += v * w

    bins = []
    for b in range(nbins):
        a, c = edges[b], edges[b + 1]
        ua, uc = math.exp(a), math.exp(c)
        mass = F_omega(uc) - F_omega(ua)
        gmass = G_log_omega(uc) - G_log_omega(ua)
        expected = J * per_l * mass
        cb = L * (1.0 - m0_bin[b] / expected) if expected > 0 else float("nan")
        # smooth-model prediction of this bin's S contribution
        pred = -J * cb * (gmass - 2.0 * A0 * mass) * per_l / L
        bins.append(
            {
                "v_lo": a,
                "v_hi": c,
                "u_lo": ua,
                "u_hi": uc,
                "count": counts[b],
                "omega_mass": mass,
                "expected": expected,
                "c_i": cb,
                "S_measured": s_bin[b],
                "S_model_from_c": pred,
                "M0_emp": m0_bin[b],
                "M1_emp": m1_bin[b],
            }
        )
    total_count = sum(counts)
    total_M0 = sum(m0_bin)
    total_S = sum(s_bin)
    total_expected = J * per_l * F_omega(4.0)
    c_mean = L * (1.0 - total_M0 / total_expected)
    pred_total = sum(b["S_model_from_c"] for b in bins)
    return {
        "x": x,
        "log_x": L,
        "nbins": nbins,
        "per_l": per_l,
        "J": J,
        "A0": A0,
        "triples": total_count,
        "M0": total_M0,
        "expected_total": total_expected,
        "c_mean": c_mean,
        "S": total_S,
        "S_over_x_over_L": total_S / per_l,
        "S_over_x_over_L2": total_S / per_l * L,
        "S_model_projection": pred_total,
        "S_model_projection_over_x_over_L2": pred_total / per_l * L,
        "bins": bins,
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("x", type=int)
    ap.add_argument("--nbins", type=int, default=16)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    res = scan(args.x, args.nbins)
    out = args.out or f"bin_deficit_{args.x}.json"
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, indent=2)
        fh.write("\n")
    print(f"x={args.x} triples={res['triples']} c_mean={res['c_mean']:.6f}")
    print(f"  S/(x/L)={res['S_over_x_over_L']:+.8f}  S/(x/L^2)={res['S_over_x_over_L2']:+.8f}")
    print(f"  projection from binned c = {res['S_model_projection_over_x_over_L2']:+.8f}")
    print("   bin        u-range        count        c_i      S_meas      S_model")
    for b in res["bins"]:
        print(
            f"  {b['v_lo']:.4f}-{b['v_hi']:.4f} "
            f"[{b['u_lo']:.4f},{b['u_hi']:.4f}] "
            f"{b['count']:9d} {b['c_i']:9.4f} {b['S_measured']:+11.4f} {b['S_model_from_c']:+11.4f}"
        )
