"""Execute the frozen 48-bit BRC prefix experiment on CPython / Linux."""

import csv
import gc
import hashlib
import json
import os
import platform
import resource
import sys
import tracemalloc
from math import gcd, isqrt
from pathlib import Path
from time import perf_counter_ns as wall, thread_time_ns as cpu

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in (*HERE.parents, Path.cwd()) if (p / "src/enterprise_math").is_dir())
sys.path.insert(0, str(ROOT / "src"))
_t, _w = cpu(), wall()
from enterprise_math import brc_opportunistic_shortcuts as sc
from enterprise_math.brc_square_gap_prefilter import (
    ceiling_completion_cost, passes_square_residue_filter,
)
IMPORT_NS = [cpu() - _t, wall() - _w]
INITIAL_RSS = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss

SEED = "BRC48-20261212-v1"
T = 1 << 47
M = 1000
FOLDS = ("cal", "hold")
ARMS = ("ratio", "ind")
POLICIES = "SLKB"
BATCH = 400
ROUNDS = 4
IDS = {"S": "structural_priority", "L": "learned_cover_prefix", "K": "kernel13_prefix"}
WILLIAMS = ((0, 1, 3, 2), (1, 2, 0, 3), (2, 3, 1, 0), (3, 0, 2, 1))


def digest(key):
    return hashlib.sha256(f"{SEED}/{key}".encode()).digest()


def prime_table():
    sieve = bytearray([1]) * 8193
    for i in range(2, 91):
        if sieve[i]:
            for j in range(i * i, 8193, i):
                sieve[j] = 0
    return [i for i in range(2, 8193) if sieve[i]]


PRIMES = prime_table()


def prime(n):
    assert 2 <= n < 8192 ** 2
    for p in PRIMES:
        if p * p > n:
            return True
        if n % p == 0:
            return False
    return True


