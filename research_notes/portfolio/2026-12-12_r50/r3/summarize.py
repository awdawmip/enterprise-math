"""Read sorted patterns on stdin and check the loop cases and search log."""
from collections import Counter
from csv import DictReader
from hashlib import sha256
from pathlib import Path
import sys


def require(test, diagnostic):
    if not test:
        raise ValueError(diagnostic)


data = sys.stdin.buffer.read()
require(sha256(data).hexdigest() == "6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f",
        "R904 pattern digest")
patterns = [tuple(map(int, line.split())) for line in data.splitlines()]
require(len(patterns) == len(set(patterns)) == 12670, "pattern count")
all_groups = set(range(26))


def diagonal(t):
    D = {i: set() for i in all_groups}
    for i, j, a, b in patterns:
        if i == j:
            D[i].add(b if t == 61 else (a+t*b) % 61)
    return D


for t in (0, 24, 61):
    within = diagonal(t)
    possible = {i for i in all_groups if 0 not in within[i]}
    if t == 61:
        require(possible == {12, 14, 20, 24}, "loop-free groups at infinity")
        for i in possible:
            require({6, 12, 18, 24, 28}.issubset(within[i]), "five-gap obstruction")
    else:
        require(not possible, "loop at each group")
    print(f"t={t} loop-free groups {sorted(possible)}")
# With twelve points at step 6, eleven gaps 5 and one gap 6 are forced.
# Five successive gaps of length 5 then give forbidden displacement 28.
require((5*5*6) % 61 == 28, "wrapped difference")

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("results.csv")
with path.open(encoding="ascii", newline="") as stream:
    rows = list(DictReader(stream))
require([int(row["direction"]) for row in rows] == list(range(62)), "direction coverage")
calls = attempts = 0
depth = Counter()
for t, row in enumerate(rows):
    step, nodes, extensions, reached = (int(row[k]) for k in ("step", "calls", "attempts", "max_prefix"))
    if t in (0, 24, 61):
        require(row["outcome"] == "loop" and not (step or nodes or extensions or reached), "loop row")
        continue
    require(row["outcome"] == "excluded" and 0 < step < 61 and 0 < nodes <= extensions and 0 < reached < 50,
            "incomplete exhaustion")
    depth[reached] += 1
    calls += nodes
    attempts += extensions
require(sum(depth.values()) == 59, "directions without loops")
print(f"calls={calls} attempts={attempts} max_prefix_histogram={dict(sorted(depth.items()))}")
print(f"rows_sha256={sha256(path.read_bytes()).hexdigest()}")
