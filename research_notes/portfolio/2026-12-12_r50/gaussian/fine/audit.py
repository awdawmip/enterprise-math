"""Read-only checks of fine line scans, extremal witnesses and the second filter."""
import argparse
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import verify as old

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
Q, T = old.Q, old.T
assert Q == 3556995 and 9**2 % 41 == 40
LIMIT = 200000


def digest(b):
    return sha256(b).hexdigest()


def table(data):
    return [tuple(map(int, line.split(b","))) for line in data.splitlines()]


def distance(points):
    # Extreme endpoints on each occupied column suffice by convexity in y.
    ends = {}
    for x, y in points:
        a, b = ends.get(x, (y, y))
        ends[x] = (min(a, y), max(b, y))
    return max((x-t)**2 + max((b-u)**2, (a-v)**2)
               for x, (a, b) in ends.items() for t, (u, v) in ends.items())


def pieces(points):
    todo = set(points)
    while todo:
        q = [todo.pop()]
        for x, y in q:
            for a, b in old.STEPS:
                w = (x+a, y+b)
                if w in todo:
                    todo.remove(w)
                    q.append(w)
        yield q


def witnesses():
    stages = table((HERE / "stages.csv").read_bytes())
    refine = table((HERE / "refine.csv").read_bytes())
    assert len(stages) == 16 and len(refine) == 5
    assert all(row[0] == 1024*i and len(row) == 17 for i, row in enumerate(stages, 1))
    end = stages[-1]
    assert end[:7] == (16384, 183932, 1001656743, 43377, 234630322, 12060, 314737)
    assert end[13:] == (43372, 6489, 5, 4127)
    raw = old.walk(end[7:9], old.STEPS, old.is_open)
    (x, y), (a, b) = end[9:11], end[11:13]
    assert (x, y) in raw and (a, b) in raw
    assert (x-a)**2 + (y-b)**2 == distance(raw) == end[6]
    max_size = old.walk((581832, 581777), old.STEPS, old.is_open)
    assert len(max_size) == 12060
    results = []
    for u, v, k, n, x, y in refine:
        assert 0 <= k < 41
        parent = old.walk((u, v), old.STEPS, old.is_open)
        keep = {p for p in parent if (p[0]+9*p[1]) % 41 != k}
        child = next(c for c in pieces(keep) if (x, y) in c)
        assert len(child) == n and (n > 4813 or distance(child) >= LIMIT)
        max_n = max_d = 0
        for l in range(41):
            for part in pieces(p for p in child if (p[0]-9*p[1]) % 41 != l):
                max_n = max(max_n, len(part))
                if len(part) >= 318:
                    max_d = max(max_d, distance(part))
        assert max_n <= 4813 and max_d < LIMIT
        results.append(dict(start=[u,v], removed=k, before=len(parent), after=n,
                            second_max_size=max_n, second_max_d2_at_least_318=max_d))
    assert max(r["second_max_size"] for r in results) == end[16]
    return results


def run_bytes(command):
    return subprocess.check_output(command, cwd=HERE)


def sieve():
    with tempfile.TemporaryDirectory() as folder:
        binary = Path(folder) / "sieve"
        subprocess.run(["c++", "-std=c++17", "-O3", HERE.parent / "sieve.cpp",
                        "-o", binary], check=True)
        row = dict(item.split("=") for item in run_bytes([binary, "108", "37"]).decode().split())
    assert len(old.generators(37)) == 11
    assert set(old.PRIMES) == {3, 5, 13, 17, 29, 37}
    assert {a*a + b*b for a,b in old.generators(37)} == {5, 9, 13, 17, 29, 37}
    assert (row["side"],row["bound"],row["ideals"],row["survivors"]) == ("108","37","11","4813")
    return {k:int(v) for k,v in row.items()}


def names(j):
    return "a" if j == 0 else f"{j:02d}"


