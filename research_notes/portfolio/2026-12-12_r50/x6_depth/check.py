"""Replay finite signed-X6 observer examples and independent combinatorial checks."""
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from functools import lru_cache
from hashlib import sha1
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from itertools import product
from pathlib import Path
import json
import sys

import depth as d

if not __debug__:
    raise RuntimeError("Run without -O")
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
NATIVE = ROOT / "experiments/x6_signed_native_spatial_v16_20260905"
OLD_CHECK = ROOT / "experiments/x6_centered_three_axis_slice_v19_20260905/check_centered_slice_rebase.py"
BRC = ROOT / "src/enterprise_math"
BASE = "66f3b5693fecfe1d357dd15552c8e34731383640"
PINS = {
    NATIVE/"x6_signed.py": "405d9bc752bbf45582f2d0a6d9f91bff9cc5f89e",
    NATIVE/"signed_brc.py": "300a96e3dc24bf6fff73743037a0347a8bc83176",
    OLD_CHECK: "406b1eea574ac3235c490dc362ce76d4b072458e",
    BRC/"brc_weighted.py": "3f205696709e847909958a153f8fe10d3f6b70f0",
    BRC/"brc_logarithm.py": "4732e5fc381ce613d240c4381ccbef03c27a69c7",
    BRC/"exact_arithmetic.py": "35ea95b0916494b83a92386e3e313928362dd79e",
}
for path, digest in PINS.items():
    raw = path.read_bytes()
    assert sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == digest
spec = spec_from_file_location("centered_slice", OLD_CHECK)
source = module_from_spec(spec)
with redirect_stdout(StringIO()) as stdout:
    spec.loader.exec_module(source)
baseline = json.loads(stdout.getvalue())
assert baseline["status"] == "PASS"
x6 = source.x6
brc = source.brc
sys.path.insert(0, str(BRC.parent))
from enterprise_math.brc_weighted import CWM_ONE, CWM_ZERO, cwm_edge, cwm_propagate, cwm_recoalesce


def raw(x):
    if len(x) == 3:
        return source.embed3(x)
    assert len(x) == 6
    return x6.Spatial6(x)


def step(x, i, sign):
    n = len(x)
    assert 0 <= i < n
    z = raw(x).step(i, sign).coords
    assert not any(z[n:])
    return z[:n]


def read(x, M):
    point = raw(x)
    if len(x) == 3:
        residual, h = source.can3(x)
        assert residual == point.observe(source.S)
    else:
        residual, h = point.relative_residual_depth()
    return residual, h % M, int(sum(x) > 0)


def geometry(n, H):
    points = list(product(range(-H, H+1), repeat=n))
    index = {x: j for j, x in enumerate(points)}
    letters = list(product(range(n), (-1, 1)))
    next_at = [tuple(index.get(step(x, *a), -1) for a in letters) for x in points]
    return points, index, letters, next_at


