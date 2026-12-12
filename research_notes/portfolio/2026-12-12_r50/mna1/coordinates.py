"""Exact rank/select on exponent vectors for H, Q and V, without enumeration."""
from math import comb


def size(m, k):
    return comb(m+k-1, m-1)


def offset(m, k, a):
    return size(m, k) - size(m, k-a)


def layer(m, k, r, skip):
    """Largest a with B_a - skip*a <= r, including k=0."""
    low, high = 0, k
    while low < high:
        a = (low + high + 1)//2
        if offset(m, k, a) - skip*a <= r:
            low = a
        else:
            high = a-1
    return low


def h_rank(v, k):
    m, a = len(v), v[-1]
    if m == 1:
        return 0
    s = k-a
    if a == 0:
        return h_rank(v[:-1], s)
    if m >= 4:
        p = q_rank(v[:-1], s)
    else:
        p = h_rank(v[:-1], s)
        if a % 2:
            p = size(m-1, s)-1-p
    return offset(m, k, a) + p


def h_select(m, k, r):
    if m == 1:
        return (k,)
    a = layer(m, k, r, 0)
    s = k-a
    p = r-offset(m, k, a)
    if m >= 4 and a:
        return q_select(m-1, s, p) + (a,)
    if a % 2:
        p = size(m-1, s)-1-p
    return h_select(m-1, s, p) + (a,)


def q_hole(m, k, a):
    return 0 if a == 0 or (m == 3 and a % 2 == 0) else k-a


def q_rank(v, k):
    m, a = len(v), v[-1]
    if a+v[0] == k:
        return k-a
    rank = h_rank(v, k)
    hole = offset(m, k, a) + q_hole(m, k, a)
    return k+1 + rank-a-int(rank > hole)


def q_select(m, k, r):
    if r <= k:
        return (r,) + (0,)*(m-2) + (k-r,)
    r -= k+1
    a = layer(m, k, r, 1)
    rank = r+a
    hole = offset(m, k, a) + q_hole(m, k, a)
    return h_select(m, k, rank + int(rank >= hole))


def v_hole(j, d, a):
    return 0 if j == 3 and a % 2 else d-a


def v_rank(v, d):
    j, a = len(v), v[-1]
    if a+v[0] == d:
        return size(j, d)-1-a
    s = d-a
    if j == 3:
        p = v[1] if a % 2 else s-v[1]
    else:
        p = q_rank(v[:-1], s)
    return offset(j, d, a)-a + p-int(p > v_hole(j, d, a))


def v_select(j, d, r):
    last = size(j, d)-d-1
    if r >= last:
        i = r-last
        return (i,) + (0,)*(j-2) + (d-i,)
    a = layer(j, d, r, 1)
    s = d-a
    p = r+a-offset(j, d, a)
    p += int(p >= v_hole(j, d, a))
    if j == 3:
        b = p if a % 2 else s-p
        return s-b, b, a
    return q_select(j-1, s, p) + (a,)


def rank(kind, v):
    m, k = len(v), sum(v)
    assert m >= (1 if kind == "H" else 3) and all(x >= 0 for x in v)
    return {"H": h_rank, "Q": q_rank, "V": v_rank}[kind](tuple(v), k)


def select(kind, m, k, r):
    assert m >= (1 if kind == "H" else 3) and k >= 0
    assert 0 <= r < size(m, k)
    return {"H": h_select, "Q": q_select, "V": v_select}[kind](m, k, r)