class Stream:
    def __init__(self, key):
        self.key = key
        self.index = 0

    def pick(self, lo, hi):
        width = hi - lo + 1
        assert width > 0
        limit = ((1 << 256) // width) * width
        while True:
            v = int.from_bytes(digest(f"{self.key}/{self.index}"), "big")
            self.index += 1
            if v < limit:
                n = lo + v % width
                if prime(n):
                    return n


def interval(a, b):
    return isqrt((6 * T * b - 1) // (5 * a)) + 1, isqrt(8 * T * b // (5 * a))


def draws():
    seen = set()
    samples = []
    for fold in FOLDS:
        for arm in ARMS:
            for a in range(1, 6):
                for b in range(1, a + 1):
                    if gcd(a, b) != 1:
                        continue
                    rng = Stream(f"{fold}/{arm}/{a}/{b}")
                    count = 0
                    while count < 20:
                        p = rng.pick(*interval(a, b))
                        if arm == "ratio":
                            radius = isqrt(36 * a * p)
                            lo = max(p + 1, (a * p - radius + b - 1) // b)
                            q = rng.pick(lo, (a * p + radius) // b)
                        else:
                            q = rng.pick(*interval(b, a))
                        n = p * q
                        if q <= p or n in seen:
                            continue
                        assert n.bit_length() == 48 and p > 5_800_000
                        seen.add(n)
                        samples.append(dict(i=len(samples), fold=fold, arm=arm,
                                            a=a, b=b, p=p, q=q, n=n))
                        count += 1
    assert len(samples) == len(FOLDS) * BATCH
    return samples


def context():
    return sc.ShortcutContext(n_bits=48, max_multiplier=M, expected_transitions=625,
                              states_materialized=False, shadow_tag="BRC48-M1000-B400")


def build(policy):
    """Use the original orders, including specialist setup and deduplication."""
    ctx = context()
    if policy == "S":
        return sc.structural_order(ctx.max_multiplier), 1
    if policy == "L":
        return sc.learned_cover_order(ctx.max_multiplier), len(sc.LEARNED_COVER_PREFIX)
    if policy == "K":
        return sc.kernel13_order(ctx.max_multiplier), 98
    assert policy == "B"
    batches = sc.multiplier_probe_batches(max_multiplier=ctx.max_multiplier,
                                          include_kernel_specialist=True, quantum=4)
    order = sc.flatten_probe_batches(batches)
    budget = sum(len(g) for name, g in batches if name != "structural_fallback")
    return order, budget


def sanity():
    expected = {m for m in range(1, M + 1) if m % 8 in (0, 1, 3, 5, 7)}
    plans = {key: build(key) for key in POLICIES}
    for key, (seq, budget) in plans.items():
        assert seq[0] == 1 and set(seq) == expected and len(seq) == len(expected) == 625
        prefix = set(seq[:budget])
        assert seq[budget:] == tuple(m for m in plans["S"][0] if m not in prefix)
    assert plans["K"][0][:98] == sc.kernel13_prefix(M)
    assert plans["L"][0][:20] == sc.LEARNED_COVER_PREFIX
    return plans


def solve(n, order):
    """The timed query has no argument for the hidden sample labels."""
    if n.bit_length() != 48 or not n & 1:
        raise ValueError("outside the declared regime")
    for m in order:
        x, gap = ceiling_completion_cost(n, m)
        if not passes_square_residue_filter(gap, 4032):
            continue
        z = isqrt(gap)
        if z * z == gap:
            f = gcd(n, x - z)
            if 1 < f < n and n % f == 0:
                return f, m
    return 0, 0


def timed_batch(fold, queries, compiled, records):
    """One timer pair per complete query. Arms and factors are not passed here."""
    assert len(queries) == BATCH
    for rep in range(ROUNDS):
        plans = {}
        for j in WILLIAMS[rep]:
            tag = POLICIES[j]
            a, b = cpu(), wall()
            plan = build(tag)
            build_cpu, build_wall = cpu() - a, wall() - b
            compiled.append(dict(fold=fold, rep=rep, tag=tag,
                                 cpu=build_cpu, wall=build_wall))
            plans[tag] = plan
        for i, n in sorted(queries, key=lambda it: digest(f"order/{rep}/{it[0]}")):
            base = digest(f"shift/{i}")[0] % len(POLICIES)
            for j in WILLIAMS[rep]:
                tag = POLICIES[(j + base) % len(POLICIES)]
                order = plans[tag][0]
                a, b = cpu(), wall()
                answer = solve(n, order)
                run_cpu, run_wall = cpu() - a, wall() - b
                f, m = answer
                key = (i, tag)
                row = records.setdefault(key, dict(i=i, tag=tag, f=f, m=m,
                                                   rank=order.index(m) + 1 if m else 0))
                if row["m"] != m or row["f"] != f:
                    raise ValueError("inconsistent timed repeats")
                row[f"c{rep}"], row[f"w{rep}"] = run_cpu, run_wall


def calibrate(compiled, records, budgets):
    """Use the pooled calibration rows, without p,q or distribution metadata."""
    call_c, call_w = cpu(), wall()
    ctx = context()
    ledger = sc.RegimeShortcutLedger()
    build_cost = {(c["rep"], c["tag"]): c["cpu"] for c in compiled if c["fold"] == "cal"}
    totals = {tag: [] for tag in IDS}
    for rep in range(ROUNDS):
        col = f"c{rep}"
        for tag, name in IDS.items():
            total = build_cost[rep, tag]
            for i in range(BATCH):
                row = records[i, tag]
                chosen = row[col] + build_cost[rep, tag] / BATCH
                base = records[i, "S"][col] + build_cost[rep, "S"] / BATCH
                ledger.record(ctx, name, hit=0 < row["rank"] <= budgets[tag],
                              probe_cost=chosen, saved_cost=base)
                total += row[col]
            totals[tag].append(total)
    written_c, written_w = cpu(), wall()
    plan = sc.adaptive_trial_plan(ctx, ledger, min_attempts=BATCH)
    priority = [s.shortcut_id for s in plan]
    chosen = "S"
    for name in priority:
        tag = next((t for t in ("L", "K") if IDS[t] == name), None)
        if tag and all(100 * alt < 99 * base for alt, base in zip(totals[tag], totals["S"])):
            chosen = tag
            break
    stop_c, stop_w = cpu(), wall()
    timing = dict(ledger_cpu=written_c - call_c, ledger_wall=written_w - call_w,
                  choose_cpu=stop_c - written_c, choose_wall=stop_w - written_w)
    return dict(priority=priority, chosen=chosen, ledger=ledger.to_dict(), totals=totals), timing


def diagnosis(n, row, plans):
    """Separate instrumented pass. This does not enter the primary CPU measure."""
    seq, budget = plans[row["tag"]]
    entries = {k: [0] * 8 for k in ("pre", "prefix", "rest")}
    rank = 0
    for j, m in enumerate(seq, 1):
        part = entries["pre" if j == 1 else "prefix" if j <= budget else "rest"]
        start = cpu()
        x, gap = ceiling_completion_cost(n, m)
        t1 = cpu()
        passes = passes_square_residue_filter(gap, 4032)
        t2 = cpu()
        part[0] += 1
        part[4] += t1 - start
        part[5] += t2 - t1
        if not passes:
            continue
        start = cpu()
        z = isqrt(gap)
        square = z * z == gap
        part[6] += cpu() - start
        part[1] += 1
        if not square:
            continue
        start = cpu()
        f = gcd(n, x - z)
        valid = 1 < f < n and n % f == 0
        part[7] += cpu() - start
        part[2] += 1
        part[3] += int(valid)
        if valid:
            rank = j
            assert row["f"] == f and row["m"] == m
            break
    assert row["rank"] == rank
    for key, nums in entries.items():
        for col, val in zip(("tries", "roots", "gcds", "hits", "eval_ns", "filter_ns",
                             "root_ns", "gcd_ns"), nums):
            row[f"{key}_{col}"] = val
    end = plans["S"][0].index(row["m"]) + 1 if rank else len(seq)
    row["skipped"] = end - entries["rest"][0] if entries["rest"][0] else 0


def memory_run(queries, records, plans):
    """Measure traced Python allocations by replay, separate from both timing passes."""
    setup = {}
    for tag in POLICIES:
        gc.collect()
        tracemalloc.start()
        tracemalloc.reset_peak()
        order, budget = build(tag)
        live, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        assert (order, budget) == plans[tag]
        setup[tag] = dict(live=live, peak=peak)
    for tag in POLICIES:
        order = plans[tag][0]
        gc.collect()
        tracemalloc.start()
        for i, n in queries:
            before = tracemalloc.get_traced_memory()[0]
            tracemalloc.reset_peak()
            result = solve(n, order)
            peak = tracemalloc.get_traced_memory()[1] - before
            row = records[i, tag]
            assert result == (row["f"], row["m"])
            row["peak"] = peak
            del result
        tracemalloc.stop()
    return setup


def save_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def measure(out):
    """Request a new destination so an old measurement is never overwritten."""
    out.mkdir(parents=True, exist_ok=False)
    samples = draws()
    save_csv(out / "inputs.csv", samples)
    plans = sanity()
    compiled, records = [], {}
    budgets = {key: b for key, (_, b) in plans.items()}
    print("inputs", len(samples), "budgets", budgets, flush=True)
    static = dict(python=platform.python_version(), machine=platform.machine(),
                  implementation=platform.python_implementation(), platform=sys.platform,
                  affinity=sorted(os.sched_getaffinity(0)), nice=os.nice(0),
                  import_cpu=IMPORT_NS[0], import_wall=IMPORT_NS[1],
                  rss_after_import_kib=INITIAL_RSS)
    gc.collect()
    gc.disable()
    try:
        for fold in FOLDS:
            queries = [(s["i"], s["n"]) for s in samples if s["fold"] == fold]
            timed_batch(fold, queries, compiled, records)
            if fold == "cal":
                routing, charges = calibrate(compiled, records, budgets)
            print("timing complete", fold, flush=True)
    finally:
        gc.enable()
    queries = [(s["i"], s["n"]) for s in samples]
    for i, n in queries:
        for tag in POLICIES:
            diagnosis(n, records[i, tag], plans)
    print("diagnostics complete", flush=True)
    memory = memory_run(queries, records, plans)
    print("memory complete", flush=True)
    static["rss_end_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    batch = dict(environment=static, budgets=budgets, compiled=compiled, routing=routing,
                 routing_charge=charges, memory=memory, timeouts=0, interrupted=0)
    (out / "batch.json").write_text(json.dumps(batch, indent=2, sort_keys=True) + "\n")
    save_csv(out / "records.csv", [records[i, tag] for i, _ in queries for tag in POLICIES])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("pass a new destination directory")
    measure(Path(sys.argv[1]))
