"""Comparison graphs for simultaneous signed A3 moves with retained pointers.

Row i is broken in q[i] of K columns when its pointer involution fails to
fix all named layers. Fixed pointer per row, fixed legal representative and
support per scale. Row and column indices in the algorithms start at zero.
"""
from fractions import Fraction


def compile_graph(a3, representatives, supports, edges):
    """Return (impossible, forced_rows, words), edges numbered from scale 1."""
    n = len(representatives)
    assert n == len(supports)
    assert all((1 << i) <= m < (2 << i) for i,m in enumerate(supports))
    assert all(1 <= i < j <= n for i,j in edges)
    words = [[] for _ in range(n)]
    forced = set()
    e,h,mul,inv = a3.e,a3.h,a3.mul,a3.inv
    transpositions = [mul(inv[g],mul(h,g)) for g in representatives]
    # The shared comparisons of any two rows come first in both words.
    for i,j in sorted(edges,reverse=True):
        all_states = 3
        trivial = []
        for r in range(i):
            A = representatives[i-1] if supports[i-1] & (1 << r) else e
            B = representatives[j-1] if supports[j-1] & (1 << r) else e
            x = [mul(inv[B],mul(w,A)) for w in (e,h)]
            full = sum(1 << w for w,t in enumerate(x) if t in (e,transpositions[r]))
            zero = sum(1 << w for w,t in enumerate(x) if t == e)
            all_states &= full
            trivial.append(zero)
        if not all_states:
            return True, frozenset(), tuple(() for _ in range(n))
        if all_states != 3:
            forced.update(r for r,t in enumerate(trivial) if not t & all_states)
        else:
            assert all(t in (1,2) for t in trivial)
            for row,t in zip(words,trivial):
                row.append(t-1)
    return False,frozenset(forced),tuple(tuple(w) for w in words)


def succeeds(data, broken):
    impossible,forced,words = data
    if impossible or not forced.isdisjoint(broken):
        return False
    longest = max((words[i] for i in broken),key=len,default=())
    return all(words[i] == longest[:len(words[i])] for i in broken)


def trie(data):
    """Parent indices precede children. Identical words terminate together."""
    _,forced,words = data
    nodes = [([],[-1,-1])]
    for i,w in enumerate(words):
        if i in forced:
            continue
        at = 0
        for b in w:
            if nodes[at][1][b] < 0:
                nodes[at][1][b] = len(nodes)
                nodes.append(([],[-1,-1]))
            at = nodes[at][1][b]
        nodes[at][0].append(i)
    return nodes


def widths(nodes, masses):
    """Maximum mass of an antichain in each subtree."""
    out = [0]*(len(nodes)+1)
    for v in reversed(range(len(nodes))):
        here,(a,b) = nodes[v]
        out[v] = max(out[a]+out[b],max((masses[i] for i in here),default=0))
    return out


