"""Finite byte-level audit of the observation reduction. No search-based upper bound."""
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import sys

PORTFOLIO = Path(__file__).resolve().parents[3]
SOURCE = PORTFOLIO / '2026-12-05_r48' / 'family'
EXPECTED = '46812e1da1467752686822a0126e4a0b88992ce694a15f094287c3081988740e'
if sha256((SOURCE / 'r37_certificate.py').read_bytes()).hexdigest() != EXPECTED:
    raise ValueError('R37 source mismatch')
sys.path.insert(0, str(SOURCE))
from r37_certificate import Segment, produce, verify  # noqa: E402

if not __debug__:
    raise RuntimeError('Use ordinary Python without -O')

# Positive R48 lower witness, then the non-sharp R49 table of the target size.
TABLES = {
    11: [0, 18, 12, 9, 8, 3, 14, 15, 30, 27, 21,
         10, 19, 22, 23, 25, 4, 20, 28, 32, 31, 12],
    13: [0, 9, 6, 15, 12, 21, 18, 27, 24, 2, 3, 33, 38,
         37, 3, 0, 7, 4, 13, 10, 19, 16, 37, 34, 2, 29],
}


def actions(s):
    return [None, *product(range(s), (-1, 0, 1))]


def small(s):
    """q=0, unique public exit R_0. A missing entry denotes halting."""
    aa = [None, *product(range(s), (0, 1))]
    bb = [None, (0, 1), *product(range(s), (-1, 0))]
    for a in product(aa, repeat=s - 1):
        for b in product(bb, repeat=s):
            if (0, 1) in b:
                yield {(i, j): v for (i, j), v in zip(product('ab', range(s)), (None,) + a + b) if v}


def literal(table, pos, x, cut=False):
    """Positive starts count a repeated start after a real step."""
    visits, used = [], set()
    while True:
        visits.append((pos, x))
        if cut and (pos, x) == (1, 0):
            return 'pivot', visits
        if (pos, x) in used:
            return None, visits
        used.add((pos, x))
        move = table.get(('aab'[pos], x))
        if move is None:
            return None, visits
        x, step = move
        pos += step
        if pos not in range(3):
            return ('L' if pos < 0 else 'R', x), visits


def labels(path):
    return frozenset(x for _, x in path)


def prefix(table, x):
    visited = set()
    while x and x not in visited:
        visited.add(x)
        move = table.get(('a', x))
        if move is None:
            break
        x, step = move
        if step == 1:
            return x, visited
        assert not step
    return None, visited


def inspect(s, public):
    right, = {('R', x) for (a, _), (x, step) in public.items() if a == 'b' and step == 1}
    public_walks = {(i, x): literal(public, i, x, True) for i, x in product((1, 2), range(s))}
    t, p = ({x for x in range(s) if public_walks[i, x][0] == right} for i in (1, 2))
    no_joint = all(public_walks[1, x][0] is None for x in p)
    profiles, physical = {}, {}
    for act in actions(s):
        table = dict(public)
        if act is not None:
            table['a', 0] = act
        a, left = literal(table, 0, 0)
        b, inner = literal(table, 1, 0)
        profiles[act] = a, b, labels(left[1:]), labels(inner)
        physical[act] = left[1:]
    assert no_joint == all(not (profiles[x, step][0] and profiles[x, step][1])
                           for x, step in product(range(s), (0, 1)))
    stats = Counter(tables=1, no_joint=int(no_joint))
    if not no_joint:
        return profiles, stats
    assert not t & p and 0 not in t | p
    for x in range(s):
        end_x, path_x = public_walks[1, x]
        _, path_y = public_walks[2, x]
        h = profiles[x, 1]
        assert h[:2] == (right if x in t else None, right if x in p else None)
        assert h[2] == labels(path_x + (path_y if end_x == 'pivot' else []))
        assert h[3] == labels(path_y) | {0}
        stats['scan_2q_without_1q'] += ((2, 0) in physical[x, 1] and
                                      (1, 0) not in physical[x, 1])
        v, c = prefix(public, x)
        stay = profiles[x, 0]
        if v is None:
            assert stay[:2] == (None, None) and stay[2] | {0} == stay[3]
        else:
            refer = profiles[v, 1]
            assert stay == (*refer[:2], refer[2] | c, refer[3] | c)
            stats['defined_prefixes'] += 1
        if x in t | p:
            y = path_x if x in t else path_y
            assert len(labels(y)) == len(y) and labels(y) <= t | p
            assert profiles[x, int(x in p)][3] == labels(y) | {0}
    return profiles, stats


def audit(s, tables):
    counts, digest = Counter(), sha256()
    fs = [frozenset(i for i in range(s) if (n >> i) & 1) for n in range(1 << s)]
    for public in tables:
        profiles, stats = inspect(s, public)
        counts.update(stats)
        # Byte equality iff the two literal ends and the two variable bits match.
        partitions = [set() for _ in fs]
        images = [set() for _ in fs]
        graphs = [set() for _ in fs]
        for act, (a, b, m, i) in profiles.items():
            table = dict(public)
            if act is not None:
                table['a', 0] = act
            for n, f in enumerate(fs):
                model = Segment('aab', s, table, f)
                packet = produce(model)
                verify(model, packet)
                digest.update(packet)
                value = (a, b, bool(m & f), bool(i & f))
                partitions[n].add(value)
                images[n].add(packet)
                graphs[n].add((value, packet))
                counts['raw_packets_verified'] += 1
        for left, right, joint in zip(partitions, images, graphs):
            assert len(left) == len(right) == len(joint)
            counts['full_partitions_compared'] += 1
        if s > 3:
            counts['distinct_profiles'] = len(set(profiles.values()))
            groups = Counter(str(int(bool(a))) + str(int(bool(b)))
                             for act, (a, b, _, _) in profiles.items()
                             if act is None or act[1] >= 0)
            assert stats['no_joint'] and counts['distinct_profiles'] == 3 * s + 1
            assert groups == ({'00': 6, '01': 9, '10': 8} if s == 11 else {'00': 11, '01': 8, '10': 8})
            counts.update({'m' + key: val for key, val in groups.items()})
    if s <= 3:
        assert counts['tables'] == (2*s + 1)**(s-1) * ((2*s+2)**s - (2*s+1)**s)
    assert counts['raw_packets_verified'] == counts['tables'] * (3*s+1) * len(fs)
    return dict(counts, packet_stream_sha256=digest.hexdigest())


def main():
    tiny = {str(s): audit(s, small(s)) for s in (1, 2, 3)}
    published = {}
    for s, codes in TABLES.items():
        options = actions(s)
        table = {k: options[v] for k, v in zip(product('ab', range(s)), codes) if v}
        published[str(s)] = dict(audit(s, [table]), table=codes)
    return dict(word='aab', q=0, public_small_exit='R_0', small=tiny, published=published,
                r37_source_sha256=EXPECTED, scope='Finite projection checks only')


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))
