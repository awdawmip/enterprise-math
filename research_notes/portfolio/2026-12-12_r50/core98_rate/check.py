"""Exact finite checks of the shell split, square weights, tilt and Taylor signs."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import factorial, prod, isqrt
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Assertions required")
HERE = Path(__file__).resolve().parent
PRIMES = (41, 47, 73, 431, 521, 3011, 3037, 4099, 8191, 16417, 1299709)
LIMITS = (2**24, 2**12, 2**6, 2**3)
SMALL = 2**48


def weights(p):
    assert all(p % v for v in range(2, isqrt(p)+1))
    # Denominator p(p+1). A and B have the same score. F splits by p^2.
    w = {"+": 4*p}
    if p % 8 == 1:
        w["-"] = 4*p
    if p % 8 == 7:
        w["f"] = 4*(p-1)
        w["F"] = 4
    w["0"] = p*(p+1) - sum(w.values())
    assert min(w.values()) > 0
    return w


def shell():
    dist = [weights(p) for p in PRIMES]
    ends = [sum(p <= z for p in PRIMES) for z in LIMITS]
    assert ends[0] == len(PRIMES) and ends[-1] == 0
    den = prod(sum(w.values()) for w in dist)
    count = Counter()
    score = Counter()
    square = [Counter() for _ in LIMITS]
    shell_checks = 0
    changes = [0]*(len(LIMITS)-1)
    values = {"0": 0, "+": 1, "-": -1, "f": 0, "F": 0}
    for x in product(*dist):
        numer = prod(w[a] for a, w in zip(x, dist))
        mass = [1]
        total = [0]
        repeated = [0]
        for p, a in zip(PRIMES, x):
            mass.append(mass[-1] * (p if a != "0" else 1))
            total.append(total[-1] + values[a])
            repeated.append(repeated[-1] + (a == "F"))
        ds = [mass[i] for i in ends]
        zs = [total[i] for i in ends]
        score[zs[0]] += numer
        for j, i in enumerate(ends):
            square[j][zs[j]] += numer * 2**repeated[i]
        first = next(i for i, d in enumerate(ds) if d <= SMALL)
        count[first] += 1
        if first and ds[first] <= isqrt(SMALL):
            g = 1
            for index in range(ends[first], ends[first-1]):
                if x[index] != "0":
                    g *= PRIMES[index]
                    if g > isqrt(SMALL):
                        break
            assert isqrt(SMALL) < g <= SMALL
            assert (ds[first-1] // ds[first]) % g == 0
            shell_checks += 1
        for j, (start, stop) in enumerate(zip(ends[1:], ends)):
            a, b = zs[j:j+2]
            gap = sum(x[r] != "0" for r in range(start, stop))
            assert abs(a-b) <= gap
            for k in range(min(a, b), max(a, b)):
                assert (a <= k) != (b <= k) and abs(k-b) <= gap
                if j < first:
                    assert abs(k-zs[first]) <= sum(t != "0" for t in x[ends[first]:])
            changes[j] += abs(a-b)
    assert shell_checks > 0 and set(count) == {0, 1, 2} and sum(score.values()) == den
    assert sum(count.values()) == prod(map(len, dist))
    # Weight 2^Q by the corresponding factor 1+1/p before splitting F.
    for j, end in enumerate(ends):
        c = Counter({0: 1})
        for p, loc in zip(PRIMES[:end], dist):
            nxt = Counter()
            original_f = loc.get("f", 0) + loc.get("F", 0)
            base = loc["0"] + F(original_f*(p+1), p)
            for a, w in c.items():
                nxt[a] += w*base
                nxt[a+1] += w*loc["+"]
                if "-" in loc:
                    nxt[a-1] += w*loc["-"]
            c = nxt
        outside = prod(sum(w.values()) for w in dist[end:])
        assert {a: b*outside for a, b in c.items()} == square[j]
    # Exact change of measure in (16), both signs, all nontrivial thresholds.
    tests = 0
    for t in (F(1, 2), F(7, 8), F(9, 8), F(2)):
        eta = 1 if t > 1 else -1
        tilted = {a: b*t**a/den for a, b in score.items()}
        norm = sum(tilted.values())
        assert norm == prod(sum(w*t**values[a] for a, w in loc.items())/sum(loc.values())
                            for loc in dist)
        for k in range(min(score)-1, max(score)+2):
            side = [a for a in score if eta*(a-k) >= 0]
            exact = F(sum(score[a] for a in side), den)
            back = norm*t**(-k)*sum(tilted[a]*t**(k-a)/norm for a in side)
            assert exact == back
            tests += 1
    return dict(primes=PRIMES, windows=ends, denominator=den,
                patterns=sum(count.values()), first_small=dict(sorted(count.items())),
                extracted_shell_products=shell_checks,
                changed_thresholds=changes, tilt_tests=tests,
                score_numerators=dict(sorted(score.items())))


def series():
    # Invert Psi'(tau)=3+h and integrate tau(h) to get I(3+h).
    top = 8
    zero = [F(0)]*(top+1)

    def compose(a, b):
        v = zero.copy()
        for coef in reversed(a):
            v = [sum((v[j]*b[i-j] for j in range(i+1)), F(0)) for i in range(top+1)]
            v[0] += coef
        return v

    psi = [F(4+(-1)**k, factorial(k)) if k else F(0) for k in range(top+1)]
    derivative = [F(4-(-1)**k, factorial(k)) for k in range(top+1)]
    t = zero.copy()
    for i in range(1, top+1):
        t[i] = (int(i == 1)-compose(derivative, t)[i])/5
    assert compose(derivative, t) == [3, 1]+zero[2:]
    corr = compose(psi, t)
    rate = [3*t[i]+(t[i-1] if i else 0)-corr[i] for i in range(top+1)]
    assert rate == [F(0)]+[t[i-1]/i for i in range(1, top+1)]
    assert rate[:4] == [0, 0, F(1, 10), -F(1, 250)]
    return dict(inverse=list(map(str, t)), rate=list(map(str, rate)))


if __name__ == "__main__":
    source = HERE.parent / "core98_tail"
    deps = {name: sha256((source / name).read_bytes()).hexdigest()
            for name in ("README.md", "rank.md", "sieve.md")}
    print(json.dumps(dict(previous=deps, finite=shell(), series=series()), indent=2))
