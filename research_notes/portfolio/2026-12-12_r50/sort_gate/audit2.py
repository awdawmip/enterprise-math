"""Finite seed minimax audit, supplemental paired full-sort summaries."""
from collections import defaultdict
from csv import writer
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
from statistics import median
import itertools
import json
import sys

from audit import METHODS, SIZES, BANKS, REPS, MASK, read, get_rows, key, fmt

ALL=(*METHODS, "mix64","prime64")
FAMILIES=("rare_fixed","rare_scaled","rare_wide","three_clean","pilot5","seed_aware",
          "prime_aware","extremal5","uniform")
ROUTES={"old":"three","trim":"trim4","mix":"mix64","prime":"prime64"}
K=1<<64
HERE=Path(__file__).resolve().parent


def arith():
    rows=[]
    for n in SIZES:
        v=n//64-16
        p=max(x for x in range(64,v+1) if all(x%q for q in range(2,isqrt(x)+1)))
        period=p**5
        lower=(K-1)//(v**5)+1
        upper=(K-1)//period+1
        d=v-p
        assert d<K%period and d<p
        assert (upper-1)*period+d<K<=upper*period+d
        assert (upper==lower)==(n>=262144)
        rows.append(dict(n=n,v=v,p=p,lower=lower,achieved=upper,ratio=fmt(F(upper,lower),10),
                         residue=K%period,witness_rank=d,period=period,
                         marginal_count_upper=(K+p-1)//p,
                         marginal_count_lower=(K//(p*p))*(p//2)))
    assert [v["p"] for v in rows]==[239,997,4079,16363]
    # All 2^9 seeds in the analogous p=5, degree 2 construction.
    p=5
    extra=[]
    for v in (5,6,7,8,9):
        paths=[]
        for s in range(512):
            a,b,c=(s//(p**i)%p for i in range(3))
            y=[(a+b*j+c*j*j)%p for j in range(5)]
            path=[x+p if x<v-p and b&1 else x for x in y]
            paths.append(path)
        assert all({row[j] for row in paths}==set(range(v)) for j in range(5))
        worst=0
        for coords in itertools.combinations(range(5),3):
            hist=defaultdict(int)
            for row in paths:
                hist[tuple(row[j] for j in coords)]+=1
            worst=max(worst,max(hist.values()))
        assert worst==5
        extra.append([v,worst])
    return dict(rows=rows,small_full_enumeration=extra)


def middle(a):
    s=sorted(a)
    return F(s[(len(s)-1)//2]+s[len(s)//2],2)


def values(data):
    cells={(f,n,b) for f in FAMILIES for n in SIZES for b in range(BANKS)}
    d,raw,order,obs={},defaultdict(list),defaultdict(set),set()
    for row in get_rows(data/"diagnostics.csv"):
        k=key(row)
        f,n,b=k
        i=FAMILIES.index(f)
        assert k not in d
        seed=0x1683d950c241eeb3 ^ (i<<40) ^ n ^ ((0x9e3779b97f4a7c15*(b+1))&MASK)
        probe=0x843c2a74e68c153f ^ (i<<32) ^ (b<<23) ^ n
        assert seed==row["input_seed"] and probe==row["probe_seed"]
        assert all(row[j] in (0,1) for j in ROUTES)
        assert row["old"]<=row["trim"] and row["reads_prime"] in (32,64)
        assert 0 <= row["scan"] <= n and 0<=row["slots"]<=n//2
        if i==4: assert not row["trim"]
        if i==5: assert row["trim"]
        if i==6: assert row["prime"]
        if i==7:
            p=(239,997,4079,16363)[SIZES.index(n)]
            assert row["prime"]==int(probe%(p**5)!=n//64-16-p)
        d[k]=row
    assert set(d)==cells
    for row in get_rows(data/"raw.csv"):
        k=key(row)
        r,m=row["rep"],row["method"]
        assert row["checked"]==1 and 0<=r<REPS and k in cells and m in ALL
        assert (k,r,m) not in obs
        obs.add((k,r,m))
        order[k,r].add(row["order"])
        for clk in ("wall","cpu"):
            t=row[clk+"_ns"]
            assert t>0
            raw[k,clk,m].append(t)
    assert len(obs)==len(cells)*REPS*len(ALL)
    assert all(s==set(range(len(ALL))) for s in order.values())
    assert all(len(v)==REPS for v in raw.values())
    return d,{k:median(v) for k,v in raw.items()}


def check(data,out):
    diag,times=values(data)
    out.mkdir(parents=True,exist_ok=True)
    with (out/"curves.csv").open("w",newline="") as fp:
        w=writer(fp,lineterminator="\n")
        w.writerow(["family","n","clock","method","median_ns","ns_per_key","over_smaller",
                    "min_of_medians","max_of_medians"])
        for f in FAMILIES:
            for clk in ("cpu","wall"):
                for method in ALL:
                    prev=None
                    for n in SIZES:
                        t=[times[(f,n,b),clk,method] for b in range(BANKS)]
                        m=median(t)
                        w.writerow([f,n,clk,method,m,fmt(F(m,n)),fmt(F(m,prev)) if prev else "",
                                    min(t),max(t)])
                        prev=m
    records={}
    with (out/"routes.csv").open("w",newline="") as fp:
        w=writer(fp,lineterminator="\n")
        w.writerow(["family","n","clock","method","on","wrong","median_regret_ns",
                    "median_net_tax_ns","median_hot_ns","wins_vs_trim","trim_over_method",
                    "wins_vs_best8","best8_over_method"])
        for f in FAMILIES:
            records[f]={}
            for clk in ("cpu","wall"):
                records[f][clk]={}
                for route,method in ROUTES.items():
                    for n in (*SIZES,0):
                        rows=[]
                        for k,d in sorted(diag.items()):
                            if k[0]!=f or n and n!=k[1]:
                                continue
                            a={m:times[k,clk,m] for m in ALL}
                            chosen=a["child_radix" if d[route] else "offset_radix"]
                            pair=min(a["child_radix"],a["offset_radix"])
                            best=min(a[m] for m in ALL[:8])
                            rows.append([d[route],int(chosen>pair),chosen-pair,
                                          a[method]-chosen,d.get("hot_"+route+"_ns",0),
                                          int(a[method]<a["trim4"]),F(a["trim4"],a[method]),
                                          int(a[method]<best),F(best,a[method])])
                        columns=list(zip(*rows))
                        rec=[sum(a) if j in (0,1,5,7) else fmt(middle(a))
                             for j,a in enumerate(columns)]
                        if route=="old":
                            rec[4]=""
                        if n:
                            w.writerow([f,n,clk,method,*rec])
                        else:
                            records[f][clk][method]=dict(zip(
                                ("on","wrong","regret_ns","net_tax_ns","hot_ns","wins_vs_trim",
                                 "trim_over_method","wins_best8","best8_over_method"),rec))
            selected=[d for k,d in diag.items() if k[0]==f]
            records[f]["model_count"]=sum(d["model"] for d in selected)
            records[f]["failed_scan"]=sum(d["scan"]>0 and d["actual_misses"]>d["n"]//2
                                          for d in selected)
    result=dict(inputs=len(diag),complete_timed_outputs=len(times)*REPS//2,
                arithmetic=arith(),summary=records,
                sha256={f:sha256((data/f).read_bytes()).hexdigest()
                        for f in ["raw.csv","diagnostics.csv"]})
    (out/"checks.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")


if __name__=="__main__":
    if len(sys.argv) not in (2,3) or not __debug__:
        raise SystemExit("Run python3 -B audit2.py OUTPUT [DATA]")
    check(Path(sys.argv[2]) if len(sys.argv)>2 else HERE/"second",Path(sys.argv[1]))
