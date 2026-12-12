"""Validate the 20-vertex return packet via the binary cycle space, from adjacency alone."""
import hashlib
import json
from collections import Counter
from itertools import combinations
from pathlib import Path


def require(ok):
    if not ok:
        raise ValueError("certificate discrepancy")


def cycles(adj):
    """Each parity solution has one chord set. Degree at most 3 implies 0 or 2."""
    n = len(adj)
    order = [0]
    parent = {0: None}
    for i in order:
        for j in sorted(adj[i]):
            if j not in parent:
                order.append(j)
                parent[j] = i
    require(len(order) == n)
    chords = [(i, j) for i in range(n) for j in sorted(adj[i])
              if i < j and i != parent[j] and j != parent[i]]
    require(len(chords) == 8)
    for mask in range(1, 1 << len(chords)):
        route = [set() for _ in adj]
        for k, (i, j) in enumerate(chords):
            if mask & (1 << k):
                route[i].add(j)
                route[j].add(i)
        for i in reversed(order[1:]):
            if len(route[i]) % 2:
                j = parent[i]
                route[i].add(j)
                route[j].add(i)
        require(all(len(row) in (0, 2) for row in route))
        support = {i for i in range(n) if route[i]}
        tour = [min(support)]
        reached = set(tour)
        for i in tour:
            for j in route[i]:
                if j not in reached:
                    reached.add(j)
                    tour.append(j)
        yield support if reached == support else None


def only(values):
    require(len(values) == 1)
    return next(iter(values))


def permutations(adj):
    two = {i for i, row in enumerate(adj) if len(row) == 2}
    hubs = {i for i, row in enumerate(adj) if len(row) == 3 and not row & two}
    spokes = set.union(*(adj[i] for i in hubs))
    ports = set(range(len(adj))) - two - hubs - spokes
    require(len(hubs) == 2 and len(two) == len(spokes) == len(ports) == 6)
    cross = {p: only(adj[p] & ports) for p in ports}
    turn = {}
    for p in ports:
        s = only(adj[p] & spokes)
        b = only(adj[s] & two)
        turn[p] = only(adj[b] & ports)
    require(set(turn.values()) == set(cross.values()) == ports)
    require(all(turn[turn[turn[i]]] == i != turn[i] and cross[cross[i]] == i != cross[i]
                for i in ports))
    return [i for i in sorted(ports) if turn[cross[i]] == cross[turn[i]]]


def read(adj):
    require(len(adj) >= 14 and sum(len(row) for row in adj) == 2*(len(adj)+7))
    for i, row in enumerate(adj):
        require(len(row) in (2, 3) and i not in row and all(i in adj[j] for j in row))
    supports = list(cycles(adj))
    require(len(supports) == 255)
    hist = Counter(len(c) for c in supports if c)
    profiles = [Counter(len(c) for c in supports if c and i in c) for i in range(len(adj))]
    profiles = [tuple(h[k] for k in range(3, len(adj)+1)) for h in profiles]
    legend = sorted(set(profiles))
    colors = [legend.index(r) for r in profiles]
    layers = []
    for _ in range(len(adj)):
        sig = [(colors[i], tuple(sorted(colors[j] for j in row))) for i, row in enumerate(adj)]
        labels = sorted(set(sig))
        layers.append(labels)
        colors = [labels.index(r) for r in sig]
    return hist, profiles, legend, colors, layers, supports


def extend(params, orientation):
    """Separate the internal vertices of every length-l path by their offset."""
    adj = [set() for _ in range(14)]
    types = [(s, k, 0) for s in range(2) for k in "HPPPTTT"]

    def path(i, j, length, side, role):
        for distance in range(1, length):
            vertex = len(adj)
            adj.append({i})
            adj[i].add(vertex)
            types.append((side, role, distance))
            i = vertex
        adj[i].add(j)
        adj[j].add(i)

    a, b, c, A, B, C, d = params
    for s, (x, y, z, turn) in enumerate(((a, b, c, 1), (A, B, C, orientation))):
        h = 7*s
        for i in range(3):
            path(h, h+1+i, x, s, "A")
            path(h+1+i, h+4+i, y, s, "B")
            path(h+1+i, h+4+(i+turn)%3, z, s, "C")
    for i in range(3):
        path(4+i, 11+i, d, 2, "D")
    require(len(adj) == 3*sum(params)-7)
    return adj, types


