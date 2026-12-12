"""Finite alphabet checks underlying the independent moving-reference theorem."""
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json
import runpy

if not __debug__:
    raise RuntimeError("assertions required")

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "euler_version"
PINS = {
    "events.py": "3e99492b52fba45229eb63a25ec78a7b5076656c8b018508a21b107e98342a2f",
    "labels.py": "407116e3bada859525aedbc8ab633859662f072df41550bb208311f1f5ad69e9",
    "inputs.json": "8fe52e58323c2c66c5fa5c0fc920192e49eb5d1ada93306fbf00f2db9bade58b",
    "versions.md": "3c184aee6ccc139abf3d9ac43f59aeaa12b7a9f518cbc9bda5d83303640af5f1",
}
for name, digest in PINS.items():
    assert sha256((OLD / name).read_bytes()).hexdigest() == digest
api = runpy.run_path(str(OLD / "events.py"))
lib = runpy.run_path(str(OLD / "labels.py"))
K, step, macro, contact = api["source"]()
X = api["atom_space"]()
F, B = lib["maps"](X, step, macro)
strict, _, delta, _ = lib["canonical_policies"](X, F, B)
I, H = F[0], F[18]
T = list(range(36))
R = [t for t in T if t not in (1, 2)]
R2 = [t for t in T if t != 1]
R3 = [t for t in R if t != 4]
J = [x[0] for x in X]


def compose(p, q):
    return tuple(p[i] for i in q)


@lru_cache(None)
def change(p):
    return tuple((J[j] - J[i]) % 3 for i, j in enumerate(p))


rel = {(a, b): compose(B[b], F[a]) for a, b in product(T, repeat=2)}
pairs = defaultdict(list)
for pair, p in rel.items():
    pairs[p].append(pair)
U = {p for p in pairs if change(p) == change(I)}
V = {p for p in pairs if p not in U and compose(p, p) == I and 0 in change(p)}
W = {p for p in pairs if p not in U and compose(p, p) == I and 0 not in change(p)}
assert (len(pairs), len(U), len(V), len(W)) == (444, 7, 33, 2)
assert H in V and all(rel[a, (a + 18) % 36] == H for a in T)
assert all((p == I) == (a == b) and (p == H) == ((b - a) % 36 == 18)
           for (a, b), p in rel.items())
assert {pair for p in W for pair in pairs[p]} == {(1, 5), (5, 1), (2, 34), (34, 2)}
assert all(len(pairs[p]) == 2 for p in V - {H})


def enc(s):
    assert all((-a % 3, -b % 3) in s for a, b in s)
    return "".join(c for a, b, c in [(0, 0, "0"), (1, 0, "X"), (0, 1, "Y"),
                                    (1, 1, "D"), (1, 2, "Z")] if (a, b) in s)


def mask(p, q):
    return frozenset(zip(change(p), change(q)))


@lru_cache(None)
def add(s, t):
    return frozenset(((a + c) % 3, (b + d) % 3) for a, b in s for c, d in t)


def ok(s):
    return (1, 2) not in s and (2, 1) not in s


