"""Generate integer bounds and replay the complete p=17,13,11 modular kernels."""
from fractions import Fraction
from io import StringIO
import json
from math import factorial, prod
from operator import mul
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Assertions required")

HERE = Path(__file__).resolve().parent
C, S, R = 2331, 1 << 54, 1 << 14


def dot(a, b):
    return sum(map(mul, a, b))


def det(rows):
    a = [r[:] for r in rows]
    sign, h = 1, 1
    for i in range(len(a) - 1):
        j = next(k for k in range(i, len(a)) if a[k][i])
        if i != j:
            sign = -sign
            a[i], a[j] = a[j], a[i]
        b = a[i][i]
        for k in range(i + 1, len(a)):
            for j in range(i + 1, len(a)):
                t = b * a[k][j] - a[k][i] * a[i][j]
                assert t % h == 0
                a[k][j] = t // h
        h = b
    return sign * a[-1][-1]


def small_allowed(b):
    for factor in (2, 3, 5, 7):
        while b % factor == 0:
            b //= factor
    return b == 1


def high(p, bottom=None):
    # For p>7 no smoothness restriction is used. For p<=7 all
    # cofactors with prime divisors at most 7 are retained.
    if bottom is None:
        bottom = p * p
    results = []
    q = bottom
    while p * q <= C + 1:
        q *= p
    while q >= bottom:
        labels = [b for b in range(1, (C + 1) // q + 1) if b % p]
        if p > 7:
            mod = [p**k for k in range(1, 7)]
            vals = [[pow(b, -k, p**k) for k in range(1, 7)] for b in labels]
        else:
            labels = list(filter(small_allowed, labels))
            mod = []
            for j in range(1, 7):
                m, z = p**j, factorial(j)
                while z % p == 0:
                    m *= p
                    z //= p
                mod.append(m)
            vals = [[prod(pow(b, -1, m) - i * p for i in range(k)) % m
                     for k, m in enumerate(mod, 1)] for b in labels]
        seen = set()
        dp = [1] + [0] * C
        for b in labels:
            for j in range(q * b - 1, C + 1):
                dp[j] += dp[j - q * b + 1]

        def visit(first, left, vector):
            assert vector not in seen
            seen.add(vector)
            for j in range(first, len(labels)):
                cost = q * labels[j] - 1
                if cost > left:
                    break
                visit(j, left - cost,
                      tuple((x + y) % m for x, y, m in zip(vector, vals[j], mod)))

        visit(0, C, (0,) * 6)
        assert len(seen) == sum(dp)
        results.append([q, len(labels), len(seen)])
        q //= p
    return results


def allowed(p):
    ds = []
    for d in range(p, C + 2, p):
        u = d // p
        for k in range(2, p):
            while u % k == 0:
                u //= k
        if u == 1:
            ds.append(d)
    return ds


def lattice(p, ds):
    raw = (HERE / f"k{p}.txt").read_text().splitlines()
    rows = [list(map(int, line.split())) for line in raw]
    assert len(rows) == len(ds) and all(len(row) == len(ds) for row in rows)
    assert [d // p for d in ds[:6]] == [1, 2, 3, 4, 5, 6]
    for j in range(1, 7):
        vals = [pow(d // p, -j, p**j) for d in ds]
        assert all(dot(row, vals) % p**j == 0 for row in rows)
    determinant = det(rows)
    assert abs(determinant) == p**21
    return [[x * (d - 1) for x, d in zip(row, ds)] for row in rows], determinant


def prepare(B):
    n = len(B)
    P = [[S * (i == j) for j in range(n)] for i in range(n)]
    g = []
    data = StringIO()

    def emit(row):
        print(*((x * R + S // 2) // S for x in row), file=data)

    for v in B:
        u = [dot(r, v) for r in P]
        emit(u)
        for r in P:
            emit(r)
        diag = dot(u, v)
        assert diag > 0
        g.append(u)
        P = [[a - (x * y + diag // 2) // diag for a, y in zip(r, u)]
             for r, x in zip(P, u)]
    dual = [None] * n
    for i in reversed(range(n)):
        u = [S * x for x in g[i]]
        for j in range(i + 1, n):
            w = dot(g[i], B[j])
            u = [x - w * y for x, y in zip(u, dual[j])]
        diag = dot(g[i], B[i])
        dual[i] = [(x + diag // 2) // diag for x in u]
    error = max(sum(abs(dot(u, v) - S * (i == j)) for j, v in enumerate(B))
                for i, u in enumerate(dual))
    assert error < S
    width = max(max(0, max(u)) - min(0, min(u)) for u in dual)
    bound = C * width // (S - error)
    stream = StringIO()
    print(n, bound, file=stream)
    for row in B:
        print(*row, file=stream)
    stream.write(data.getvalue())
    return stream.getvalue(), {"scale": S, "error": error, "width": width, "bound": bound}


def survivors(p, ds, raw):
    out = []
    for row in raw:
        assert any(row) and all(x % (d - 1) == 0 for x, d in zip(row, ds))
        z = [x // (d - 1) for x, d in zip(row, ds)]
        for j in range(1, 7):
            assert sum(k * pow(d // p, -j, p**j) for k, d in zip(z, ds)) % p**j == 0
        if next(x for x in z if x) < 0:
            z = [-x for x in z]
        a = sum(max(k, 0) * (d - 1) for k, d in zip(z, ds))
        b = sum(max(-k, 0) * (d - 1) for k, d in zip(z, ds))
        assert max(a, b) <= C
        gap = sum(k * (16 * Fraction(d - 1, d)**2 - 8 * Fraction(d - 1, d))
                  for k, d in zip(z, ds))
        assert gap > C - b or -gap > C - a
        out.append({"signed_denominators": [[d, k] for d, k in zip(ds, z) if k],
                    "masses": [a, b], "gap": str(gap)})
    assert len(out) == int(p == 11)
    return out


def all_cases(exe, p):
    h = high(p)
    ds = allowed(p)
    B, determinant = lattice(p, ds)
    data, bounds = prepare(B)
    raw = run([str(exe)], input=data, check=True, text=True, capture_output=True)
    lines = [list(map(int, line.split())) for line in raw.stdout.splitlines()]
    assert len(lines) >= 3 and all(len(r) == len(ds) for r in lines)
    tries, budget, cuts = lines[:3]
    assert all(0 <= b + c <= t for t, b, c in zip(tries, budget, cuts))
    assert tries[0] - budget[0] - cuts[0] == 1 + len(lines[3:])
    leaves = survivors(p, ds, lines[3:])
    return {"p": p, "higher": h, "denominators": ds, "determinant": determinant,
            "coefficient": bounds, "counts": [sum(tries), sum(budget), sum(cuts)],
            "nodes_by_index": tries, "budget_cuts": budget, "separator_cuts": cuts,
            "modular_leaves_up_to_sign": leaves}


def main():
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "search"
        run(["g++", "-O3", "-std=c++17", "-Wall", "-Wextra", "-Wpedantic",
             str(HERE / "enumerate.cpp"), "-o", str(exe)], check=True)
        result = [all_cases(exe, p) for p in (17, 13, 11)]
    guards = {p: high(p, q) for p, q in ((7, 49), (5, 125), (3, 81), (2, 64))}
    print(json.dumps({"large": result, "small_guards": guards}, indent=2))


if __name__ == "__main__":
    main()
