"""Exact observer replay. Run with python3 -I -B verify.py from this folder."""

import hashlib
import json
import sys
from fractions import Fraction as F
from itertools import permutations
from math import prod
from pathlib import Path


if not __debug__:
    raise RuntimeError("assertions required")
HERE = Path(__file__).resolve().parent
SRC = HERE.parents[3] / "src"
WEIGHTED = SRC / "enterprise_math" / "brc_weighted.py"
RECORD = HERE.parent / "w59a" / "checked.json"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


assert digest(WEIGHTED) == "4f3e356227a1c964d33a3ddae94922463ba28097a43b8d1b8f6cd9ca5615fc9f"
assert digest(RECORD) == "a2a5c632174f7bb9ab20ff735fbdd244d74102f6d3df2272cdae500e8e58273d"
sys.path.insert(0, str(SRC))
from enterprise_math import brc_weighted as brc

assert Path(brc.__file__).resolve() == WEIGHTED


def trajectory():
    steps = json.loads(RECORD.read_text(encoding="utf-8"))["moments"]["signed_moves"]
    origin = (1, -2, 3)
    state = origin
    assert len(steps) == 12
    for s in range(0, len(steps), 2):
        assert steps[s] == [-a for a in state]
        assert steps[s + 1] == [
            (-1 if a > 0 else 1) * abs(state[(t + 1) % 3]) for t, a in enumerate(state)
        ]
        state = tuple(steps[s + 1])
        assert (state == origin) == (s == 10)
    return {"record": digest(RECORD), "cwm": digest(WEIGHTED), "steps": steps}


def words(table, start, m):
    rows = [table[(start + i) % 12] for i in range(m)]
    return tuple(sorted(zip(*rows)))


def scale(table):
    return min(12 / sum(F(1) / x for x in w) for w in words(table, 0, 12))


def value(ws, k, i, j):
    """S from ordinary signed matrix powers. Internal indices start at one."""
    ans = 0
    for w in ws:
        vec = [int(r == i) for r in range(len(w) + 1)]
        for _ in range(k):
            vec = [0] + [
                w[r - 1] * (vec[r] - vec[r - 1]) + w[r] * (vec[r] - vec[r + 1])
                for r in range(1, len(w))
            ] + [0]
        ans += vec[j]
    return (-1 if (i - j) % 2 else 1) * ans


