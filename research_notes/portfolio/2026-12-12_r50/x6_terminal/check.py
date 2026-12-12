"""Recompute terminal-test theorems and examples. Python 3.11+, no network."""
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha1, sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from pathlib import Path
import json
import sys

import fixed
from terminal import Fibre, ceildiv, length, letters, response, vectors

if not __debug__:
    raise RuntimeError("run with assertions enabled")

HERE = Path(__file__).resolve().parent
ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parents[3]
PINS = json.loads((HERE/"inputs.json").read_text())
paths = {}
for item in PINS["groups"]["x6_terminal"]:
    p = ROOT/item["path"]
    raw = p.read_bytes()
    assert len(raw) == item["bytes"] and sha256(raw).hexdigest() == item["sha256"]
    assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest() == item["blob"]
    paths[p.name] = p


def load_source(name):
    spec = spec_from_file_location("reference_"+name, paths[name+".py"])
    module = module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


x6 = load_source("x6_signed")
prefix = load_source("depth")


def raw(x):
    return x6.Spatial6(tuple(x)+(0,)*(6-len(x)))


def read(x, H, M):
    if max(map(abs, x)) > H:
        return None
    if len(x) == 3:
        r, h, hidden = x6.hidden_slice_coordinates(raw(x), (0, 1, 2))
        assert hidden == (0, 0, 0)
    else:
        r, h = raw(x).relative_residual_depth()
    return r, h % M, int(sum(x) > 0)


def trial(x, d, H, M):
    u = raw(x)
    for axis, s in letters(d):
        u = u.step(axis, s)
    z = u.coords[:len(x)]
    assert z == tuple(a+b for a, b in zip(x, d)) and not any(u.coords[len(x):])
    return read(z, H, M)


def reference_pattern(f, d, primitive=False):
    word = []
    for j in range(f.N):
        x = f.raw(j)
        y = tuple(a+b for a, b in zip(x, d))
        bit = 0 if max(map(abs, y)) > f.H else 1+int((sum(y) > 0) != bool(f.kappa))
        word.append(bit)
        if primitive:
            value = trial(x, d, f.H, f.M)
            assert bit == (0 if value is None else 1+int(value[-1] != f.kappa))
    return tuple(word)


