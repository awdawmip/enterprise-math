"""Replay from the Python standard library. Run without -O."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import comb, prod
import json

from visibility import (Row, certificate, factors, franel_depths, paired_jet,
                        prime, target, vp)

if not __debug__:
    raise RuntimeError("Run without -O to check assertions")


def add(*polys):
    return [sum(p[i] for p in polys if i < len(p)) for i in range(max(map(len, polys)))]


def mul(*polys):
    out = [1]
    for p in polys:
        z = [0] * (len(out) + len(p) - 1)
        for i, u in enumerate(out):
            for j, v in enumerate(p):
                z[i + j] += u * v
        out = z
    return out


def eliminate():
    # Formal recurrence starting from F_{x-2}=0, F_{x-1}=1, with cleared
    # denominator prod_{j=x}^{x+k}(j^2) at F_{x+k}.
    def A(i):
        return [7 * i * i + 7 * i + 2, 14 * i + 7, 7]

    def fourth(i):
        return mul(*([[i, 1]] * 4))

    g0 = A(-1)
    g1 = add(mul(A(0), g0), mul([8], fourth(0)))
    H = add(mul(A(1), g1), mul([8], fourth(1), g0))
    J = A(3)
    Q = [141816, -34430, 8043, -1820, 455]
    a, b = 124605, 381113
    assert mul([7], H) == add(mul(Q, J), mul([-32], [b, a]))
    c = 7 * b * b - 49 * a * b + 86 * a * a
    assert c == 25060066648 and factors(c) == (2, 2, 2, 8369, 374299)
    exclusions = []
    for q in factors(c)[3:]:
        r = -b * pow(5 * a, -1, q) % q
        assert q % 24 not in (5, 23)
        assert 6 * r - 1 > q
        exclusions.append(dict(q=q, mod24=q % 24, required_r_mod_q=r))
    return dict(H=H, J=J, Q=Q, constant=c, factors=factors(c),
                ascending_coefficients=True, exclusions=exclusions)


def franel(i):
    return sum(comb(i, j)**3 for j in range(i + 1))


def rational_basis(stop=137):
    # Compute the Franel shadow on ratios of successive actual central
    # binomials by triangular elimination in Q*. No p-adic recursion here.
    F = [franel(j) for j in range(stop + 1)]
    B = [comb(2 * j, j) for j in range(stop + 1)]
    images = {2: Fraction(F[1])}
    delta = {}
    for j in range(2, stop + 1):
        ratio = Fraction(B[j], B[j - 1])
        image = Fraction(1)
        unseen = []
        for number, sign in ((ratio.numerator, 1), (ratio.denominator, -1)):
            for q in factors(number):
                if q in images:
                    image *= images[q] ** sign
                else:
                    unseen.append((q, sign))
        fq = Fraction(F[j], F[j - 1])
        if unseen:
            assert unseen == [(2 * j - 1, 1)]
            images[2 * j - 1] = fq / image
            image *= images[2 * j - 1]
        assert bool(unseen) == prime(2 * j - 1)
        delta[j] = fq / image
        if unseen:
            assert delta[j] == 1
    checked = scale = 0
    for p in range(5, stop + 1):
        if not prime(p):
            continue
        d, _, _ = franel_depths(p, p - 1, precision=1)
        assert d == [vp(v, p) for v in F[:p]]
        row = Row([vp(v, p) for v in F])
        for j, value in delta.items():
            assert row.delta(j) == vp(value.numerator, p) - vp(value.denominator, p)
            checked += 1
        if p % 6 == 5:
            m, n = (p - 1) // 2, (p - 2) // 3
            assert delta[p] == delta[n + 1] * Fraction(
                F[p] * F[m + 1] * F[n], 4 * F[p - 1] * F[m] * F[n + 1])
            scale += 1
        if p == 5:
            assert row.delta(5) == -2
        if p == 73:
            assert F[10] % p == 57 and F[11] % p == 52
            assert row.delta(11) == 1
    return dict(max_index=stop, exact_defect_valuations=checked,
                scale_fraction_identities=scale, outside_sector_73=[F[10] % 73, F[11] % 73],
                endpoint_5=-2)


def forced(p, audit_jet=False):
    m, n = (p - 1) // 2, (p - 2) // 3
    d, values, prec = franel_depths(p, p - 1, (n, n + 1, m, m + 1, p - 1))
    assert d[m] > 0 and d[m + 1] == 0 and d[p - 1] == 0
    assert all(not (a and b) for a, b in zip(d, d[1:]))
    assert all(bool(a) == bool(b) for a, b in zip(d, reversed(d)))
    cert = certificate(p, d)
    row = Row(d + [0])  # F_p = 2 mod p by Lucas
    assert row.delta(p) - row.delta(n + 1) == d[n] - d[n + 1] - d[m]
    cert.update(precision=prec, d_n=d[n], d_n1=d[n + 1], d_m=d[m],
                delta_p=row.delta(p), delta_n=row.delta(n), delta_n1=row.delta(n + 1))
    if audit_jet:
        jet = paired_jet(p)
        assert jet["C"] == 0 and (jet["U"] - 2 * jet["T"]) % p == 0
        assert (values[m] - jet["S_mod_p2"] + 3 * p * jet["T"]) % (p*p) == 0
        M = values[m] // p % p
        assert (2 * M + 3 * jet["U"]) % p == 0
        jet.update(M=M, F_n1_mod_p=values[n + 1] % p)
        if d[n]:
            jet.update(F_n_over_p_mod_p=values[n] // p % p,
                       W=values[n] // p * pow(2, -n, p) % p)
        cert["jet"] = jet
    return cert


def replay():
    symbolic = eliminate()
    exact = rational_basis()
    # The three odd-twin residue branches and both even-twin branches.
    examples = {1373, 4349, 19157, 43517, 61493, 82493, 536111, 663983}
    old = {536111: (417942, 511977, 372315, 139415),
           663983: (121653, 643589, 432594, 426218)}
    selected = {}
    counts = Counter()
    digest = sha256()
    precisions = Counter()
    depths = Counter()
    paired = 0
    cutoff = 20000
    for p in sorted({p for p in range(6, cutoff + 1) if target(p)} | examples):
        assert target(p)
        jets = p <= 2500 or p in examples
        row = forced(p, jets)
        paired += int(jets)
        digest.update((json.dumps(row, sort_keys=True) + "\n").encode())
        counts[row["branch"]] += 1
        precisions[row["precision"]] += 1
        depths[row["depth"]] += 1
        if p in examples or row["branch"] not in selected:
            selected.setdefault(row["branch"], []).append(row)
        if p in old:
            jet = row["jet"]
            assert (jet["F_n_over_p_mod_p"], jet["M"], jet["W"], jet["F_n1_mod_p"]) == old[p]
            assert (row["d_n"], row["d_n1"], row["d_m"]) == (1, 0, 1)
            assert (row["delta_n"], row["delta_n1"], row["delta_p"]) == (1, -1, -1)
    assert set(counts) == {"midpoint-prime", "midpoint-composite", "left-composite",
                           "right-composite", "odd-0", "odd-1", "odd-4", "even-2", "even-0"}
    assert sum(counts.values()) == 563 + sum(p > cutoff for p in examples)
    extra = Counter()
    for p in range(11, 5001):
        if not prime(p) or target(p):
            continue
        d, _, _ = franel_depths(p, (p + 1) // 6)
        if any(d):
            d, _, _ = franel_depths(p, p - 1)
            extra[certificate(p, d)["branch"]] += 1
    return dict(elimination=symbolic, rational_basis=exact, forced_cutoff=cutoff,
                forced_with_examples=sum(counts.values()), paired_jets=paired,
                branches=counts, source_depths=depths, final_precisions=precisions,
                selected=selected, forced_sha256=digest.hexdigest(),
                outside_sector_high_to_5000=extra)


if __name__ == "__main__":
    print(json.dumps(replay(), sort_keys=True, indent=2))
