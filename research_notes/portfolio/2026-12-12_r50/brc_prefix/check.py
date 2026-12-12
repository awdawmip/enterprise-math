"""Regenerate the fixed input, independently check all 800,000 multipliers, rescore."""
import csv
import json
import sys
from math import gcd, isqrt
from pathlib import Path

import prefix as p

RAW = Path(sys.argv[1]) if len(sys.argv) > 1 else p.HERE
TAGS = p.POLICIES
MOD = 4032
SQUARES = {i * i % MOD for i in range(MOD)}
PHASES = ("pre", "prefix", "rest")


def read_csv(name, labels):
    with (RAW / name).open(encoding="utf-8", newline="") as file:
        return [{k: v if k in labels else int(v) for k, v in row.items()}
                for row in csv.DictReader(file)]


def primitive_hits(s):
    """At most one reduced ratio, and its square refinements form an initial segment."""
    a, b, x, y = s["a"], s["b"], s["p"], s["q"]
    assert x > 5_800_000 and s["n"] == x * y and y > x
    assert all(z % i for z in (x, y) for i in range(2, isqrt(z) + 1))
    possible = set()
    for v in range(1, 32):
        u = (v * y + x // 2) // x
        if abs(u * x - v * y) < 66000:
            g = gcd(u, v)
            possible.add((u // g, v // g))
    assert len(possible) <= 1
    if s["arm"] == "ratio":
        assert possible == {(a, b)} and (a * x - b * y) ** 2 <= 36 * a * x
    if not possible:
        return set()
    u, v = possible.pop()
    d = 1 if u * v % 2 else 2
    good = set()
    seen_miss = False
    for h in range(1, isqrt(p.M // (d * d * u * v)) + 1):
        z = d * h
        if (z * (u * x - v * y)) ** 2 < 4 * z * (u * x + v * y) - 4:
            assert not seen_miss
            good.add(z * z * u * v)
        else:
            seen_miss = True
    return good


def reference(s):
    """Direct integer ceiling using isqrt(t-1)+1, no BRC library operations."""
    n = s["n"]
    hits = {}
    filters = set()
    for m in range(1, p.M + 1):
        x = 1 + isqrt(m * n - 1)
        gap = x * x - m * n
        if gap % MOD in SQUARES:
            filters.add(m)
        z = isqrt(gap)
        if z * z == gap:
            assert m in filters
            f = gcd(x - z, n)
            assert f in (s["p"], s["q"])
            hits[m] = f
    assert set(hits) == primitive_hits(s)
    return hits, filters


def verify(rows, samples, plans, batch):
    assert samples == p.draws()
    assert len(samples) == len({s["n"] for s in samples}) == 800
    assert len(rows) == 3200 and batch["timeouts"] == batch["interrupted"] == 0
    assert batch["budgets"] == {tag: b for tag, (_, b) in plans.items()}
    routing, _ = p.calibrate(batch["compiled"], rows, batch["budgets"])
    assert routing == batch["routing"]
    for s in samples:
        i = s["i"]
        hits, filters = reference(s)
        structural = plans["S"][0]
        base = rows[i, "S"]["rank"]
        assert bool(base) == bool(hits)
        for tag, (seq, budget) in plans.items():
            row = rows[i, tag]
            rank = next((k for k, m in enumerate(seq, 1) if m in hits), 0)
            m = seq[rank - 1] if rank else 0
            assert rank == row["rank"] and m == row["m"] and hits.get(m, 0) == row["f"]
            end = rank or len(seq)
            for part, portion in zip(PHASES, (seq[:1], seq[1:min(end, budget)], seq[budget:end])):
                count = sum(m in hits for m in portion)
                assert row[f"{part}_tries"] == len(portion)
                assert row[f"{part}_roots"] == sum(v in filters for v in portion)
                assert row[f"{part}_gcds"] == row[f"{part}_hits"] == count
                for stage in ("eval", "filter", "root", "gcd"):
                    assert row[f"{part}_{stage}_ns"] >= 0
            prefix = set(seq[:budget])
            skipped = 0
            if end > budget:
                skipped = sum(v in prefix for v in structural[:base or len(seq)])
                assert (base or len(seq)) + budget - skipped == end
            assert skipped == row["skipped"] and row["peak"] > 0
            assert all(row[f"{c}{r}"] > 0 for c in "cw" for r in range(p.ROUNDS))


def nearest(values, quantile):
    return sorted(values)[(len(values) * quantile - 1) // 100]


def rounded(total, n):
    return (2 * total + n) // (2 * n)


def summarize(samples, rows, batch):
    """Cost integers with factor 400 keep every setup split exact."""
    costs = {(r["fold"], r["tag"], r["rep"]): r for r in batch["compiled"]}
    assert len(costs) == 32
    aggregate = []
    for fold in p.FOLDS:
        for arm in ("pool", *p.ARMS):
            indices = [s["i"] for s in samples if s["fold"] == fold
                       and (arm == "pool" or s["arm"] == arm)]
            groups = {
                "all": indices,
                "after_first": [i for i in indices if rows[i, "S"]["rank"] != 1],
                "hit": [i for i in indices if rows[i, "S"]["rank"]],
                "after_first_hit": [i for i in indices if rows[i, "S"]["rank"] > 1],
                "miss": [i for i in indices if rows[i, "S"]["rank"] == 0],
            }
            for group, ids in groups.items():
                for tag in TAGS:
                    records = [rows[i, tag] for i in ids]
                    n = len(ids)
                    if n == 0:
                        continue
                    result = dict(fold=fold, arm=arm, group=group, tag=tag, n=n)
                    rank = [r["rank"] for r in records]
                    nprobe = batch["budgets"][tag]
                    result.update(hits=sum(bool(r) for r in rank),
                                  pre=sum(r == 1 for r in rank),
                                  early=sum(0 < r <= nprobe for r in rank),
                                  hit20=sum(0 < r <= 20 for r in rank),
                                  hit98=sum(0 < r <= 98 for r in rank))
                    for col in ("tries", "roots", "gcds", "eval_ns", "filter_ns",
                                "root_ns", "gcd_ns"):
                        result[col] = sum(r[f"{k}_{col}"] for r in records for k in PHASES)
                    result.update(prefix=sum(r["prefix_tries"] for r in records),
                                  rest=sum(r["rest_tries"] for r in records),
                                  skipped=sum(r["skipped"] for r in records))
                    for unit, field in (("cpu", "c"), ("wall", "w")):
                        setup = [costs[fold, tag, j][unit] for j in range(p.ROUNDS)]
                        for j, prep in enumerate(setup):
                            result[f"{unit}{j}_x400"] = n * prep + p.BATCH * sum(
                                r[f"{field}{j}"] for r in records)
                        paid = [sum(setup) + p.BATCH * sum(r[f"{field}{j}"]
                                                            for j in range(p.ROUNDS)) for r in records]
                        scale = p.BATCH * p.ROUNDS
                        result[f"{unit}_sum"] = rounded(sum(paid), scale)
                        result[f"{unit}_mean"] = rounded(sum(paid), n * scale)
                        result[f"{unit}_cold_mean"] = rounded(
                            sum(paid) + n * (p.BATCH - 1) * sum(setup), n * scale)
                        result[f"{unit}_setup"] = rounded(sum(setup), p.ROUNDS)
                        for q in (50, 95, 99):
                            result[f"{unit}_p{q}"] = rounded(nearest(paid, q), scale)
                    run_peak = max(r["peak"] for r in records)
                    mem = batch["memory"][tag]
                    result.update(run_peak=run_peak,
                                  combined_peak=max(mem["peak"], mem["live"] + run_peak))
                    aggregate.append(result)
    return aggregate


def show(agg, batch):
    print("verified", "800 semiprimes", "800000 multipliers", "3200 order traces")
    print("calibration decision", batch["routing"]["chosen"])
    for r in agg:
        if r["group"] == "all":
            print(r["fold"], r["arm"], r["tag"], "counts", r["hits"], r["pre"], r["early"],
                  "tries", r["tries"], "cpu ns", r["cpu_mean"], "p95", r["cpu_p95"],
                  "cold model", r["cpu_cold_mean"])
    for arm in ("pool", *p.ARMS):
        a = {row["tag"]: row for row in agg
             if row["group"] == "all" and row["fold"] == "hold" and row["arm"] == arm}
        for tag in "LKB":
            gains = [100 * (1 - a[tag][f"cpu{j}_x400"] / a["S"][f"cpu{j}_x400"])
                     for j in range(p.ROUNDS)]
            print("hold", arm, tag, "CPU savings %", *(f"{g:.3f}" for g in gains))


def thresholds(runs, build, n, left, right):
    """Integers b>=1 with right*cost(plan)<left*cost(S) at every recorded round."""
    lo, hi = 1, None
    for (S, P), (gs, gp) in zip(runs, build):
        x, y = left * S - right * P, n * (right * gp - left * gs)
        # Need b*x > y. Keep the upper endpoint when x is negative.
        if x > 0:
            lo = max(lo, y // x + 1)
        elif x < 0:
            h = (y + 1) // x
            hi = h if hi is None else min(hi, h)
        elif y >= 0:
            return 0, 0
    if hi is not None and hi < lo:
        return 0, 0
    return lo, (-1 if hi is None else hi)


def tradeoffs(samples, rows, batch):
    out = []
    setup = {(r["fold"], r["tag"], r["rep"]): r["cpu"] for r in batch["compiled"]}
    for fold in p.FOLDS:
        for arm in ("pool", *p.ARMS):
            ids = [s["i"] for s in samples if s["fold"] == fold and
                   (arm == "pool" or s["arm"] == arm)]
            n = len(ids)
            for tag in "LKB":
                budget = batch["budgets"][tag]
                early, late, miss = [], [], []
                for i in ids:
                    r = rows[i, tag]["rank"]
                    if not r:
                        miss.append(i)
                    elif r <= budget:
                        early.append(i)
                    else:
                        late.append(i)
                gain = sum(rows[i, "S"]["rank"] - rows[i, tag]["rank"] for i in early)
                lost = sum(budget - rows[i, tag]["skipped"] for i in late)
                assert all(rows[i, tag]["skipped"] == budget for i in miss)
                assert gain - lost == sum(rows[i, "S"]["rank"] - rows[i, tag]["rank"] for i in ids)
                runs = [(sum(rows[i, "S"][f"c{j}"] for i in ids),
                         sum(rows[i, tag][f"c{j}"] for i in ids)) for j in range(p.ROUNDS)]
                build = [(setup[fold, "S", j], setup[fold, tag, j]) for j in range(p.ROUNDS)]
                lo, hi = thresholds(runs, build, n, 1, 1)
                tlo, thi = thresholds(runs, build, n, 99, 100)
                for count in (1, 2, 10, 50, 100, 200, 400, 1000, 10000):
                    test = all(100 * (b * count + h * n) < 99 * (a * count + g * n)
                               for (a, b), (g, h) in zip(runs, build))
                    assert test == (tlo > 0 and tlo <= count and (thi == -1 or count <= thi))
                row = dict(fold=fold, arm=arm, tag=tag, n=n, early=len(early), late=len(late),
                           miss=len(miss), early_gain=gain, late_loss=lost, net=gain-lost,
                           failed_noninitial_probes=(budget - 1) * (len(late) + len(miss)),
                           run_saving4=sum(a-b for a, b in runs),
                           setup_extra4=sum(h-g for g, h in build),
                           lo=lo, hi=hi, lo99=tlo, hi99=thi)
                out.append(row)
    return out


def show_recovery(aggregate, batch):
    tag = batch["routing"]["chosen"]
    totals = {(r["fold"], r["tag"]): sum(r[f"cpu{j}_x400"] for j in range(p.ROUNDS)) // p.BATCH
              for r in aggregate if r["group"] == "all" and r["arm"] == "pool"}
    overhead = sum(batch["routing_charge"][k] for k in ("ledger_cpu", "choose_cpu"))
    charged = p.ROUNDS * (sum(totals["cal", k] for k in TAGS) + overhead) - totals["cal", "S"]
    saving = totals["hold", "S"] - totals["hold", tag]
    print("calibration extra (4 x ns)", charged, "hold saving (4 x ns)", saving)
    print("batch recovery under repeated held-out costs", charged // saving + 1 if saving > 0 else "none")


def main():
    samples = read_csv("inputs.csv", ("fold", "arm"))
    records = read_csv("records.csv", ("tag",))
    rows = {(r["i"], r["tag"]): r for r in records}
    assert len(rows) == len(records)
    batch = json.loads((RAW / "batch.json").read_text())
    verify(rows, samples, p.sanity(), batch)
    agg = summarize(samples, rows, batch)
    path = RAW / "report.csv"
    if path.exists():
        assert agg == read_csv("report.csv", ("tag", "arm", "fold", "group"))
    else:
        p.save_csv(path, agg)
    breaks = tradeoffs(samples, rows, batch)
    path = RAW / "trade.csv"
    if path.exists():
        assert breaks == read_csv("trade.csv", ("tag", "arm", "fold"))
    else:
        p.save_csv(path, breaks)
    show(agg, batch)
    show_recovery(agg, batch)


if __name__ == "__main__":
    main()
