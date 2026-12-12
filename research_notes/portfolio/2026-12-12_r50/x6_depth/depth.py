"""Observer arithmetic and finite probe designs on raw signed endpoint coordinates.

n=3 uses the first three axes of a fixed X6 chart with three zero coordinates.
n=6 uses the entire chart. No operation here creates a final Cell address.
"""
from math import comb


def ceildiv(x, y):
    return -(-x//y)


def validate(n, H, T, M):
    if any(type(k) is not int for k in (n, H, T, M)) or n not in (3, 6) or H < 0 or T < 0 or M < 1:
        raise ValueError("expected n=3 or 6, H,T>=0 and M>=1")


def alphabet(n, H, T, M):
    validate(n, H, T, M)
    W = min(2*H, T+M*ceildiv(T, M)+M-1)
    boundary = min(W, H-ceildiv(2*H-W, n))//M
    sign = min(H//M, ceildiv(T, M)+ceildiv(T, n*M))
    return 1+max(boundary, sign)


def bounded_sum(n, width, lim):
    if width < 0 or lim < 0:
        return 0
    return sum((-1)**j*comb(n, j)*comb(lim-j*(width+1)+n, n)
               for j in range(min(n, lim//(width+1))+1))


def pairs(n, H, T, M, k):
    """Sum of max(0, class size - k + 1); k=1 counts raw points."""
    validate(n, H, T, M)
    if type(k) is not int or k < 1:
        raise ValueError("k must be positive")
    if k == 1:
        return (2*H+1)**n
    J = H-T
    span = M*(k-1)
    W = 2*J-span
    lim = n*(J-span)-T
    return bounded_sum(n, W, lim)+bounded_sum(n, W, lim-1)


def states(n, H, T, M):
    return pairs(n, H, T, M, 1)-pairs(n, H, T, M, 2)


def classes_of_size(n, H, T, M, k):
    a, b, c = (pairs(n, H, T, M, i) for i in (k, k+1, k+2))
    return a-2*b+c


def first_injective(n, H, M):
    validate(n, H, 0, M)
    return max(0, n*(H-M)//(n+1)+1)


def base(x, M):
    h = min(x)
    return tuple(i-h for i in x), h % M, int(sum(x) > 0)


def interval(key, H, T, M):
    """(first depth, total levels, first and last collapsed level indices)."""
    r, residue, b = key
    n, s, R = len(r), sum(r), max(r)
    validate(n, H, T, M)
    split = (-s)//n
    low = max(-H, split+1) if b else -H
    high = H-R if b else min(H-R, split)
    start = low+(residue-low) % M
    if start > high:
        raise ValueError("empty observation fiber")
    total = (high-start)//M+1
    near = -H+T
    far = H-R-T
    if b:
        near = max(near, (T-s)//n+1)
    else:
        far = min(far, (-T-s)//n)
    a = max(0, ceildiv(near-start, M))
    z = min(total-1, (far-start)//M)
    if z <= a:
        a = z = 0
    return start, total, a, z


def encode(x, H, T, M):
    if any(type(i) is not int or abs(i) > H for i in x):
        raise ValueError("expected a signed point in the box")
    key = base(x, M)
    first, _, a, z = interval(key, H, T, M)
    i = (min(x)-first)//M
    return key, i-max(0, min(z, i)-a)


def representative(code, H, T, M):
    key, slot = code
    start, count, a, z = interval(key, H, T, M)
    if type(slot) is not int or not 0 <= slot < count-(z-a):
        raise ValueError("invalid class index")
    h = start+M*(slot if slot <= a else slot+z-a)
    return tuple(v+h for v in key[0])


def transition(code, H, T, M, letter, step):
    """Use the supplied raw signed interface and reduce the remaining horizon."""
    if code is None:
        return None
    if T < 1:
        raise ValueError("no future steps remaining")
    y = step(representative(code, H, T, M), *letter)
    if max(map(abs, y)) > H:
        return None
    return encode(y, H, T-1, M)


def cuts(key, H, M, probes):
    """Class starts in a given base fiber for any prescribed probe list.

    Each probe is a list of (axis, direction, length) runs. An exit is
    observed immediately. All live prefix outputs are observed as well.
    """
    r, _, _ = key
    n, s = len(r), sum(r)
    first, total, _, _ = interval(key, H, 0, M)
    result = {0}
    for word in probes:
        lo, hi = 0, total-1
        x = list(r)
        value = s
        for axis, direction, length in word:
            assert 0 <= axis < n and direction in (-1, 1) and length > 0
            for _ in range(length):
                x[axis] += direction
                value += direction
                oldlo, oldhi = lo, hi
                if direction > 0:
                    hi = min(hi, (H-x[axis]-first)//M)
                    if lo <= hi < oldhi:
                        result.add(hi+1)
                else:
                    lo = max(lo, ceildiv(-H-x[axis]-first, M))
                    if oldlo < lo <= hi:
                        result.add(lo)
                if lo > hi:
                    break
                k = ((-value)//n-first)//M+1
                if lo < k <= hi:
                    result.add(k)
            if lo > hi:
                break
    return sorted(result)


def probe_number(n, H, T, M):
    validate(n, H, T, M)
    if T == 0 or M > H:
        return 0
    C, D = n*(H-M), 2*H-M
    if (n+1)*T <= C:
        return 2*n
    if T > min(C, D):
        return 1
    if 2*T > D:
        return 2
    return max(2, ceildiv(2*C+1, T)-2)


def probes(n, H, T, M):
    k = probe_number(n, H, T, M)
    C, D = n*(H-M), 2*H-M
    if not k:
        return []
    if (n+1)*T <= C:
        return [[(i, sign, T)] for i in range(n) for sign in (-1, 1)]
    if k == 1:
        return [[(0, 1, T)]]
    if k == 2:
        return [[(0, sign, T)] for sign in (-1, 1)]
    assert 2*T <= D
    out = []
    remainders = []
    for sign, need in ((-1, C+1-T), (1, C-T)):
        assert need >= T
        q, r = divmod(need, T)
        axis = int(sign > 0)
        assert q+int(r > 0) <= n
        for j in range(1, q+1):
            out.append([((axis+j) % n, sign, T)])
        if r:
            remainders.append((axis, sign, r))
    if remainders:
        if sum(v for _, _, v in remainders) <= T:
            out.append(remainders)
        else:
            out.extend([v] for v in remainders)
    assert len(out) == k
    return out


def full_by_extrema(n, H, M, programs):
    """Injectivity of the combined full-prefix observation for fixed programs."""
    lows, highs = [0]*n, [0]*n
    up = down = 0
    for word in programs:
        x = [0]*n
        for i, sign, length in word:
            x[i] += sign*length
            lows[i] = max(lows[i], -x[i])
            highs[i] = max(highs[i], x[i])
            up = max(up, sum(x))
            down = max(down, -sum(x))
    C = n*(H-M)
    return (M > H or max(a+b for a, b in zip(lows, highs)) > 2*H-M or
            (sum(lows)+up >= C+1 and sum(highs)+down >= C))


def local_probes(key, H, T, M):
    """Given F_M, match every T-step test with fewest total letters and words."""
    r, _, b = key
    n, R = len(r), max(r)
    validate(n, H, T, M)
    first, count, _, _ = interval(key, H, T, M)
    if count == 1:
        return []
    if b:
        first = -R-first-M*(count-1)
        r = tuple(R-a for a in r)
    s = sum(r)
    # The m=count-1 adjacent cuts are numbered 0..m-1.
    # Each side can reach a prefix/suffix, with a possible central gap.
    m = count-1
    L = min(m, max(0, (T-H-first-1)//M+1))
    P = min(m, max(0, min(ceildiv(H-R+1-T-first, M),
                         ceildiv(1-b-s-T-n*first, n*M))-1))

    def costs(k):
        left = H+first+M*(k-1)+1 if k else 0
        i = max(k, P)
        h = first+(i+1)*M
        right = min(H-R-h+1, 1-b-s-n*h) if i < m else 0
        assert 0 <= left <= T and 0 <= right <= T
        return left+right, left, right

    choices = {min(P, L), L}
    if P < m and L == m:
        choices.add(m-1)
    cost, left, right = min(map(costs, choices))
    i = r.index(0)
    j = next(j for j in range(n) if j != i and r[j] == R)
    direction = 1-2*b
    runs = [run for run in ((j, direction, right), (i, -direction, left)) if run[2]]
    if not runs:
        return []
    return [runs] if cost <= T else [[a] for a in runs]
