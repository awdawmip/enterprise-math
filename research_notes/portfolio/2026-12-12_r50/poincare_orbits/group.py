"""Integral coker of all repaired observations. Factors here need not be Smith ordered."""
from arithmetic import factors, valuation


def cyclic_prediction(m, h, g, rank2, increase):
    a = m-h-rank2
    assert a >= 0 and increase in (0, 1)
    if not g:
        assert a >= increase
        return h, [2]*(a-increase)
    shift = increase-int(g % 2 != 0)
    assert shift in (0, 1) and shift <= a
    return h-1, [2]*(a-shift)+[g*(1 << shift)]


def elementary(cyclic):
    return sorted(p**valuation(x, p) for x in cyclic for p in factors(x))


def determinant(mat):
    A = list(map(list, mat))
    n = len(A)
    prev = sign = 1
    for i in range(n-1):
        k = next(j for j in range(i, n) if A[j][i])
        if i != k:
            A[i], A[k] = A[k], A[i]
            sign = -sign
        x = A[i][i]
        for j in range(i+1, n):
            for t in range(i+1, n):
                A[j][t], rem = divmod(x*A[j][t]-A[j][i]*A[i][t], prev)
                assert rem == 0
            A[j][i] = 0
        prev = x
    return sign*A[-1][-1]


def mul(A, B):
    def dot(x, y):
        assert len(x) == len(y)
        return sum(a*b for a, b in zip(x, y))

    return [[dot(row, v) for v in zip(*B)] for row in A]


def reduce_certificate(rec):
    A, U, V = (rec[k] for k in ('matrix', 'left_rows', 'right_basis'))
    assert abs(determinant(V)) == 1
    AV = mul(A, V)
    D = mul(U, AV)
    n = len(V)
    r = len(D)
    assert all(row[i] > 0 and all(j == i or x == 0 for j, x in enumerate(row))
               for i, row in enumerate(D))
    diag = [D[i][i] for i in range(r)]
    assert all(all(x % a == 0 for a, x in zip(diag, row)) and not any(row[r:]) for row in AV)
    assert all(len(row) == n for row in AV)
    return diag, mul(rec['euler'], V)