def packing(nodes, masses):
    """Subtree total and maximum integer number of incomparable pairs."""
    size = [0]*(len(nodes)+1)
    pairs = [0]*(len(nodes)+1)
    for v in reversed(range(len(nodes))):
        here,(a,b) = nodes[v]
        z = size[a]+size[b]
        size[v] = z+sum(masses[i] for i in here)
        pairs[v] = min(z//2,size[b]+pairs[a],size[a]+pairs[b])
    return size,pairs


def bounds(data, q, k):
    impossible,forced,words = data
    assert type(k) is int and k >= 0 and len(words) == len(q)
    assert all(type(x) is int and 0 <= x <= k for x in q)
    if impossible:
        return 0,0
    nodes = trie(data)
    lo = max(0,k-sum(q[i] for i in forced)-packing(nodes,q)[1][0])
    left = max((q[i] for i in forced),default=0)
    right = k
    while left < right:
        t = (left+right)//2
        w = widths(nodes,[max(0,x-t) for x in q])[0]
        if w <= k-t:
            right = t
        else:
            left = t+1
    return lo,k-left


def fractional(data, q, k):
    """Rational endpoints for integer row masses, before denominator rounding."""
    impossible,forced,words = data
    if impossible:
        return Fraction(),Fraction()
    nodes = trie(data)
    two = packing(nodes,[2*x for x in q])[1][0]
    lo = max(Fraction(),k-sum(q[i] for i in forced)-Fraction(two,2))
    # For each cardinality keep the largest sum on an antichain.
    f = [[0] for _ in range(len(nodes)+1)]
    for v in reversed(range(len(nodes))):
        here,(a,b) = nodes[v]
        z = [-1]*(len(f[a])+len(f[b])-1)
        for i,x in enumerate(f[a]):
            for j,y in enumerate(f[b]):
                z[i+j] = max(z[i+j],x+y)
        if here:
            if len(z) == 1:
                z.append(0)
            z[1] = max(z[1],max(q[i] for i in here))
        f[v] = z
    t = max((q[i] for i in forced),default=0)
    for j,x in enumerate(f[0]):
        if j >= 2:
            t = max(t,Fraction(x-k,j-1))
    return lo,Fraction(k)-t


def maximize(data, q, k):
    """Each row is a list of broken half-open integer intervals."""
    impossible,forced,words = data
    if impossible:
        return [[(0,x)] if x else [] for x in q]
    t = k-bounds(data,q,k)[1]
    result = [[(0,min(x,t))] if min(x,t) else [] for x in q]
    nodes = trie(data)
    residual = [max(0,x-t) for x in q]
    w = widths(nodes,residual)
    assert w[0] <= k-t
    start = [t]*len(nodes)
    for v,(here,(left,right)) in enumerate(nodes):
        for i in here:
            if residual[i]:
                result[i].append((start[v],start[v]+residual[i]))
        if left >= 0:
            start[left] = start[v]
        if right >= 0:
            start[right] = start[v]+w[left]
    return result


def incomparable_pairs(nodes, masses, need):
    """Allocate a requested number of pairs in compressed form."""
    from collections import deque
    size,cap = packing(nodes,masses)
    assert 0 <= need <= cap[0]
    assigned = [0]*(len(nodes)+1)
    assigned[0] = need
    for v,(_, (a,b)) in enumerate(nodes):
        if size[a] < size[b]:
            a,b = b,a
        if assigned[v] > size[b]:
            assigned[a] = assigned[v]-size[b]
            assert assigned[a] <= cap[a]
    pool = [deque() for _ in range(len(nodes)+1)]
    output = []
    for v,(here,(a,b)) in reversed(list(enumerate(nodes))):
        carry = assigned[v]-assigned[a]-assigned[b]
        while carry:
            i,x = pool[a].popleft()
            j,y = pool[b].popleft()
            w = min(x,y,carry)
            assert w > 0
            output.append((i,j,w))
            carry -= w
            if x > w:
                pool[a].appendleft((i,x-w))
            if y > w:
                pool[b].appendleft((j,y-w))
        if len(pool[a]) < len(pool[b]):
            a,b = b,a
        if a >= 0:
            pool[v] = pool[a]
            pool[v].extend(pool[b])
        pool[v].extend((i,masses[i]) for i in here if masses[i])
    assert sum(w for i,j,w in output) == need
    return output


def minimize(data, q, k):
    impossible,forced,words = data
    if impossible:
        return [[(0,x)] if x else [] for x in q]
    result = [[] for x in q]
    first = min(k,sum(q[i] for i in forced))
    at = 0
    for i in sorted(forced):
        size = q[i]
        if size:
            offset = at % first
            cut = min(first-offset,size)
            result[i].append((offset,offset+cut))
            if size > cut:
                result[i].append((0,size-cut))
            at += size
    at = first
    need = k-first-bounds(data,q,k)[0]
    for i,j,w in incomparable_pairs(trie(data),q,need):
        result[i].append((at,at+w))
        result[j].append((at,at+w))
        at += w
    for i,r in enumerate(result):
        r.sort()
        rest = q[i]-sum(b-a for a,b in r)
        assert rest >= 0
        at = 0
        for a,b in r+[(k,k)]:
            delta = min(rest,a-at)
            if delta:
                r.append((at,at+delta))
                rest -= delta
            at = b
        assert not rest
        r.sort()
    return result


def score(data, q, k, result):
    """Recheck a compact realization directly, without antichain or pair DP."""
    events = []
    for i,(x,r) in enumerate(zip(q,result,strict=True)):
        assert x == sum(b-a for a,b in r)
        edge = 0
        for a,b in r:
            assert edge <= a < b <= k
            edge = b
            events += [(a,1,i),(b,0,i)]
    at = total = 0
    broken = set()
    for u,begin,i in sorted(events):
        if at != u and succeeds(data,broken):
            total += u-at
        if begin:
            broken.add(i)
        else:
            broken.remove(i)
        at = u
    assert not broken
    return total+(k-at)*succeeds(data,broken)


def product_probability(data,q,k):
    """Probability when the rows choose their labels independently."""
    impossible,forced,words = data
    if impossible:
        return Fraction()
    if k <= 0:
        raise ValueError("sampling requires positive row totals")
    nodes = trie(data)
    root = [(1,1)]*(len(nodes)+1)
    for v,(here,(a,b)) in reversed(list(enumerate(nodes))):
        x,p = root[a]
        y,r = root[b]
        none = x*y
        good = p*y+(r-y)*x
        for i in here:
            none *= k-q[i]
            good *= k
        root[v] = none,good
    total = root[0][1]
    for i in forced:
        total *= k-q[i]
    return Fraction(total,k**len(words))