def measure(adj, types, details=False):
    n = len(adj)
    lengths = [[0]*n for _ in range(n)]
    powers = [[0]*n for _ in range(n)]
    counts = [[0]*n for _ in range(n)]
    nine = [[0]*n for _ in range(n)]
    eight = [[0]*n for _ in range(n)]
    hist, pro, _, _, _, support = read(adj)
    require(sum(hist.values()) == 161)
    for c in support:
        if c:
            k = len(c)
            for i, j in combinations(sorted(c), 2):
                lengths[i][j] += k
                counts[i][j] += 1
                powers[i][j] += 1 << k
                if details:
                    nine[i][j] += int(k == 9)
                    eight[i][j] += int(k == 8)
    rows = {}
    for i in range(n):
        signature = (pro[i], tuple(sorted((types[j], j in adj[i], counts[min(i,j)][max(i,j)])
                                         for j in range(n) if j != i)))
        require(rows.setdefault(types[i], signature) == signature)
    pairs = list(combinations(range(n), 2))
    result = dict(n=n, elementary_cycles=sum(hist.values()),
                  ordinary_sum=sum(counts[i][j] for i, j in pairs),
                  base_two_squares=sum(powers[i][j]**2 for i, j in pairs),
                  length_sum=sum(lengths[i][j] for i, j in pairs),
                  length_squares=sum(lengths[i][j]**2 for i, j in pairs))
    if details:
        def census(x):
            return sorted(Counter(x[i][j] for i, j in pairs).items())
        result.update(through_eight=census(eight), through_nine=census(nine))
        c = [x for x in support if x]
        require(result["length_squares"] ==
                sum(len(x)*len(y)*len(x & y)*(len(x & y)-1)//2 for x in c for y in c))
    return rows, result


def audit_witness():
    body = (Path(__file__).resolve().parent.parent / "q30" / "witness.json").read_bytes()
    pin = hashlib.sha256(body).hexdigest()
    require(pin == "a65d37526e7182c1c1d88e501ffafddae2417b590030ed6ea64fcfaa3dd6f04c")
    src = json.loads(body)["witness"]
    require(src["n"] == 20 and len(src["representatives"]) == 2)
    out = []
    for direction, g in zip((1, -1), src["representatives"]):
        adj, types = extend((1, 1, 2, 1, 1, 2, 1), direction)
        require(g["adjacency"] == [sorted(x) for x in adj])
        _, pro, legend, colors, layers, _ = read(adj)
        for value, evidence in ((pro, g["root_profiles_3_through_n"]), (legend, src["initial_legend"]),
                                (layers, src["refinements"]), (colors, g["final_colors"]),
                                (sorted(colors), src["sorted_final"])):
            require(json.loads(json.dumps(value)) == evidence)
        require(len(legend) == 4 and all(len(layer) == 4 for layer in layers))
        commuting = permutations(adj)
        require(len(commuting) == (6 if direction == 1 else 0))
        _, v = measure(adj, types, True)
        out.append(dict(direction=direction, commuting_at=commuting, **v))
    require(out[0]["through_eight"] == out[1]["through_eight"])
    require(out[0]["through_nine"] != out[1]["through_nine"])
    return dict(sha256=pin, refinements_checked=20, parity_subgraphs_per_graph=256, graphs=out)


def sample():
    from itertools import product
    cases = list(product((1, 2), repeat=7)) + [
        (3, 2, 4, 1, 1, 3, 2), (2, 4, 2, 3, 1, 6, 4),
        (1, 2, 3, 4, 3, 2, 1), (2, 1, 1, 3, 4, 5, 7), (1, 3, 1, 1, 4, 2, 12)]
    checks = Counter()
    for p in cases:
        u, a = measure(*extend(p, 1))
        v, b = measure(*extend(p, -1))
        require(u == v and a["length_sum"] == b["length_sum"])
        require(a["ordinary_sum"] == b["ordinary_sum"])
        require(a["base_two_squares"] == b["base_two_squares"])
        diff = a["length_squares"] - b["length_squares"]
        require(diff == -96*(p[1]-p[2])*(p[4]-p[5]))
        checks[diff] += 1
    return dict(pairs=len(cases), difference_distribution=sorted(checks.items()))


if __name__ == "__main__":
    print(json.dumps(dict(witness=audit_witness(), family=sample()), indent=2))