def table_ok():
    idx = {x: i for i, x in enumerate(X)}
    flip = tuple(idx[-j % 3, 1 - s, f, w, t] for j, s, f, w, t in X)
    shift = tuple(idx[(j + 1) % 3, s, f, w, t] for j, s, f, w, t in X)
    for p in F:
        for a in (flip, shift):
            assert compose(a, p) == compose(p, a)
    signs = Counter(delta)
    assert all(Counter(delta[i] for i, a in enumerate(J) if a == j) ==
               {k: n // 3 for k, n in signs.items()} for j in range(3))
    assert all((change(p) == change(I)) ==
               (all(J[i] == J[j] for i, j in zip(B[a], B[b])))
               for (a, b), p in rel.items())
    raw = lib["fields"](X, F, delta)
    return dict(maps=len(pairs), fixed=len(U), moving_involutions=[len(V), len(W)],
                strict_classes=[g for g in strict if len(g) > 1],
                H_delta=signs, half_field_requirements=raw)


def cyclic():
    # Simultaneously remember (A,A^2), (A,A^3) and the flag 'all factors in V'.
    alphabet = set()
    for p in pairs:
        if p in U | W:
            continue
        p2 = compose(p, p)
        alphabet.add((mask(p, p2), mask(p, compose(p, p2)), p in V))
    states = alphabet
    output = [len(states)]
    good = []
    for length in range(2, 8):
        nxt = {(add(a, u), add(b, v), e and f) for a, b, e in states
               for u, v, f in alphabet}
        safe = sorted((enc(a), enc(b), e) for a, b, e in nxt if ok(a) and ok(b))
        assert safe and all(e for _, _, e in safe)
        output.append(len(nxt))
        good.append(safe)
        if states == nxt:
            break
        states = nxt
    else:
        raise ArithmeticError("failed to stabilize")
    assert output == [28, 16, 8, 8]
    return dict(state_counts=output, safe_from_two=good)


def useful(alphabet):
    # A distinguished position and at least one further summand.
    states = alphabet
    counts, usable = [], set()
    for length in range(1, 9):
        usable.update(a for a in alphabet if any(ok(add(a, b)) for b in states))
        nxt = {add(a, b) for a in alphabet for b in states}
        counts.append(len(states))
        if nxt == states:
            counts.append(len(nxt))
            break
        states = nxt
    else:
        raise ArithmeticError("failed to stabilize")
    return usable, dict(counts=counts, usable=sorted(map(enc, usable)))


def multiple():
    # The same active support, with all active projections in V.
    A = {mask(p, q) for p, q in product(V, repeat=2)}
    viable, record = useful(A)
    assert record["usable"] == ["0D", "0Z", "XY", "XYD"]
    options = {p: [q for q in V if mask(p, q) in viable] for p in V}
    assert options[H] == [H]
    assert max(map(len, options.values())) == 3
    assert all(H not in options[p] for p in V - {H})
    record["candidate_histogram"] = Counter(map(len, options.values()))
    # All-strict tuple Q. Compare A and AQ.
    C = {(p, q): mask(p, compose(p, q)) for p, q in product(V, U)}
    viable, fixed = useful(set(C.values()))
    assert fixed["usable"] == ["0D"]
    assert all(q == I for (p, q), z in C.items() if p == H and z in viable)
    assert all(q == I or all(a not in R3 or b not in R3 for a, b in pairs[q])
               for (p, q), z in C.items() if z in viable)
    return dict(active=record, strict=fixed)


def rigidity():
    # Allow arbitrary pairs, including those involving times 1, 2.
    C = {q: mask(H, q) for q in pairs}
    A = set(C.values())
    states = A
    y = frozenset([(0, 1), (0, 2)])
    for _ in range(7):
        assert all(not ok(add(a, y)) for a in states)
        nxt = {add(a, b) for a in states for b in A}
        if nxt == states:
            break
        states = nxt
    else:
        raise ArithmeticError("no closure")
    viable, record = useful(A)
    assert record["usable"] == ["0D", "0X"]
    assert not ok(add(mask(H, I), mask(H, H)))
    for q, z in C.items():
        if z in viable:
            assert (enc(z) == "0X" and q in U) or (enc(z) == "0D" and compose(q, H) in U)
    assert {q for q in pairs if lib["orbits"](X, [H, q])} == {I, H}
    return record


def projected(times):
    # Single-axis groups, including all possible all-strict mergers.
    edges = defaultdict(list)
    for a, b in combinations(times, 2):
        p = min(rel[a, b], rel[b, a])
        if lib["orbits"](X, [p]):
            edges[p].append((a, b))
    eliminated = rel[2, 34]
    counts = Counter()
    critical = []

    def visit(chosen, pending):
        if not lib["orbits"](X, chosen):
            return
        blocks = lib["components"](36, [e for p in chosen for e in edges[p]])
        n = len(blocks) - 36 + len(times)
        if H not in chosen:
            counts[n] += 1
            if n < 31:
                # An actual direct relative map p in this set, tested against W.
                witness = next(p for p in chosen if not ok(add(mask(p, eliminated),
                                                              frozenset([(0, 1), (0, 2)]))))
                critical.append(dict(merges=[edges[p] for p in chosen],
                                     witness_pair=next([a, b] if rel[a, b] == witness else [b, a]
                                                       for a, b in edges[witness])))
        else:
            assert len(chosen) == 1
        for i, p in enumerate(pending):
            visit(chosen + [p], pending[i + 1:])

    visit([], list(edges))
    assert min(counts) == (30 if times == R else 31)
    assert len(critical) == (4 if times == R else 0)
    return dict(no_half=counts, below_31=critical)


def shifts():
    witness = {}
    for d in T:
        inside = [a for a in R if (a + d) % 36 in R]
        assert inside
        bad = [a for a in inside if not lib["orbits"](X, [rel[a, (a + d) % 36]])]
        if bad:
            witness[d] = bad[0]
    assert set(T) - set(witness) == {0, 18}
    assert rel[0, 3] not in U | V | W and rel[3, 0] not in U | V | W
    return witness


def cancellation():
    p, q = rel[0, 4], rel[1, 5]
    assert not lib["orbits"](X, [p]) and q in W
    powers = [(I, I)]
    for _ in range(4):
        u, v = powers[-1]
        powers.append((compose(p, u), compose(q, v)))
    assert powers[4] == (I, I)
    rows = []
    for i, j in combinations(range(1, 4), 2):
        a, b = [mask(powers[i][t], powers[j][t]) for t in (0, 1)]
        assert ok(add(a, b))
        rows.append([i, j, enc(a), enc(b), enc(add(a, b))])
    return rows


def report():
    return {"sha256": {"euler_version/" + k: v for k, v in PINS.items()},
            "table": table_ok(), "cancellation": cancellation(), "cyclic": cyclic(), "multiple": multiple(),
            "rigidity": rigidity(), "projection": {len(t): projected(t) for t in [R, R2, T]},
            "bad_shift_starts": shifts()}


if __name__ == "__main__":
    print(json.dumps(report(), indent=2, sort_keys=True))
