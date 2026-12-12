"""Cross-check with geng, the binary cycle space and exact coefficient counts.

No samples, reconstructed shard or historical verifier is used in this route.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
import json
from math import comb, factorial, prod
from pathlib import Path
import subprocess

N = 13
ALL = (1 << N) - 1


def require(test, what):
    if not test:
        raise ValueError(what)


def digest(rows):
    return sha256(("\n".join(sorted(rows)) + "\n").encode("ascii")).hexdigest()


def vertices(bits):
    while bits:
        low = bits & -bits
        yield low.bit_length() - 1
        bits ^= low


def parse(line):
    require(len(line) == 14 and ord(line[0]) == 63+N, "graph6 length")
    data = 0
    for digit in line[1:]:
        require(63 <= ord(digit) <= 126, "graph6 digit")
        data = 64*data + ord(digit) - 63
    rows = [0]*N
    for j in range(N-1, 0, -1):
        for i in range(j-1, -1, -1):
            if data & 1:
                rows[i] |= 1 << j
                rows[j] |= 1 << i
            data >>= 1
    require(all(a.bit_count() in {2, 3} for a in rows), "degree")
    return rows


def cycle_profiles(rows):
    edges = [(i, j) for i, a in enumerate(rows) for j in vertices(a) if i < j]
    bits = {(i, j): 1 << k for k, (i, j) in enumerate(edges)}
    tree = 0
    paths = {0: 0}
    search = [0]
    while search:
        v = search.pop()
        for w in vertices(rows[v]):
            if w not in paths:
                edge = bits[min(v, w), max(v, w)]
                tree |= edge
                paths[w] = paths[v] ^ edge
                search.append(w)
    require(len(paths) == N, "not connected")
    even = [0]
    for (i, j), bit in bits.items():
        if not tree & bit:
            basis = paths[i] ^ paths[j] ^ bit
            even += [h ^ basis for h in even]
    profiles = [[0]*(N-2) for _ in rows]
    for mask in even[1:]:
        # A nonempty even subgraph has degree two on its support.
        # Keep exactly one connected component, ignoring unused vertices.
        adj = [0]*N
        for idx in vertices(mask):
            i, j = edges[idx]
            adj[i] |= 1 << j
            adj[j] |= 1 << i
        start = 1 << i
        found = todo = start
        while todo:
            x = todo & -todo
            todo ^= x
            new = adj[x.bit_length()-1] & ~found
            todo |= new
            found |= new
        size = mask.bit_count()
        if found.bit_count() == size:
            for vertex in vertices(found):
                profiles[vertex][size-3] += 1
    return list(map(tuple, profiles))


def packet(rows):
    def names(values):
        table = sorted(set(values))
        lookup = dict(zip(table, range(len(table))))
        return table, [lookup[v] for v in values]
    first, labels = names(cycle_profiles(rows))
    layers = []
    neighbors = [list(vertices(a)) for a in rows]
    for _ in range(N):
        table, labels = names([(labels[i], tuple(sorted(labels[j] for j in nb)))
                               for i, nb in enumerate(neighbors)])
        layers.append(table)
    return json.dumps([first, layers, sorted(labels)], separators=(",", ":"))


def automorphisms(rows):
    # Propagate domains under both adjacency and non-adjacency.
    masks = [sum(1 << j for j, b in enumerate(rows) if b.bit_count() == a.bit_count())
             for a in rows]

    def extend(remaining, choices):
        if not remaining:
            return 1
        u = min(vertices(remaining), key=lambda i: choices[i].bit_count())
        tail = remaining ^ (1 << u)
        total = 0
        for v in vertices(choices[u]):
            next_choices = choices.copy()
            for x in vertices(tail):
                allowed = rows[v] if rows[u] >> x & 1 else ALL ^ (rows[v] | 1 << v)
                next_choices[x] &= allowed
                if not next_choices[x]:
                    break
            else:
                total += extend(tail, next_choices)
        return total
    return extend(ALL, masks)


@cache
def terms(x, y):
    """Coefficients of the loop and multiple-edge corrections by residual degree."""
    if not x+y:
        return {0: F(1)}
    a = 2 if x else 3
    m, n = x - int(a == 2), y - int(a == 3)
    out = defaultdict(F)

    def add(u, v, degree, ratio):
        for k, value in terms(u, v).items():
            out[k+degree] += value*ratio
    add(m, n, a, F(1, factorial(a)))
    add(m, n, a-2, F(-1, 2))
    if m:
        add(m-1, n, a-2, F(-m, 2))
    if n:
        add(m, n-1, a-1, F(-n, 2))
        if a == 3:
            add(m, n-1, 0, F(n, 3))
    return dict(out)


@cache
def total(x, y):
    z = sum(v*prod(range(1, k, 2)) for k, v in terms(x, y).items() if not k % 2)
    require(z >= 0 and z == int(z), "coefficient")
    return int(z)


@cache
def connected(x, y):
    # Euler derivative of log(A) where A is the two-sort labelled series.
    n = x+y
    z = n*total(x, y)
    for u in range(x+1):
        for v in range(y+1):
            if 0 < u+v < n:
                z -= (u+v)*comb(x, u)*comb(y, v)*connected(u, v)*total(x-u, y-v)
    require(z >= 0 and not z % n, "connected coefficient")
    return z // n


def audit(geng):
    root = Path(__file__).resolve().parents[4]
    folder = root / "research_artifacts/P000_PHILOSOPHY_FIRST_RETURN_PROFILE_1WL_N13_COLLISION_FRONTIER"
    raw = (folder / "P000_Q29_RETURN_PROFILE_1WL_N13_EXACT_ORBIT_CERTIFICATE_V1.json").read_bytes()
    require(sha256(raw).hexdigest() == "0ede009b974b5cd3a4ca6458d8db1cfb64838854053b248f5db3e98a0f1ce05e",
            "frozen aggregate manifest")
    target = json.loads(raw)
    lines = subprocess.check_output([geng, "-q", "-c", "-d2", "-D3", "13", "14:19"]).decode("ascii").splitlines()
    by_sector = defaultdict(list)
    for g in lines:
        rows = parse(g)
        r = sum(row.bit_count() == 3 for row in rows)
        by_sector[r].append(rows)
    require(sorted(by_sector) == list(range(2, 13, 2)), "sectors")
    result = {}
    global_set = set()
    mass = 0
    for r in sorted(by_sector):
        s = target["sectors"][str(r)]
        group = factorial(r)*factorial(N-r)
        hist = Counter()
        sector = []
        for rows in by_sector[r]:
            word = packet(rows)
            require(word not in global_set, "repeated packet")
            global_set.add(word)
            sector.append(word)
            order = automorphisms(rows)
            require(order > 0 and not group % order, "bad group order")
            hist[order] += 1
        volume = sum(group//order * count for order, count in hist.items())
        check = connected(N-r, r)
        sha = digest(sector)
        require(volume == check == s["expected_normalized_connected"] == s["normalized_label_orbit_sum"],
                "orbit sum")
        require(sha == s["packet_image_sha256"] and len(sector) == s["representative_count"], "sector")
        mass += volume
        result[r] = dict(representatives=len(sector), normalized=volume, packets_sha256=sha,
                         automorphism_orders=dict(sorted(hist.items())))
    image = digest(global_set)
    require(image == target["combined_packet_image_sha256"], "aggregate")
    return dict(representatives=len(lines), distinct=len(global_set), normalized=mass,
                combined_sha256=image, sectors=result)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--geng", required=True, type=Path)
    args = ap.parse_args()
    print(json.dumps(audit(args.geng), indent=2))
