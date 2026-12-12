"""Couplings of local masks 0=neither, 1=e, 2=h, 3=both.

All inputs are integer multiplicities with the same total. Output rows are
lists of disjoint half-open intervals (first, end, mask) in [0,total).
The number of intervals per row is bounded independently of the total.
"""


def validate(rows):
    if not rows:
        raise ValueError("at least one retained shell is required")
    total = sum(rows[0])
    if any(len(r) != 4 or sum(r) != total or any(type(t) is not int or t < 0 for t in r)
           for r in rows):
        raise ValueError("need four nonnegative integer counts per row, same total")
    return total


def flow(a, b):
    """Maximum number of disjoint cross-shell pairs of opposite singletons."""
    sa, sb = sum(a), sum(b)
    return min(sa, sb, sa+sb-max(x+y for x, y in zip(a, b, strict=True)))


def bounds(rows):
    total = validate(rows)
    z, a, b, c = zip(*rows)
    low = max(0, total-sum(z)-flow(a, b))
    high = min(total-max(z), min(x+w for x, w in zip(a, c)) + min(y+w for y, w in zip(b, c)))
    return low, high


def fill(amount, limits):
    """Assign a total to the given capacities, in the given order."""
    out = []
    for cap in limits:
        assert cap >= 0
        v = min(cap, amount)
        out.append(v)
        amount -= v
    assert amount == 0
    return out


def circular(start, size, period, offset, mask):
    """Place an interval of length <= period on a circle, cut at zero."""
    if not size:
        return []
    assert 0 < size <= period
    i = start % period
    j = min(size, period-i)
    pieces = [(offset+i, offset+i+j, mask)]
    if j < size:
        pieces.append((offset, offset+size-j, mask))
    return pieces


def complete(row, pieces):
    """Fill the unassigned positions with the marginal counts left over."""
    total = sum(row)
    rest = list(row)
    for i, j, t in pieces:
        assert 0 <= i < j <= total and 0 <= t < 4
        rest[t] -= j-i
    assert min(rest) >= 0
    out = []
    at = 0
    for left, right, mask in sorted(pieces)+[(total, total, 0)]:
        assert at <= left
        for t in range(4):
            step = min(left-at, rest[t])
            if step:
                out.append((at, at+step, t))
                rest[t] -= step
                at += step
        assert at == left
        if right > left:
            out.append((left, right, mask))
        at = right
    assert sum(rest) == 0
    return tuple(out)


def pair_counts(a, b, need):
    """Return p,q with sums need, p<=a, q<=b, p_i+q_i<=need."""
    safe = [min(x, max(0, need-y)) for x, y in zip(a, b)]
    used = min(need, sum(safe))
    p = fill(used, safe)
    extra = fill(need-used, [min(need,x)-u for x,u in zip(a,p)])
    p = [u+v for u,v in zip(p,extra)]
    q = fill(need, [min(y,need-u) for y,u in zip(b,p)])
    return p, q


def minimize(rows):
    """Attain the smallest number of successes."""
    total = validate(rows)
    z, a, b, _ = zip(*rows)
    first = min(total, sum(z))
    need = min(total-first, flow(a,b))
    p, q = pair_counts(a,b,need)
    up = vp = shift = 0
    for u,v in zip(p,q):
        up += u
        shift = max(shift, up-vp)
        vp += v
    result = []
    zp = up = vp = 0
    for row,z0,u,v in zip(rows,z,p,q):
        pieces = (circular(zp,z0,first,0,0)
                  + circular(up,u,need,first,1)
                  + circular(vp+shift,v,need,first,2))
        result.append(complete(row,pieces))
        zp += z0
        up += u
        vp += v
    return tuple(result)


def maximize(rows):
    """Attain the largest number of successes."""
    high = bounds(rows)[1]
    left = min(high, min(a+c for z,a,b,c in rows))
    right = high-left
    result = []
    for row in rows:
        z,a,b,c = row
        u,v = min(a,left), min(b,right)
        fixed = [(0,u,1), (u,left,3), (left,left+v,2), (left+v,high,3)]
        result.append(complete(row,[(i,j,t) for i,j,t in fixed if i < j]))
    return tuple(result)


