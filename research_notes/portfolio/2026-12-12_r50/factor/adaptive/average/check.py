"""R50 自适应平均问数的有限复核。仅用标准库，默认运行全部检查。"""

from fractions import Fraction as F
from itertools import product


def local_count(p, exponent):
    """直接数有限模上的 (u,v) 与有序单位对，不使用渐近公式生成。"""
    mod = p ** (2 * exponent)
    square = {i * i % mod for i in range(mod)}
    units = [i for i in range(mod) if i % p]
    valuation = [2 * exponent] + [0] * (mod - 1)
    for i in range(1, mod):
        if not i % p:
            valuation[i] = valuation[i // p] + 1
    far = [0] * (exponent + 1)
    near = [0] * (exponent + 1)
    for u, v in product(units, range(mod)):
        d = (v * v - u) % mod
        actual = valuation[d]
        if d in square:
            far[actual // 2] += 1
        for j in range(exponent):
            t = p ** (2 * j + 1)
            opened = (d + t * (2 * v + t)) % mod in square
            if d in square:
                assert opened == (actual < 2 * j + 1)
            elif opened:
                assert actual == 2 * j + 1
    for a, b in product(units, repeat=2):
        near[min(exponent, valuation[(a - b) % mod])] += 1
    for i in range(exponent):
        pfar = F(far[i], len(units) * mod)
        pnear = F(near[i], len(units) ** 2)
        assert pfar == (F(p - 2, 2 * p) if not i else F(p - 1, 2 * p ** (2 * i + 1)))
        assert pnear / pfar == F(2 * p ** (i + 1), p - 1)
    for r in range(exponent):
        assert F(sum(near[r + 1:]), len(units) ** 2) == F(1, (p - 1) * p ** r)
        # 用无限模下的高真尾替换恰为零的有限模原子。
        corrected = F(sum(far[r + 1:-1]), len(units) * mod) + F(p, 2 * (p + 1) * mod)
        assert corrected == F(1, 2 * p * (p + 1) * p ** (2 * r))
    return far, near


# 标记用 ±1 表示，零为完整行，2 为双符号标记。
def split(rows, h, kind, high, active, pivot_open):
    """首问前 h 列开启。独立按行构造两边，返回 (原序号, 新状态)。"""
    no, yes = [], []
    for i, x in enumerate(rows):
        if i >= h or (kind == "odd" and i < high):
            no.append((i, x))
        elif kind == "odd" or i > high or (i == high and kind == "even"):
            yes.append((i, x))
        elif i < high:
            if x in (0, 2, active):
                yes.append((i, active))
            if x in (0, 2, -active):
                no.append((i, -active))
        else:
            assert i == high and kind == "equal"
            if x == 0:
                yes.append((i, -active))
                no.append((i, 2))
            elif x == active or not pivot_open:
                no.append((i, x))
            else:
                yes.append((i, -active))
    return no, yes


def prefix_marked(state):
    p = next((i for i, (_, x) in enumerate(state) if not x), len(state))
    assert all(x == 0 for _, x in state[p:])
    return p, [x for _, x in state[:p]]


def charge(state):
    p, marked = prefix_marked(state)
    eps = int(p > 0 and marked[-1] == 2)
    assert len(set(marked[:p - eps])) <= 1 and 2 not in marked[:p - eps]
    return 2 * p - eps


def orientations(h):
    for high in range(h):
        yield "odd", high, 1, False
        for active in (1, -1):
            yield "even", high, active, False
            if high + 1 < h:
                for opened in (False, True):
                    yield "equal", high, active, opened


def check_charges():
    """逐个查 Z 的符号，分别统计需要 Y1、Y2 和普通三角容量的次数。"""
    counts = [0, 0, 0]
    for n in range(3, 26):
        for p in range(n - 1):
            for eps in range(min(p, 1) + 1):
                rows = [1] * (p - eps) + [2] * eps + [0] * (n - p)
                original = charge(list(enumerate(rows)))
                for h in range(p + 1, n):
                    for kind, high, active, opened in orientations(h):
                        no, yes = split(rows, h, kind, high, active, opened)
                        mult = len(no) + len(yes) - n
                        assert mult >= 0 and {i for i, _ in no + yes} == set(range(n))
                        b, signs = prefix_marked(yes)
                        assert len(set(signs[:-1])) <= 1
                        # 双符号在通过侧可以选择任一根，只有最后一项可能需要该选择。
                        assert 2 not in signs[:-1]
                        zcost = 3 * (1 - mult) + charge(no) - original
                        if zcost <= 0:
                            counts[0] += 1
                        elif b <= 1:
                            counts[1] += 1
                            assert zcost <= 3
                        else:
                            # 无需取用更多失败行。核实恰好是同号双标记，且能保留 R。
                            assert b == 2 and signs == [active] * 2 and kind != "odd"
                            assert all(i >= p for i, _ in yes) and zcost <= 3
                            counts[2] += 1
    return counts


def check_near():
    """列开启前缀下，接近满额的共首位表可以保权。"""
    count = 0
    for n in range(1, 19):
        for p in range(n + 1):
            for alternate in range(1 + int(p > 1)):
                rows = [1] * (p - alternate) + [-1] * alternate + [0] * (n - p)
                # 允许行切点与列切点无先后关系，含首问无开行。
                for h in range(n + 1):
                    for kind, high, active, opened in orientations(n + 1):
                        a, b = split(rows, h, kind, high, active, opened)
                        total = 0
                        for i, state in enumerate((a, b)):
                            p1, marked = prefix_marked(state)
                            # 完整等号行的关闭标记只取与高行关闭时相同的符号。
                            marked = [x if x != 2 else -active for x in marked]
                            assert len(set(marked[:-1])) <= 1 and 2 not in marked
                            total += 2 * len(state) - p1
                        assert total == 2 * n - p
                        count += 1
    return count

# 以下真的生成二叉树。内部结点 (x,y,left,right) 两个门限表示正奇赋值，
# None 表示局部零偏移，left 为 1 分支。布尔叶 True 判远，False 判近。
def exponents(C):
    out = []
    y = 1
    while y < C:
        z, a = y, 0
        while 3 * z < C:
            z *= 3
            a += 1
        out.append(a)
        y *= 5
    return out


def q(d):
    return 0 if d == 1 else (1 << (d - 1)) - (d - 1)


def depth_budget(n):
    d = 1
    while q(d) < n:
        d += 1
    return d


def first_short(n, D):
    return next(r for r in range(1, D) if (1 << (D - 1 - r)) <= (1 << (D - 1)) - n + 1)


def max_depth(node):
    if isinstance(node, bool):
        return 0
    return 1 + max(max_depth(node[2]), max_depth(node[3]))


def trace(node, a, b):
    depth = 0
    while not isinstance(node, bool):
        x, y, one, zero = node
        node = one if (x is None or a <= x) and (y is None or b <= y) else zero
        depth += 1
    return node, depth


def invalid_safe(node, a, b):
    """负数 -s-1 代表原点失败、只有偏移门限 s 才可能局部过的层。"""
    if isinstance(node, bool):
        return node
    x, y, one, zero = node
    for val, cut in ((a, x), (b, y)):
        if val < 0 and cut != -1 - val:
            return invalid_safe(zero, a, b)
        if val >= 0 and cut is not None and val > cut:
            return invalid_safe(zero, a, b)
    # 对能够发生的相消，两种可能都检查，不要求后续选择与本次一致。
    return invalid_safe(zero, a, b) and invalid_safe(one, a, b)


def ordered(A, J, start=None, end=None, star=False, short=()):
    """有序比较，start/end 非空时，已经通过该段首问。"""
    if not J:
        return False
    if len(J) == 1:
        j = J[0]
        if j is None or j == start:
            return True
        return A[j], j, True, False
    k = max(1, len(J) - short[0]) if short else len(J) // 2
    j = J[k - 1]
    left = ordered(A, J[:k], start, end, star, short[1:])
    right = ordered(A, J[k:], start, end, star)
    if star and j == end:
        return None, None, left, right
    return A[start] + 1 if star else None, j, left, right


def passed(A, J, d, r=None, star=False):
    sizes = [] if r is None else [1 << (d - i - 1) for i in range(2, r + 1)]
    return ordered(A, J + ([None] if star else []), J[0], J[-1], star, sizes)


def gated(A, J, d, r, index):
    u = 1 << (d - 1)
    w = max(1, len(J) - u // 2)
    assert w <= u // 2 - (u >> r) + 1
    block = J[index:index + w]
    rest = J[:index] + J[index + w:]
    assert len(block) == w
    return A[block[0]], block[-1], passed(A, block, d, r), ordered(A, rest)


def worst_tree(A, d, ell, r):
    """平均问数文第 5 节。先按段选择，再接原点分支。"""
    u = 1 << (d - 1)
    n0 = u // 2 - (u >> ell) - (ell - 2)
    w = max(1, len(A) - n0)
    assert w <= u // 2 - (u >> r)
    start = (len(A) - w) // 2
    J = list(range(len(A)))
    block = J[start:start + w]
    rest = J[:start] + J[start + w:]
    gates = []
    first = min(len(rest), (u >> ell) // 2)
    for pos in range(2, ell):
        size = (u >> pos) - 1
        group = rest[first:first + size]
        if group:
            assert len(group) == size
            gates.append((group, d - pos + 1))
            del rest[first:first + size]
    assert len(rest) <= (u >> ell)
    no = (None, None, ordered(A, rest), True)
    for group, budget in reversed(gates):
        no = (A[group[0]], group[-1], passed(A, group, budget, star=True), no)
    return A[start], block[-1], passed(A, block, d, r, star=True), no


def check_trees():
    counters = [0, 0, 0]
    for C in [5 ** k + i for k in range(4, 25) for i in (0, 1)] + [
            3 ** 7 * 5 ** k for k in (25, 27, 43, 53, 54, 56, 83, 116)]:
        A = exponents(C)
        n = len(A)
        D = depth_budget(n)
        T = 1 << (D - 1)
        J = list(range(n))
        for missing in ([], [n // 2], [n // 3, 2 * n // 3]):
            rest = [i for i in J if i not in missing]
            r = first_short(len(rest), D)
            tree = gated(A, rest, D, r, len(rest) // 4)
            assert max_depth(tree) <= D and trace(tree, 0, 0)[1] == r
            counters[0] += 1
            for b in range(n + 1):
                top = next((A[i] for i in rest if i >= b), -1)
                for a in range(A[0] + 2):
                    assert trace(tree, a, b)[0] == (a <= top)
                    counters[1] += 1
        paths = [(D + 1, 2, 2)]
        for l, r in product(range(2, D), repeat=2):
            if T - (T >> l) - (T >> r) - l + 2 >= n:
                paths.append((D, l, r))
        for d, l, r in paths:
            tree = worst_tree(A, d, l, r)
            counters[0] += 1
            assert max_depth(tree) <= d and trace(tree, 0, 0)[1] <= r
            for a, b in product(range(A[0] + 2), range(n + 1)):
                assert trace(tree, a, b)[0] == (3 ** a * 5 ** b < C)
                counters[1] += 1
            if n <= 24:
                for a, b in product(range(-A[0] - 3, A[0] + 2), range(-n - 2, n + 1)):
                    if a < 0 or b < 0:
                        assert invalid_safe(tree, a, b)
                        counters[2] += 1
    return counters


def dyadic(n, T, s):
    """码字用 [left,right) 的二进制对齐区间表示。"""
    S = T - n
    last = 0
    out = []
    for i in range(n):
        x = S + ((S << (s + 1)) if i > s else 0)
        width = 1 + (x >> (i + 2))
        size = 1 << max(0, width.bit_length() - 2)
        origin = ((last + size - 1) // size) * size
        assert last <= origin and origin + size <= last + width <= T
        offset = i if i <= s else i - s - 1
        assert (size << (4 + offset)) >= S
        out.append((origin, size))
        last += width
    return out


def code_tree(A, blocks, start, stop):
    if start + 1 == stop:
        return A[start], start, True, False
    left = blocks[start][0]
    right = blocks[stop - 1][0]
    # 从最高个不同的二进制位分叉，自动删去单支结点。
    step = 1 << ((left ^ right).bit_length() - 1)
    k = next(i for i in range(start, stop) if blocks[i][0] & step)
    assert start < k < stop
    return (None, k - 1, code_tree(A, blocks, start, k), code_tree(A, blocks, k, stop))


def check_sizes():
    tested = codes = 0
    for D in range(5, 21):
        T = 1 << (D - 1)
        for K in range(q(D - 1) + 1, q(D) + 1):
            G = q(D) - K
            if G + 1 >= 8:
                l = D - (G + 1).bit_length() + 3
                assert 2 <= l < D
                assert K <= T - 2 * (T >> l) - (l - 2)
            tested += 1
        if D <= 15:
            for K in (q(D - 1) + 1, T // 2, 3 * T // 4, q(D)):
                for s in range(K // 2 - 1, K // 2 + 2):
                    codes += len(dyadic(K, T, s))
    return tested, codes


def tails(C):
    y, s = 1, 0
    pi = F(15 * C, 2 + 15 * C)
    triples = []
    while y <= C:
        x, r = 1, 0
        while 3 * x * y <= C:
            x *= 3
            r += 1
        f3, f5 = F(1, 24 * x * x), F(1, 60 * y * y)
        g3, g5 = F(1, 2 * x), F(1, 4 * y)
        X = pi * F(19, 60) * f3 + (1 - pi) * g3
        Y = pi * F(5, 24) * f5 + (1 - pi) * g5
        I = pi * f3 * f5 + (1 - pi) * g3 * g5
        triples.append((X + Y - I, min(X, Y), X, Y, r, s))
        y *= 5
        s += 1
    return triples


def distribution(p, last):
    """真输入按半赋值 0 至 last 及更高一桶分布，整数权重。"""
    near_den = (p - 1) * p ** last
    far_den = 2 * (p + 1) * p ** (2 * last + 1)
    near = [(p - 2) * p ** last] + [(p - 1) * p ** (last - i) for i in range(1, last + 1)] + [1]
    far = [(p - 2) * (p + 1) * p ** (2 * last)] + [
        (p * p - 1) * p ** (2 * (last - i)) for i in range(1, last + 1)] + [1]
    assert sum(near) == near_den
    assert F(sum(far), far_den) == {3: F(5, 24), 5: F(19, 60)}[p]
    return near_den, near, far_den, far


def true_cost(A, C, d, tree):
    """输入已过原点。返回全体中超出 1+rho 的额外均值。"""
    assert max_depth(tree) <= d - 1
    nx, xa, fx, xb = distribution(3, A[0])
    ny, ya, fy, yb = distribution(5, len(A) - 1)
    cost_n = cost_f = 0
    for a, b in product(range(len(xa)), range(len(ya))):
        decision, depth = trace(tree, a, b)
        weight = 3 ** a * 5 ** b
        assert depth >= 1 and (weight == C or decision == (weight < C))
        cost_n += xa[a] * ya[b] * (depth - 1)
        cost_f += xb[a] * yb[b] * (depth - 1)
    return (2 * F(cost_n, nx * ny) + 15 * C * F(cost_f, fx * fy)) / (2 + 15 * C)


def benchmarks(C):
    """对临界 C 的全真层赋权，实际走过构造的树。"""
    A = exponents(C)
    K = len(A)
    D = depth_budget(K)
    T = 1 << (D - 1)
    L2 = first_short(K - 2, D)
    powers = tails(C)
    M0, _, _, _, r, s = min(powers)
    J = list(range(K))
    codes = dyadic(K, T, s)
    t2 = (r, s, True, code_tree(A, codes, 0, K))
    a2 = true_cost(A, C, D + 2, t2)
    assert first_short(K - 1, D) * M0 <= a2 <= (D + 1) * M0
    first, second = K // 3, (2 * K) // 3
    assert first < s < second

    def skew(i, rest):
        return A[i], i, True, rest

    def choose(M, w):
        hi = sorted(M, key=lambda p: p[0] + w * p[1])[0]
        X, Y = hi[2:4]
        v, u = (first, second) if X >= Y else (second, first)
        return hi[0] + w * hi[1], hi[4], hi[5], v, u

    t3_split = (r, s, True, (None, s, skew(first, ordered(A, J[:s + 1])),
                                      skew(second, ordered(A, J[s + 1:]))))
    a3 = true_cost(A, C, D + 3, t3_split)
    assert a3 >= 2 * M0
    value3, x, y, v, _ = choose(powers, L2)
    assert v != y and y < K and A[y] <= x
    residual = [i for i in J if i not in (y, v)]
    target = K // 4 if v == second else (K // 2 + T // 2) // 2
    start = sum(i < target for i in residual)
    t3_gate = (x, y, True, skew(v, gated(A, residual, D, L2, start)))
    a3_alt = true_cost(A, C, D + 3, t3_gate)
    assert a3_alt >= value3
    a3 = min(a3, a3_alt)
    predicted3 = min(2 * M0, value3)
    predicted4, x, y, v, u = choose(powers, 1)
    t4 = (x, y, True, skew(v, skew(u, ordered(A, J))))
    a4 = true_cost(A, C, D + 4, t4)
    assert a4 >= predicted4
    # 在这些实例上额外核实小量近似，不用浮点数做比较。
    assert (a4 - predicted4) ** 3 * C ** 4 < (100 * D) ** 3
    assert (a3 - predicted3) * C < F(1, 100)
    return [K, D, L2] + [f"{float(C * v):.10f}" for v in (M0, a2, a3, predicted3, a4, predicted4)]


def main():
    for p in (3, 5):
        print("local", p, *local_count(p, 2))
    print("all-zero charges (ordinary, Y1, Y2)", *check_charges())
    print("near-capacity assignments", check_near())
    print("trees, true inputs, adversarial invalid inputs", *check_trees())
    print("slack checks, codewords", *check_sizes())
    print("C=5^K,  K D L2  C*M_min  C*tree2  C*tree3  C*term3  C*tree4  C*term4")
    for K in (19, 31, 39, 46, 53, 58, 60, 70, 87, 113, 121):
        print(*benchmarks(5 ** K))


if __name__ == "__main__":
    main()
