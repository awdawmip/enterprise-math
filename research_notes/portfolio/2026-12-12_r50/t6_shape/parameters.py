"""Exact dual map for the p=11 horizontal signature. No CAS is needed.

Generate a C++ header on stdout after checking all matrix identities.
"""
if not __debug__:
    raise RuntimeError("Do not use -O")

P = 11
M = P**6
CAP = 2331
WEIGHTS = [P*r-1 for r in range(1, P)]

T = [
    [-1983, 367, -1219, -1030, -664, -1804, 793, 999, -795, -2254],
    [-675, -1124, -3422, 350, 2906, -4103, -2096, -373, -1522, 1622],
    [-5875, 1248, -7659, -4890, -2073, -1793, -4066, 1499, 3046, 2116],
    [-3870, 6733, -5285, -3310, 3387, -2321, 2830, -7849, 981, -437],
    [-7562, 3765, -12302, -11888, 7356, -6655, -7768, -4000, 6342, -12300],
    [-10741, -4485, -7561, -9655, -1818, 2002, -11332, -2218, -7529, -2972],
    [-10701, 5490, -2546, 848, 4993, -11088, 4315, 4042, 14192, 267],
    [-4291, -1777, -11861, -14856, 3856, -18062, -1030, -13549, 6038, -1074],
    [249, -6404, -15533, 2253, 17987, -11792, 2260, 10176, 13361, -20103],
    [-14248, 15283, -4618, -19433, 8499, 4796, -15795, 7654, 8918, 5182],
]
U = [
    [45, 63, 67, -58, 54, -141, -110, 19, -4, 9],
    [231, 154, 42, 29, 133, -136, -25, -70, -66, 6],
    [12, -31, -208, -98, 31, 26, 68, 21, -42, 18],
    [-213, 181, 44, 2, 125, -12, 73, -108, -45, -78],
    [-132, 54, -167, 88, -103, 68, 4, 21, 66, 56],
    [-251, -216, 34, 109, -84, 78, -27, -18, 56, 14],
    [214, -215, -15, 145, -213, 40, -28, 65, 83, 33],
    [316, 32, 43, -57, -70, -41, -37, -1, 34, 49],
    [-343, -161, 71, -47, 45, -12, 56, 10, 3, -21],
    [-121, 56, 51, 37, -124, 11, -3, 37, 15, 32],
]


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col, strict=True))
             for col in zip(*b, strict=True)] for row in a]


def inv_mod(a):
    n = len(a)
    z = [row+[int(i == j) for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        k = next(k for k in range(i, n) if z[k][i] % P)
        z[i], z[k] = z[k], z[i]
        inv = pow(z[i][i], -1, M)
        z[i] = [x*inv % M for x in z[i]]
        for j in range(n):
            if i != j:
                z[j] = [(x-z[j][i]*y) % M for x, y in zip(z[j], z[i])]
    return [row[n:] for row in z]


def parameters():
    identity = [[M*int(i == j) for i in range(10)] for j in range(10)]
    assert matmul(T, U) == matmul(U, T) == identity
    h = [[pow(r, -j, M) for j in range(1, 7)] for r in range(1, P)]
    c = [[v % M for v in row] for row in matmul(inv_mod(h[:6]), T[:6])]
    assert all(all(v % (P**(6-j)) == 0 for v in row)
               for j, row in enumerate(c, 1))
    assert [[v % M for v in row] for row in matmul(h, c)] == [
        [v % M for v in row] for row in T]
    lower = [max([0]+[-(t//w) for t, w in zip(col, WEIGHTS)]) for col in zip(*T)]
    upper = [max([0]+[-(-t//w) for t, w in zip(col, WEIGHTS)]) for col in zip(*T)]
    for i in range(10):
        for j, w in enumerate(WEIGHTS):
            assert -lower[i]*w <= T[j][i] <= upper[i]*w
        assert 2*CAP*(lower[i]+upper[i]) < M
    return c, lower, upper


def header():
    c, lower, upper = parameters()

    def vec(s):
        return "{"+", ".join(map(str, s))+"}"

    def mat(s):
        return "{\n    "+",\n    ".join(map(vec, s))+"\n}"

    return "\n".join((
        "constexpr int T[10][10] = "+mat(T)+";",
        "constexpr int U[10][10] = "+mat(U)+";",
        "constexpr int coeff[6][10] = "+mat(c)+";",
        "constexpr int lower[10] = "+vec(lower)+";",
        "constexpr int upper[10] = "+vec(upper)+";",
    ))


if __name__ == "__main__":
    print(header())