def conditional(n, H):
    """Independent Moore refinement over all raw states and all letters."""
    pts, index, letters, nxt = geometry(n, H)
    count = Counter()
    for M in range(1, H+2):
        observed = [read(x, M) for x in pts]
        labels = None
        prior_codes = None
        for T in range(2*H+2):
            serial = {}
            codes = []
            code_to_label = {}
            base_slots = defaultdict(set)
            fresh = []
            for i, x in enumerate(pts):
                signature = observed[i]
                if T:
                    signature += tuple(labels[j] if j >= 0 else -1 for j in nxt[i])
                label = serial.setdefault(signature, len(serial))
                fresh.append(label)
                code = d.encode(x, H, T, M)
                assert code[0] == observed[i]
                assert code_to_label.setdefault(code, label) == label
                codes.append(code)
                base_slots[code[0]].add(code[1])
            assert len(code_to_label) == len(serial) == d.states(n, H, T, M)
            hist = Counter(Counter(fresh).values())
            assert sum(k*v for k, v in hist.items()) == len(pts)
            for k in range(1, H+2):
                assert d.classes_of_size(n, H, T, M, k) == hist[k]
            assert max(map(len, base_slots.values())) == d.alphabet(n, H, T, M)
            assert all(min(slots) == 0 and max(slots)+1 == len(slots)
                       for slots in base_slots.values())
            assert (len(serial) == len(pts)) == (T >= d.first_injective(n, H, M))
            count["state_checks"] += len(pts)
            count["models"] += 1
            if T:
                # Every member of one code class has the same successor
                # code. Check this via raw transitions for every state.
                transition = {}
                for i, code in enumerate(codes):
                    target = tuple(prior_codes[j] if j >= 0 else None for j in nxt[i])
                    assert transition.setdefault(code, target) == target
                    count["transitions"] += len(letters)
                for j, (code, target) in enumerate(transition.items()):
                    i = index[d.representative(code, H, T, M)]
                    assert codes[i] == code
                    assert target == tuple(prior_codes[v] if v >= 0 else None for v in nxt[i])
                    if j % 137 == 0:
                        for letter, out in zip(letters, target):
                            assert d.transition(code, H, T, M, letter, step) == out
                            count["step_api"] += 1
            labels = fresh
            prior_codes = codes
    return {"n": n, "H": H, "checks": count}


