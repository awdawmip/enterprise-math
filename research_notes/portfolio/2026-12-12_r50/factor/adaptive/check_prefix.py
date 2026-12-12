"""R50 path-compatible offsets. Local arithmetic and independent exact
search on the canonical odd-offset panel, without any proof-based pruning.
"""
from functools import lru_cache
from itertools import combinations, product


def require(ok, value):
    if not ok:
        raise ValueError(value)


def square(x, p):
    if x == 0:
        return True
    parity = 0
    while x % p == 0:
        x //= p
        parity ^= 1
    return parity == 0 and pow(x, (p-1)//2, p) == 1


def families(p, v, levels):
    if p == 3:
        z = tuple(range(v, 9, 3))
        choices = [u for r in range(1, 3) for u in combinations(z, r)]
    else:
        choices = [(x,) for x in range(1, 5) if (v*x) % 5 in (1, 4)]
    for cs in product(choices, repeat=levels):
        tests = []
        for z in range(1, p*p):
            if z % p:
                if ((p == 3 and (z+v) % 3 == 0)
                        or (p == 5 and (z-v) % 5 in (0, v))):
                    tests.append((0, z))
                tests.extend((s, z*p**s) for s in range(1, 2*levels+2, 2))
        trues = [(0, 1) if p == 3 else (v, 4*v*v)]
        for h, choice in enumerate(cs, start=1):
            scale = p**(2*h)
            if p == 3:
                root = next(x for x in range(v, 9, 3) if x not in choice) * scale
                r = -root*(2*v+root)
                tests.extend((2*h, z*scale) for z in choice)
            else:
                r = scale * (1 if v*choice[0] % 5 == 1 else 4)
                tests.extend((2*h, z*scale) for z in range(1, 25) if z % 5 in choice)
            trues.append((v, r))
        yield trues, tests


def local():
    for p in (3, 5):
        rounds = tr = bad = 0
        for v in range(1, p):
            for trues, tests in families(p, v, 3):
                rounds += 1
                for a, (w, d) in enumerate(trues):
                    require(square(d, p) and (w*w-d) % p, (p, w, d))
                    for s, t in tests:
                        require(square(d+t*(2*w+t), p) == (2*a < s), (p, a, s, t))
                        tr += 1
                for s, t in tests:
                    if not s:
                        continue
                    c = t*(2*v+t)
                    if s % 2:
                        d = -c + p**(s+1)
                    else:
                        d = (c//p**s % p)*p**s
                    require(not square(d, p) and square(d+c, p), (p, v, s, t))
                    for j, x in tests:
                        if j < s:
                            require(not square(d+x*(2*v+x), p), (p, j, s, t, x))
                            bad += 1
        print("prime", p, "families", rounds, "true probes", tr, "trap pairs", bad)


def decision(k, depth):
    # Nonnegative codes are true levels in increasing local order, k is
    # an extra high level. Negative codes are failed states. For each
    # standard gap one can choose a failure passing only that offset.
    axes = tuple(range(-k-1, k+1))
    cells = tuple(product(axes, repeat=2))
    far = sum(1 << i for i, (x, y) in enumerate(cells)
              if min(x, y) < 0 or x+y < k)

    def test(x, j):
        return (0 <= x <= j) or (j < k and x == -j-1)

    probes = sorted({sum(1 << i for i, (x, y) in enumerate(cells)
                         if test(x, a) and test(y, b))
                     for a, b in product(range(k+1), repeat=2)})

    @lru_cache(None)
    def solve(active, left):
        f = active & far
        n = active ^ f
        if not f or not n:
            return True
        if left == 0:
            return False
        if left == 1:
            return any((t & active) in (n, f) for t in probes)
        cuts = {active & t for t in probes} - {0, active}
        for yes in sorted(cuts, key=lambda v: (abs(2*(v & n).bit_count()-n.bit_count()), v)):
            if solve(active ^ yes, left-1) and solve(yes, left-1):
                return True
        return False

    outcome = solve((1 << len(cells))-1, depth)
    solve.cache_clear()
    return outcome


if __name__ == "__main__":
    local()
    for d, q in enumerate((0, 1, 2, 5), start=1):
        bits = "".join("1" if decision(k, d) else "0" for k in range(9))
        print("depth", d, "solvable K=0..8", bits)
        require(bits == "1"*(q+1) + "0"*(8-q), (d, bits))