def recover(table):
    """Use the prescribed 8-by-8 queries only, testing unordered row roots."""
    # Homogeneity: multiply weights by 4, so each k-th moment scales by 4**k.
    assert all(x > 0 and int(4*x) == 4*x for row in table for x in row)
    table = tuple(tuple(int(4*x) for x in row) for row in table)
    n = 12
    calls = set()

    def S(s, end, k, i, j):
        assert s < i < end and s < j < end and 2 <= end - s <= 8 and 1 <= k <= 8
        calls.add((s % n, end - s, k, i - s, j - s))
        return value(words(table, s, end - s), k, i - s, j - s)

    sub = {}
    for p in range(n):
        x = S(p - 1, p + 2, 1, p, p + 1)
        y = S(p - 1, p + 2, 2, p + 1, p + 1) - S(p, p + 2, 2, p + 1, p + 1)
        z = S(p - 1, p + 2, 3, p + 1, p + 1) - S(p, p + 2, 3, p + 1, p + 1)
        b = S(p - 1, p + 3, 3, p + 1, p + 2) - S(p, p + 3, 3, p + 1, p + 2)
        c = S(p - 2, p + 2, 3, p, p - 1) - S(p - 2, p + 1, 3, p, p - 1)
        # Verify the supplied roots by all three power sums.
        row = table[p]
        assert (x, y, z - 2*b - c) == (sum(row), sum(a*a for a in row), 3*sum(a**3 for a in row))
        sub[p, 1] = tuple((a,) for a in sorted(row))
    for p in range(n):
        ab = S(p - 1, p + 3, 2, p, p + 2)
        aab = S(p - 1, p + 3, 3, p + 1, p + 2) - S(p, p + 3, 3, p + 1, p + 2)
        options = set()
        for tail in permutations(sub[(p + 1) % n, 1]):
            pair = tuple(sorted(x + y for x, y in zip(sub[p, 1], tail)))
            if sum(x*y for x, y in pair) == ab and sum(x*x*y for x, y in pair) == aab:
                options.add(pair)
        sub[p, 2], = options
    ambiguity = []
    for m in range(3, 8):
        options = {}
        for p in range(n):
            lft = sub[p, m - 1]
            rgt = sub[(p + 1) % n, m - 1]

            def short(ws):
                return value(ws, m, 1, m - 1)

            Q = S(p, p + m, m, p + 1, p + m - 1)
            Q -= short([w + (0,) for w in lft])
            Q -= short([(0,) + w for w in rgt])
            Q += short([(0,) + w[1:] + (0,) for w in lft])
            options[p] = set()
            for tail in permutations(rgt):
                if all(x[1:] == y[:-1] for x, y in zip(lft, tail)):
                    joined = tuple(sorted(x + y[-1:] for x, y in zip(lft, tail)))
                    if sum(prod(w) for w in joined) == Q:
                        options[p].add(joined)
            assert 1 <= len(options[p]) <= 2
        ambiguity.append(sum(len(opts) > 1 for opts in options.values()))
        for p in range(n):
            old = options[(p - 1) % n]
            internal, = {sum(w[1] * prod(w) for w in ws) for ws in old}
            b = S(p - 1, p + m, m + 1, p + 1, p + m - 1)
            b -= S(p, p + m, m + 1, p + 1, p + m - 1)
            b -= internal
            b -= sum(w[0] * prod(w) * (3 * (w[0] + w[1]) + 2 * sum(w[2:]))
                     for w in sub[p, m - 1])
            sub[p, m], = [ws for ws in options[p] if sum(w[0] * prod(w) for w in ws) == b]
    assert all(ws == words(table, p, m) for (p, m), ws in sub.items())
    # Cross-check all global assignments using a prefix, then enforcing all arcs.
    profiles = {sub[0, 7]}
    for p in range(7, 12):
        extended = set()
        for prefix in profiles:
            for col in permutations(sub[p, 1]):
                whole = tuple(sorted(x + y for x, y in zip(prefix, col)))
                if tuple(sorted(w[-7:] for w in whole)) == sub[p - 6, 7]:
                    extended.add(whole)
        profiles = extended
    answers = {ws for ws in profiles if all(
        tuple(sorted((w + w)[p:p+7] for w in ws)) == sub[p, 7] for p in range(6, 12)
    )}
    assert answers == {words(table, 0, n)}
    return {"queries": len(calls), "first_pass_unresolved_3_to_7": ambiguity}


def endpoints(ws, K):
    """Positive path algebra, coalescing tokens only for endpoint readout."""
    n = len(ws[0]) - 1
    zero, one = brc.CWM_ZERO, brc.CWM_ONE
    plus, mul = brc.cwm_recoalesce, brc.cwm_propagate
    diag = {(i, i): one for i in range(1, n + 1)}
    state = [diag for _ in ws]
    links = []
    for w in ws:
        edge = [brc.cwm_edge(x) for x in w]
        lanes = {}
        for j in range(1, n + 1):
            lanes[j] = [(j, edge[j-1]), (j, edge[j])]
            if j > 1:
                lanes[j].append((j-1, edge[j-1]))
            if j < n:
                lanes[j].append((j+1, edge[j]))
        links.append(lanes)
    for _ in range(K):
        total = {}
        for t, old in enumerate(state):
            new = {}
            for (i, j), branch in old.items():
                for l, edge in links[t][j]:
                    new[i, l] = plus(new.get((i, l), zero), mul(branch, edge))
            for key, branch in new.items():
                total[key] = plus(total.get(key, zero), branch)
            state[t] = new
        yield total


def tables(z, a, b, c, extra=None):
    def make(q):
        w = [(1, 1, 1) for _ in range(12)]
        if extra is not None:
            w[1] = w[11] = (extra,) * 3
        w[0] = tuple(F(x, z) for x in a)
        w[6] = tuple(F(x, z) for x in q)
        return tuple(w)

    return make(b), make(c)


def record(v):
    return [v.count, str(v.total), str(v.dominant)]


def mixed(table, u, v):
    return sum(w[0]**u * w[6]**v for w in words(table, 0, 7))


