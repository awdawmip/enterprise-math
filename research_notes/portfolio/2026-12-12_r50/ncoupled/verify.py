"""Exact finite tests of the RR133 scheduler statements. No oracle or factor input."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from hashlib import sha1, sha256
from itertools import product
import json
from pathlib import Path


if not __debug__:
    raise RuntimeError("assertions required")

HERE = Path(__file__).resolve().parent
PREFIX = "research_notes/portfolio/2026-12-12_r50/ncoupled/"
FILES = ("README.md", "sources.md", "verify.py", "results.json")
WIDTH = 4
# n,t in 0..3; geometric overflow is a distinct finite outcome.
W = (8, 4, 2, 1, 1)
assert sum(W) == 16
EVENTS = (None,) + tuple(product(range(WIDTH), (0, 1)))
PURE = tuple(product((0, 8), repeat=WIDTH))
DIRECT_DEN = 16 * 8 * 8  # time, action, last three chance bits


def direct(event, action):
    """Retain every action, time and 3-bit word. action means Pr(a=1)=action/8."""
    mass = paired = binary = paths = 0
    for t, tw in enumerate(W):
        hit = event is not None and event[0] == t
        for a, aw in ((0, 8 - action), (1, action)):
            for r in range(8):
                w = tw * aw
                paths += int(w > 0)
                mass += w
                threshold = 4 if not hit else 4 + 4 * a - (1 + 2 * event[1])
                assert threshold in (1, 3, 4, 5, 7)
                paired += w * int(r < threshold)
                binary += w * int(r < 4 and (not hit or a == event[1]))
    assert mass == DIRECT_DEN and paths == (80 if 0 < action < 8 else 40)
    if event is None:
        assert paired == binary == DIRECT_DEN // 2
    else:
        t, b = event
        target = 2 + 4 * b
        # p(z=1)=1/2+w_t*(x-r)/2. Binary loss is w_t*wrong/2.
        assert paired == DIRECT_DEN // 2 + W[t] * (action - target) * 4
        wrong = 8 - action if b else action
        assert binary == DIRECT_DEN // 2 - W[t] * wrong * 4
    return paired, binary


def rank(rows):
    """Fraction-free elimination. Signs and zero pivots tested as integers."""
    pivots = {}
    for row in rows:
        v = list(row)
        for j in range(len(v)):
            x = v[j]
            if not x:
                continue
            if j not in pivots:
                pivots[j] = v
                break
            p = pivots[j]
            v = [a * p[j] - x * b for a, b in zip(v, p)]
    return len(pivots)


def solve(a, b):
    m = [[Fraction(z) for z in row] + [Fraction(rhs)] for row, rhs in zip(a, b)]
    n = len(m)
    assert all(len(row) == n + 1 for row in m)
    for k in range(n):
        j = next(i for i in range(k, n) if m[i][k])
        m[k], m[j] = m[j], m[k]
        pivot = m[k][k]
        m[k] = [v / pivot for v in m[k]]
        for i in range(n):
            if i != k and m[i][k]:
                m[i] = [v - m[i][k] * w for v, w in zip(m[i], m[k])]
    return tuple(row[-1] for row in m)


def witness(table, schedule, action):
    # A non-overflow output is the pair (n,z), represented by I_(2*n+z+1).
    # The overflow output is I_9 in this finite model.
    v = []
    for i, event in enumerate(schedule):
        good = table[event, action[i]][0]
        v += [W[i] * (DIRECT_DEN - good), W[i] * good]
    v.append(W[-1] * DIRECT_DEN)
    assert min(v) > 0 and sum(v) == 16 * DIRECT_DEN
    return tuple(v)


def finite_families():
    table = {(e, x): direct(e, x) for e in EVENTS for x in range(9)}
    dims = Counter()
    binary_optima = Counter()
    mixture_tests = 0
    last = WIDTH
    for schedule in product(EVENTS, repeat=WIDTH):
        active = [i for i, e in enumerate(schedule) if e is not None]
        k = len(active)
        columns = [witness(table, schedule, x) for x in PURE]
        observed_rank = rank(tuple(a - b for a, b in zip(v, columns[0]))
                             for v in columns[1:])
        assert observed_rank == k
        dims[k] += 1
        # The binary overflow response is fair, independent of the action.
        vals = [W[last] * (DIRECT_DEN // 2) +
                sum(W[i] * table[e, x[i]][1] for i, e in enumerate(schedule))
                for x in PURE]
        assert max(vals) == 8 * DIRECT_DEN
        multiplicity = vals.count(max(vals))
        assert multiplicity == (1 << (WIDTH - k))
        binary_optima[multiplicity] += 1
        # Full-support endpoints (rational action probabilities 1/8 to 7/8).
        base = [4 if not e else 1 + 6 * e[1] for e in schedule]
        policies = [base]
        for i in active:
            copy = base.copy()
            copy[i] = 8 - copy[i]
            policies.append(copy)
        simplex = [witness(table, schedule, x) for x in policies]
        target_policy = [4 if not e else 2 + 4 * e[1] for e in schedule]
        target = witness(table, schedule, target_policy)
        assert all(target[2 * i] == target[2 * i + 1] == W[i] * (DIRECT_DEN // 2)
                   for i in range(WIDTH))
        # Independent projected linear solve, then check every coordinate.
        yi = [2 * i + 1 for i in active]
        weights = solve([[1] * (k + 1)] + [[v[j] for v in simplex] for j in yi],
                        [1] + [target[j] for j in yi])
        assert min(weights) > 0
        assert weights == (1 - Fraction(k, 6),) + (Fraction(1, 6),) * k
        assert all(sum(w * v[j] for w, v in zip(weights, simplex)) == z
                   for j, z in enumerate(target))
        mixture_tests += len(target)
    assert sum(dims.values()) == 9 ** WIDTH
    return dict(schedule_count=sum(dims.values()), local_law_tables=len(table),
                chance_action_time_words_per_table=80, dimension_histogram=dims,
                binary_optimum_multiplicity=binary_optima,
                pure_policies_per_schedule=len(PURE),
                reconstructed_marginal_coordinates=mixture_tests)


def obstruction():
    # Triggering at j turns a previously fair binary trial into certain zero.
    # The partial zero mass first strictly exceeds 1/2 at horizon j+1.
    starts = []
    for j in range(65):
        zero = Fraction(0)
        for d in range(j + 2):
            p = Fraction(1, 1 << (d + 1))
            zero += p if d == j else p / 2
            if zero > Fraction(1, 2):
                starts.append(d)
                break
        assert starts[-1] == j + 1
    return dict(first_trigger_times=[0, 64], certificates=len(starts),
                first_excess_delay=1)


def manifest():
    rows = []
    for name in FILES:
        data = (HERE / name).read_bytes()
        obj = b"blob " + str(len(data)).encode("ascii") + b"\0" + data
        rows.append(dict(path=PREFIX + name, git_blob_sha1="sha1:" + sha1(obj).hexdigest(),
                         sha256="sha256:" + sha256(data).hexdigest()))
    return dict(scope="portable_author_output_manifest_only", output_manifest=rows)


def encoded(x):
    return json.dumps(x, sort_keys=True, indent=2) + "\n"


def main():
    parser = ArgumentParser()
    p = parser.add_mutually_exclusive_group()
    p.add_argument("--manifest", action="store_true")
    p.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = encoded(dict(finite_models=finite_families(), finite_excess=obstruction()))
    if args.manifest or args.check:
        assert (HERE / "results.json").read_bytes() == result.encode()
        rows = encoded(manifest())
        if args.check:
            assert (HERE / "output_manifest.json").read_bytes() == rows.encode()
            print("OK")
        else:
            print(rows, end="")
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
