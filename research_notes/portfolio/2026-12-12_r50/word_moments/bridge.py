"""Forward map through genuine CWM signatures, compared with a direct matrix product."""
from functools import lru_cache
from itertools import product
import json
from math import lcm, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from capacity import first, lift
from path_check import patch, BLOB

D = 7
DEPTH = D//2


def symbol(a):
    return tuple(tuple((-1)**(i-j-1)*a**(i-j)*prod(range(j+1, i)) if j != i else 1
                       for j in range(i+1)) for i in range(D))


def multiply(X, Y):
    return tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(j, i+1))
                       for j in range(i+1)) for i in range(D))


def run(ports, nmax):
    scale = lcm(*range(1, len(ports)+1))
    codes = {c: scale//i for i, c in enumerate(ports, 1)}
    letters = {c: symbol(a) for c, a in codes.items()}

    @lru_cache(None)
    def term(pattern):
        c = codes[pattern[0]]
        if len(pattern) == 1:
            return first(c)
        return lift(term(pattern[1:]), c)

    def reconstruct(coeffs):
        W = [[0]*(i+1) for i in range(D)]
        for pattern, state in coeffs.items():
            assert state.total == state.count and state.dominant == 1
            if pattern:
                matrix = term(pattern)
                for i in range(1, D):
                    for j in range(i):
                        W[i][j] += state.count*matrix[i][j]
        H = [[int(i == j) for j in range(i+1)] for i in range(D)]
        for i in range(1, D):
            for j in range(i):
                value = sum(W[i][k]*H[k][j] for k in range(j, i))
                H[i][j], rem = divmod(value, i-j)
                assert rem == 0
        return tuple(map(tuple, H))

    @lru_cache(None)
    def data(w):
        return patch.signature(w, DEPTH)

    total = cuts = 0
    for n in range(nmax+1):
        for word in product(ports, repeat=n):
            M = symbol(0)
            for c in word:
                M = multiply(M, letters[c])
            coeffs = data(word)
            assert reconstruct(coeffs) == M
            for cut in range(n+1):
                assert patch.concat(data(word[:cut]), data(word[cut:]), DEPTH) == coeffs
                cuts += 1
            total += 1
    stats = dict(ports=list(ports), common_scale=scale, words=total, cuts=cuts, max_length=nmax)
    if len(ports) == 2:
        P, Q = (reconstruct(data(w)) for w in ((1, 2, 2, 1), (2, 1, 1, 2)))
        assert P[:5] == Q[:5] and P[5][0]-Q[5][0] == 6
        forward, reverse = (reconstruct(data(w)) for w in ((1, 2), (2, 1)))
        assert forward[:3] == reverse[:3] and forward[3][0]-reverse[3][0] == -2
        stats.update(pair_1221_2112_first_dimension=6, pair_entry=6, order_entry=-2)
    return stats


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    cases = [run((1, 2), 8), run(patch.PORTS, 3)]
    print(json.dumps(dict(source_blob=BLOB, dimension=D, depth=DEPTH,
                          cases=cases, calls=patch.CALLS), sort_keys=True, indent=2))
