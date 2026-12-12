"""Regenerate deterministic mathematics and all paired summaries from raw rows."""
from collections import Counter, defaultdict
from csv import DictReader, writer
from decimal import Decimal, localcontext
from fractions import Fraction as F
from hashlib import sha256
import json
from math import comb
from pathlib import Path
from statistics import median
import sys


METHODS = ("full_brc","child_radix","offset_radix","pdqsort","std_sort","range_or_radix",
           "flat_frequency","probe5","three","trim4")
FAMILIES = ("rare_fixed","rare_scaled","rare_wide","three_clean","narrow","uniform",
            "pilot4","pilot5","masked","seed_aware")
SIZES = (16384,65536,262144,1048576)
BANKS, REPS = 5, 3
MASK = (1<<64)-1
HERE = Path(__file__).resolve().parent


def fmt(x, places=5):
    t = F(x)
    with localcontext() as ctx:
        ctx.prec = 34
        return format(Decimal(t.numerator)/Decimal(t.denominator), f".{places}f")


def exact_probability(m,r):
    # Number of assignments to m labeled observations with each population >r.
    dp = [1]+[0]*m
    for weight in (11,10,10,1):
        old = dp
        dp = [sum(comb(j,k)*weight**k*old[j-k] for k in range(r+1,j+1))
              for j in range(m+1)]
    return 1-F(dp[m],32**m)


def probabilities():
    p = {}
    for r in range(6):
        a,b = (exact_probability(m,r) for m in (32,64))
        assert 0 <= b <= a <= 1
        p[r] = dict(pilot=str(a), final=str(b), expected_reads=str(32+32*a),
                    pilot_decimal=fmt(a,10), final_decimal=fmt(b,10), reads_decimal=fmt(32+32*a))
    return p


def get_rows(path):
    with path.open(newline="") as f:
        for row in DictReader(f):
            yield {k:v if k in ("family","method") else int(v) for k,v in row.items()}


def key(row):
    return row["family"],row["n"],row["bank"]


def tags(f,n,b):
    c = {7:6,9:8}.get(f,f)
    inp = 0x754d381d69f28cb1 ^ (c<<40) ^ n ^ ((0xd1b54a32d192ed03*(b+1))&MASK)
    token = 0xc02a134962ddfb9d ^ (c<<32) ^ (b<<23) ^ n
    return inp, token


def read(data):
    expected = {(f,n,b) for f in FAMILIES for n in SIZES for b in range(BANKS)}
    diagnostic, times, orders = {},defaultdict(list),defaultdict(set)
    seen = set()
    for d in get_rows(data/"diagnostics.csv"):
        addr = f,n,b = key(d)
        assert addr not in diagnostic
        assert (d["input_seed"],d["probe_seed"])==tags(FAMILIES.index(f),n,b)
        assert 0 <= d["old"] <= d["trim"] <= 1
        assert d["reads_old"] in (32,64) and d["reads_trim"] in (32,64)
        assert d["reads_old"] <= d["reads_trim"]
        assert d["dp_calls"] in (0,1,2)
        assert 0 <= d["slots"] <= n//2 and d["scan"] <= n
        if f in ("pilot4","pilot5","seed_aware"):
            assert d["old"]==0 and d["trim"]==int(f!="pilot5")
        if f in ("three_clean","narrow"):
            assert d["old"]==d["trim"]==1
        diagnostic[addr] = d
    assert set(diagnostic)==expected
    for row in get_rows(data/"raw.csv"):
        addr = key(row)
        rep,method = row["rep"],row["method"]
        assert addr in expected and 0 <= rep < REPS and method in METHODS
        obs = addr,rep,method
        assert obs not in seen and row["checked"]==1
        seen.add(obs)
        orders[addr,rep].add(row["order"])
        for clock in ("cpu","wall"):
            nsec = row[clock+"_ns"]
            assert nsec > 0
            times[addr,method,clock].append(nsec)
    assert len(seen)==len(expected)*REPS*len(METHODS)
    assert all(order==set(range(len(METHODS))) for order in orders.values())
    assert all(len(v)==REPS for v in times.values())
    return diagnostic,{k:median(v) for k,v in times.items()}