def relative_scan():
    """All possible residual spreads and sums, both sign sectors."""
    count = Counter()
    for n in (3, 6):
        for H in range(10):
            for T in range(H+3):
                for M in range(1, H+3):
                    best = 0
                    for R in range(2*H+1):
                        W = 2*H-R
                        for s in range(R, (n-1)*R+1):
                            for strict in (0, 1):
                                A = min(W, H-d.ceildiv(s+strict, n))
                                U = min(W-T, H-d.ceildiv(s+strict+T, n))
                                for j in range(min(M, A+1)):
                                    total = (A-j)//M+1
                                    core = max(0, (U-j)//M-d.ceildiv(T-j, M)+1)
                                    best = max(best, total-max(0, core-1))
                                    count["nonempty_fibers"] += 1
                    assert best == d.alphabet(n, H, T, M)
                    count["models"] += 1
    return count


def pair_hit(trace, x, y):
    return trace[x] != trace[y]


def cover_min(masks):
    """Exact set cover by splitting at an uncovered pair."""
    masks = sorted(set(masks)-{0}, key=int.bit_count, reverse=True)
    kept = []
    for mask in masks:
        if all(mask & ~z for z in kept):
            kept.append(mask)
    full = 0
    for mask in kept:
        full |= mask
    options = {}
    bits = full
    while bits:
        bit = bits & -bits
        options[bit] = [m for m in kept if m & bit]
        bits -= bit

    @lru_cache(None)
    def solve(need):
        if not need:
            return 0
        w = need
        best = kept
        while w:
            bit = w & -w
            if len(options[bit]) < len(best):
                best = options[bit]
            if len(best) == 1:
                break
            w -= bit
        return 1+min(solve(need & ~m) for m in best)

    return solve(full), len(kept), solve.cache_info().currsize


def fixed_experiments(n, H, T, M):
    """Every length-T word. Test pair separation by direct prefix readout."""
    pts, index, letters, nxt = geometry(n, H)
    observed = [read(x, M) for x in pts]
    groups = defaultdict(list)
    for i, key in enumerate(observed):
        groups[key].append(i)
    pairs = [(i, j) for group in groups.values() for i in group for j in group if i < j]
    masks = []
    checks = 0
    for word in product(range(2*n), repeat=T):
        probes = [[(*letters[k], 1) for k in word]]
        mask = 0
        for key, group in groups.items():
            if len(group) < 2:
                continue
            traces = {}
            for x in group:
                t = []
                i = x
                for a in word:
                    i = nxt[i][a]
                    if i < 0:
                        t.append(None)
                        break
                    t.append(observed[i])
                traces[x] = tuple(t)
            jumps = [0]+[i for i in range(1, len(group))
                         if pair_hit(traces, group[i-1], group[i])]
            assert len(set(traces.values())) == len(jumps)
            assert jumps == d.cuts(key, H, M, probes)
            checks += 1
        for k, (i, j) in enumerate(pairs):
            a, b = i, j
            for letter in word:
                a, b = nxt[a][letter], nxt[b][letter]
                if a == b == -1:
                    break
                if min(a, b) < 0 or observed[a] != observed[b]:
                    mask |= 1 << k
                    break
        masks.append(mask)
    optimum, retained, dp = cover_min(masks)
    constructed = d.probes(n, H, T, M)
    assert len(constructed) == optimum == d.probe_number(n, H, T, M)
    full = d.full_by_extrema(n, H, M, constructed)
    assert full == (T >= d.first_injective(n, H, M))
    for key, group in groups.items():
        assert len(d.cuts(key, H, M, constructed)) == len(
            {d.encode(pts[i], H, T, M) for i in group})
    return {"case": [n, H, T, M], "pairs": len(pairs), "cut_checks": checks,
            "full_length_words": len(masks), "undominated": retained,
            "minimum": optimum, "cover_dp": dp, "design": constructed}


def signed_paths():
    """Retain actual signed endpoints and separate ordered paths before grouping."""
    x = (3, 4, 0)
    y = (4, 5, 1)
    assert d.encode(x, 6, 1, 1) == d.encode(y, 6, 1, 1)
    assert d.encode(x, 6, 2, 1) != d.encode(y, 6, 2, 1)
    sample = []
    for a, norm, count in [(x, 25, 35), (y, 42, 1260), ((-3, -4, 0), 25, 35),
                           ((1, 0, 4), 17, 5), ((1, 1, 1), 3, 6)]:
        z = raw(a).coords
        assert brc.spatial_norm_squared(z) == norm == x6.full_distance_squared(source.origin, raw(a))
        assert brc.shortest_path_multiplicity(z) == count
        assert brc.endpoint_multiplicity(brc.shortest_event_count(z), z) == count
        sample.append({"raw": a, "norm_squared": norm, "shortest_count": count})
    ray = []
    for a in (x, y):
        b = step(step(a, 1, 1), 1, 1)
        ray.append({"start": a, "end": b, "live": max(map(abs, b)) <= 6})
    assert [t["live"] for t in ray] == [True, False]
    x6a, x6b = x+(0, 0, 0), y+(1, 1, 1)
    assert d.encode(x6a, 7, 2, 1) == d.encode(x6b, 7, 2, 1)
    pos, neg = tuple(range(2, 8)), tuple(range(7, 1, -1))
    by_displacement = defaultdict(dict)
    for word in product(product(range(6), (-1, 1)), repeat=2):
        a, b = x6a, x6b
        value = CWM_ONE
        weight = 1
        for i, sign in word:
            a, b = step(a, i, sign), step(b, i, sign)
            assert max(map(abs, a+b)) <= 7
            assert tuple(q-p for p, q in zip(a, b)) == (1,)*6
            assert read(a, 1) == read(b, 1)
            w = (pos if sign > 0 else neg)[i]
            weight *= w
            value = cwm_propagate(value, cwm_edge(w))
        displacement = tuple(p-q for p, q in zip(a, x6a))
        assert displacement == tuple(p-q for p, q in zip(b, x6b))
        assert word not in by_displacement[displacement]
        assert value.count == 1 and value.total == value.dominant == weight
        by_displacement[displacement][word] = (value, weight)
    overall = CWM_ZERO
    for disp, paths in by_displacement.items():
        c = CWM_ZERO
        for value, weight in paths.values():
            c = cwm_recoalesce(c, value)
        assert c.count == len(paths) == brc.endpoint_multiplicity(2, disp)
        assert c.total == brc.endpoint_weight(2, disp, pos, neg)
        assert c.dominant == max(w for _, w in paths.values())
        overall = cwm_recoalesce(overall, c)
    assert overall.count == 144 and overall.total == (sum(pos)+sum(neg))**2
    assert overall.dominant == 49 and len(by_displacement) == 73
    return {"slice": sample, "ray_axis_1_positive_twice_H6": ray,
            "six_axis_H7_T2": {"starts": (x6a, x6b), "relative_targets": len(by_displacement),
                               "positive": pos, "negative": neg,
                               "cwm": (overall.count, int(overall.total), int(overall.dominant))}}


def designs_scan():
    stats = Counter()
    for n in (3, 6):
        for H in range(20):
            for T in range(2*H+2):
                for M in range(1, H+3):
                    programs = d.probes(n, H, T, M)
                    assert len(programs) == d.probe_number(n, H, T, M)
                    assert all(1 <= sum(k for _, _, k in word) <= T for word in programs)
                    assert all(0 <= i < n and s in (-1, 1) and k >= 1
                               for word in programs for i, s, k in word)
                    full = d.full_by_extrema(n, H, M, programs)
                    assert full == (T >= d.first_injective(n, H, M))
                    if full:
                        for i in range(len(programs)):
                            reduced = programs[:i]+programs[i+1:]
                            assert not d.full_by_extrema(n, H, M, reduced)
                            stats["deletions"] += 1
                    stats["models"] += 1
    return stats


def local_costs(n, H, T, M):
    pts, _, letters, nxt = geometry(n, H)
    observed = [read(x, M) for x in pts]
    groups = defaultdict(list)
    for i, key in enumerate(observed):
        groups[key].append(i)
    stats = Counter()
    for key, group in groups.items():
        design = d.local_probes(key, H, T, M)
        assert all(sum(k for _, _, k in word) <= T for word in design)
        if len(group) == 1:
            assert not design
            continue
        masks = {}
        for t in range(1, T+1):
            for word in product(range(2*n), repeat=t):
                traces = []
                for i in group:
                    sequence = []
                    for a in word:
                        i = nxt[i][a]
                        if i == -1:
                            sequence.append(None)
                            break
                        sequence.append(observed[i])
                    traces.append(sequence)
                mask = sum(1 << i for i in range(len(group)-1)
                           if traces[i] != traces[i+1])
                masks.setdefault(mask, t)
                stats["tested_words"] += 1
        dp = {0: 0}
        full = 0
        for mask, t in masks.items():
            full |= mask
            for prior, cost in list(dp.items()):
                goal = prior | mask
                dp[goal] = min(dp.get(goal, cost+t), cost+t)
        assert dp[full] == sum(k for word in design for _, _, k in word)
        assert len(design) == (0 if not full else 1 if full in masks else 2)
        assert sum(1 << (i-1) for i in d.cuts(key, H, M, design)[1:]) == full
        stats["fibers"] += 1
        stats["minimum_%d_words" % len(design)] += 1
    return {"case": [n, H, T, M], "checks": stats}


def main():
    samples = [(3, 3, 1, 1), (3, 3, 2, 1), (3, 2, 2, 1), (3, 2, 4, 1),
               (3, 2, 1, 2), (6, 2, 1, 1), (3, 4, 3, 1), (3, 5, 3, 2)]
    result = {
        "base": BASE,
        "pinned_blobs": {str(path.relative_to(ROOT)): digest for path, digest in PINS.items()},
        "replayed_centered_slice": baseline,
        "signed_paths": signed_paths(),
        "design_test": designs_scan(),
        "refinement": [conditional(n, H) for n, H in ((3, 1), (3, 2), (3, 3), (6, 1), (6, 2))],
        "alphabet_test": relative_scan(),
        "local_cover": [local_costs(*args) for args in
                        ((3, 4, 1, 1), (3, 4, 2, 1), (3, 4, 3, 1), (3, 5, 3, 2), (6, 2, 1, 1))],
        "set_cover": [fixed_experiments(*args) for args in samples],
    }
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
