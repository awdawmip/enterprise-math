"""Construct the compatible Hamilton orders in the proof.

Vertices here are sorted tuples of prime indices, with repetitions.
Use coordinates.py to compute H, Q, V positions without listing the shell.
"""
from math import comb


def size(m, k):
    return comb(m+k-1, k)


def reflected(axes, k):
    """The predecessor's reflected path with a specified axis permutation."""
    if k == 0:
        return [()]
    if len(axes) == 1:
        return [(axes[0],)*k]
    path = []
    for a in range(k+1):
        row = reflected(axes[:-1], k-a)
        if a % 2:
            row.reverse()
        path.extend(tuple(sorted(v + (axes[-1],)*a)) for v in row)
    return path


def line(m, d):
    return [(1,)*i + (m,)*(d-i) for i in range(d+1)]


def Q(m, d):
    assert m >= 3
    return line(m, d) + [v for v in H(m, d) if any(1 < i < m for i in v)]


def H(m, k):
    if m <= 3:
        return reflected(tuple(range(1, m+1)), k)
    return H(m-1, k) + [v + (m,)*a for a in range(1, k+1)
                        for v in Q(m-1, k-a)]


def V(j, d):
    """Prepare a final endpoint 1^d j in dimension j by adding j to V."""
    assert j >= 3 and d >= 1
    path = []
    for a in range(d):
        s = d-a
        if j == 3:
            row = reflected((1, 2), s)
            if a % 2 == 0:
                row.reverse()
        else:
            row = Q(j-1, s)
        path.extend(v + (j,)*a for v in row if v != (1,)*s)
    return path + line(j, d)


def prepared(j, k):
    return H(j-1, k) + [v + (j,) for v in V(j, k-1)]


def pointwise(m, k):
    assert m >= 4 and k >= 2
    return prepared(m-1, k) + [v + (m,) for v in H(m, k-1)]


def axes(m, start, end):
    return (start,) + tuple(i for i in range(1, m+1)
                            if i not in (start, end)) + (end,)


def switch_block(m, k, exact):
    """Enter from b_(m-1) if exact, and from pure m-1 otherwise."""
    d = k-1
    base = H(m-1, d) if exact else Q(m-1, d)
    end = reflected(axes(m, m-1, 1), d-1)
    return [v + (m,) for v in base] + [v + (m, m) for v in end]


def one_block(m, k):
    """Each listed residual gets one extra m to make the new block."""
    j, d = m-1, k-1
    assert d >= 2 and j >= 4
    inner = [(1,)*(d-1) + (j,)] + H(j-1, d)
    row = reflected((1, j) + tuple(range(2, j)), d-1)
    inner.extend(v + (j,) for v in reversed(row[1:]))
    bridge = reflected(tuple(range(1, j)) + (m,), d-1)
    bridge.extend(tuple(sorted(v + (j,)))
                  for v in reflected(axes(m, m, 1), d-2))
    inner.extend(v + (m,) for v in reversed(bridge))
    return [v + (m,) for v in inner]


def tail(m, k, uniform=False):
    """The early one-slack tail, optionally preserving global optimum k-1."""
    assert k >= 3
    b = k if uniform and k == 4 else k+1
    assert m >= b
    path = H(b-1, k) if uniform else prepared(b-1, k)
    path.extend(switch_block(b, k, not uniform))
    for i in range(b+1, m+1):
        path.extend(one_block(i, k))
    return path
