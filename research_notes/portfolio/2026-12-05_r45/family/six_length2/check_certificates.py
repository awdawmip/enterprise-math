"""Check every short panel via R43, every exceptional tree obstruction via native R37
bytes, and the orbit census by independently counting permutation fixed tables."""
import json
from collections import Counter, defaultdict
from itertools import combinations, permutations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from r37_certificate import produce, verify
from r43_probes import Experiment


def public_table(code):
    rules = {}
    for q in range(1, 6):
        code, v = divmod(code, 19)
        if v:
            r, d = divmod(v - 1, 3)
            rules['a', q] = r, d - 1
    assert code == 0
    return rules


def burnside():
    values = Counter()
    for p in permutations(range(1, 6)):
        unused = set(range(1, 6))
        lengths = []
        while unused:
            v = min(unused)
            n = 0
            while v in unused:
                unused.remove(v)
                v = p[v-1]
                n += 1
            lengths.append(n)
        values[tuple(sorted(lengths))] += 1
    rows = []
    for lengths, count in sorted(values.items()):
        counts = []
        for orientation in (1, -1):
            fixed = 1
            for k in lengths:
                fixed_states = 1 + sum(x for x in lengths if k % x == 0)
                fixed *= 1 + fixed_states * (3 if orientation ** k == 1 else 1)
            counts.append(fixed)
        rows.append([lengths, count, *counts])
    total = sum(n * (a + b) for _, n, a, b in rows)
    assert total == 240 * 12660
    return rows


def check_exceptional(e, anchors):
    rows = []
    for a in range(19):
        raw = []
        for f in range(64):
            model = e.model(a, f)
            packet = produce(model)
            verify(model, packet)
            assert e.read(packet) == e.signature(a, f)
            raw.append(packet)
        rows.append(raw)

    # Pairwise native-byte requirements and their action IDs. Compute f via independent
    # disjoint singleton-constrained classes of probes if possible, otherwise exact search.
    full = [tuple(row) for row in rows]
    masks = {}
    for a,b in combinations(range(19), 2):
        if full[a] != full[b]:
            masks[a,b] = sum(1 << f for f in range(64) if rows[a][f] != rows[b][f])
    assert len(anchors)==64
    for first,anchor in enumerate(anchors):
        assert 0 <= anchor < 19
        obstruction = [m for (a,b),m in masks.items()
                       if rows[a][first] == rows[b][first] == rows[anchor][first]]
        assert obstruction and all(any(not (m >> g) & 1 for m in obstruction) for g in range(64))

    req = sorted(set(masks.values()), key=int.bit_count)
    def can_cover(missing, k):
        if not missing:
            return True
        if not k:
            return False
        first = missing[0]
        while first:
            bit = first & -first
            if can_cover([m for m in missing if not m & bit], k-1):
                return True
            first -= bit
        return False
    assert not can_cover(req,5)
    assert can_cover(req,6)
    # Full native-byte decision-tree recurrence on the action classes, with no
    # dependency on either C++ trace compression or the R43 Design optimizer.
    from functools import lru_cache
    @lru_cache(None)
    def depth(alive):
        if len({full[a] for a in alive}) <= 1:
            return 0
        best = 19
        for f in range(64):
            groups = defaultdict(list)
            for a in alive:
                groups[rows[a][f]].append(a)
            if len(groups) > 1:
                best = min(best,1 + max(depth(tuple(g)) for g in groups.values()))
        return best
    return dict(classes=len(set(full)),fixed=6,adaptive=depth(tuple(range(19))),native_packets=1216)


def main():
    kind_counts = Counter()
    labelled = Counter()
    panels = Counter()
    exceptional = []
    prev = -1
    for line in (HERE / 'orbits.txt').read_text().splitlines():
        fields = line.split()
        code, weight = map(int, fields[:2])
        assert prev < code
        prev = code
        kind = fields[2]
        cert = list(map(int, fields[3:]))
        e = Experiment('aa',6,public_table(code),'a',0)
        kind_counts[kind] += 1
        labelled[kind] += weight
        if kind == 'P':
            assert len(set(cert)) == len(cert) <= 5
            assert all(0 <= f < 64 for f in cert)
            obs = {tuple(e.signature(a,f) for f in cert) for a in range(19)}
            assert len(obs) == len(e.classes)
            panels[len(cert)] += 1
        else:
            assert kind == 'T'
            checks = check_exceptional(e,cert)
            checks.update(code=code,weight=weight)
            exceptional.append(checks)
    assert len(exceptional) == 2
    assert sum(labelled.values()) == 19**5
    assert sum(kind_counts.values()) == 12660
    return dict(burnside=burnside(),orbits=kind_counts,labelled=labelled,panel_lengths=panels,
                exceptional=exceptional,native_packets=sum(r['native_packets'] for r in exceptional))


if __name__ == '__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
