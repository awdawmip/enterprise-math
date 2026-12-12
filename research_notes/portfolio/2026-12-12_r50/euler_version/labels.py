"""Timestamp lower bounds and witnesses for reversible, clean universal writes."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("assertions required")

HERE = Path(__file__).resolve().parent


def inverse(p):
    q = [None] * len(p)
    for a, b in enumerate(p):
        assert q[b] is None
        q[b] = a
    return tuple(q)


def maps(atoms, step, macro):
    idx = {x: i for i, x in enumerate(atoms)}
    f = [tuple(range(len(atoms)))]
    for t in range(36):
        p = tuple(idx[step(atoms[i], "HUC"[t % 3])] for i in f[-1])
        assert len(set(p)) == len(atoms)
        f.append(p)
    assert f[0] == f[36]
    assert all(atoms[f[3][i]] == macro(x) for i, x in enumerate(atoms))
    assert all(f[18][f[18][i]] == i for i in f[0])
    return f[:-1], list(map(inverse, f[:-1]))


def orbits(atoms, generators):
    """A permutation and its inverse have the same undirected steps."""
    seen = set()
    out = []
    for i in range(len(atoms)):
        if i in seen:
            continue
        seen.add(i)
        front = [i]
        used = set()
        for j in front:
            used.add(atoms[j][0])
            if len(used) == 3:
                return None
            for p in generators:
                if p[j] not in seen:
                    front.append(p[j])
                    seen.add(p[j])
        out.append((front, used))
    return out


def components(n, edges):
    parts = [{i} for i in range(n)]
    for u, v in edges:
        if parts[u] != parts[v]:
            group = parts[u] | parts[v]
            for t in group:
                parts[t] = group
    return [sorted(p) for i, p in enumerate(parts) if i == min(p)]


def assignment(groups):
    label = {}
    for group in groups:
        for i in group:
            label[i] = min(group)
    return label


def canonical_policies(atoms, f, back):
    columns = [tuple(atoms[i][0] for i in col) for col in back]
    by_word = defaultdict(list)
    for i, c in enumerate(columns):
        by_word[c].append(i)
    classes = list(by_word.values())
    assert len(classes) == 31
    assert all(any(columns[i] != columns[(i + s) % 36] for i in range(36))
               for s in range(1, 36))
    pairs = [[i, i + 18] for i in range(18)]
    delta = [(atoms[f[18][i]][0] - x[0]) % 3 for i, x in enumerate(atoms)]
    assert Counter(delta) == {0: 144, 1: 120, 2: 120}
    assert all((delta[i] + delta[f[18][i]]) % 3 == 0 for i in range(384))
    table = {}
    for (_, s, F, w, theta), d in zip(atoms, delta):
        key = (s, (F >> 1) & 1, w, theta)
        assert table.setdefault(key, d) == d
    return classes, pairs, delta, [list(k) + [v] for k, v in sorted(table.items())]


def fields(atoms, f, delta):
    def bits(x):
        j, s, F, w, t = x
        return j, s, F >> 2, (F >> 1) & 1, F & 1, w >> 1, w & 1, t
    valid = []
    for mask in range(1 << 7):
        # The channel, calibrated reference and sign remain available.
        buckets = defaultdict(list)
        for i, x in enumerate(atoms):
            key = tuple(v for b, v in enumerate(bits(x)) if not b or (mask >> (b - 1)) & 1)
            buckets[key].append(i)
        links = [(u, v) for g in buckets.values() for u, v in zip(g, g[1:])]
        links += [(i, j) for i, j in enumerate(f[18]) if delta[i] == 0]
        if all(not {1, 2} <= {delta[i] for i in group} for group in components(384, links)):
            valid.append(mask)
    minimal = [i for i in valid if not any(j != i and (i & j) == j for j in valid)]
    assert len(minimal) == 1 and minimal[0] == 1 + 4 + 16 + 32 + 64
    assert len(valid) == 4
    return dict(fields=["sheet", "F1", "F2", "F3", "w_high", "w_low", "theta"],
                valid_masks=valid, minimal_mask=minimal[0])


def check_witness(atoms, f, back, groups):
    # Build reachable equality classes independently, without the pair search.
    edges = []
    for g in groups:
        for h in g[1:]:
            edges.extend(zip(back[g[0]], back[h]))
    blocks = components(len(atoms), edges)
    assert all(len({atoms[i][0] for i in block}) <= 2 for block in blocks)
    labels = assignment(blocks)
    assert all(labels[back[g[0]][i]] == labels[back[t][i]]
               for g in groups for t in g for i in range(len(atoms)))
    # Test a full universal write at every component, offset and input receiver.
    for block in blocks:
        for a, sign in product(range(3), (-1, 1)):
            residuals = [z for z in range(3) if all(
                (sign * (atoms[i][0] - a) - z) % 3 in (0, 1) for i in block)]
            assert residuals
            z = min(residuals)
            for i in block:
                e = (sign * (atoms[i][0] - a) - z) % 3
                assert all((r + sign * (e + z)) % 3 == (r + atoms[i][0] - a) % 3
                           for r in range(3))


def optimum(atoms, f, back, classical, unknown_step):
    # A simultaneous time-label merger generates permutations of early states.
    by_map = defaultdict(list)
    for h, k in combinations(range(36), 2):
        p = tuple(back[k][y] for y in f[h])
        by_map[min(p, inverse(p))].append((h, k))
    allowed = [p for p in by_map if orbits(atoms, [p]) is not None]
    codes = {pair: i for i, p in enumerate(allowed) for pair in by_map[p]}
    adj = [set() for _ in allowed]
    good = {}
    for i, j in combinations(range(len(allowed)), 2):
        if orbits(atoms, [allowed[i], allowed[j]]) is not None:
            adj[i].add(j)
            adj[j].add(i)

    def enumerate_sets(ids, possible):
        if orbits(atoms, [allowed[i] for i in ids]) is None:
            return
        edges = [e for i in ids for e in by_map[allowed[i]]]
        good[frozenset(ids)] = components(36, edges)
        # Every feasible set has all pairs feasible. Recheck the entire set above.
        for i in sorted(possible):
            enumerate_sets(ids + (i,), {j for j in possible & adj[i] if j > i})

    enumerate_sets((), set(range(len(allowed))))
    half = codes[0, 18]
    assert not adj[half] and by_map[allowed[half]] == [(i, i + 18) for i in range(18)]
    assert len(by_map) == 240 and len(allowed) == 49 and len(codes) == 78
    non_half = min(len(g) for ids, g in good.items() if half not in ids)
    assert non_half == 31
    bound = []
    traces = []
    easy = assignment(classical)
    for n in range(1, 37):
        subset = lambda groups: [[v for v in g if v < n] for g in groups if g[0] < n]
        groups = min((subset(g) for g in good.values()), key=lambda z: (len(z), z))
        check_witness(atoms, f, back, groups)
        row = dict(horizon=n - 1, exact_contacts=len(set(easy[t] for t in range(n))),
                   extra_slot=len(groups), merging=[g for g in groups if len(g) >= 2])
        bound.append(row)

        def automatic(strict):
            for q in range(1, n + 1):
                for prefix in range(q):
                    period = q - prefix
                    pairs = [(h, h + period) for h in range(prefix, n - period)]
                    if strict:
                        fit = all(easy[h] == easy[k] for h, k in pairs)
                    else:
                        fit = frozenset(codes.get(p, -1) for p in pairs) in good
                    if fit:
                        return [q, prefix, period]
            raise AssertionError(n)

        traces.append(dict(horizon=n - 1, strict=automatic(True), extra_slot=automatic(False)))
        assert traces[-1]["strict"][0] >= row["exact_contacts"]
        assert traces[-1]["extra_slot"][0] >= row["extra_slot"]
    assert bound[-1]["extra_slot"] == 18
    assert traces[-1]["extra_slot"][0] == 18
    # With no aligned initial source phase, elapsed time one can mean H or C.
    idx = {x: i for i, x in enumerate(atoms)}
    H = tuple(idx[unknown_step(x, "H")] for x in atoms)
    C = tuple(idx[unknown_step(x, "C")] for x in atoms)
    hi = inverse(H)
    unsynced = tuple(hi[i] for i in C)
    assert orbits(atoms, [unsynced]) is None
    return dict(total_pairs=630, single_generator_count=len(by_map), viable_pairs=len(codes),
                viable_generators=len(allowed), half_turn_index=half, half_turn_pairs=by_map[allowed[half]],
                no_half_minimum=non_half, pulse_automata=traces, exported_label_minima=bound,
                feasible_set_histogram=Counter(len(ids) for ids in good),
                compatible_generator_degrees=Counter(map(len, adj)))


def execute():
    api = runpy.run_path(str(HERE / "events.py"))
    _, step, macro, _ = api["source"]()
    atoms = api["atom_space"]()
    f, back = maps(atoms, step, macro)
    classes, pairs, delta, table = canonical_policies(atoms, f, back)
    assert len(pairs) == 18
    return dict(single_late_classes=classes, two_late_classes=pairs, delta_counts=Counter(delta),
                delta_fixed_fields=table, exact_raw_bit_masks=fields(atoms, f, delta),
                bounds=optimum(atoms, f, back, classes, step))


if __name__ == "__main__":
    print(json.dumps(execute(), indent=2, sort_keys=True))
