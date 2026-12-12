"""Exact finite arithmetic for the angular moments and pole-count argument."""
from fractions import Fraction as F
from hashlib import sha256
from math import comb, gcd, isqrt, prod
from pathlib import Path
import json


def need(ok, where):
    if not ok:
        raise ArithmeticError(where)


def anchors():
    expected = {
        "README.md": "656dc653d9cf3b0ba3685fb7c8d45c397f15c19fa997de3d5694e8474838bd9a",
        "divisor.md": "bf485e6e9039a17dd6142851ccd4903e4ba2a83e82e4151d7c5ea838e1b4978f",
        "hecke.md": "f88b985e6d8d2626e0e544af2db668e2418831ba1e53a0a24c8ff78636499b2d",
        "horizontal.md": "2f42adec8716d604f19ca01147d0f96c07f8e15cc998d4be03e7bd923b8e10bb",
    }
    base = Path(__file__).resolve().parent.parent / "euler_boundary"
    for fn, digest in expected.items():
        need(sha256((base / fn).read_bytes()).hexdigest() == digest, fn)
    return expected


def add(*polys):
    n = max(map(len, polys))
    out = [F(0)]*n
    for p in polys:
        for i, x in enumerate(p):
            out[i] += x
    while len(out) > 1 and not out[-1]:
        out.pop()
    return out


def scale(p, c):
    return [x*c for x in p]


def shift(p, n):
    return [F(0)]*n + p


def mul(p, q):
    return add(*(shift(scale(p, y), j) for j, y in enumerate(q)))


def derivative(p):
    return [i*x for i, x in enumerate(p)][1:] or [F(0)]


def at(p, x):
    return sum((u*x**i for i, u in enumerate(p)), F(0))


def square_norm(p):
    return sum(x/(i+1) for i, x in enumerate(mul(p, p)))


def at_one_minus_t(p):
    return [sum(p[j]*comb(j, i)*(-1)**i for j in range(i, len(p))) for i in range(len(p))]


def exponential(x):
    need(0 <= x <= 4, "exp range")
    value = term = F(1)
    n = 48
    for j in range(1, n+1):
        term = term*x/j
        value += term
    tail = (term*x/(n+1))/(1-x/(n+2))
    return value, value+tail


