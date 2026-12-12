"""R50 adaptive depth. Exhaust the relaxed two-level obstructions and
exercise the ragged binary search on every possible short transcript type.
Python 3.10+, standard library only. All checks run even under python -O.
"""
from functools import lru_cache
from itertools import product


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


# N near, F far, . unconstrained. A digit 3 denotes an entire local
# level. A digit 1 means that we keep one representative, with no
# closure rule when that representative alone passes.
TABLES = {
    "I": (("FFNF", "FNNF"), "11", "1333"),
    "II": ((".FNF", ".NNF", "FNNF", "NNNF", "FFFF"), "13111", "1311"),
    "III": (("FFF", "FNF"), "13", "133"),
    "IV": (("FFN", "FNN", "FFF"), "111", "133"),
    "V": (("FFF", "FFN", "FNN"), "111", "133"),
}


def masks(sizes):
    """Enumerate local masks. A fully passing triple forces earlier levels."""
    def valid(bits):
        i = 0
        for n in sizes:
            if n == 3 and all(bits[i:i+3]) and not all(bits[:i]):
                return False
            i += n
        return True
    return [v for v in product((0, 1), repeat=sum(sizes)) if valid(v)]


def expanded(sizes):
    return [i for i, n in enumerate(sizes) for _ in range(n)]


def exhaust(name, data):
    table, rows, cols = data
    rows, cols = tuple(map(int, rows)), tuple(map(int, cols))
    rr, cc = expanded(rows), expanded(cols)
    cells = [(i, j) for i, j in product(range(len(rr)), range(len(cc)))
             if table[rr[i]][cc[j]] != "."]
    exact = (1 << len(cells)) - 1
    near = sum(1 << h for h, (i, j) in enumerate(cells)
               if table[rr[i]][cc[j]] == "N")
    left, right = masks(rows), masks(cols)
    probes = {sum(1 << h for h, (i, j) in enumerate(cells) if a[i] and b[j])
              for a, b in product(left, right)}

    @lru_cache(None)
    def one(active):
        target = active & near
        # The two constant choices are included via the all-zero probe.
        return any((active & t) in (target, active ^ target) for t in probes)

    ok = sum(one(t) and one(exact ^ t) for t in probes)
    require(ok == 0, ("depth-2 tree", name, ok))
    print(f"{name:>3} {len(cells):5} {len(left):9} {len(right):9}"
          f" {len(probes):12} {ok:7}")


def cap(d):
    return 0 if d == 1 else 2**(d-1) - d + 1


def abstract(k, a_index, b, failure):
    """a_index is the number of strict low-product corners that include a.
    A square b has target F exactly when b < a_index. For a failed
    5-component, one (and at most one) odd threshold may pass.
    """
    d = 1
    while cap(d) < k:
        d += 1
    calls = 0
    passed = b is not None and failure is None

    def origin():
        nonlocal calls
        calls += 1
        return passed

    def column(j):
        nonlocal calls
        calls += 1
        return b <= j if passed else failure == j

    def corner(j):
        nonlocal calls
        calls += 1
        require(passed, "corner without a verified square")
        return b <= j and j < a_index

    def visit(low, depth):
        if low == k:
            return not origin()
        if depth == 2:
            require(low == k-1, "last corner")
            return not origin() or corner(low)
        upper = min(k-1, low + 2**(depth-2) - 2)
        if not column(upper):
            return visit(upper+1, depth-1)
        lo, hi = low, upper+1
        while lo < hi:
            pivot = (lo+hi)//2
            hit = origin() if pivot == upper else column(pivot)
            if hit:
                hi = pivot
            else:
                lo = pivot+1
        return lo > upper or corner(lo)

    decision = visit(0, d)
    require(decision == (not passed or b < a_index), (k, a_index, b, failure))
    require(calls <= d, ("too deep", k, d, calls))
    return calls


def search_cases():
    total = 0
    for k in range(129):
        samples = [(a, b, None) for a in range(k+1) for b in range(k+1)]
        # b=k also represents every higher square. Failure=None with
        # b=None covers a failed 3-component or all threshold answers 0.
        samples += [(0, None, f) for f in [None] + list(range(k))]
        total += len(samples)
        depth = max(abstract(k, *x) for x in samples)
        require(cap(depth) >= k and (depth == 1 or cap(depth-1) < k), k)
    print("search transcripts", total, "for K=0..128")
    print("boundary capacities", [cap(i) for i in range(1, 12)])


if __name__ == "__main__":
    print("tab cells row_masks col_masks unique_tests success")
    for label, table in TABLES.items():
        exhaust(label, table)
    search_cases()