def runs(f, d):
    """Pattern of a concrete terminal read, by threshold arithmetic on that test."""
    n = len(f.x)
    y = [a+(1-2*f.kappa)*b for a, b in zip(f.x, d)]
    i = max(0, ceildiv(-f.H-min(y), f.M))
    k = min(f.N, (f.H-max(y))//f.M+1)
    c = max(i, min(k, (-f.kappa-sum(y))//(n*f.M)+1))
    return (i, c, k) if i < k else None


def direct_opt(words, prices, size):
    """Independent DP on partitions and successive subset sizes."""
    all_classes = tuple(range(size))
    start = (all_classes,)
    best = {start: (0, 0)}

    def refine(block, word):
        pieces = defaultdict(list)
        for i in block:
            pieces[word[i]].append(i)
        return tuple(tuple(v) for v in pieces.values())

    for word, cost in zip(words, prices):
        for state, (a, b) in list(best.items()):
            new = tuple(sorted(j for t in state for j in refine(t, word)))
            x, y = best.get(new, (a+1, b+cost))
            best[new] = min(x, a+1), min(y, b+cost)
    tree = {(j,): (0, 0) for j in all_classes}
    for r in range(2, size+1):
        for block in combinations(all_classes, r):
            options = []
            for word, c in zip(words, prices):
                parts = refine(block, word)
                if len(parts) > 1:
                    options.append((1+max(tree[t][0] for t in parts),
                                    c+max(tree[t][1] for t in parts)))
            tree[block] = tuple(map(min, zip(*options)))
    return best[tuple((i,) for i in all_classes)] + tree[all_classes]


def log_ceil(n, b):
    depth, pow_b = 0, 1
    while pow_b < n:
        depth += 1
        pow_b *= b
    return depth


def check_tree(f, tree, domain):
    if isinstance(tree, int):
        assert domain == (tree,)
        return 0
    d, branches = tree
    word = reference_pattern(f, d)
    labels = [word[j] for j in domain]
    runs_of_indices = []
    for j in domain:
        if not runs_of_indices or word[j] != word[runs_of_indices[-1][0]]:
            runs_of_indices.append([])
        runs_of_indices[-1].append(j)
    assert len(set(labels)) == len(branches) == len(runs_of_indices)
    return 1+max(check_tree(f, sub, tuple(block)) for sub, block in zip(branches, runs_of_indices))


def check_long(f, count):
    design = f.long_design()
    assert len(design) == (0 if f.N <= 1 else ceildiv(f.N, 3))
    if design:
        assert len(set(zip(*(reference_pattern(f, d) for d in design)))) == f.N
    assert check_tree(f, f.long_adaptive(), tuple(range(f.N))) == log_ceil(f.N, 3)
    count["long_fibres"] += 1
    for a, b in combinations(range(1, f.N+1), 2):
        d = f.partition(a, b)
        w = reference_pattern(f, d)
        assert len(set(w)) == 2+(b < f.N)
        assert {i for i in range(1, f.N) if w[i-1] != w[i]} == {a, b}-{f.N}
        count["two_or_three_parts"] += 1


def compare_local(f, T, count):
    by_pattern = {}
    direct = {}
    for d in vectors(len(f.x), T):
        w = reference_pattern(f, d)
        pattern = runs(f, d)
        assert w == tuple(response(pattern, j) if pattern else 0 for j in range(f.N))
        by_pattern[pattern] = min(by_pattern.get(pattern, T+1), length(d))
        direct[w] = min(direct.get(w, T+1), length(d))
        count["local_vector_trials"] += 1
    for i, k in combinations(range(f.N+1), 2):
        for c in range(i, k+1):
            pat = (i, c, k)
            d = f.optimal(pat)
            if d is not None:
                assert runs(f, d) == pat
            assert by_pattern.get(pat) == (length(d) if d is not None and length(d) <= T else None)
            count["pattern_minima"] += 1
    for h in range(T+1):
        reps = f.cuts(h)
        bank, metrics = f.exact(h)
        tests = [w for w in direct if direct[w] <= h]
        values = list(zip(*tests))
        assert reps == tuple(j for j in range(f.N) if values[j] not in values[:j])
        words = [tuple(w[j] for j in reps) for w in tests]
        prices = [direct[w] for w in tests]
        expected = direct_opt(words, prices, len(reps))
        assert tuple(i[0] for i in metrics) == expected
        for slot, (target, outcome) in enumerate(metrics):
            if slot < 2:
                traces = [tuple(bank[j][2][i] for j in outcome) for i in range(len(reps))]
                assert len(set(traces)) == len(reps)
                assert sum(length(bank[j][1]) if slot else 1 for j in outcome) == target
            else:
                leaves = []
                worst = 0
                for i in range(len(reps)):
                    branch, paid, path = outcome, 0, []
                    while branch is not None:
                        j, children = branch
                        paid += length(bank[j][1]) if slot == 3 else 1
                        label = bank[j][2][i]
                        path.append(label)
                        branch = children[label]
                    worst = max(worst, paid)
                    leaves.append(tuple(path))
                assert len(set(leaves)) == len(reps) and worst == target
        assert {w for w in words if len(set(w)) > 1} == {v for _, _, v in bank}
        count["exact_local"] += 1
        if all(len(set(w)) <= 2 for w in words):
            probes = f.binary_design(h)
            assert len(probes) == expected[0] and expected[2] == log_ceil(len(reps), 2)
            assert not probes or len(set(zip(*(reference_pattern(f, d) for d in probes)))) == len(reps)
            count["binary_local"] += 1


def small():
    count = Counter()
    seen = set()
    for n, H, T in [(3, 1, 4), (3, 2, 5), (3, 3, 4), (3, 4, 4), (6, 1, 2), (6, 2, 2)]:
        points = list(product(range(-H, H+1), repeat=n))
        tests = list(vectors(n, T))
        for M in range(1, H+2):
            classes = set()
            groups = defaultdict(list)
            for x in points:
                groups[read(x, H, M)].append(x)
            count["initial_points"] += len(points)
            for group in groups.values():
                f = Fibre.from_point(H, M, group[0])
                assert group == [f.raw(j) for j in (
                    reversed(range(f.N)) if f.kappa else range(f.N))]
                count["initial_fibres"] += 1
                if f.N < 2:
                    continue
                ident = (n, H, M, sum(f.x), min(f.x), max(f.x), f.kappa)
                if ident not in seen:
                    seen.add(ident)
                    check_long(f, count)
                    compare_local(f, T, count)
                for h in range(T+1):
                    prior = [prefix.encode(f.raw(j), H, h, M) for j in range(f.N)]
                    assert f.cuts(h) == tuple(j for j in range(f.N) if prior[j] not in prior[:j])
                    count["full_prefix_matches"] += 1
                for i, j in combinations(range(f.N), 2):
                    x, y = f.raw(i), f.raw(j)
                    row = fixed.pair_row(x, y, H, T)
                    hit = False
                    for d in tests:
                        a = trial(x, d, H, M)
                        b = trial(y, d, H, M)
                        assert fixed.separates(row, d) == (a != b)
                        hit |= a != b
                    count["primitive_pair_probes"] += len(tests)
                    if hit:
                        classes.add(row)
            got = {row for row, (x, y) in fixed.rows(n, H, T, M)}
            assert classes == got
            count["pair_rows"] += len(got)
            count["boxes"] += 1
    return count


def extended():
    count = Counter()
    for n in (3, 6):
        for H in range(2, 22):
            for M in sorted({1, 2, H//2, H}):
                for u in (0, M-1):
                    for v in (0, H//2, H, H+1, H+H//2):
                        for flip in (1, -1):
                            x = tuple(flip*(-H+max(v if j == 0 else 0, u)) for j in range(n))
                            if max(map(abs, x)) > H:
                                continue
                            f = Fibre.from_point(H, M, x)
                            check_long(f, count)
                            for t in sorted({1, H//3, H, H+1}):
                                catalogue = list(f.catalogue(t))
                                if not any(len(set(w)) == 3 for _, _, w in catalogue):
                                    probes = f.binary_design(t)
                                    if probes:
                                        profiles = [reference_pattern(f, d) for d in probes]
                                        assert len(set(zip(*profiles))) == len(f.cuts(t))
                                    elif len(f.cuts(t)) > 1:
                                        raise AssertionError
                                    count["binary_designs"] += 1
    return count


def corners(n, T, M, designs):
    """All combinations of low/high slack classes at w=M, including double OUT."""
    m = ceildiv(T, M)
    r = T-(m-1)*M
    slacks = [r+M*j-1 for j in range(m)]
    # If all strengths have this residue, a slack class can be represented
    # by its right endpoint for both the first and the second exit threshold.
    for ds in designs:
        assert all(v == 0 or (abs(v)-r) % M == 0 for d in ds for v in d)
        weights = sorted({0, *(sum(d) for d in ds if sum(d) > 0)})
        assert weights[-1] == T and max(b-a for a, b in zip(weights, weights[1:])) <= n*M
        weights = sorted({0, *(-sum(d) for d in ds if sum(d) < 0)})
        assert weights[-1] == T and max(b-a for a, b in zip(weights, weights[1:])) <= n*M
    # Pack all Cartesian-product cases as bits. A probe must not lose one
    # endpoint at each end of the box simultaneously.
    bins = [(s, T) for s in slacks]+[(T, s) for s in slacks]+[(T, T)]
    size = len(bins)**n
    full = (1 << size)-1
    masks = {}
    for axis in range(n):
        step = len(bins)**axis
        stride = len(bins)*step
        repeated = (full//((1 << stride)-1))*((1 << step)-1)
        for j, (a, b) in enumerate(bins):
            masks[axis, a, b] = repeated << (j*step)
    for ds in designs:
        covered = 0
        for d in ds:
            low_out = high_out = 0
            for i, u in enumerate(d):
                for a, b in bins:
                    if u < -a or u > b+M:
                        low_out |= masks[i, a, b]
                    if u > b or u < -a-M:
                        high_out |= masks[i, a, b]
            covered |= low_out ^ high_out
        assert covered == (1 << (size-1))-1
    return size-1


def brute_schedule(n, m, r, M):
    """Allow all subsets, with no inclusion-maximal pruning."""
    T = (m-1)*M+r

    @lru_cache(None)
    def dp(state):
        if min(state) == m:
            return 0
        options = set()
        active = tuple(i for i, t in enumerate(state) if t < m)
        for width in range(1, len(active)+1):
            for indices in combinations(active, width):
                if sum(state[i]*M+r for i in indices) <= T:
                    options.add(tuple(sorted(a+(i in indices) for i, a in enumerate(state))))
        return 1+min(map(dp, options))

    value = 2*dp((0,)*n)
    dp.cache_clear()
    return value


def large_cases():
    short = []
    total_corners = 0
    for n in (3, 6):
        for T, M in ((1, 1), (2, 1), (3, 2), (4, 3), (5, 4), (6, 5), (3, 1),
                     (5, 2), (7, 3), (8, 3), (11, 5), (13, 5)):
            H = fixed.large_box(n, T, M)
            banks = fixed.short_frontier(n, H, T, M)
            cheap, _ = fixed.economy(n, H, T, M)
            assert len(cheap) == banks[-1][0]
            ds = [q for _, _, q in banks]+[cheap, fixed.grouped(n, T, M)]
            cells = corners(n, T, M, ds)
            total_corners += cells*len(ds)
            short.append(dict(n=n, T=T, M=M, H=H, frontier=[[a, b] for a, b, _ in banks],
                              corner_rows=cells))
    schedules = []
    for n in (3, 6):
        for m in range(1, 22 if n == 3 else 8):
            for r in (1, 2, 3, 4):
                T = (m-1)*4+r
                design, _ = fixed.economy(n, 10**40, T, 4)
                assert len(design) == brute_schedule(n, m, r, 4)
                if n == 3:
                    assert len(design) == len(fixed.three_economy(T, 4))
                schedules.append(len(design))
    farey = ((1, 5), (1, 4), (1, 3), (2, 5), (1, 2),
             (3, 5), (2, 3), (3, 4), (4, 5), (1, 1))
    rows = []
    for m in range(1, 11):
        row = []
        for r, M in farey:
            T = (m-1)*M+r
            d, _ = fixed.economy(6, 10**40, T, M)
            row.append(len(d))
        rows.append(row)
    d, states = fixed.economy(6, 10**40, 40, 2)
    return dict(short=short, total_corners=total_corners,
                unpruned_matches=len(schedules), farey_right_endpoints=farey,
                six_axis_counts=rows, long_six=dict(T=40, M=2, words=len(d),
                letters=sum(map(length, d)), states=states),
                long_three=dict(T=10**40, M=1, words=fixed.three_count(10**40, 1)))


def exact_examples():
    fixed_runs = []
    for args in [(3, 2, 1, 1), (3, 3, 2, 1), (3, 2, 2, 1), (3, 3, 3, 1),
                 (6, 1, 1, 1), (6, 2, 1, 1), (3, 10**40, 2, 1),
                 (3, 8, 3, 1), (3, 10**40, 3, 1)]:
        c, a, b = fixed.exact(*args)
        records = list(fixed.rows(*args))
        for bank in (a, b):
            assert all(any(fixed.separates(key, d) for d in bank) for key, _ in records)
        n, H, T, M = args
        if H >= fixed.large_box(n, T, M):
            front = fixed.short_frontier(*args)
            assert len(a) == front[0][0] and sum(map(length, b)) == front[-1][1]
            assert all(all(any(fixed.separates(key, d) for d in bank)
                           for key, _ in records) for _, _, bank in front)
        fixed_runs.append(dict(args=args, rows=c, fewest=len(a),
                               letters=sum(map(length, b)), fewest_example=a))
    local = []
    for H, x, horizons in [(20, (-20, -20, 11), (4, 6, 11)),
                            (9, (-9,)*3, (6, 8, 11, 15)),
                            (12, (-12, -11, 7), (2, 8, 11))]:
        f = Fibre.from_point(H, 1, x)
        for T in horizons:
            bank, answers = f.exact(T)
            best = [bank[i][1] for i in answers[0][1]]
            words = [reference_pattern(f, d, primitive=True) for d in best]
            assert len(set(zip(*words))) == len(f.cuts(T))
            local.append(dict(H=H, x=x, T=T, classes=len(f.cuts(T)),
                              arity=max(len(set(w)) for _, _, w in bank),
                              optimum=[s for s, _ in answers], minimum_bank=best))
    return dict(local=local, fixed=fixed_runs)


def returning():
    f = Fibre.from_point(2, 1, (-2,)*3)
    pat = reference_pattern(f, (-1, 3, 0), True)
    assert pat == (0, 1, 0)
    # Directly walk two test words having the same endpoint. One leaves first.
    runs = []
    for w in (((0, -1), (0, 1)), ((0, 1), (0, -1))):
        y = raw(f.raw(0))
        hist = []
        for i, v in w:
            y = y.step(i, v)
            hist.append(read(y.coords[:3], f.H, f.M))
        runs.append(hist)
    assert runs[0][0] is None and runs[1][0] is not None and runs[0][-1] == runs[1][-1]
    return dict(pattern=pat, histories=runs)


if __name__ == "__main__":
    report = dict(pins=len(PINS["groups"]["x6_terminal"]), returning=returning(),
                  small=small(), extended=extended(), large=large_cases(),
                  examples=exact_examples())
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