def enclose(x, y, d=10**12):
    need(x <= y, ("bounds", x, y))
    return [x*d//1, -(-y*d//1)]


def constants():
    p = [F(0), F(43, 50), F(0), F(7, 50)]
    U, V, theta = square_norm(derivative(p)), square_norm(p), F(99, 100)
    out = dict(U=str(U), V=str(V), bounds_scale=10**12)
    rows = [
        (F(5, 8), [F(12, 25), F(13, 25)], F(2246, 1000), F(35, 100)),
        (F(3, 4), [F(49, 100), F(63, 100), F(0), F(-12, 100)], F(2606, 1000), F(36, 100)),
    ]
    for R, Q, bound, target in rows:
        need(at(Q, 1) == 1 and Q[0] and not any(Q[2::2]), ("odd part", R))
        q = at_one_minus_t(Q)
        d = add(at_one_minus_t(derivative(Q)), scale(q, -R))
        integrand = add(scale(mul(q, q), U/theta), scale(mul(d, d), theta*V))
        # Expand Q(1+D) on exp(-a t) and a exp(-a t) separately at a=-R.
        dual = [sum(Q[j]*comb(j, i) for j in range(i, len(Q))) for i in range(len(Q))]
        f1, f2 = [F(0)], [F(0)]
        for k, c in enumerate(dual):
            term = shift([c*(-1)**k], k)
            f1 = add(f1, term)
            f2 = add(f2, scale(term, -R))
            if k:
                f2 = add(f2, shift([k*c*(-1)**(k-1)], k-1))
        need(f1 == q and f2 == d, ("shifted derivatives", R))
        # Solve H'+2R H=integrand. The final value is C0+C1 exp(4R).
        H = [F(0)]*(len(integrand)+1)
        for i in reversed(range(len(integrand))):
            H[i] = (integrand[i]-(i+1)*H[i+1])/(2*R)
        need(add(derivative(H), scale(H, 2*R)) == integrand, ("integral", R))
        C0 = F(1, 2)-at(H, 0)
        C1 = at(Q, -1)**2/2 + at(H, 2)
        lo, hi = sorted(C0+C1*y for y in exponential(4*R))
        e0, e1 = exponential((1-target)*2*R)
        need(1 < lo <= hi < bound < e0, ("target", target))
        out["degree_"+str(len(Q)-1)] = dict(R=str(R), constant=enclose(lo, hi),
                                            comparison=enclose(e0, e1), lower_proportion=str(target),
                                            coefficient_pair=[str(C0), str(C1)])
    return out


def rational_prime(n):
    return n > 1 and all(n % p != 0 for p in range(2, isqrt(n)+1))


def ideal_data(Y):
    # Distinct ideal labels include both primes above each split rational prime.
    labels = []
    for p in range(2, Y+1):
        if not rational_prime(p):
            continue
        if p == 3:
            labels.append(p)
        elif p % 3 == 1:
            labels.extend([p, p])
        elif p*p <= Y:
            labels.append(p*p)
    norms = {0: 1}
    for i, q in enumerate(labels):
        norms.update({d | (1 << i): n*q for d, n in norms.items() if n*q <= Y})
    return labels, norms


def diagonal():
    Y = 180
    labels, n = ideal_data(Y)
    mu = {k: (-1)**k.bit_count() for k in n}
    phi = {k: prod(q-1 for i, q in enumerate(labels) if k >> i & 1) for k in n}
    # Rational test profile for (1) and (4), independent of the limiting polynomial in (3).
    profile = {k: 1+F((Y-n[k])**2, Y**2) for k in n}
    G = sum(profile[g]/phi[g] for g in n)
    lam = {d: mu[d]*n[d]/G * sum(profile[g]/phi[g] for g in n if g & d == d) for d in n}
    need(lam[0] == 1, "identity ideal")
    tests = powers = 0
    answers = []
    for a, c in [(0, 0), (0, 1), (1, 2), (3, 2)]:
        direct = F(0)
        for d in n:
            for e in n:
                g = d & e
                direct += lam[d]*lam[e]*n[g]/(n[d]*n[e]*n[e ^ g]**a*n[d ^ g]**c)
                tests += 1
        rebuilt = F(0)
        for g in n:
            def y(x):
                raw = sum(lam[d]/n[d]**(1+x) for d in n if d & g == g)
                inner = sum(profile[g | h]/phi[h]*prod(
                    1-F(1, q**x) for i, q in enumerate(labels) if h >> i & 1)
                    for h in n if not (h & g) and n[h]*n[g] <= Y)
                need(raw == mu[g]*inner/(n[g]**x*phi[g]*G), ("inversion", x, g))
                return raw
            phi_z = prod(q**(1+a+c)-1 for i, q in enumerate(labels) if g >> i & 1)
            rebuilt += phi_z*y(a)*y(c)
            powers += 2
        need(direct == rebuilt, ("diagonal", a, c))
        answers.append(enclose(direct, direct))
    return dict(ideal_bound=Y, squarefree_ideals=len(n), ideal_pairs=tests,
                shifted_inner_sums=powers, value_bounds_times_10_to_12=answers)


def square_divisors(n):
    out = [1]
    p = 2
    while p*p <= n:
        if n % p == 0:
            a = 0
            while n % p == 0:
                n //= p
                a += 1
            out = [h*p**k for h in out for k in range(2*a+1)]
        p += 1
    if n != 1:
        out = [h*n**k for h in out for k in range(3)]
    return out


def harmonic():
    # (2m1-n)(2m2-n)=n^2 versus coprime u,v and n=huv.
    limit = 30001
    direct = set()
    for n in range(7, limit+1, 6):
        for k in square_divisors(n):
            if k >= n:
                continue
            a, b = (n+k)//2, (n+n*n//k)//2
            if a % 6 == b % 6 == 1:
                need(n*(a+b) == 2*a*b, ("harmonic mean", a, b, n))
                direct.add((n, a, b))
    other = set()
    for u in range(1, isqrt(limit)+1, 2):
        for v in range(u+2, limit//u+1, 2):
            if gcd(u, v) > 1:
                continue
            for h in range(1, limit//(u*v)+1):
                n = h*u*v
                a, b = h*u*(u+v)//2, h*v*(u+v)//2
                if a % 6 == b % 6 == n % 6 == 1:
                    other.add((n, a, b))
    need(direct == other and (13, 7, 91) in direct, "two enumerations")
    # Both real parts within 1/20 of 1/2.
    middle = {(n, a, b) for n, a, b in direct if 10*abs(n-a) <= 3*a}
    for n, a, b in direct:
        need((10*abs(n-a) <= 3*a) == (10*abs(n-b) <= 3*b), ("reflection", n, a, b))
    for n, a, b in middle:
        g = gcd(a, b)
        u, v = a//g, b//g
        need(v <= 2*u and n % (u*v) == 0, ("close divisors", n, u, v))
    need(middle, "near examples")
    return dict(max_n=limit, triples=len(direct), middle_triples=len(middle),
                middle_distinct_n=len({n for n, a, b in middle}),
                first_middle=min(middle))


def valuations():
    tables = {}
    for name, vQ, shifts in [
        ("split", 1, ((-1, -1), (-1, 5))),
        ("inert", 2, ((-2, 4), (-2, 4))),
    ]:
        def allowed(a, b):
            candidates = {-F(a), -F(b, 6), F(a-b, 5)}
            out = []
            for s in candidates:
                row = [F(0), s+a, 6*s+b]
                if row.count(min(row)) >= 2:
                    out.append(s)
            return sorted(out)
        left, right = [allowed(*z) for z in shifts]
        candidates = sorted({-(x+y)/(2*vQ) for x in left for y in right})
        need(not any(F(1, 3) < s < F(1, 2) for s in candidates), name)
        tables[name] = dict(left=list(map(str, left)), right=list(map(str, right)),
                            rational_real_part_candidates=list(map(str, candidates)))
    return tables


def main():
    data = dict(anchors=anchors(), moment_constants=constants(), sieve=diagonal(),
                harmonic=harmonic(), valuations=valuations())
    print(json.dumps(data, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
