"""Finite replay. Independent spans, truth tables, cover minima and sparse masks."""

from functools import lru_cache
from itertools import product
import json
from random import Random

from machine import Compiler, Cursor, Ring, dot, require, dense
from math import comb
from fixtures import programmable, programmable_mask, sharp


MODES = ("labeled", "layers", "delta")


def tuples(n, q):
    return list(product(range(q), repeat=n))


def submodules(n, q):
    """Adjoin each possible element to every known proper submodule."""
    all_points = tuples(n, q)
    zero = frozenset({(0,)*n})
    seen = {zero}
    work = [zero]
    for u in work:
        for z in all_points:
            if z in u:
                continue
            enlarged = frozenset(tuple((x + k*y) % q for x, y in zip(v, z))
                                 for v in u for k in range(q))
            if enlarged not in seen:
                seen.add(enlarged)
                work.append(enlarged)
    return work


def cover_size(rows):
    """Minimum number of columns distinguishing every row from the full row."""
    targets = len(rows) - 1
    masks = set()
    for column in zip(*rows):
        masks.add(sum((bit != column[-1]) << j for j, bit in enumerate(column[:-1])))
    masks = [m for m in masks if m and not any(m != k and m | k == k for k in masks)]
    covering = [[m for m in masks if m & (1 << i)] for i in range(targets)]
    require(all(covering))
    order = sorted(range(targets), key=lambda i: len(covering[i]))

    @lru_cache(None)
    def best(missing):
        if not missing:
            return 0
        i = next(j for j in order if missing & (1 << j))
        return 1 + min(best(missing & ~m) for m in covering[i])

    return best((1 << targets) - 1)


