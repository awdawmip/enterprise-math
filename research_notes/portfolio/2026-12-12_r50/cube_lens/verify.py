#!/usr/bin/env python3
"""Exact guards and incidence counts for the cube-lens proof."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations, product
from json import dumps
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCES = [
    "research_task_records/RS-GEO8-BORSUK-R6-LASSAK-33-COMPRESSION-PRESSURE/TP2-75A6C3F81E2D094B67CF.json",
    "research_tasks/GEO8_BORSUK_R6_LASSAK_33_COMPRESSION_PRESSURE_REVALIDATION_GEN2_20260902.md",
    "research_result_records/RS-GEO8-BORSUK-R6-LASSAK-33-COMPRESSION-PRESSURE/RR-68BA014D54542DA7221C.json",
    "research_returns/GEO8_BORSUK_R6_LASSAK_33_COMPRESSION_PRESSURE_RETURN_20260902.md",
    "research_notes/portable_direct/2026-12-01_borsuk_r6_shifted_halfball_cube_cone_obstruction.md",
    "research_notes/portable_direct/BORSUK_R6_AXIS_ASYMMETRIC_WITNESS_20261202_8d1d42ed.md",
    "research_notes/portable_direct/BORSUK_R6_GAIN_DISPERSION_AXIAL_EXTENSION_20261202_237f5b36.md",
]
D = 10**16
R2 = F(12, 7)


def lo(v):
    v = F(v)
    return F(isqrt(v.numerator*D*D//v.denominator), D)


def hi(v):
    return lo(v)+F(1, D)


def qroot(k, lower):
    a, b = F(lower, 10**10), F(lower+1, 10**10)
    assert lo(R2-a*a)+lo(4-a*a) > hi(R2)+2*a/lo(k)
    assert hi(R2-b*b)+hi(4-b*b) < lo(R2)+2*b/hi(k)
    assert a > 1 and b < F(11, 10)
    assert b*b*(1+F(1, k)) < R2
    return [str(a), str(b)]


def averages(h, s, c, k=3):
    angle_lo = (lo(6)+lo(2))/4
    angle_hi = (hi(6)+hi(2))/4
    upper = [
        hi(k-1)*h+F(92, 100)*s+c,
        hi(F(k-1, 2))*h+s+c*hi(F(3, 2)),
        hi(k-1)*h*angle_hi+s*hi(F(7, 8))+c*hi(2-angle_lo**2),
    ]
    assert max(upper) < 2
    return [int(x*10**9)+1 for x in upper]


def guards():
    upper = F(1038, 1000)
    h = upper/lo(3)
    assert upper*upper*F(4, 3) < 2 and 2*h*h < 1
    assert 3*F(92, 100) > hi(F(15, 2))
    assert F(92, 100) > hi(F(2, 3))
    q = F(1)
    hh = F(5775, 10000)
    s = F(632, 1000)
    y = F(211, 1000)
    c2 = q*q-2*hh*hh
    assert 3*hh**2 > q*q and hh < s < 1 and c2 > 0
    assert q*q+s*s < 2 and s*s+c2 < 1
    assert q*q+(y+s)**2 < R2 and q*q+(hi(R2)-y+s)**2 < 4
    assert (s-hh)*44 > 2*hi(q*q+s*s)
    return {
        "q4_interval": qroot(4, 10909353995),
        "q3_interval": qroot(3, 10378973373),
        "rhs9_upper_scaled_1e9": averages(h, h, h),
        "tilt_1_over_44_rhs9_upper_scaled_1e9": averages(hh, s, hi(c2)),
    }


def dimensions():
    rows = []
    for k in range(3, 21):
        n = k+3
        r2 = F(2*n, n+1)
        def test(x):
            f = lo(r2-x*x)+lo(4-x*x)-hi(r2)-2*x/lo(k)
            g = hi(r2-x*x)+hi(4-x*x)-lo(r2)-2*x/hi(k)
            assert f > 0 or g < 0
            return f > 0
        a, b = F(1), F(327, 250)
        assert test(a) and not test(b)
        for _ in range(30):
            p = (a+b)/2
            if test(p):
                a = p
            else:
                b = p
        row = {"dimension": n, "q_upper_ceil_1e9": int(b*10**9)+1}
        if k <= 6:
            h = b/lo(k)
            row["rhs9_upper_scaled_1e9"] = averages(h, h, h, k)
            assert hi(F(18, 5)) < (lo(6)+lo(2))/2
        else:
            assert b*(hi(k-1)+2) < 2*lo(k)
        rows.append(row)
    return rows


def incidence():
    universe = set(range(4))
    sets = [set(p) for p in combinations(range(4), 2)]
    pairs = {}
    for i, j in permutations(range(4), 2):
        pairs[i, j] = [k for k, f in enumerate(sets) if i in f and j not in f]
        assert len(pairs[i, j]) == 2
    ok = Counter()
    for mult in product(range(3), repeat=6):
        if any(mult[a]+mult[b] not in (0, 2) for a, b in pairs.values()):
            continue
        assert 1 not in mult or mult == (1,)*6
        if any(mult[a] and mult[b] and sets[a].isdisjoint(sets[b])
               for a, b in combinations(range(6), 2)):
            key = "contains_complement"
        elif any(mult):
            assert sorted(mult) == [0]*5 + [2]
            key = "one_sign_choice_twice"
        else:
            key = "empty"
        ok[key] += 1
    forced = 0
    for s in sets:
        for i in range(4):
            neighbors = universe-s if i in s else s
            outgoing = []
            for j in neighbors:
                a, b = (i, j) if i in s else (j, i)
                t, = [sets[k] for k in pairs[a, b] if sets[k] != s]
                assert len(t & s) == 1
                outgoing.append(t)
            assert len(outgoing) == 2 and outgoing[0] != outgoing[1]
            forced += 1
    return {"multiplicity_vectors": 3**6, "passing_11": dict(ok),
            "two_distinct_opposite_face_requirements": forced}


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    result = {"script_sha256": digest(Path(__file__)),
              "source_sha256": {p: digest(ROOT.parents[3]/p) for p in SOURCES},
              **guards(), **incidence(), "dimension_check": dimensions()}
    print(dumps(result, ensure_ascii=False, indent=2))
