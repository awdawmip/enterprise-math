"""Exact series for all unlabelled graphs and for two-graph packets at r=14."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations_with_replacement
import json
from math import comb, factorial, lcm, prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Assertions required")
HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "q30"
PAIRS = [1, 3, 10, 24, 48, 88, 136, 192, 242, 270, 276, 248, 200, 144, 88, 48, 21, 7, 2]


# Polynomials in increasing order. Negative entries are formal coefficients.
def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i+j] += x*y
    return out


def binomial(k):
    return [1] + [0]*(k-1) + [-1]


def divide(a, b):
    """Exact polynomial division by b with b(0)=1. Return None on a nonzero remainder."""
    assert b[0] == 1 and b[-1]
    work = list(a)
    q = []
    nz = [(j, y) for j, y in enumerate(b[1:], 1) if y]
    for i in range(len(a)-len(b)+1):
        x = work[i]
        q.append(x)
        if x:
            for j, y in nz:
                work[i+j] -= x*y
    if any(work[len(q):]):
        return None
    return q


def denominators():
    """Phi[1]=1-z and Phi[k] the ordinary cyclotomic polynomials for k>1."""
    phi = {}
    full = [1]
    for k in range(1, 22):
        full = multiply(binomial(k), full)
        f = binomial(k)
        for d in range(1, k):
            if k % d == 0:
                f = divide(f, phi[d])
                assert f
        phi[k] = f
    return full, phi


def one_profile(key, full):
    term = full
    degree = 0
    for code in key.split():
        t, k = code[0], int(code[1:])
        assert t in "SLD" and k > 0
        term = divide(term, binomial(k))
        degree += k
        if t == "D":
            term = divide(term, binomial(2*k))
            h = [0]*(3*k + 1)
            h[k], h[2*k], h[3*k] = 1, 1, -1
            term = multiply(h, term)
            degree += k
        if t == "L":
            term = [0]*(2*k) + term
    assert degree == 21 and len(term) <= len(full) - 5
    return term


def graph_series(data):
    full, phi = denominators()
    weights = {key: Fraction(mass) for key, count, mass, top in data["rows"]}
    assert len(weights) == data["profiles"] == len(data["rows"])
    assert sum(weights.values()) == data["total"]["total"] == 21096
    assert sum(row[1] for row in data["rows"]) == data["total"]["count"]
    norm = lcm(*(w.denominator for w in weights.values()))
    sums = [0]*len(full)
    for key, w in weights.items():
        factor = int(w * norm)
        assert factor > 0 and factor == w * norm
        for i, x in enumerate(one_profile(key, full)):
            sums[i] += factor*x
    assert all(x % norm == 0 for x in sums)
    while sums[-1] == 0:
        sums.pop()
    num = [x//norm for x in sums]
    den = full
    poles = {}
    for k, f in phi.items():
        while (q := divide(den, f)) is not None:
            u = divide(num, f)
            if u is None:
                break
            den, num = q, u
        mult = 0
        copy = den
        while (copy := divide(copy, f)) is not None:
            mult += 1
        if mult:
            poles[k] = mult
    assert len(num) < len(den) and poles[1] == 21
    at_one = den
    for _ in range(21):
        at_one = divide(at_one, binomial(1))
    sigma = Fraction(sum(num), sum(at_one))
    assert sigma == stub_weight()
    return {"numerator": num, "denominator": den, "pole_orders": poles,
            "minimal_period": lcm(*poles), "leading_times_factorial20": str(sigma)}


def packet_check(series):
    """Use the same reduced denominator for packets and for singleton packets."""
    _, phi = denominators()
    den = series["denominator"]
    remainder = den
    for k in [3]*4 + [6]*2 + [12]:
        remainder = divide(remainder, binomial(k))
        assert remainder
    offset = multiply([0]*6 + [1, 0, 0, -1, 0, 0, 2], remainder)
    for k in (1, 2):
        num = list(series["numerator"])
        for i, x in enumerate(offset):
            num[i] -= k*x
        assert all(divide(num, phi[d]) is None for d in series["pole_orders"])
        values = series_prefix({"numerator": num, "denominator": den}, 401)
        assert all(g-v == k*collisions(m+14)[0]
                   for m, (g, v) in enumerate(zip(series_prefix(series, 401), values)))
    return offset


def stub_weight():
    """Connected labelled pairings with loop weight two, normalized by vertex and stub labels."""
    raw, connected = {}, {}
    for r in range(0, 15, 2):
        raw[r] = sum(comb(r, k) * 3**k * prod(range(1, 3*r-2*k, 2)) for k in range(r+1))
        if r:
            connected[r] = raw[r] - sum(comb(r-1, k-1)*connected[k]*raw[r-k]
                                         for k in range(2, r, 2))
    return Fraction(connected[14], factorial(14)*6**14)


def series_prefix(series, length):
    num, den = series["numerator"], series["denominator"]
    seq = []
    for i in range(length):
        v = num[i] if i < len(num) else 0
        seq.append(v-sum(y*seq[i-j] for j, y in enumerate(den[1:i+1], 1)))
    return seq


def graph_count(series, m):
    """Evaluate the m-th coefficient by powering modulo the characteristic polynomial."""
    assert m >= 0
    den = series["denominator"]
    d = len(den)-1
    start = series_prefix(series, d)

    def compose(x, y):
        v = multiply(x, y)
        while len(v) > d:
            a = v.pop()
            if a:
                for k, value in enumerate(den[1:], 1):
                    v[-k] -= a*value
        return v

    power, result = [0, 1], [1]
    while m:
        if m & 1:
            result = compose(result, power)
        m >>= 1
        if m:
            power = compose(power, power)
    return sum(x*y for x, y in zip(result, start))


def collisions(n):
    if n < 20 or (n-20) % 3:
        return 0, 0
    j = (n-20)//3
    pairs = sum(x*comb((j-k)//4+6, 6) for k, x in enumerate(PAIRS)
                if k <= j and (j-k) % 4 == 0)
    # Equal sides have series 1/[(1-z)(1-z^2)^2(1-z^4)].
    symmetric = sum(x*comb((j-k)//4+3, 3) for k, x in
                    enumerate([1, 1, 3, 3, 3, 3, 1, 1]) if k <= j and (j-k) % 4 == 0)
    return pairs, symmetric


def sector(series, n):
    assert n >= 14
    graphs = graph_count(series, n-14)
    pairs, equal = collisions(n)
    return {"n": n, "graphs": graphs, "packets": graphs-pairs,
            "singletons": graphs-2*pairs, "pairs": pairs,
            "C3_vs_C3": pairs-equal, "C6_vs_S3": equal}


def check_pairs():
    p = [1, -1, 2]
    for f in [[1, 1, 1, 1]]*4 + [[1, 0, 1]]*2:
        p = multiply(f, p)
    assert p == PAIRS and all(sum(p[i::4]) == 512 for i in range(4))
    sides = [(u, v, w) for u in range(21) for v in range(11) for w in range(21)
             if u + 2*v + w <= 20]
    costs = [u + 2*v + w for u, v, w in sides]
    freq = Counter(x+y for x, y in combinations_with_replacement(costs, 2))
    diag = Counter(2*x for x in costs)
    for j in range(21):
        assert collisions(20+3*j) == (sum(freq[k] for k in range(j+1)),
                                       sum(diag[k] for k in range(j+1)))


def main():
    raw = (HERE / "index.json").read_bytes()
    series = graph_series(json.loads(raw))
    if len(sys.argv) == 2:
        print(json.dumps(sector(series, int(sys.argv[1])), indent=2))
        return
    check_pairs()
    offset = packet_check(series)
    prefix = series_prefix(series, 401)
    assert all(x > 0 for x in prefix)
    for i in [0, 1, 3, 10, 55, 99, 265, 400]:
        assert graph_count(series, i) == prefix[i]
    for n in (16, 17, 18):
        original = json.loads((SOURCE / f"n{n}.json").read_bytes())
        row, = [x for x in original["sectors"] if x["r"] == 14]
        assert row["orbit_cwm"]["count"] == prefix[n-14]
    sample_n = [14, 15, 16, 17, 18, 19] + [20+3*j for j in range(12)] + [3020, 3000000020]
    print(json.dumps({"index_sha256": sha256(raw).hexdigest(), "r": 14, "m": "n-14",
                      "series": series, "offset_numerator_for_pairs": offset,
                      "pair_numerator_over_fourth_steps": PAIRS,
                      "brute_pair_checks_j": [0, 20], "direct_census_agreement_n": [16, 17, 18],
                      "values": [sector(series, n) for n in sample_n]}, indent=2))


if __name__ == "__main__":
    main()