def scans(folder):
    stages = table((HERE / "stages.csv").read_bytes())
    rows, groups = [], []
    cnt = volume = heavy = wide = 0
    for j, stage in enumerate(stages):
        name = names(j)
        summary = (folder / f"{name}.csv").read_bytes()
        picks = (folder / f"{name}.pick").read_bytes()
        if not j:
            assert summary == (HERE.parent / "lines.csv").read_bytes()
        start = len(rows)
        for line in summary.splitlines():
            items = line.split(b",")
            assert len(items) == 10 and len(items[-1]) == 16 and int(items[-1],16) >= 0
            r = tuple(map(int, items[:-1]))
            assert r[0] == len(rows) and 0 < r[2] <= r[3] and 0 < r[4] <= 2**21
            assert 0 <= r[5] <= T and 0 <= r[7] <= T and 0 <= r[8] <= 1054
            rows.append(r)
        assert len(rows) == stage[0]+1
        selected = table(picks)
        prev = (-1,-1)
        for i, x, y, size, w, h in selected:
            assert start <= i < len(rows) and x == rows[i][1] and 0 <= y <= T
            assert prev < (i,y) and 0 < size <= rows[i][4] and 0 <= min(w,h) <= max(w,h) <= rows[i][6]
            prev = (i,y)
            assert size > 4813 or w*w+h*h >= LIMIT
            heavy += size > 4813
            wide += w*w+h*h >= LIMIT
            cnt += 1
            volume += size
        assert (cnt, volume) == stage[1:3]
        groups.append(dict(name=name, first=start, past_last=len(rows), selected=len(selected),
                           lines_sha256=digest(summary), picks_sha256=digest(picks)))
    m = 16384
    assert sorted(r[1] for r in rows) == [j*Q//(2*m) for j in range(m+1)]
    pos = sorted({s*r[1] % Q for r in rows for s in (-1,1)})
    assert len(pos) == 32769 and pos[0] == 0
    gap = max(b-a for a,b in zip(pos, pos[1:]+[Q]))
    assert gap == 109
    assert max(r[4] for r in rows) == 12060
    assert max(r[6] for r in rows) == 561
    assert rows[680][1] == 581832 and rows[680][5] == 581777 and rows[680][4] == 12060
    assert cnt == 183932 and volume == 1001656743 and heavy == 183901 and wide == 2452
    return dict(groups=groups, lines=len(rows), residues=len(pos), gap=gap,
                largest_away=max(r[8] for r in rows), components=sum(r[2] for r in rows),
                visits=sum(r[3] for r in rows), large=heavy, wide=wide, selected=cnt,
                selected_volume=volume)


def quick():
    exceptional = old.exceptional(41)
    assert exceptional["additional_exceptionals_outside_root"] == 0
    assert exceptional["max_norm"] == 2053 and exceptional["size"] == 720
    best = max(i*i+isqrt(LIMIT-1-i*i)**2 for i in range(isqrt(LIMIT-1)+1))
    assert best == 199994 and best*2 >= 4*2053
    return dict(refined=witnesses(), sieve=sieve(), exceptional=exceptional,
                prime_size_bound=4813, prime_squared_diameter_bound=2*best,
                exact_presieve_size=12060, exact_presieve_squared_diameter=2*314737,
                diagnostic_hashes={f:digest((HERE/f).read_bytes()) for f in (
                    "stages.csv", "refine.csv", "filter.cpp", "plane.hpp", "emit.py",
                    "../lines.cpp", "../sieve.cpp", "../verify.py")},
                generated_stream_source_sha256=digest(run_bytes([sys.executable, "-B", "emit.py"])))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", type=Path, help="the sixteen scan pairs")
    parser.add_argument("--emit", action="store_true", help="print the recomputed report")
    args = parser.parse_args()
    report = {"witnesses": quick()}
    if args.folder:
        report["scan"] = scans(args.folder)
    if args.emit:
        print(json.dumps(report, indent=2, sort_keys=True))
        return
    saved = json.loads((HERE / "report.json").read_bytes())
    for key, value in report.items():
        if saved[key] != value:
            raise ValueError(f"{key} mismatch")
    print("PASS:", ", ".join(report), "only. Full replay also needs both compiled passes.")


if __name__ == "__main__":
    main()
