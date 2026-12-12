"""Sharpness examples and the programmable pair of fixed matrices."""

from machine import dense, require


def sharp(b, w, s, observable):
    """Two interior masks differing for the first time on the entire exterior."""
    r = w + s
    n = b + r
    require(observable in ("labeled", "delta"))
    require((observable == "labeled" and w) or (observable == "delta" and (b > 1 or w)))

    def row(*items):
        z = [0]*n
        for i, v in items:
            z[i] += v
        return z

    link = [row((i, 1), (i+1, -1)) for i in range(b, n-1)]
    if observable == "labeled":
        inside = [row((b, 1)), row((b, 1), (0, -1))]
        exterior = link + [row((n-1, 1))]
    else:
        x = [1]*(b-1) + [0]*(r+1)
        if w:
            x[b] = 1
        y = x.copy()
        y[b-1] = 1
        inside = [x, y]
        if w or r == 0:
            exterior = [row((i, 1)) for i in range(b-1)] + link
            if w:
                exterior += [row((n-1, 1))]
        else:
            exterior = ([row((i, 1)) for i in range(1, b-1)] +
                        [row((0, 1), (b, -1))] + link + [row((n-1, 1))])
    # Extra inactive columns make x_2,...,x_w genuine crossing row labels.
    inside.extend(row((b+i, 1)) for i in range(1, w))
    a, targets = dense(b, inside + exterior)
    return a, targets, len(inside)


def programmable(q, b, w):
    """d equations inside; one outside. Selectors are pairs of adjacent columns."""
    d, bits = b + w, (q-1).bit_length()
    equations = []
    aux = d

    def block():
        nonlocal aux
        acc = aux
        aux += 1
        equations.append({acc: 1})
        for _ in range(bits):
            copy, double = aux, aux+1
            aux += 2
            equations.append({copy: 1, acc: -1})
            equations.append({double: 1, acc: -1, copy: -1})
            acc = double
            for j in range(d):
                new = aux
                aux += 1
                equations.append({new: 1, acc: -1})
                equations.append({new: 1, acc: -1, j: -1})
                acc = new
        equations.append({acc: 1})

    for _ in range(d):
        block()
    cut = len(equations)
    block()
    require(all(len(eq) <= 3 for eq in equations))
    a, targets = dense(b, [[eq.get(j, 0) for j in range(aux)] for eq in equations])
    return a, targets, cut


def programmable_mask(q, rows):
    """Activate exactly one column per selector, and all copy and endpoint clauses."""
    bits = (q-1).bit_length()
    flags = []
    for row in rows:
        flags.append(1)
        for k in reversed(range(bits)):
            flags.extend((1, 1))
            for value in row:
                bit = (value >> k) & 1
                flags.extend((1-bit, bit))
        flags.append(1)
    return sum(v << i for i, v in enumerate(flags))
