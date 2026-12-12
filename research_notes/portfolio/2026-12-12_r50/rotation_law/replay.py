"""Check each emitted decision tree on all maps for its visible representative."""
import csv
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from registers import code, law, maps, state, visible


def run():
    base = Path(__file__).resolve().parent
    with (base/"answers.csv").open() as fp:
        depths = {(row['slice'],int(row['powers'])):int(row['minimum']) for row in csv.DictReader(fp)}
    assert len(depths) == 12
    lines = (base/"strategies.txt").read_text().splitlines()
    total = leaves = probes = 0
    for line in lines:
        label, p, d, *rest = line.split()
        p, d = int(p), int(d)
        assert depths.pop((label,p)) == d
        g = next(g for g in visible() if code(g) == label)
        data = list(maps(g))
        total += len(data)
        classes = sorted(set(map(law,data)))
        tokens = iter(map(int,rest))

        def visit(candidates,left):
            nonlocal leaves,probes
            assert candidates
            token = next(tokens)
            if token < 0:
                leaves += 1
                assert 0 <= -1-token < len(classes)
                assert all(law(f)==classes[-1-token] for f in candidates)
                return 0
            row,x = divmod(token,64)
            k,i = divmod(row,3)
            assert 0 <= k < p and 1 <= x < 64 and left >= 1
            children = [[],[]]
            for f in candidates:
                probes += 1
                y = x
                for _ in range(k+1):
                    y = state(f,y)
                children[(y>>(i+3))&1].append(f)
            return 1 + max(visit(part,left-1) for part in children)

        assert visit(data,d) == d
        assert next(tokens,None) is None
    assert not depths
    print(f"{len(lines)} trees, {total} maps with multiplicity, {leaves} leaves, {probes} queries")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    run()