def one(d, times, addr,clock):
    t = {m:times[addr,m,clock] for m in METHODS}
    r = {"paired_three_over_trim":F(t["three"],t["trim4"]),
         "trim_beats_three":int(t["trim4"]<t["three"]),
         "best8_over_trim":F(min(t[m] for m in METHODS[:8]), t["trim4"]),
         "beats_all8":int(min(t[m] for m in METHODS[:8])>t["trim4"]),
         "best_pair":min(t["child_radix"],t["offset_radix"]),
         "best8":min(t[m] for m in METHODS[:8]),
         "wall_cpu":F(times[addr,"trim4","wall"],times[addr,"trim4","cpu"])}
    for g,tag in [("old","three"),("trim","trim4")]:
        cost = t["child_radix" if d[g] else "offset_radix"]
        r[g+"_regret_ns"]=cost-r["best_pair"]
        r[g+"_wrong"]=int(cost>r["best_pair"])
        r[g+"_net_tax_ns"]=t[tag]-cost
    return r


def summaries(data,out):
    diag,times = read(data)
    out.mkdir(parents=True,exist_ok=True)
    with (out/"curves.csv").open("w",newline="") as fp:
        wr=writer(fp,lineterminator="\n")
        wr.writerow(["family","n","clock","method","median_ns","ns_per_key","over_smaller",
                     "min_of_medians","max_of_medians"])
        for f in FAMILIES:
            for clk in ("cpu","wall"):
                for m in METHODS:
                    last=None
                    for n in SIZES:
                        a=[times[(f,n,b),m,clk] for b in range(BANKS)]
                        t=median(a)
                        wr.writerow([f,n,clk,m,t,fmt(F(t,n)),fmt(F(t,last)) if last else "",min(a),max(a)])
                        last=t
    grouped = {}
    counts = ["old","trim","dp_calls","model"]
    typical = ["actual_misses","scan","slots","reads_old","reads_trim","hot_three_ns","hot_trim_ns"]
    sums = ["trim_beats_three","beats_all8","old_wrong","trim_wrong"]
    cols = ["paired_three_over_trim","best8_over_trim","best_pair","best8",
            "old_regret_ns","trim_regret_ns","old_net_tax_ns","trim_net_tax_ns","wall_cpu"]
    with (out/"routes.csv").open("w",newline="") as fp:
        wr=writer(fp,lineterminator="\n")
        wr.writerow(["family","n","clock"]+counts+typical+sums+cols)
        for f in FAMILIES:
            for n in SIZES:
                addresses = [(f,n,b) for b in range(BANKS)]
                for clk in ("cpu","wall"):
                    cost = [one(diag[a],times,a,clk) for a in addresses]
                    prefix = [sum(diag[a][j] for a in addresses) for j in counts]
                    typical_values = [median(diag[a][j] for a in addresses) for j in typical]
                    total=[sum(c[j] for c in cost) for j in sums]
                    row = [median(c[j] for c in cost) for j in cols]
                    wr.writerow([f,n,clk]+prefix+typical_values+total+
                                [fmt(x) if isinstance(x,F) else x for x in row])
                    grouped[f,n,clk] = cost
    result = {}
    for f in FAMILIES:
        items = [diag[(f,n,b)] for n in SIZES for b in range(BANKS)]
        d = {j:sum(i[j] for i in items) for j in counts}
        d["fallback_after_scan"]=sum(i["scan"]>0 and i["actual_misses"]>i["n"]//2 for i in items)
        for clk in ("cpu","wall"):
            x = [c for n in SIZES for c in grouped[f,n,clk]]
            by_clock = {j:sum(c[j] for c in x) for j in sums}
            for j in cols:
                a = [c[j] for c in x]
                by_clock[j]=fmt((sorted(a)[9]+sorted(a)[10])*F(1,2))
            d[clk]=by_clock
        result[f]=d
    report=dict(inputs=len(diag), complete_timed_outputs=len(times)*REPS//2,
                support_probability=probabilities(), summary=result,
                sha256={f:sha256((data/f).read_bytes()).hexdigest()
                        for f in ["raw.csv","diagnostics.csv"]})
    (out/"checks.json").write_text(json.dumps(report,sort_keys=True,indent=2)+"\n")


if __name__=="__main__":
    if len(sys.argv) not in (2,3) or not __debug__:
        raise SystemExit("Run python3 -B audit.py OUTPUT [DATA]")
    summaries(Path(sys.argv[2]) if len(sys.argv)>2 else HERE,Path(sys.argv[1]))
