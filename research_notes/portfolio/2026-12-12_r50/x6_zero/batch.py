"""Post-hoc statistics of the existing public fixed batch, no native rerun."""
from collections import defaultdict
from hashlib import sha256
from math import comb
from pathlib import Path
import json
import runpy
import sys


ROOT = Path(__file__).resolve().parent.parent / "x6fac"
if not __debug__:
    raise RuntimeError("assertions required")
for name, value in [
    ("cases.py", "1cc79d61ca5f42d500a785c38c7c58d3383afdf28db22d0f39393131527e95cb"),
    ("readout.py", "ec72f4ab276ef973ac95a36ea5d0e545e3c639f80124c0fa43cc17ba706f2058"),
    ("summary.json", "088f9adcdac5ef8be13fce1060c27c569ad890278c8e95a5285ede3289a2e9da")]:
    assert sha256((ROOT/name).read_bytes()).hexdigest() == value
api = runpy.run_path(str(ROOT/"readout.py"))
summary = json.loads((ROOT/"summary.json").read_bytes())


def process(raw):
    data = list(api["rows"](raw))
    digest = api["exact_digest"](data)
    assert digest == summary["digest"] and len(data) == 3072
    cells = defaultdict(list)
    for case, _ in data:
        b, p, q = (case[k] for k in ["b", "p", "q"])
        for r, (w, d, t, _) in zip(api["widths"](b)[:5], case["seeds"][1][0]):
            assert 2 <= r < p < q < 2*p - 1
            size = q - p + 1
            holes = max(0, r - min(2*size, size + min(p % r, -p % r)))
            cells[b, r].append((w, d, t, holes))
    seq = []
    for (b, r), rows in sorted(cells.items()):
        assert len(rows) == 512
        stats = {}
        for positive in (False, True):
            subset = [x for x in rows if bool(x[3]) == positive]
            stats["exposed" if positive else "covered"] = dict(
                cases=len(subset),
                holes=sum(x[3] for x in subset),
                absolute=sum(abs(x[3] - x[0]) for x in subset),
                count_by_family=[sum(x[j] for x in subset) for j in range(3)],
                newly_hit=[sum(x[j] > 0 and not any(x[:j]) for x in subset)
                           for j in range(3)])
        expected = []
        for k in (1, 8, 16):
            if k > r:
                expected.append(None)
                continue
            denominator = comb(r, k) * len(rows)
            misses = sum(comb(r-w, k) for w, _, _, _ in rows)
            expected.append(10**9 * (denominator-misses) // denominator)
        seq.append(dict(B=b, R=r, rows=stats, random_floor_billionths=expected,
                        divisor_slots=sum(api["divisors"](r))-r))
    assert len(seq) == 30
    return dict(digest=digest, groups=seq)


if __name__ == "__main__":
    print(json.dumps(process(sys.argv[1]), indent=2, sort_keys=True))
