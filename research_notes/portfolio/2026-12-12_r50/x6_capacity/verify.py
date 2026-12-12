"""Author checks for C6 capacity, binary section volume and deck counts."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha1
from itertools import combinations, permutations, product
import json
from math import comb, factorial, gcd, prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("run without -O")

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PREVIOUS = HERE.parent / "x6_jets"
PINS = {
    PREVIOUS / "check.py": "5667f2bd88601959529bb965ff26098153096a95",
    PREVIOUS / "decks.py": "bac6324f68e179cea04e74e844826e014cba395c",
    PREVIOUS / "reduction.md": "945945600a234e17362b44fe877a169981219d8f",
    ROOT / "research_tasks/EM7D3C9A_1255_GLOBAL_JET_COMPOSITION_20260909.md":
        "542486b53438dde295929f5680b4a63ad13002ed",
}
for path, digest in PINS.items():
    raw = path.read_bytes()
    assert sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == digest
sys.path.insert(0, str(PREVIOUS))
import check as source

# Actual tensor letters use 0,1,2. Abstract letters e,h0,h1,h2,z0,z1,z2
# use 0 through 6. The two sets are never multiplied together.
ONE = {(): 1}
ORDER = 6


def add(*terms):
    ans = Counter()
    for f in terms:
        ans.update(f)
    return {w: n for w, n in ans.items() if n}


def scale(f, k):
    return {w: n * k for w, n in f.items() if n * k}


def wt(w):
    return sum(2 + int(x >= 4) for x in w)


def multiply(f, g, degree=len):
    ans = Counter()
    if len(g) > len(f):
        by_budget = {}
        for u, n in f.items():
            budget = ORDER - degree(u)
            if budget not in by_budget:
                by_budget[budget] = list(restrict(g, budget, degree).items())
            for v, m in by_budget[budget]:
                ans[u + v] += n * m
    else:
        for v, m in g.items():
            budget = ORDER - degree(v)
            for u, n in f.items():
                if degree(u) <= budget:
                    ans[u + v] += n * m
    return {w: n for w, n in ans.items() if n}


def inverse(f):
    assert f[()] == 1
    g = add(ONE, scale(f, -1))
    z = ONE
    for _ in range(ORDER):
        z = add(ONE, multiply(z, g))
    assert multiply(z, f) == multiply(f, z) == ONE
    return z


def restrict(f, d, degree=len):
    return {w: n for w, n in f.items() if degree(w) <= d}


def tensor(cycles):
    z = ONE
    for step in source.lift(cycles):
        axis, sign = source.step_letter(step)
        z = multiply(z, {(): 1, (axis,): sign})
    return z


def abstract(cycles):
    z = ONE
    for bits in cycles:
        for i, bit in enumerate(bits):
            if bit == "1":
                term = {(): 1, (i % 3 + 1,): 1}
                if i < 3:
                    term[(i + 4,)] = 1
                z = multiply(z, term, wt)
        z = multiply(z, {(): 1, (0,): 1}, wt)
    return z


def axis_product(*indices):
    axes = [source.AXES[i] for i in indices]
    return {tuple(x for x, _ in axes): prod(y for _, y in axes)}


def extract(f, *indices):
    (w, sign), = axis_product(*indices).items()
    return f.get(w, 0) * sign


def letters():
    c0 = tensor(["000000"])
    e = add(c0, scale(ONE, -1))
    right = inverse(c0)
    ds = [multiply(tensor(["0" * i + "1" + "0" * (5-i)]), right)
          for i in range(6)]
    h = [add(x, scale(ONE, -1)) for x in ds[3:]]
    z = [add(x, scale(y, -1)) for x, y in zip(ds[:3], ds[3:])]
    assert restrict(e, 2) == {(i, i): -2 for i in range(3)}
    for i in range(3):
        k = add(axis_product(i, i+1), scale(axis_product(i+1, i), -1))
        assert restrict(h[i], 2) == k
        delta = add(multiply(axis_product(i), k),
                    scale(multiply(k, axis_product(i+1)), -1))
        assert restrict(z[i], 3) == scale(delta, 2)
    matrix = []
    for i in range(3):
        def test(f):
            return extract(f, i, i, i+1) - extract(f, i+2, i+2, i+1)
        matrix.append([test(f) for f in z])
        for f, j in product([e] + h, range(3)):
            assert test(multiply(restrict(f, 2), axis_product(j))) == 0
    assert matrix == [[2 * int(i == j) for j in range(3)] for i in range(3)]
    forms = [e] + h + z
    cases = [
        ["111111", "011010"],
        ["110000", source.B],
        ["010100", source.A],
        ["000011", "000101", "101010"],
        ["001100", "010101", "111111", "000000"],
    ]
    for cycles in cases:
        expected = tensor(cycles)
        expanded = {}
        for word, count in abstract(cycles).items():
            term = {(): count}
            for i in word:
                term = multiply(term, forms[i])
            expanded = add(expanded, term)
        assert expected == expanded
    diff = add(abstract(cases[1]), scale(abstract(cases[2]), -1))
    assert restrict(diff, 4, wt) == {(1, 2): 1, (2, 1): -1}
    history = []
    u, v = "1", "0"
    for j in range(4):
        record = source.witness(u, v, 3 + 2*j)
        assert abs(record["deck_delta"]) == 2**comb(j, 2)
        history.append(record)
        u, v = u + v, v + u
    return {"prefix_tests_on_Z": matrix, "tensor_agreement_to_order_6": cases,
            "two_cycle_mixed": source.mixed(), "recursive_examples": history}


def two_cycles():
    counts = {d: set() for d in range(2, 6)}
    sparse = {d: set() for d in counts}
    words = ["".join(u) for u in product("01", repeat=6)]
    for a, b in product(words, repeat=2):
        f = abstract([a, b])
        for d in counts:
            counts[d].add(tuple(sorted(restrict(f, d, wt).items())))
        c = tuple(int(x) + int(y) for x, y in zip(a, b))
        total = lambda v: tuple(int(v[i]) + int(v[i+3]) for i in range(3))
        sparse[2].add(total(c))
        sparse[3].add(c)
        sparse[4].add(c + total(b))
        sparse[5].add((a, b))
    assert [len(counts[d]) for d in counts] == [125, 729, 3860, 4096]
    assert [len(sparse[d]) for d in sparse] == [125, 729, 3375, 4096]
    return {d: {"full": len(counts[d]), "sparse": len(sparse[d])} for d in counts}


def mu(n):
    if n == 1:
        return 1
    return -sum(mu(j) for j in range(1, n) if n % j == 0)


def dimension(r, s, a, b):
    n = a + b
    z = sum(mu(j) * comb(n//j, a//j) * r**(a//j) * s**(b//j)
            for j in range(1, n+1) if gcd(a, b) % j == 0)
    assert z >= 0 and z % n == 0
    return z // n


def exponent(r, s, d):
    return sum((a+b) * dimension(r, s, a, b) for a in range(d//2 + 1)
               for b in range(d//3 + 1) if 0 < 2*a + 3*b <= d) - 1


def primitive(w):
    return all(w < w[i:] + w[:i] for i in range(1, len(w)))


def growth():
    for q in range(2, 5):
        for n in range(1, 7):
            assert dimension(q, 0, n, 0) == sum(
                primitive(w) for w in product(range(q), repeat=n))
    test = Counter()
    for n in range(1, 7):
        for w in product(range(7), repeat=n):
            b = sum(x >= 4 for x in w)
            if 2*n + b <= 12 and primitive(w):
                test[n-b, b] += 1
    for a in range(7):
        for b in range(5):
            if 0 < 2*a + 3*b <= 12:
                assert test[a, b] == dimension(4, 3, a, b)
    rows = {}
    for d in range(2, 19):
        full = exponent(4, 3, d)
        sparse = 3 * (d//2) * ((d+1)//2)
        assert full >= sparse + (6 if d >= 4 else 0)
        rows[d] = {"full": full, "sparse": sparse, "binary_lift": exponent(1, 1, d)}
    assert [rows[d]["full"] for d in range(2, 7)] == [3, 6, 18, 42, 108]
    assert [rows[d]["binary_lift"] for d in range(2, 9)] == [0, 1, 1, 3, 3, 6, 9]
    return rows


def determinant_volume():
    ans = {0: "1"}
    v = Q(1)
    for m in range(1, 8):
        # Integrate each signed monomial of the determinant over the ordered simplex.
        total = Q(0)
        for perm in permutations(range(1, m+1)):
            inv = sum(x > y for x, y in combinations(perm, 2))
            total += Q((-1)**inv, prod(sum(perm[:j]) for j in range(1, m+1)))
        v *= Q(factorial(m-1), factorial(2*m-1))
        assert v == total / prod(factorial(i) for i in range(m))
        ans[m] = str(v)
    return ans


def record_class(pair, key, value):
    forward, backward = pair
    assert forward.setdefault(key, value) == value
    assert backward.setdefault(value, key) == key


def binary_decks():
    rows = {}
    for n in range(3, 11):
        maps = [({}, {}) for _ in range(4)]
        classes = Counter()
        for word in product((0, 1), repeat=n):
            # Integer subsequences before the exponential change of variable.
            top = [0] * 8
            for i, j, k in combinations(range(n), 3):
                top[4*word[i] + 2*word[j] + word[k]] += 1
            a = b = t = u = w = 0
            for bit in word:
                if bit:
                    b += 1
                else:
                    a += 1
                    u += t
                    w += comb(b, 2)
                    t += b
            key = (a, b, t, u, w)
            record_class(maps[0], key, tuple(top))
            classes[key] += 1
            moments = tuple(sum(bit * comb(i, j) for i, bit in enumerate(word))
                            for j in range(3))
            deck = source.deck("".join(map(str, word)), 8)
            for j, d in enumerate((5, 7, 8), 1):
                sig = tuple(sorted((k, num) for k, num in deck.items()
                                   if source.weight(k) <= d))
                record_class(maps[j], key if d == 8 else moments[:j+1], sig)
        assert len(maps[1][0]) == n + 1 + comb(n+1, 3)
        rows[n] = {"T5": len(maps[1][0]), "T7": len(maps[2][0]), "T8": len(classes),
                   "top_three_by_ones": [sum(k[1] == b for k in classes)
                                         for b in range(n+1)]}
    return rows


def powers(i, a, b):
    return (b**(i+1) - a**(i+1)) / Q(i+1)


def clipped(alpha, beta):
    """Integrate clip(alpha - beta*y, 0, 1) and its required moments."""
    lo = min(Q(1), max(Q(0), (alpha-1) / beta))
    hi = min(Q(1), max(Q(0), alpha / beta))
    i0, i1, i2 = (powers(i, lo, hi) for i in range(3))
    return (lo + alpha*i0 - beta*i1, lo**2 + 2*alpha*i1 - 2*beta*i2,
            lo + alpha**2*i0 - 2*alpha*beta*i1 + beta**2*i2)


def check_extrema():
    n_cases = 0
    for j in range(1, 13):
        t = Q(j, 24)
        for k in range(1, 9):
            f = Q(k, 8)
            c = t*f
            assert clipped((t+c)/(2*c), 1/(2*c)) == (t, t*t + c*c/3, t - c/3)
            s = (1-f)*4*t*t/3 + f*2*t/3
            a, length = 4*t*t/(3*s), 3*s/(2*t)
            assert clipped(a, a/length) == (t, s, 8*t**3/(9*s))
            s = t - f*t/3
            assert clipped(t + 3*(t-s), 6*(t-s)) == (t, s, t*t + 3*(t-s)**2)
            s = t*t + f*(t-t*t)
            x = t - (s-t*t)/(1-t)
            p = (t-x)/(1-x)
            assert 0 <= x <= t and 0 <= p <= 1
            assert (1-p)*x + p == t and (1-p)*x*x + p == s
            assert x + p*p*(1-x) == 2*t - 1 + (1-t)**3/(1-2*t+s)
            n_cases += 4
    finite = 0
    # All distributions with masses in eighths on 0,1/4,1/2,3/4,1.
    for bars in combinations(range(12), 4):
        cuts = (-1,) + bars + (12,)
        mass = [Q(v-u-1, 8) for u, v in zip(cuts, cuts[1:])]
        assert sum(mass) == 1
        t = sum(Q(i, 4)*p for i, p in enumerate(mass))
        if t > Q(1, 2):
            mass.reverse()
            t = 1-t
        s = sum(Q(i*i, 16)*p for i, p in enumerate(mass))
        v = sum(Q(min(i, j), 4) * pi * pj
                for i, pi in enumerate(mass) for j, pj in enumerate(mass))
        assert v <= 2*t - 1 + (1-t)**3/(1-2*t+s)
        if s <= 4*t*t/3:
            assert 3*(t-v)**2 <= s-t*t
        elif s <= 2*t/3:
            assert v >= 8*t**3/(9*s)
        else:
            assert v >= t*t + 3*(t-s)**2
        finite += 1
    return {"piece_tests": n_cases, "rational_distributions": finite}


def volume():
    # Separate coefficients of 1 and log(2).
    half = Q(1, 2)
    upper_poly = -powers(1, 0, half) + 3*powers(2, 0, half) - 2*powers(3, 0, half)
    upper = (upper_poly + (1-half**4)/16, -half**4/4)
    assert upper == (Q(7, 256), Q(-1, 64))
    # For the first subinterval integrate in c, with ds = 2c/3 dc, t=1.
    first = Q(2, 3) * (powers(1, 0, 1) - powers(2, 0, 1)/3)
    last = Q(1, 3) + 3*powers(2, 0, Q(1, 3))
    lower = (first+last)*powers(3, 0, half) + Q(8, 9)*half**4/16
    assert (first, last, lower) == (Q(7, 27), Q(10, 27), Q(23, 1728))
    constant, logpart = (upper[0]-lower)/2, upper[1]/2
    assert (constant, logpart) == (Q(97, 13824), Q(-108, 13824))
    factor = Q(factorial(4)**2, factorial(9))
    assert factor == Q(1, 630)
    # Enclose 2 atanh(1/3) by a finite sum and a geometric tail.
    x = Q(1, 3)
    r = 20
    start = sum(2*x**(2*j+1)/(2*j+1) for j in range(r))
    end = start + 2*x**(2*r+1)/(2*r+1)/(1-x*x)
    data = {}
    for name, f in [("fixed_4_4", Q(1)), ("total_9", factor)]:
        lo, hi = [f*(constant + logpart*y) for y in (end, start)]
        scale = 10**20
        assert lo > 0 and int(lo*scale) == int(hi*scale)
        data[name] = {"constant": str(f*constant), "log2": str(f*logpart),
                      "floor_scaled_by_1e20": int(lo*scale)}
    return data


def rounding():
    # Four directions, group map (0,0,1,1), two cells split into quarters.
    choices = [x for x in product(range(5), repeat=4) if sum(x) == 4]
    tested = 0
    largest = 0
    changed = 0
    for rows in product(choices, repeat=2):
        total = sum(row[-1] + row[-2] for row in rows)
        if total % 4:
            continue
        residual = [0] * 4
        word = []
        for row in rows:
            residual = [a+b for a, b in zip(residual, row)]
            index = residual.index(max(residual))
            residual[index] -= 4
            word.append(index)
            assert sum(residual) == 0 and -4 < min(residual) and max(residual) < 12
        corrected = word[:]
        while sum(i//2 for i in corrected) != total//4:
            excess = int(sum(i//2 for i in corrected) > total//4)
            j = next(i for i, x in enumerate(corrected) if x//2 == excess)
            corrected[j] = 2*(1-excess)
        changed += int(word != corrected)
        for j in range(1, 3):
            for i in range(4):
                error = abs(4 * corrected[:j].count(i) - sum(r[i] for r in rows[:j]))
                largest = max(largest, error)
        tested += 1
    assert largest < 4 * (4 + 4**2) and changed
    return {"tests": tested, "corrections": changed, "max_prefix_error": str(Q(largest, 4))}


if __name__ == "__main__":
    print(json.dumps({
        "base_x6_jets": "b36e2a322699140654c306860a41bc0155fe938f",
        "git_blobs": {str(k.relative_to(ROOT)): v for k, v in {**source.PINS, **PINS}.items()},
        "fixed_C6": letters(), "two_cycles_all_pairs": two_cycles(),
        "fixed_order_exponents": growth(), "single_column_constants": determinant_volume(),
        "binary_examples": binary_decks(), "extrema": check_extrema(), "volume": volume(),
        "rounding": rounding(),
    }, indent=2, sort_keys=True))
