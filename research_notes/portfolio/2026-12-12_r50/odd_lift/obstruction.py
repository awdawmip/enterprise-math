"""Compute the two Frobenius obstructions without a root list.
This test implements the characteristic change F_p -> F_q by value masks.
The method here takes p>deg(F), p == 1 mod q and zeta in F_p.
The final direct comparison with descent.json uses known fixture roots.
"""
from pathlib import Path
import json

here = Path(__file__).resolve().parent


class Masks:
    def __init__(self, F, p, q, zeta):
        self.F, self.p, self.q, self.zeta = tuple(F), p, q, zeta
        self.n = n = len(F)-1
        assert n < p and F[-1] == 1 and n % q == 0
        assert (p-1) % q == 0 and pow(zeta, q, p) == 1 and zeta != 1
        self.zero = (0,)*n
        self.one = (1,)+(0,)*(n-1)
        self.x = (0, 1)+(0,)*(n-2)
        assert self.power_poly(self.x, p) == self.x
        self.powers = [self.one]
        for i in range(1, 2*n-1):
            self.powers.append(self.polymul(self.powers[-1], self.x))
        self.traces = [self.trace(a) for a in self.powers]
        self.gram = [[self.traces[i+j] for i in range(n)] for j in range(n)]
        self.O = (self.zero,)*n
        self.I = (self.one,)+(self.zero,)*(n-1)

    def polymul(self, a, b):
        n, p = self.n, self.p
        t = [0]*(2*n-1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    t[i+j] += x*y
        for k in range(len(t)-1, n-1, -1):
            if t[k] % p:
                for j, c in enumerate(self.F[:-1]):
                    t[k-n+j] -= c*(t[k] % p)
        return tuple(x % p for x in t[:n])

    def power_poly(self, a, t):
        v = self.one
        while t:
            if t & 1:
                v = self.polymul(v, a)
            a = self.polymul(a, a)
            t //= 2
        return v

    def trace(self, a):
        return sum(self.polymul(a, self.powers[j])[j] for j in range(self.n)) % self.p

    def add(self, A, B, c=1):
        return tuple(tuple((a+b*c) % self.p for a, b in zip(x, y)) for x, y in zip(A, B))

    def pointwise(self, A, B):
        # Multiply in F_p[X,Y]/(F(X),F(Y)).
        n = self.n
        rows = [[0]*n for _ in range(2*n-1)]
        for i, u in enumerate(A):
            if u != self.zero:
                for j, v in enumerate(B):
                    if v != self.zero:
                        t = self.polymul(u, v)
                        for k, x in enumerate(t):
                            rows[i+j][k] += x
        for k in range(2*n-2, n-1, -1):
            for j, x in enumerate(rows[k]):
                if x % self.p:
                    for i, a in enumerate(self.F[:-1]):
                        rows[k-n+i][j] -= a*(x % self.p)
        return tuple(tuple(x % self.p for x in r) for r in rows[:n])

    def power(self, A, t):
        v = self.I
        while t:
            if t & 1:
                v = self.pointwise(v, A)
            t //= 2
            if t:
                A = self.pointwise(A, A)
        return v

    def dot(self, A, B):
        cols = list(zip(*B))
        return tuple(tuple(sum(x*y for x, y in zip(u, v)) % self.p for v in cols) for u in A)

    def add_masks(self, A, B):
        out = [self.O]*self.q
        for i, a in enumerate(A):
            for j, b in enumerate(B):
                k = (i+j) % self.q
                out[k] = self.add(out[k], self.pointwise(a, b))
        return out

    def multiply_masks(self, A, B):
        # K_c is the count matrix of indices contributing c to the dot product.
        K = [self.O]*self.q
        for i, a in enumerate(A):
            g = self.dot(a, self.gram)
            for j, b in enumerate(B):
                c = (i*j) % self.q
                K[c] = self.add(K[c], self.dot(g, b))
        out = [self.I]+[self.O]*(self.q-1)
        for c in range(1, self.q):
            vals = [self.O]*self.q
            for u in range(self.n+1):
                mask = self.add(self.I, self.power(self.add(K[c], self.I, -u), self.p-1), -1)
                vals[c*u % self.q] = self.add(vals[c*u % self.q], mask)
            out = self.add_masks(out, vals)
        return out

    def compute(self):
        n, p, q, zeta = self.n, self.p, self.q, self.zeta
        diff = (tuple(-x % p for x in self.x), self.one)+(self.zero,)*(n-2)
        diag = self.add(self.I, self.power(diff, p-1), -1)
        derivative = tuple((i+1)*a % p for i, a in enumerate(self.F[1:]))
        diag_term = self.power_poly(derivative, p-1-(p-1)//q)
        result = self.add(self.power(diff, (p-1)//q),
                          self.pointwise(diag, (diag_term,)+(self.zero,)*(n-1)))
        M = [self.add(self.I, self.power(self.add(result, self.I, -pow(zeta, i, p)), p-1), -1)
             for i in range(q)]
        P = M
        for _ in range(q-1):
            P = self.multiply_masks(P, M)
        return M, self.add_masks(P, [M[-i] for i in range(q)])

    def equal_columns(self, M):
        mask = list(self.zero)
        for A in M:
            counts = list(self.dot([self.traces[:self.n]], A)[0])
            counts[0] -= self.n
            neq = self.power_poly(counts, self.p-1)
            mask = [(x+u-v) % self.p for x, u, v in zip(mask, self.one, neq)]
        assert self.polymul(mask, mask) == tuple(mask)
        # gcd(F, mask-1)
        a, b = list(self.F), [(x-y) % self.p for x, y in zip(mask, self.one)]
        while b and not b[-1]:
            b.pop()
        while b:
            while len(a) >= len(b):
                c = a[-1]*pow(b[-1], -1, self.p) % self.p
                for j in range(1, len(b)+1):
                    a[-j] = (a[-j]-c*b[-j]) % self.p
                while a and not a[-1]:
                    a.pop()
            a, b = b, a
        return [(x*pow(a[-1], -1, self.p)) % self.p for x in a]

    def reveal(self, M, roots):
        assert tuple(roots) == tuple(range(self.n))
        V = [[pow(x, i, self.p) for i in range(self.n)] for x in roots]
        masks = [self.dot(self.dot(V, A), zip(*V)) for A in M]
        assert all(sum(A[i][j] for A in masks) == 1 for i in roots for j in roots)
        return [[next(a for a in range(self.q) if masks[a][i][j]) for i in roots] for j in roots]


def run():
    p = 13
    F = [0, 7, 6, 6, 4, 11, 1, 0, 3, 1]
    # Replace only X-8 by X-10.
    G = [0, 12, 0, 10, 12, 5, 7, 4, 1, 1]
    results = []
    for poly in [F, G]:
        m = Masks(poly, p, 3, 3)
        A, B = m.compute()
        results.append(dict(F=poly, first_zero=m.equal_columns(A), higher_zero=m.equal_columns(B)))
        if poly == F:
            # This is the only direct use of the known roots of F.
            evidence = json.loads((here/'descent.json').read_text())
            for k, labels in enumerate((A, B)):
                rows = m.reveal(labels, range(9))
                for i, row in enumerate(rows):
                    pol = evidence[i]['obstructions'][k]['labels']
                    observed = [[1, 3, 9].index(sum(x*pow(t, j, p)
                                                  for j, x in enumerate(pol)) % p)
                                for t in range(9)]
                    assert len({(x-y) % 3 for x, y in zip(row, observed)}) == 1
                results[-1][('M', 'M3_minus_M')[k]] = rows
    assert results[0]['first_zero'] == results[0]['higher_zero'] == [1]
    assert results[1]['first_zero'] == [1] and results[1]['higher_zero'] == [3, 1]
    return results


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(run(), sort_keys=True, indent=2))
