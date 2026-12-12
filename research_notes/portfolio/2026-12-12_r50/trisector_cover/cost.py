"""Two-row cyclic transfer. q is an odd prime >= 5 and d excludes 0,+1,-1."""
from functools import lru_cache
from math import gcd, isqrt


def orbit(q, d):
    x = d % q
    r = pow(x, -1, q)
    return min(x, q-x, r, q-r)


def charts(q, d):
    limit = isqrt(q)
    result = set()
    for t in range(1, limit+1):
        x = (d*t) % q
        y = min(x, q-x)
        if y <= limit and gcd(y, t) == 1:
            result.add((min(y, t), max(y, t)))
    return sorted(result)


def short_upper(q, u, v):
    if u % 2 == v % 2:
        k = (u+1)*(v+1)//4
        return (2*q+u+v)*k//(4*k-1)+1
    return (q+u+v)//2+1


def odd_parameter(q, d):
    return min((u+1)*(v+1)-1 for v in range(1, q, 2) for a in [d*v % q]
               for u in [a if a % 2 else q-a])


def exact(q, d, fixed):
    """Exact fixed or adaptive cost. Worst-case time and space exponential in sqrt(q)."""
    u, v = min(charts(q, d), key=lambda pair: sum(pair))
    w = u+v
    shape = ((0, 0), (1, u), (1, v), (0, w))
    delta = sorted({(a ^ b, i-j) for a, i in shape for b, j in shape if i > j})
    length = 2*w if fixed else w
    size = 1 << (2*length)
    sentinel = 2*q+1

    @lru_cache(None)
    def local(window):
        # Bit 2*i+j denotes a center in row j, i columns before the newest.
        def signature(row, back):
            out = 0
            for a, i in shape:
                if window & (1 << (2*(back+i)+(row ^ a))):
                    out |= 1 << (2*((back+i) % q)+(row ^ a))
            return out

        holes = 0
        for row in (0, 1):
            s = signature(row, 0)
            if fixed and any(s == signature(row ^ a, i) for a, i in delta):
                return -1
            if not s:
                holes |= 1 << row
        return holes

    optimum = sentinel
    for start in range(size):
        states = {(start, 0, 0): 0}
        for t in range(q):
            if not states:
                break
            after = {}
            # In the last 'length' steps the final memory has to equal start.
            choices = range(4) if t+length < q else ((start >> (2*(q-1-t))) & 3,)
            for (window, holes, inside), price in states.items():
                for col in choices:
                    x = (window << 2) | col
                    blank = local(x)
                    if blank < 0:
                        continue
                    h = holes+blank.bit_count()
                    if h > (1 if fixed else 4):
                        continue
                    j = inside
                    if not fixed:
                        j += sum((blank >> a) & 1 for a, i in shape if i == t)
                    z = price+col.bit_count()
                    key = (x % size, h, j)
                    if z < optimum and z < after.get(key, sentinel):
                        after[key] = z
            states = after
        for (window, holes, inside), price in states.items():
            if window == start and (holes < 4 or inside == 2):
                optimum = min(optimum, price)
    assert optimum < sentinel
    return optimum if fixed else optimum+2