def plan(rows, goal):
    """Determine an exact intersection histogram. Return its allocation or None."""
    total = validate(rows)
    if len(goal) != 4 or any(type(x) is not int or x < 0 for x in goal) or sum(goal) != total:
        raise ValueError("goal requires four counts with the same total as the rows")
    Z,A,B,C = goal
    z,a,b,c = zip(*rows)
    sa,sb = sum(a),sum(b)
    need = max(0,Z-sum(z))
    x,y = [min(v,A) for v in a],[min(v,B) for v in b]
    high_a,high_b = min(sum(x),sa-need),min(sum(y),sb-need)

    def requirements(L):
        t = [max(0,total-Z-w,L+need-sa-sb+u+v) for u,v,w in zip(a,b,c)]
        low_a = max(A,sum(max(0,h-v) for h,v in zip(t,y)))
        low_b = max(B,sum(max(0,h-u) for h,u in zip(t,x)))
        return t,low_a,low_b

    t0,p0,q0 = requirements(0)
    L = max(sum(t0),p0+q0)
    t,low_a,low_b = requirements(L)
    if (any(h > u+v for h,u,v in zip(t,x,y)) or sum(t) > L
            or low_a > high_a or low_b > high_b or not (low_a+low_b <= L <= high_a+high_b)):
        return None

    U = max(low_a,L-high_b)
    V = L-U
    low = [max(0,h-v) for h,v in zip(t,y)]
    high = [min(h,u) for h,u in zip(t,x)]
    U0 = max(sum(low),sum(t)-V)
    add = fill(U0-sum(low), [r-l for l,r in zip(low,high)])
    u = [k+j for k,j in zip(low,add)]
    v = [k-j for k,j in zip(t,u)]
    ua = fill(U-sum(u), [i-j for i,j in zip(x,u)])
    vb = fill(V-sum(v), [i-j for i,j in zip(y,v)])
    u = [i+j for i,j in zip(u,ua)]
    v = [i+j for i,j in zip(v,vb)]
    return L,u,v


def realize(rows, goal):
    """Construct an exact integer realization if the four requested counts work."""
    assignment = plan(rows,goal)
    if assignment is None:
        return None
    Z,A,B,C = goal
    L,u,v = assignment
    remaining = [(z,a-i,b-j,c-A-B-C+i+j) for (z,a,b,c),i,j in zip(rows,u,v)]
    assert bounds(remaining)[0] == 0
    fail = minimize(remaining)
    filled = []
    up = vp = 0
    for row,w,i,j in zip(rows,fail,u,v):
        pieces = list(w) + circular(up,i,A,Z,1) + circular(vp,j,B,Z+A,2)
        filled.append(complete(row,pieces))
        up += i
        vp += j
    return tuple(filled)


def histogram(rows, matrix):
    """Check marginal counts and simultaneous witnesses by a sweep of endpoints."""
    total = validate(rows)
    changes = []
    for row,pieces in zip(rows,matrix,strict=True):
        tally = [0]*4
        edge = 0
        for i,j,t in pieces:
            assert i == edge and i < j <= total and 0 <= t < 4
            edge = j
            tally[t] += j-i
            changes.append((i,1-(t&1),1-(t>>1)))
            changes.append((j,(t&1)-1,(t>>1)-1))
        assert edge == total and tuple(tally) == tuple(row)
    bad0 = bad1 = at = 0
    answer = [0]*4
    for j,da,db in sorted(changes):
        answer[(bad0==0)+2*(bad1==0)] += j-at
        bad0 += da
        bad1 += db
        at = j
    assert at == total and bad0 == bad1 == 0
    return tuple(answer)


def spectrum(rows):
    """The possible integer success sizes, as one or two finite ranges."""
    lo,hi = bounds(rows)
    k = sum(rows[0])
    active = [r for r in rows if r[3] != k]
    if len(active) >= 2 and all(z == c == 0 for z,a,b,c in active):
        if len(active) == 2:
            assert (hi-lo) % 2 == 0
            return (range(lo,hi+1,2),)
        if hi == k and lo < k:
            assert lo <= k-2
            return (range(lo,k-1), range(k,k+1))
    return (range(lo,hi+1),)


def pointed(rows):
    """Two sharp event intervals for the row types allowed by retained pointers.

    Returns None for general masks outside the theorem.
    """
    k = validate(rows)
    if any(a*b or z*c for z,a,b,c in rows):
        return None
    result = []
    for j in (1,2):
        heights = [r[j]+r[3] for r in rows]
        result.append((max(0,k-sum(k-x for x in heights)),min(heights)))
    return tuple(result)


def pointed_goal(rows, success):
    """Choose a feasible four-count histogram for a prescribed success count."""
    (l0,h0),(l1,h1) = pointed(rows)
    k = sum(rows[0])
    if not max(l0,l1) <= success <= min(k,h0+h1):
        return None
    e,h = min(h0,success),min(h1,success)
    return k-success,success-h,success-e,e+h-success
