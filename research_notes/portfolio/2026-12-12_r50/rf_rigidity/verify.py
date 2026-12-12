"""R50 local rigidity. Positive weighted BRC runs and formal cyclotomic identities."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Run without -O.")

source = Path(__file__).resolve().parent.parent/"rf_scale"/"verify.py"
digest = sha256(source.read_bytes()).hexdigest()
assert digest == "b6a998929e0c90726eb4f8da1d7f333852466a632e88456f16ced1bc4b94b2a7"
spec = spec_from_file_location("r50_rf_scale_verify", source)
rf = module_from_spec(spec)
spec.loader.exec_module(rf)


def periodic(u, s):
    return u == u[s:]+u[:s]


def census(n, widths, alph, lam, T=6):
    # Refine identical prefixes by the terminal state or a periodic certificate.
    lower = {s: [set() for _ in range(T+1)] for s in widths}
    upper = {s: set() for s in widths}
    direct = {s: set() for s in widths}
    for u in product(alph, repeat=n):
        rows = rf.path(u, T, lam)
        for s in widths:
            obs = tuple(rf.means(w, s) for w in rows)
            for t in range(T+1):
                lower[s][t].add(obs[:t+1])
            terminal = () if periodic(rows[-1], s) else rows[-1]
            upper[s].add((obs, terminal))
            if lam <= Q(1, 2):
                key = (sum(u)/n,) if periodic(u, s) else u
                direct[s].add(key)
    data = []
    for s in widths:
        L = [len(S) for S in lower[s]]
        U = len(upper[s])
        assert L[-1] <= U
        entry = dict(n=n, width=s, lam=lam, alphabet=alph, prefixes=L, terminal_refinement=U)
        if direct[s]:
            assert L[-1] <= len(direct[s]) <= U
            entry["classified_directly"] = len(direct[s])
        data.append(entry)
    return data


def center(u):
    mu = sum(u)/len(u)
    return tuple(x-mu for x in u)


def primitive(u):
    x = []
    y = Q(0)
    for a in center(u):
        y -= a
        x.append(y)
    assert y == 0
    z = center(x)
    assert D(z) == center(u)
    return z


def D(u):
    return tuple(u[i-1]-a for i, a in enumerate(u))


def P(u, c):
    return tuple((1-c)*a+c*u[i-1] for i, a in enumerate(u))


def prod(a, b):
    return tuple(x*y for x, y in zip(a, b))


def identities(u, v, lam):
    assert sum(u) == sum(v)
    c = lam*sum(u)/len(u)
    a, b = primitive(u), primitive(v)
    y, z = P(a, c), P(b, c)
    assert rf.diff(P(prod(a, b), c), prod(y, z)) == tuple(
        c*(1-c)*r for r in prod(D(a), D(b)))
    for x, px in ((u, y), (v, z)):
        nxt = rf.path(x, 1, lam)[1]
        residual = rf.diff(primitive(nxt), px)
        assert residual == tuple(lam*r/2 for r in center(prod(center(x), center(x))))


def examples():
    def build(t, eps):
        return tuple(Q(z, z+t[i-1])+eps*(-1)**i*(z+t[i-1]) for i, z in enumerate(t))

    e = Q(1, 100)
    t = (1, 2, 3, 1, 1, 1, 1, 1)
    u, v = build(t, e), build(t, -e)
    x = build((1, 2, 3)*4, e)
    y = build((2, 3, 1)*4, 3*e)
    data = []
    for a, b, s, mu in ((u, v, 4, Q(241, 480)), (x, y, 3, Q(91, 180))):
        assert a != b and not periodic(a, s) and not periodic(b, s)
        assert min(a+b) >= 0 and max(a+b) <= 1
        assert sum(a)/len(a) == sum(b)/len(b) == mu
        A, B = rf.path(a, 5, Q(1)), rf.path(b, 5, Q(1))
        for z, w in zip(A, B):
            assert rf.means(z, s) == rf.means(w, s)
            identities(z, w, Q(1))
        if s == 4:
            assert A[1] == B[1]
        else:
            assert A[1] != B[1] and periodic(A[1], 3) and periodic(B[1], 3)
        data.append(dict(width=s, input=[a, b], average=mu, after_one=[A[1], B[1]],
                         first_means=rf.means(a, s), next_means=rf.means(A[1], s)))
    return data


def divide(poly, divisor):
    """Formal monic integer polynomial division, lowest exponent first."""
    assert divisor[-1] == 1
    left = list(poly)
    quotient = [0]*max(len(poly)-len(divisor)+1, 0)
    for k in reversed(range(len(quotient))):
        a = left[k+len(divisor)-1]
        quotient[k] = a
        if a:
            for i, z in enumerate(divisor):
                left[k+i] -= a*z
    assert not any(left[len(divisor)-1:])
    return tuple(quotient), tuple(left[:len(divisor)-1])


@lru_cache(None)
def cyclotomic(n):
    p = (-1,)+(0,)*(n-1)+(1,)
    for d in range(1, n):
        if n % d == 0:
            p, rem = divide(p, cyclotomic(d))
            assert not any(rem)
    return p


def formal(n):
    phi = cyclotomic(n)
    roots = [divide([0]*i+[1]+[0]*(n-i), phi)[1] for i in range(n)]
    assert len(set(roots)) == n
    zero = tuple(0 for _ in roots[0])

    def term(*pairs):
        out = [0]*len(zero)
        for a, k in pairs:
            for i, v in enumerate(roots[k % n]):
                out[i] += a*v
        return tuple(out)

    counts = Counter()
    for s in range(2, n):
        if n % s:
            continue
        m = n//s
        for c in (Q(1, 5), Q(1, 3), Q(1, 2), Q(2, 3), Q(4, 5)):
            if c == Q(1, 2) and s % 2:
                continue
            b, d = c.numerator, c.denominator
            a = d-b
            for t in range(1, m):
                alias = list(range(t, n, m))
                singles = {term((d*a, 0), (d*b, j)) for j in alias}
                assert len(singles) == s
                collision_allowed = bool(s % 2 and 2*t == m)
                products = set()
                for i, j in product(range(m, n, m), alias):
                    w = term((a*a, 0), (a*b, i), (a*b, j), (b*b, i+j))
                    assert w not in singles
                    counts["no_resonance"] += 1
                    if w == zero:
                        assert c == Q(1, 2) and 2*i == n and s % 2 == 0
                        counts["periodic_zero_factor"] += 1
                    elif w in products:
                        assert collision_allowed
                        counts["product_repetitions"] += 1
                    products.add(w)
                if collision_allowed:
                    # Check all potential torsion ratios in the ambient n-th roots.
                    base = {term((a, 0), (b, j)) for j in alias}
                    for j in alias:
                        for k in range(1, n):
                            assert term((a, k), (b, j+k)) not in base
                            counts["nonunit_ratio"] += 1
                counts["alias_classes"] += 1
    return counts


def main():
    binary, ternary = (Q(0), Q(1)), (Q(0), Q(1, 2), Q(1))
    results = []
    for lam in (Q(1, 2), Q(1)):
        results.extend(census(8, (4,), ternary, lam))
        results.extend(census(12, (3, 6), binary, lam))
    symbolic = Counter()
    sizes = tuple(range(4, 49, 4))+(60, 64, 72)
    for n in sizes:
        symbolic.update(formal(n))
    print(json.dumps(dict(sibling_sha256=digest, kernel_sha256=rf.DIGEST,
                          reports=results, examples=examples(), work=rf.work,
                          formal_sizes=sizes, formal=symbolic),
                     default=str, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
