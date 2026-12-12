"""Complete integer replay of the reduced T6 collision classification through 2434.

The square and rectangular dual-bound computations extend
../t6_shape/{modular/verify.py,lower/kernel.py}. No lattice package is used.
"""
from fractions import Fraction as Q
from argparse import ArgumentParser
from io import StringIO
import json
from math import comb, factorial, isqrt, prod
from operator import mul
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Assertions required")

HERE = Path(__file__).resolve().parent
C, DMAX = 2434, 2339
S, R = 1 << 54, 1 << 14
LARGE = {19: 135, 23: 110, 29: 86, 31: 81, 37: 67, 41: 60, 43: 58, 47: 53}
MOD = HERE.parent / "t6_shape" / "modular"


def elementary():
    # Equality of positive-order moments forces equality of lengths.
    degree_six = run_path(str(HERE/"length.py"))["solve"](6)
    assert degree_six == json.loads((HERE/"length.json").read_text())[5]
    rate = Q(degree_six["max_mass_per_gap"])
    assert rate == Q(13179234718, 20825) and C < 632856 < rate
    # Residual side mass after deleting a single entry.
    bounds = []
    for k in range(2, 15):
        t = 1+Q(2, k)
        f = (4*t**3-3*t)**2
        n = max(7, -(-f.numerator // f.denominator))
        bounds.append([k, str(f), n, (k-1)*(n-1)+18])
    assert min(t[-1] for t in bounds) == 96 and 13*6+18 == 96
    assert DMAX == C+1-96
    # The two interpolation polynomials are checked on every integer.
    interpolation = {}
    for d, roots, hits in ((2, [4, 6, 18], [3, 5, 9, 70]),
                           (3, [5, 7, 24], [4, 6, 12, 90])):
        nodes = roots+hits
        coeff = [(t, Q((t-1)*t**6, prod(t-w for w in nodes if w != t))) for t in hits]

        def f(x):
            return sum(a*prod(x-w for w in nodes if w != t) for t, a in coeff)/x**6

        vals = [f(x)/(x-1) for x in range(d+1, DMAX+1)]
        assert Q(-1, 100) < min(vals) <= 0 <= max(vals) < Q(101, 100)
        assert f(d) > Q(102, 100)*C
        interpolation[str(d)] = [str(f(d)), str(min(vals)), str(max(vals))]
    return {"length_mass_per_gap": str(rate), "remaining_mass": bounds,
            "small_label_separation": interpolation}


def primes(start, stop):
    return [x for x in range(start, stop)
            if all(x % i for i in range(2, isqrt(x)+1))]


def smooth(x, p):
    assert x > 0
    for k in range(2, p+1):
        while x % k == 0:
            x //= k
    return x == 1


def signature(p, b):
    assert b % p
    mod, vec = [], []
    for j in range(1, 7):
        m = p**j
        if p >= 7:
            x = pow(b, -j, m)
        else:
            u = factorial(j)
            while u % p == 0:
                u //= p
                m *= p
            x = prod(pow(b, -1, m)-i*p for i in range(j)) % m
        mod.append(m)
        vec.append(x)
    return mod, vec


def profiles(cap, weights):
    dp = [1]+[0]*cap
    for w in reversed(weights):
        for i in range(w, cap+1):
            dp[i] += dp[i-w]
    return sum(dp)


def direct(exe):
    jobs = []
    assert primes(19, 53) == list(LARGE)
    assert C//(179-1) == 13 and 2*13 < sum(range(1, 8))
    for p in primes(53, 179):
        cap = C//(p-1)
        jobs.append((p, 1, cap, list(range(1, cap+1))))
    for p, q in ((17, 289), (13, 169), (11, 121), (7, 49), (5, 125), (2, 64)):
        bs = [b for b in range(1, DMAX//q+1) if b % p and (p != 2 or smooth(b, 7))]
        jobs.append((p, q, C, bs))
    s = StringIO()
    print(len(jobs), file=s)
    report = []
    for p, q, cap, bs in jobs:
        weights = [q*b-(q != 1) for b in bs]
        report.append([p, q, cap, len(bs), profiles(cap, weights)])
        print(cap, len(bs), *signature(p, 1)[0], file=s)
        for weight, b in zip(weights, bs):
            print(weight, *signature(p, b)[1], file=s)
    census = run([str(exe)], check=True, input=s.getvalue(), capture_output=True, text=True)
    assert [int(x) for x in census.stdout.split()] == [row[-1] for row in report]
    return report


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


def prepare(B, cap):
    n = len(B[0])
    m = len(B)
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
    dual = [None] * m
    for i in reversed(range(m)):
        u = [S * x for x in g[i]]
        for j in range(i + 1, m):
            w = dot(g[i], B[j])
            u = [x - w * y for x, y in zip(u, dual[j])]
        diag = dot(g[i], B[i])
        dual[i] = [(x + diag // 2) // diag for x in u]
    error = max(sum(abs(dot(u, v) - S * (i == j)) for j, v in enumerate(B))
                for i, u in enumerate(dual))
    assert error < S
    width = max(max(0, max(u)) - min(0, min(u)) for u in dual)
    bound = cap * width // (S - error)
    stream = StringIO()
    print(n, m, bound, cap, file=stream)
    for row in B:
        print(*row, file=stream)
    stream.write(data.getvalue())
    return stream.getvalue(), {"scale": S, "error": error, "width": width, "bound": bound}


def rank_mod(rows, prime):
    work = [[x % prime for x in row] for row in rows]
    pivots = 0
    for j in range(len(rows[0])):
        i = next((t for t in range(pivots, len(work)) if work[t][j]), None)
        if i is None:
            continue
        work[pivots], work[i] = work[i], work[pivots]
        scale = pow(work[pivots][j], -1, prime)
        for t in range(pivots+1, len(work)):
            x = work[t][j]*scale % prime
            if x:
                work[t] = [(u-x*v) % prime for u, v in zip(work[t], work[pivots])]
        pivots += 1
    return pivots


def basis(case):
    if case in LARGE:
        p = case
        cap = LARGE[p]
        assert cap >= C//(p-1)
        labels = [b for b in range(1, cap+1) if b % p]
        weights = labels
        bs = labels
        path = HERE/f"p{p}.txt"
    elif case in (11, 13, 17):
        p = case
        cap = C
        bs = [b for b in range(1, DMAX//p+1) if smooth(b, p-1)]
        labels = [p*b for b in bs]
        weights = [d-1 for d in labels]
        path = MOD/f"k{p}.txt"
    elif case == 25:
        p = 5
        cap = C
        labels = [d for d in range(25, DMAX+1, 25) if 151200 % d == 0]
        weights = [d-1 for d in labels]
        bs = [d//25 for d in labels]
        path = HERE/"square.txt"
    else:
        assert case == 30240
        cap = C
        labels = [d for d in range(4, DMAX+1) if case % d == 0]
        weights = [d-1 for d in labels]
        path = HERE/"exact.txt"
    rows = [list(map(int, line.split())) for line in path.read_text().splitlines()]
    m, n = len(rows), len(labels)
    assert m == n-(7 if case == 30240 else 0)
    assert all(len(row) == n for row in rows)
    determinant = det([row[:m] for row in rows])
    extra = {}
    if case == 30240:
        xs = [case//d for d in labels]
        assert len(set(xs)) == n
        for j in range(7):
            vals = [x**j for x in xs]
            assert all(dot(row, vals) == 0 for row in rows)
        assert determinant == -15120 and abs(determinant) == 2**4*3**3*5*7
        ranks = [[r, rank_mod(rows, r)] for r in (2, 3, 5, 7)]
        assert all(k == m for _, k in ranks)
        extra["primitive_ranks"] = ranks
    else:
        mods = signature(p, 1)[0]
        vals = [signature(p, b)[1] for b in bs]
        for column, modulus in zip(zip(*vals), mods):
            assert all(dot(row, column) % modulus == 0 for row in rows)
        assert abs(determinant) == p**21
        if case == 25:
            assert bs[:6] == [1, 2, 3, 4, 6, 7] and prod(mods) == p**23
            # An integer lift using common input precision so the determinant
            # agrees with the falling-factorial Vandermonde to three digits.
            xs = [pow(b, -1, p**7) for b in bs[:6]]
            lifted = [[prod(x-j*p for j in range(i)) for i in range(1, 7)]
                      for x in xs]
            assert all((x-y) % mod == 0 for a, b in zip(lifted, vals)
                       for x, y, mod in zip(a, b, mods))
            minor = det(lifted)
            assert minor % p**2 == 0 and minor % p**3 != 0
            extra["lifted_minor"] = minor
        else:
            assert bs[:6] == list(range(1, 7)) and det(vals[:6]) % p != 0
    B = [[x*w for x, w in zip(row, weights)] for row in rows]
    return cap, labels, weights, B, {"rank": m, "columns": n, "minor": determinant, **extra}


def decode(raw, labels, weights, cap):
    z = []
    assert len(raw) == len(labels) and any(raw)
    for x, w in zip(raw, weights):
        assert x % w == 0
        z.append(x//w)
    if next(x for x in z if x) < 0:
        z = [-x for x in z]
    a = sum(max(0, x)*w for x, w in zip(z, weights))
    b = sum(max(0, -x)*w for x, w in zip(z, weights))
    assert max(a, b) <= cap
    return {"signed": [[d, x] for d, x in zip(labels, z) if x], "masses": [a, b]}


def prove(exe, case):
    cap, labels, weights, B, evidence = basis(case)
    stream, bounds = prepare(B, cap)
    output = run([str(exe)], input=stream, check=True, capture_output=True, text=True)
    lines = [list(map(int, line.split())) for line in output.stdout.splitlines()]
    tries, over, cuts = lines[:3]
    assert len(tries) == len(over) == len(cuts) == len(B)
    assert all(0 <= x+y <= z for x, y, z in zip(over, cuts, tries))
    assert tries[0]-over[0]-cuts[0] == len(lines)-2
    leaves = [decode(raw, labels, weights, cap) for raw in lines[3:]]
    count = profiles(cap, weights)
    return {"case": case, "cap": cap, **evidence, "coefficients": bounds,
            "side_profiles": count, "counts": list(map(sum, lines[:3])),
            "tried": tries, "over": over, "cuts": cuts, "leaves": leaves}



def sharp(p):
    # A common q=2 test gives the sharp answer for all real q >= 2.
    if p == 2:
        m, pair = 31, [[1, 1, 29], [9, 9, 13]]
    else:
        assert p == 3
        m, pair = 33, [[1, 1, 31], [4, 10, 19]]
    cap = 2*m-3
    bs = [b for b in range(1, m) if b % p]
    weights = [2*b-1 for b in bs]
    vals = [signature(p, b)[1] for b in bs]
    mods = signature(p, 1)[0]
    seen, repeats = {}, []
    count = 0

    def visit(start, room, key, path):
        nonlocal count
        count += 1
        if key in seen:
            repeats.append([sorted([seen[key], path]), list(key)])
        seen[key] = path
        for j in range(start, len(bs)):
            if weights[j] > room:
                break
            new = tuple((x+y) % h for x, y, h in zip(key, vals[j], mods))
            visit(j, room-weights[j], new, path+[bs[j]])

    visit(0, cap, (0,)*6, [])
    assert count == profiles(cap, weights) == len(seen)+1
    assert len(repeats) == 1 and repeats[0][0] == pair
    assert all(len(seq) == 3 and sum(seq) == m for seq in pair)
    return {"p": p, "slope": m, "test_cap": cap, "profiles": count,
            "keys": len(seen), "pair": pair, "key": repeats[0][1]}


def finish_eleven(leaves):
    # The 27-layer is forced nonempty but has both costs below 33*27-3.
    assert 33*81-3 > C
    assert len(leaves) == 3
    records = []
    for leaf in leaves:
        row = leaf["signed"]
        assert all(d % 11 == 0 and d % 121 and d % 81 for d, t in row)
        layer = [[d, t] for d, t in row if d % 27 == 0]
        assert layer
        upper = [C-cost+sum((d-1)*max(t*sign, 0) for d, t in layer)
                 for cost, sign in zip(leaf["masses"], (1, -1))]
        assert max(upper) < 33*27-3
        records.append({"layer": layer, "cost_bounds": upper})
    return records


def conclusion(leaves):
    assert len(leaves) == 1
    [leaf] = leaves
    assert leaf["masses"] == [2276, 2332]
    signed = {d: -z for d, z in leaf["signed"]}
    heavy = [[d-1, z] for d, z in signed.items() if z > 0]
    light = [[d-1, -z] for d, z in signed.items() if z < 0]
    assert heavy == [[39, 5], [59, 14], [119, 8], [359, 1]]
    assert light == [[35, 1], [44, 8], [71, 14], [179, 5]]
    assert all(360 % d == 0 for d in signed)
    poly = {360//d: z for d, z in signed.items()}
    for k in range(11):
        assert poly.get(k, 0) == sum((-1)**i*comb(7, i)*comb(2, j)
                                     for i in range(8) for j in range(3) if i+j+1 == k)
    H = [sum(z*Q(d-1, d)**k for d, z in signed.items()) for k in range(8)]
    assert all(x == 0 for x in H[:7])
    assert H[7] == Q(4*factorial(7), 360**7) == Q(7, 272097792000000)
    assert 2332-2276 == 56 and 56 % 3 and 56//8 % 2 == 1
    assert C-2332 == 102
    total = profiles(102, range(1, 103))
    last = total-profiles(101, range(1, 102))
    assert total == 2098739073 and last == 241265379
    return {"threshold": 2332, "heavy": heavy, "light": light,
            "hidden_moment_difference": str(H[7]), "full_cap": C,
            "padding_mass": 102, "last_coefficient": last, "pairs": total}


CASES = [*LARGE, 17, 13, 11, 25, 30240]


def check(case, record):
    assert case == record["case"]
    leaves = record["leaves"]
    if case == 11:
        record["completion_bounds"] = finish_eleven(leaves)
    elif case == 30240:
        conclusion(leaves)
    else:
        assert not leaves
    return record


def full(tables, proofs):
    assert [t["case"] for t in proofs] == CASES
    assert sum(c for p, q, a, n, c in tables if q == 1) == 1459240
    assert [p for p, q, a, n, c in tables if q > 1] == [17, 13, 11, 7, 5, 2]
    assert [31*128-3, 33*81-3] == [3965, 2670] and C < 2670
    assert 2**5*3**3*5**2*7 == 151200 == 5*30240
    return {"elementary": elementary(), "sharp_signatures": [sharp(2), sharp(3)],
            "direct_columns": ["prime", "multiplier", "cap", "labels", "profiles"],
            "direct": tables, "kernels": proofs, "conclusion": conclusion(proofs[-1]["leaves"])}


def replay(case):
    with TemporaryDirectory() as path:
        def build(name):
            exe = Path(path)/name
            run(["g++", "-std=c++17", "-O3", "-march=native", str(HERE/(name+".cpp")),
                 "-o", str(exe)], check=True)
            return exe

        solver = build("search")
        if case is not None:
            return check(case, prove(solver, case))
        tables = direct(build("direct"))
        proofs = [check(c, prove(solver, c)) for c in CASES]
        return full(tables, proofs)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--case", type=int, choices=CASES,
                        help="only replay this lattice, without the global deductions")
    args = parser.parse_args()
    print(json.dumps(replay(args.case), indent=2))