def probes(p, k, b, w):
    ring = Ring(p, k)
    d, q = b+w, ring.q
    points = tuples(d, q)
    modules = sorted(submodules(d, q), key=len)
    signatures = []
    vertical = 0
    for m in modules:
        projection = {z[:b] for z in m}
        vertical += (len(projection) == 1)
        bits = {c: {z[:b] for z in m if dot(z, c) % q == 0} != projection for c in points}
        signatures.append(tuple(bits.values()))
        if len(projection) == 1:
            require(not any(bits.values()))
            continue
        def step(c):
            return tuple(ring.p*v % q for v in c)

        eta = next(c for c in points if not any(c[b:]) and bits[c] and not bits[step(c)])
        dual = {c for c in points if not bits[c] and
                bits[tuple((x+y) % q for x, y in zip(c, eta))]}
        require(dual == {c for c in points if all(dot(c, z) % q == 0 for z in m)})
        require({z for z in points if all(dot(c, z) % q == 0 for c in dual)} == m)
        require(ring.kernel(sorted(dual), d) == ring.basis(sorted(m), d))
    classes = len(set(signatures))
    require(classes == len(modules) - vertical + 1)
    minimum = cover_size(signatures)
    require(minimum == (p**b - 1 + 2*(p**w - 1))//(p-1))
    return {"p": p, "K": k, "b": b, "w": w, "modules": len(modules),
            "classes": classes, "bits_examined": len(points)*len(modules),
            "minimum_full_certificate": minimum}


def base_p(x, p):
    t = 0
    require(x > 0)
    while x > 1:
        require(x % p == 0)
        t += 1
        x //= p
    return t


def direct(ring, a, b):
    """For every active mask, enumerate u and observation coefficients."""
    q = ring.q
    n = len(b[0])
    us = tuples(len(b), q)
    xs = tuples(len(a), q)
    cols = list(zip(*(tuple(b) + tuple(a))))
    table = [0]*(1 << n)
    for i, u in enumerate(us):
        for x in xs:
            assignment = tuple(-t for t in u) + x
            satisfied = sum((dot(assignment, c) % q == 0) << j for j, c in enumerate(cols))
            table[satisfied] |= 1 << i
    for j in range(n):
        for h in range(1 << n):
            if not (h >> j) & 1:
                table[h] |= table[h | (1 << j)]
    outputs = {mode: [] for mode in MODES}
    cache = {}
    for bitset in table:
        if bitset not in cache:
            f = [u for i, u in enumerate(us) if (bitset >> i) & 1]
            values = [0]
            for j in range(1, ring.K+1):
                reduced = {tuple(t % (ring.p**j) for t in u) for u in f}
                values.append(j*len(b)-base_p(len(reduced), ring.p))
            cache[bitset] = tuple(y-x for x, y in zip(values, values[1:]))
        layers = cache[bitset]
        outputs["labeled"].append(bitset)
        outputs["layers"].append(layers)
        outputs["delta"].append(sum(layers))
    return outputs


def subsets(mask):
    s = mask
    while s:
        yield s
        s = (s-1) & mask
    yield 0


def fixed(ring, a, b, split=None):
    machine = Compiler(ring, a, b, split)
    direct_results = direct(ring, a, b)
    us = tuples(len(b), ring.q)
    masks = (1 << machine.n)-1
    total = 0
    for mode in MODES:
        machine.minimize(mode)
        result = direct_results[mode]
        decoding = {}
        for code, observed in machine.decoder.items():
            if mode == "labeled":
                dual = ring.kernel(observed, len(b))
                decoding[code] = sum(int(all(dot(z, u) % ring.q == 0 for z in dual)) << i
                                     for i, u in enumerate(us))
            else:
                decoding[code] = observed
        cursor = Cursor(machine)
        last = 0
        for j in range(1 << machine.n):
            active = j ^ (j >> 1)
            if j:
                change = last ^ active
                require(change.bit_count() == 1)
                cursor.toggle(change.bit_length()-1)
            code = cursor.values[id(machine.root)]
            require(cursor.output() == machine.decoder[code] and decoding[code] == result[active])
            last = active
        for t in machine.nodes:
            outside = masks ^ t.mask()
            s = sum(bool(support) and all(outside & (1 << i) for i in support)
                    for support in machine.support)
            r = s + len(t.border)
            bound = (r if mode == "labeled" else r + len(b) - 1)
            contexts = list(subsets(outside))
            full, short, states = {}, {}, {}
            for active in subsets(t.mask()):
                state = machine.replay(t, active)
                truth = tuple(result[active | ctx] for ctx in contexts)
                prefix = tuple(y for y, ctx in zip(truth, contexts) if ctx.bit_count() <= bound)
                require(full.setdefault(truth, state) == state)
                require(short.setdefault(prefix, state) == state)
                require(states.setdefault(state, truth) == truth)
                if t is machine.root:
                    require(decoding[state] == result[active])
            require(len(states) == t.count())
            for i, h in enumerate(t.representatives):
                for j, k in enumerate(t.representatives[:i]):
                    witness = machine.distinguish(t, i, j)
                    if witness is not None:
                        require(not witness & t.mask())
                        require(result[h | witness] != result[k | witness])
                        total += 1
            require(len(full) == len(short) == t.count())
    return total, direct_results


def standard_cases():
    rng = Random(43)
    runs, masks, witnesses, cuts = 0, 0, 0, 0
    for b in (1, 2):
        for values in product(range(2), repeat=9):
            rows = [values[j:j+3] for j in range(0, 9, 3)]
            count, _ = fixed(Ring(2, 1), rows[b:], rows[:b])
            runs += 1
            masks += 8
            cuts += 5
            witnesses += count
    for p, k, b, r, n, times in ((2, 2, 2, 2, 6, 12), (2, 3, 1, 2, 6, 4),
                                (3, 2, 2, 1, 5, 4), (5, 2, 1, 1, 5, 2),
                                (2, 4, 1, 1, 4, 2)):
        ring = Ring(p, k)
        for _ in range(times):
            rows = [tuple(rng.randrange(ring.q) if rng.randrange(4) else 0
                          for _ in range(n)) for _ in range(b+r)]
            count, _ = fixed(ring, rows[b:], rows[:b])
            runs += 1
            masks += 1 << n
            cuts += 2*n - 1
            witnesses += count
    return {"pairs": runs, "cuts": cuts, "masks": masks, "witnesses": witnesses,
            "single_column_updates": len(MODES)*(masks-runs)}


def tight():
    runs = 0
    high = {"labeled": 0, "delta": 0}
    for p, k in ((2, 1), (2, 2), (3, 1)):
        for b, w, s in ((1, 1, 0), (1, 2, 2), (2, 0, 0), (2, 0, 2),
                        (2, 1, 1), (3, 2, 2)):
            for observable in ("labeled", "delta"):
                if observable == "labeled" and not w:
                    continue
                a, y, split = sharp(b, w, s, observable)
                _, out = fixed(Ring(p, k), a, y, split)
                m = len(y[0])-split
                require(m == w + s + (b-1 if observable == "delta" else 0))
                for h in range(1 << m):
                    i, j = (h << split) | 1, (h << split) | 2
                    if h + 1 == 1 << m:
                        require(out[observable][i] != out[observable][j])
                        require(all(x != z for x, z in zip(out["layers"][i], out["layers"][j])))
                    else:
                        require(out[observable][i] == out[observable][j])
                        require(out["layers"][i] == out["layers"][j])
                high[observable] = max(m, high[observable])
                runs += 1
    return {"instances": runs, "largest_minimal_masks": high}


def programmed(case):
    p, k, b, w = (case[key] for key in ("p", "K", "b", "w"))
    ring = Ring(p, k)
    q, d = ring.q, b+w
    a, y, cut = programmable(q, b, w)
    compiler = Compiler(ring, a, y, cut)
    l, r = compiler.root.children
    require(l.border == r.border == tuple(range(w)))
    require(len(l.modules) == case["modules"])
    require(all(len([x for x in col if x]) <= 3 for col in zip(*(a + y))))
    for mode in MODES:
        compiler.minimize(mode)
        require(l.count() == case["classes"])
    counts = compiler.statistics()
    require(counts["width"] <= w+4)
    samples = 0
    vectors = tuples(d, q)
    for equations in product(vectors, repeat=d):
        idx = programmable_mask(q, equations)
        expected = l.modules.index(ring.kernel(equations, d))
        require(compiler.raw_replay(l, idx) == expected)
        samples += 1
    for v in vectors:
        idx = programmable_mask(q, [v]) << cut
        expected = r.modules.index(ring.kernel([v], d))
        require(compiler.raw_replay(r, idx) == expected)
    return {"q": q, "b": b, "w": w, "interior_columns": cut,
            "interior_programs": samples, "exterior_programs": len(vectors),
            "cut_classes": l.count(), "delta": counts}


def single_exterior(p, k, b):
    ring = Ring(p, k)
    q = ring.q
    inside = [v for v in tuples(b+1, q) if any(v) and
              v == min(tuple(c*x % q for x in v) for c in range(1, q) if c % p)]
    probe = (1,) + (0,)*(b-1) + (1,)
    a, y = dense(b, inside + [probe])
    compiler = Compiler(ring, a, y, len(inside))
    left = compiler.root.children[0]
    modules = submodules(b+1, q)
    require(len(left.modules) == len(modules))
    labeled = set()
    for m in modules:
        start = frozenset(v[:b] for v in m)
        end = frozenset(v[:b] for v in m if dot(v, probe) % q == 0)
        labeled.add((start, end))
    targets = submodules(b, q)
    expected = set()
    for start in targets:
        for end in targets:
            if end <= start and any(
                {tuple((x+t*y) % q for x, y in zip(z, v))
                 for z in end for t in range(q)} == start for v in start):
                expected.add((start, end))
    require(expected == labeled)
    out = {"q": q, "b": b, "raw_cut": len(modules)}
    expected_counts = [len(labeled), comb(2*b+k, k), (k+1)*(b*k+1)-k*(k+1)//2]
    for mode, count in zip(MODES, expected_counts):
        compiler.minimize(mode)
        require(left.count() == count)
        out[mode] = {"cut_classes": count, "all_nodes": compiler.statistics()}
    return out


def strip_formula():
    from itertools import combinations_with_replacement
    checked, coordinates = 0, 0
    for b in range(1, 6):
        for k in range(1, 7):
            sizes = set()
            for parts in combinations_with_replacement(range(k+1), 2*b):
                z = parts[::-1]
                lam, mu = z[::2], z[1::2]
                heights = [sum(lam[i:])-sum(mu[i:]) for i in range(b)]
                for j in range(k+1):
                    change = sum(min(j, x)-min(j, y) for x, y in zip(lam, mu))
                    observed = max([0] + [min(j, x)-x+h for x, h in zip(lam, heights)])
                    require(observed == change)
                    coordinates += 1
                sizes.add((sum(mu), sum(lam)))
                checked += 1
            require(len(sizes) == (k+1)*(b*k+1)-k*(k+1)//2)
    return {"interlacing_pairs": checked, "coordinates": coordinates}


def main():
    cases = ((2, 1, 1, 0), (2, 1, 1, 1), (2, 1, 1, 2), (2, 1, 2, 1),
             (2, 1, 2, 2), (2, 2, 1, 1), (2, 2, 1, 2), (2, 2, 2, 1),
             (2, 3, 1, 1), (3, 1, 1, 1), (3, 1, 2, 1), (5, 1, 1, 1))
    all_probes = [probes(*args) for args in cases]
    checks = [programmed(all_probes[i]) for i in (0, 1, 2, 3, 5, 8, 9)]
    single = [single_exterior(*args) for args in
              ((2, 1, 3), (2, 2, 2), (3, 1, 2), (2, 3, 1))]
    result = {"single_exterior": single, "strip_formula": strip_formula(),
              "all_probes": all_probes, "programmed": checks,
              "fixed": standard_cases(), "sharp": tight()}
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
