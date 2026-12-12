"""Author-side arithmetic checks using raw rational turns and run-length paths."""
from collections import defaultdict
from math import gcd
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frontier as f


def sector(x, y):
    for j in range(4):
        if x > 0 and y >= 0:
            return 2*j + (y >= x)
        x, y = y, -x
    raise ArithmeticError


def project(x, y):
    g = gcd(x, y)
    return x // g, y // g


def turns(b, a, limit):
    for sign in (1, -1):
        x, y, j = 1, 0, 0
        for c in range(1, limit + 1):
            x, y = b*x - sign*a*y, sign*a*x + b*y
            o = sector(x, y)
            if o != j % 8:
                assert o == (j + sign) % 8
                j += sign
            yield project(x, y), j, c*sign


def dictionary(H):
    """No primitive roots or valuation labels in this production of small pairs."""
    byray = defaultdict(list)
    pairs = {}
    for b in range(2, H + 1):
        for a in range(1, b):
            if gcd(a, b) > 1:
                continue
            for (x, y), j, c in turns(b, a, 3*H.bit_length()):
                target = project(x+y, x-y)
                for w, i in byray[target]:
                    if w != (b, a):
                        key = w + (b, a)
                        assert (i+j+1) % 8 == 1
                        pairs[key] = pairs.get(key, False) or (i+j+1 == 1)
                byray[(x, y)].append(((b, a), j))
    ranked = []
    for (b, a, d, e), principal in pairs.items():
        lo, hi = f.price(b, a)
        u, v = f.price(d, e)
        ranked.append((d, b.bit_length()+d.bit_length(), lo+u, hi+v, (b, a, d, e), principal))
    ranked.sort()
    result = []
    for mode in (False, True):
        candidates, events = [], []
        for h, bits, lo, hi, key, principal in ranked:
            if mode and not principal:
                continue
            if any(k <= bits and r < lo for k, r in candidates):
                continue
            assert all(k > bits or hi < r for k, r in candidates)
            candidates = [(k, r) for k, r in candidates if k < bits or r < lo]
            events.append(key)
            candidates.append((bits, hi))
        result.append(events)
    assert result[0] == result[1]
    return dict(height=H, endpoint=len(pairs), principal=sum(pairs.values()), events=result[0])


def side(b, a, r, j):
    return f.floor_label(b, a, r) < j


def last_true(predicate):
    assert predicate(1)
    lo, hi = 1, 2
    while predicate(hi):
        lo, hi = hi, hi*2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if predicate(mid):
            lo = mid
        else:
            hi = mid
    return lo


def runs(H, r, j):
    """Yield z(t)=(b+t*d,a+t*c), 1 <= t <= n, without scanning the n terms."""
    cap = 2 * H * H
    v, u, y, x = 1, 0, 1, 1
    while (v+y)**r < cap:
        ascending = side(v+y, u+x, r, j)
        if ascending:
            b, a, d, c = v, u, y, x
        else:
            b, a, d, c = y, x, v, u
        def same(t):
            return (b+t*d)**r < cap and side(b+t*d, a+t*c, r, j) == ascending
        n = last_true(same)
        yield b, a, d, c, n
        if ascending:
            v, u = v+n*y, u+n*x
        else:
            y, x = y+n*v, x+n*u


def paths(H):
    steps = count = big = 0
    longest = (0, 0, 0, 0, 0)
    labels = 0
    for r in range(2, (2*H.bit_length() + 1)//22 + 1):
        for j in range(1, r):
            if gcd(r, j) > 1:
                continue
            lengths = []
            for b, a, d, c, n in runs(H, r, j):
                assert abs(b*c-a*d) == 1
                for t in {1, n}:
                    B, A = b+t*d, a+t*c
                    X, Y, expected = 1, 0, 0
                    for _ in range(r):
                        X, Y = B*X - A*Y, A*X + B*Y
                        o = sector(X, Y)
                        expected += (o != expected % 8)
                        assert expected % 8 == o
                    assert expected == f.floor_label(B, A, r)
                    labels += 1
                lengths.append(n)
                start = max(1, (f.BASE-b)//d + 1)
                if start <= n:
                    if (d+c) % 2:
                        first = start + ((b+a+start+1) % 2)
                        big += (n-first)//2+1
                    elif (b+a) % 2:
                        big += n-start+1
            count += len(lengths)
            steps += sum(lengths)
            if lengths:
                longest = max(longest, (sum(lengths), r, j, len(lengths), max(lengths)))
    return dict(runs=count, nodes=steps, path_roots=big, longest=longest, labels=labels)


def check_entry(row):
    b, a, k, p, m, j = row['key']
    sig = []
    lift = 0
    x, y = 1, 0
    for (r, tag), c in zip(((k, p), (m, j)), row['coefficients']):
        B, A, _ = f.atom(b, a, r, tag)
        sig.extend((B, A))
        for _ in range(abs(c)):
            zs = A if c > 0 else -A
            x, y = B*x - zs*y, zs*x + B*y
            if sector(x, y) != lift % 8:
                lift += 1 if c > 0 else -1
            assert sector(x, y) == lift % 8
    assert x == y > 0 and lift == 1
    return tuple(sig)


def proof():
    result = json.loads(Path(__file__).with_name('frontier.json').read_text())
    H = result['height_max']
    stats = result['counts']
    raw = dictionary(120)
    small = [check_entry(row) for row in result['changes'] if row['height'] <= raw['height']]
    assert raw['events'] == small
    for row in result['changes']:
        assert f.describe(row['key']) == {k: v for k, v in row.items() if k != 'remove_bits'}
        check_entry(row)
    first_exit = next(row for row in result['changes'] if row['remove_bits'])
    start = next(row for row in result['changes'] if row['bits'] == first_exit['remove_bits'][0])
    assert start['grid'][0] > first_exit['grid'][1]
    short = json.loads(json.dumps(f.result(10**6)))
    assert short['changes'] == [v for v in result['changes'] if v['height'] <= 10**6]
    other = paths(H)
    assert other['nodes'] == stats['path_steps']
    assert other['longest'][0] == stats['longest_path']
    assert other['path_roots'] == stats['path_roots']
    return dict(raw=raw, small_prefix=short['final_bits'], paths=other,
                direct_lifts=len(result['changes']),
                first_removal=dict(before=start, after=first_exit))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Do not use Python -O')
    print(json.dumps(proof(), sort_keys=True, indent=2))
