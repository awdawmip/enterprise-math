"""Symbolic split tests for terminal.md. Python 3.9+."""
from collections import Counter
from itertools import product


def checked_depth_two(terminal):
    # Rows are in descending valuation order. A failed row is highest.
    if terminal:
        labels = ("FF", "FN", ".F")
        cols = (3, 3)
    else:
        labels = ("FNN", ".FN", "..F")
        cols = (3, 1, 1)
    m = sum(cols)
    n = 3 * len(labels)
    row_mask = [(1 << m)-1 << (i*m) for i in range(n)]
    col_mask = [sum(1 << (i*m+j) for i in range(n)) for j in range(m)]
    far = near = 0
    for i in range(n):
        j = 0
        for label, count in zip(labels[i//3], cols):
            block = ((1 << count)-1) << (i*m+j)
            if label == "F":
                far |= block
            if label == "N":
                near |= block
            j += count

    def row_close(a):
        for k in (0, 3):
            if (a >> k) & 7 == 7:
                return a | (((1 << n)-1) ^ ((1 << k)-1))
        return a

    def col_close(b):
        if terminal:
            return [b | 7 if b >> 3 == 7 else b]
        if (b >> 3) and not (b & 7):
            return [b | i for i in (1,2,4)]
        return [b]

    def lift(mask, parts):
        return sum(t for i, t in enumerate(parts) if mask >> i & 1)

    def project(cells, parts):
        return sum(1 << i for i, t in enumerate(parts) if cells & t)

    def separates(target, opposite):
        rows = lift(row_close(project(target,row_mask)),row_mask)
        return any(not (rows & lift(b,col_mask) & opposite)
                   for b in col_close(project(target,col_mask)))

    def one(active):
        f, g = active & far, active & near
        return separates(f,g) or separates(g,f)

    row_sets = [lift(a,row_mask) for a in range(1 << n) if a == row_close(a)]
    col_sets = [lift(b,col_mask) for b in range(1 << m) if b in col_close(b)]
    for a, b in product(row_sets,col_sets):
        assert not (one(a & b) and one(~(a & b)))
    return len(row_sets) * len(col_sets)


def columns(n, weak):
    # A fixed final representative has a definite bit. A free contact
    # can be split (2). Repetition of a pure prefix is harmless.
    result = {(1,)*h + (0,)*(n-h) for h in range(n+1)}
    for i in range(n):
        for value in ((0,1) if i in weak else (2,)):
            for tail in (0,1):
                result.add((1,)*i + (value,) + (tail,)*(n-i-1))
    return sorted(result)


def describe(col):
    n = len(col)
    if 2 in col:
        j = col.index(2)
        if j+1 < n and col[j+1] == 1:
            return "hole", j
    if 0 in col:
        j = col.index(0)
        if j+1 < n and col[j+1] == 1:
            raise ValueError("fixed inner column should have been projected out")
    return "prefix", sum(t != 0 for t in col)


def check_mixed(n, m, eta, kind, h):
    B = n//2
    if kind == "prefix":
        if not h:
            return
        if not m:
            assert eta
            assert max(h,n-h+1) > B
            return
        r = min(m,h)
        u = int(eta and m < h)
        yes = r + max(0,h-m-eta) - r//3
        no = n-h+r+u - (r+u)//3
        assert max(yes,no) > B
        return
    if not m:
        assert eta and n-1 > B
        return
    if m+eta >= 3*B//2:
        # Fixed sign with one extra column, or all n rows.
        assert m+eta < n or n > 3*B//2
        return
    j = h
    yes = n-eta-int(not eta or j != m) - (m-int(j < m))//3
    if yes <= B:
        assert B == 2 and eta == m == 1 and j in (0,2)
        # Keep the passing pivot if j=0. Append j to the no side if j=2.
        assert (n-1 if j == 0 else m+eta+1) > B


def assign(n, m, col):
    kind, h = describe(col)
    if kind == "prefix":
        return tuple(int(m <= i < h) for i in range(n))
    return tuple(int(i >= m and i != h) for i in range(n))


def induction(B):
    n = 2*B
    totals = Counter()
    for m in range(n+1):
        for eta in range(1+int(m<n)):
            if m == eta == 0:
                continue
            for col in columns(n,{n-1}):
                kind,h = describe(col)
                check_mixed(n,m,eta,kind,h)
                totals["mixed"] += 1

    for col in columns(n+1,{n-1,n}):
        common = col[:n-1]
        for m in range(n+2):
            left = assign(n,min(m,n),common+col[n-1:n])
            right = assign(n,min(m,n),common+col[n:])
            totals["paired"] += 1
            if sum(left) != B or sum(right) != B:
                continue
            assert m <= B and left == right
            side = left[-1]
            kept = [i for i, flag in enumerate(left[:-1]) if flag == side]
            kept += [n-1,n]
            assert len(kept) == B+1
            for i in kept:
                for j in kept:
                    if j < i:
                        continue
                    if side:
                        assert i >= m and col[j] == 1
                    else:
                        assert i < m or col[j] == 0
            totals["inherited"] += 1

    for m,c in product(range(n+1),repeat=2):
        for eta in range(1+int(c<n)):
            h = c+eta
            totals["two_signs"] += 1
            if h-m != B or c == n:
                continue
            if h == n:
                assert eta and m+1 > B
            elif n-m-eta <= B:
                assert c == n-2 and eta and n-m == B+1
                totals["penultimate"] += 1
    return totals


if __name__ == "__main__":
    print("depth_two  W H", checked_depth_two(False), checked_depth_two(True))
    counts = Counter()
    for d in range(3, 8):
        counts.update(induction(2**(d-2)))
    print("depths_3_to_7", sorted(counts.items()))
