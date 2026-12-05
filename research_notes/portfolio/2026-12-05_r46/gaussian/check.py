"""Exact whole-plane floods for the radius-2 plateau and its first merger."""
from collections import Counter, deque
from functools import cache
from hashlib import sha256
from math import isqrt


@cache
def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


@cache
def gaussian(z):
    x, y = z
    if x == 0 or y == 0:
        t = abs(x + y)
        return t % 4 == 3 and prime(t)
    return prime(x*x + y*y)


@cache
def steps(cutoff):
    r = isqrt(cutoff)
    return [(a, b) for a in range(-r, r + 1) for b in range(-r, r + 1)
            if 0 < a*a + b*b <= cutoff]


def neighbors(z, cutoff):
    for a, b in steps(cutoff):
        w = (z[0] + a, z[1] + b)
        if gaussian(w):
            yield w


def flood(start, cutoff):
    visited = {start}
    todo = deque([start])
    while todo:
        for w in neighbors(todo.popleft(), cutoff):
            if w not in visited:
                visited.add(w)
                todo.append(w)
    return visited


def digest(vertices):
    data = ''.join(f'{x},{y}\n' for x, y in sorted(vertices))
    return sha256(data.encode('ascii')).hexdigest()


def main():
    z = (8, 23)
    assert gaussian(z)
    assert set(neighbors(z, 7)) == set()
    assert set(neighbors(z, 8)) == {(6, 25), (10, 21)}
    print('Endpoint witness', z, 'at 8:', sorted(neighbors(z, 8)))

    old = flood((1, 1), 4)
    new = flood((1, 1), 8)
    assert flood((1, 1), 7) == old
    assert len(old) == 720 and old < new and z in new
    reached = set()
    component = {}
    histogram = Counter()
    for start in sorted(new):
        if start in reached:
            continue
        block = flood(start, 4)
        assert block <= new and block.isdisjoint(reached)
        assert block == flood(start, 7)
        histogram[len(block)] += 1
        component.update((v, start) for v in block)
        reached.update(block)

    bridges = Counter()
    five_edges = 0
    for u in new:
        for v in neighbors(u, 8):
            if u >= v:
                continue
            squared = (u[0] - v[0])**2 + (u[1] - v[1])**2
            if squared == 5:
                five_edges += 1
                assert component[u] == component[v]
            if component[u] != component[v]:
                assert squared == 8
                bridges[tuple(sorted((component[u], component[v])))] += 1

    # An independent closure check over the entire bounding rectangle + a
    # halo, using a rational sieve and all squared distances directly.
    bound = max(max(abs(x), abs(y)) for x, y in new) + 3
    cap = 2 * bound * bound
    sieve = bytearray([1]) * (cap + 1)
    sieve[:2] = bytes(2)
    for d in range(2, isqrt(cap) + 1):
        if sieve[d]:
            for i in range(d*d, cap + 1, d):
                sieve[i] = 0

    indices = {z: i for i, z in enumerate(sorted(new))}
    representatives = list(range(len(indices)))

    def root(i):
        while representatives[i] != i:
            representatives[i] = representatives[representatives[i]]
            i = representatives[i]
        return i

    for x in range(-bound, bound + 1):
        for y in range(-bound, bound + 1):
            t = abs(x + y)
            valid = sieve[x*x + y*y] if x*y else t % 4 == 3 and sieve[t]
            coordinates = (x, y)
            if valid and coordinates not in new:
                assert all((x+a, y+b) not in new for a, b in steps(8))
            if coordinates not in new:
                continue
            assert valid
            for a, b in steps(8):
                j = indices.get((x + a, y + b))
                if j is not None:
                    representatives[root(j)] = root(indices[coordinates])
    assert len({root(i) for i in range(len(indices))}) == 1

    axes = sum(not x*y for x, y in new)
    first_octant = sum(x >= y >= 0 for x, y in new)
    farthest = max(x*x + y*y for x, y in new)
    assert (len(new), first_octant, axes, farthest) == (2996, 380, 40, 8737)
    assert histogram == {1: 108, 2: 84, 3: 16, 4: 56, 5: 20, 6: 16, 7: 20,
                         8: 24, 9: 8, 10: 20, 14: 4, 17: 4, 23: 8, 32: 8,
                         38: 4, 53: 4, 720: 1}
    assert (len(bridges), sum(bridges.values()), five_edges) == (520, 704, 24)
    print('Radius 2 root:', len(old), digest(old))
    print('Radius sqrt(8) root:', len(new), digest(new),
          'first octant', first_octant, 'axes', axes, 'max norm', farthest)
    print('Old components:', sum(histogram.values()),
          'size:multiplicity', sorted(histogram.items()))
    print('New links between old components:', len(bridges), 'pairs,',
          sum(bridges.values()), 'edges; squared-5 edges inside the root:', five_edges)


if __name__ == '__main__':
    main()
