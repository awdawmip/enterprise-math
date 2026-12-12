"""Rational and integer elimination for the leading commutator directions."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
import json


def act(row, letter):
    n = len(row)-1
    result = [0]*(n+3)
    for j, c in enumerate(row):
        if letter == 'A':
            result[j+2] += (n+1-j)*c
            result[j+1] -= (n+2-j)*c
        else:
            assert letter == 'B'
            result[j] += (j+1)*c
            result[j+1] -= (j+2)*c
    return tuple(result)


def vector(word):
    row = (1,)
    for x in word:
        row = act(row, x)
    return row


def select(words):
    pivots, keep = {}, []
    for w in words:
        row = list(map(Fraction, vector(w)))
        for i in range(len(row)):
            t = row[i]
            if not t:
                continue
            if i in pivots:
                row = [a-t*b for a, b in zip(row, pivots[i])]
            else:
                pivots[i] = [a/t for a in row]
                keep.append(w)
                break
    return keep


@lru_cache(None)
def basis(k):
    assert k >= 3 and k % 2
    if k <= 11:
        words = [''.join(t) for t in product('AB', repeat=(k-3)//2)]
    else:
        words = [s+x for s in basis(k-2) for x in 'AB']
    out = select(words)
    assert len(out) == {3: 1, 5: 2, 7: 3, 9: 6}.get(k, k-2)
    return out


def determinant(rows):
    a = list(map(list, rows))
    n = len(a)
    prev, sign = 1, 1
    for j in range(n-1):
        if not a[j][j]:
            i = next(i for i in range(j+1, n) if a[i][j])
            a[i], a[j] = a[j], a[i]
            sign *= -1
        for i in range(j+1, n):
            for l in range(j+1, n):
                value, rem = divmod(a[j][j]*a[i][l]-a[i][j]*a[j][l], prev)
                assert not rem
                a[i][l] = value
        prev = a[j][j]
    return a[-1][-1]*sign


if __name__ == '__main__':
    rows = [vector(s) for s in basis(11)]
    det = determinant(rows)
    assert det != 0
    print(json.dumps(dict(words=basis(11), rows=rows, determinant=det), indent=2))