def check(label, A, B, expected, M, K, diff):
    assert words(A, 0, 12) != words(B, 0, 12)
    assert all(sorted(a) == sorted(b) for a, b in zip(A, B))
    calibrated = all(sum(row) == 3 for row in A)
    assert calibrated == (label in "ABD")
    assert [str(scale(X)) for X in (A, B)] == expected
    xprod = [[u[0]*u[6] for u in words(X, 0, 7)] for X in (A, B)]
    if label != "A":
        assert sum(xprod[0]) == sum(xprod[1])
        assert (max(xprod[0]) == max(xprod[1])) == (label in "CD")
    stats = {"scales": expected, "means_one": calibrated, "terms": xprod,
             "arcs": [recover(A), recover(B)]}
    tested = equal = 0
    first = None
    for m in range(7, M + 1):
        for s in range(12):
            if not {0, 6} <= {(s + i) % 12 for i in range(m)}:
                assert words(A, s, m) == words(B, s, m)
                continue
            tested += 1
            aa, bb = words(A, s, m), words(B, s, m)
            states = zip(endpoints(aa, K+1), endpoints(bb, K+1))
            for k, (lhs, rhs) in enumerate(states, 1):
                assert lhs.keys() == rhs.keys()
                assert all(s1.count == rhs[key].count for key, s1 in lhs.items())
                if k <= K:
                    assert lhs == rhs, (label, m, s, k)
                    equal += (m-1)**2
                elif lhs != rhs and first is None:
                    i, j = next(key for key in sorted(lhs) if lhs[key] != rhs[key])
                    l, r = lhs[i, j], rhs[i, j]
                    assert l.total == value(aa, k, i, j)
                    assert r.total == value(bb, k, i, j)
                    first = dict(m=m, s=s, k=k, i=i, j=j, left=record(l), right=record(r))
    assert first is not None and first["k"] == K + 1
    if diff == "mass":
        assert first["left"][1] != first["right"][1]
    elif diff == "max":
        assert first["left"][:2] == first["right"][:2]
    else:
        raise ValueError(diff)
    stats["equal_CWM"] = dict(M=M, K=K, windows=tested, endpoint_pairs=equal)
    stats["first_extra_difference"] = first
    if label != "A":
        def delta(i, j):
            return mixed(A, i, j) - mixed(B, i, j)

        def gap(k, i, j):
            return value(words(A, 0, 7), k, i, j) - value(words(B, 0, 7), k, i, j)

        P = prod(row[0] for row in A[1:6])
        assert gap(8, 1, 6) == P * (delta(2, 1) + delta(1, 2))
        assert gap(13, 1, 1) == P**2 * (3 * delta(2, 1) + 2 * delta(1, 2))
        if label in "EG":
            lft, rgt = A[1][0], A[5][0]
            d = min(A[6]) - min(A[0])
            assert d == 1 and delta(2, 1) == -delta(1, 2)
            assert gap(9, 1, 6) == P * delta(2, 1) * (lft - rgt - d)
            if lft == rgt + d:
                assert gap(10, 1, 6) == P * delta(2, 1) * (lft*lft - rgt*rgt)
        stats["gaps_S8_S9_S10_S13"] = [gap(k, 1, 6) for k in range(8, 11)] + [gap(13, 1, 1)]
    return stats


def main():
    a = (1, 2, 3)
    pairs = {
        "A": (tables(2, a, a, a[::-1]), ["6/7", "18/19"], 7, 6, "mass"),
        "B": (tables(4, (2, 4, 6), (4, 5, 3), (5, 3, 4)), ["12/13", "15/16"], 8, 7, "mass"),
        "C": (tables(1, a, (4, 6, 2), (6, 2, 4)), ["16/15", "72/67"], 9, 7, "mass"),
        "D": (tables(2, a, (2, 3, 1), (3, 1, 2)), ["12/13", "12/13"], 7, 12, "mass"),
        "E": (tables(1, a, (3, 4, 2), (4, 2, 3), 2), ["36/31", "48/41"], 7, 9, "mass"),
        "G": (tables(1, a, (3, 4, 2), (4, 2, 3)), ["18/17", "16/15"], 7, 8, "mass"),
    }
    pairs["B9"] = (pairs["B"][0], pairs["B"][1], 9, 6, "max")
    out = {"trajectory": trajectory()}
    for name, ((A, B), expected, M, K, diff) in pairs.items():
        out[name] = check(name[0], A, B, expected, M, K, diff)
    generic = tuple(tuple(1 + (3*s*t + 5*s*s + t*t) % 11 for t in range(3)) for s in range(12))
    binary = tuple(tuple(1 + int(t == s % 3) for t in range(3)) for s in range(12))
    out["generic"] = recover(generic)
    out["binary"] = recover(binary)
    print(json.dumps(out, indent=2, sort_keys=True, default=str))


if __name__ == "__main__":
    main()
