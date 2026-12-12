"""Construct a midpoint for the 0/1 by 0/1/2 cost table on a complete block."""
from transport import dot, margins, reachable


def midpoint(rows, cols, up, b, high, low, two, zero, middle):
    """Return a legal table of cost C(b)+1.

    Row and column indices are disjoint. Cells use row-major order, after
    subtracting fixed lower bounds. The directed +2 rectangle is
    high -> two -> low -> zero -> high, and middle must lie in its SCC.
    """
    nr, nc = len(rows), len(cols)
    n = nr+nc
    labels = rows+cols
    assert set(rows) == {0, 1} and set(cols) == {0, 1, 2}
    assert (labels[high], labels[low], labels[two], labels[zero], labels[middle]) == (1, 0, 2, 0, 1)
    assert 0 <= low < nr and 0 <= high < nr
    assert all(nr <= j < n for j in (two, zero, middle))
    assert len(up) == len(b) == nr*nc and min(up) > 0
    edges = [(i, j) for i in range(nr) for j in range(nr, n)]
    w = [labels[i]*labels[j] for i, j in edges]
    rectangle = [high, two, low, zero]

    def arc(u, v):
        i, j = sorted((u, v))
        assert i < nr <= j
        return i*nc+j-nr, 1 if u == i else -1

    def cycle(base, path):
        assert len(path) >= 4 and len(set(path)) == len(path)
        x = list(base)
        for u, v in zip(path, path[1:]+path[:1]):
            k, sign = arc(u, v)
            x[k] += sign
            assert 0 <= x[k] <= up[k]
        return tuple(x)

    def solve(x, allow_flip):
        xp = cycle(x, rectangle)
        d = dot(x, w)
        assert dot(xp, w) == d+2
        adj = [[] for _ in range(n)]
        for (i, j), cap, r in zip(edges, up, x):
            if r < cap:
                adj[i].append(j)
            if r:
                adj[j].append(i)
        assert reachable(adj, high, middle) and reachable(adj, middle, high)

        if middle in adj[high] and low in adj[middle]:
            return cycle(x, [high, middle, low, zero]), "direct", 0
        if middle in adj[low] and high in adj[middle]:
            return cycle(x, [low, middle, high, two]), "direct", 0
        if middle not in adj[high]:
            assert allow_flip and middle not in adj[low]
            flip = lambda y: tuple(cap-r for cap, r in zip(up, y))
            mid, kind, length = solve(flip(xp), False)
            return flip(mid), "flip_"+kind, length

        # A shortest path from the middle column to any rectangle vertex.
        assert high not in adj[middle] and low not in adj[middle]
        q = [middle]
        prev = {middle: None}
        for v in q:
            if v in rectangle:
                break
            for j in adj[v]:
                if j not in prev:
                    prev[j] = v
                    q.append(j)
        path = [v]
        assert v in rectangle
        while path[-1] != middle:
            path.append(prev[path[-1]])
        path.reverse()
        length = len(path)-1
        charge = 0
        last_row = 0
        for i in range(1, length, 2):
            last_row = labels[path[i]]
            if i > 1:
                # The closing arc is forced by shortest-path minimality.
                assert middle in adj[path[i]]
                c = cycle(x, path[:i+1])
                t = dot(c, w)-d
                assert t == charge + last_row*(1-labels[path[i-1]])
                if abs(t) == 1:
                    return (c if t > 0 else cycle(xp, path[:i+1])), "prefix", length
                assert t == 0
            charge += last_row*(labels[path[i+1]]-labels[path[i-1]])
            assert charge == last_row*(labels[path[i+1]]-1)
        if v == zero:
            end = [high] if not last_row else [high, two, low]
            return cycle(x, path+end), "zero", length
        if v == two:
            end = [low] if last_row else [low, zero, high]
            return cycle(x, path+end), "two", length
        u = (last_row-labels[v])*(labels[path[-2]]-1)
        if u:
            return cycle(x if u > 0 else xp, path), "row_short", length
        end = [two, low] if v == high else [zero, high]
        return cycle(x, path+end), "row_long", length

    result, kind, length = solve(b, True)
    assert dot(result, w) == dot(b, w)+1
    assert margins(n, edges, result) == margins(n, edges, b)
    assert all(0 <= r <= t for r, t in zip(result, up))
    return result, kind, length
