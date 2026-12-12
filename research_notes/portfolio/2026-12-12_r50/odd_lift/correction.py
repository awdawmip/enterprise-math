"""Recover the full finite order lattice from its residue kernel in one solve."""
from collections import defaultdict
from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from chains import F, Divider
from curve import Div, Fn


class Module(Divider):
    def decode(self, obj):
        if isinstance(obj, (list, tuple)):
            return tuple(self.decode(c) for c in obj)
        assert type(obj) is int and 0 <= obj < self.Q
        t = obj
        value = 0
        for i in range(self.degree):
            value |= (t % self.p) << (self.bits*i)
            t //= self.p
        return value

    def decode_div(self, D):
        return Div(self.decode(D['rows']), self.decode(D['denominator']), tuple(D['infinity']))

    def pivots(self, rows):
        piv = {}
        for a in rows:
            row = list(a)
            for i in range(len(row)):
                x = row[i]
                if not x:
                    continue
                if i in piv:
                    c = self.neg(x)
                    for j in range(i, len(row)):
                        if piv[i][j]:
                            row[j] = self.add(row[j], self.mul(c, piv[i][j]))
                else:
                    v = self.inv(x)
                    piv[i] = tuple(self.mul(v, y) for y in row)
                    break
        return piv

    def finite_lattice(self, blocks, branch):
        N, d = self.N, len(blocks)
        eq = defaultdict(lambda: [0]*(N*d))
        for b, block in enumerate(blocks):
            local = block[4]
            for j, (H, _, _) in enumerate(branch):
                for (l, r), value in local[j].items():
                    for t in range(N):
                        for k, c in enumerate(value):
                            eq[j, l, r, k][b*N+N-1-t] = c
                        value = self.product(value, self.X, H)
        kernel = self.kernel(eq.values(), N*d)
        assert len(kernel) == 3*N and len(eq) == 6*N
        # Column order is increasing block, then decreasing polynomial degree.
        piv = self.pivots(kernel)
        M = []
        for i in range(d):
            j = max((j for j in piv if j//N == i), default=None)
            if j is None:
                row = [()]*d
                row[i] = self.F
            else:
                v = piv[j]
                row = [self.poly(v[k*N:k*N+N][::-1]) for k in range(d)]
            assert row[i][-1] == 1 and not any(row[:i])
            M.append(row)
        assert sum(len(r[i])-1 for i, r in enumerate(M)) == 6*N
        return M, eq

    def normalize_lattice(self, M, weights):
        d = len(M)

        def degree(row):
            return max((len(a)-1+weights[i], i) for i, a in enumerate(row) if a)

        levels = [degree(r) for r in M]
        start = sum(d*m+i for m, i in levels)
        steps = 0
        while len({t for m, t in levels}) < d:
            i, j = next((i, j) for i in range(d) for j in range(d)
                        if i != j and levels[i][1] == levels[j][1] and levels[i][0] >= levels[j][0])
            m, t = levels[i]
            n = levels[j][0]
            c = self.neg(self.mul(M[i][t][-1], self.inv(M[j][t][-1])))
            M[i] = [self.plus(x, y, c, m-n) for x, y in zip(M[i], M[j])]
            assert max(map(len, M[i]))-1 <= 2*self.N-self.N//3
            levels[i] = degree(M[i])
            assert levels[i] < (m, t)
            steps += 1
        mu = [x for x, i in levels]
        assert sum(mu) == 0 and sorted(mu) == sorted(-x for x in mu)
        assert min(mu) >= -2*self.N//3
        budget = start-d*(d-1)//2
        assert steps <= budget
        return mu, steps, budget

    def check_lattice(self, D, x):
        top, bottom, c, branch = self.local_norm(D, x)
        blocks = self.blocks(D, branch, c)
        weights = [b[3] for b in blocks]
        assert all(-self.N <= w <= -self.N//3 for w in weights)
        M, eq = self.finite_lattice(blocks, branch)
        levels, steps, budget = self.normalize_lattice(M, weights)
        for row in M:
            v = []
            for entry in row:
                a = self.quot(entry, self.F)[1]
                v.extend([0]*(self.N-len(a)))
                v.extend(reversed(a))
            assert not any(self.apply(eq.values(), v))
        s = min(levels)
        indices = [i for i, t in enumerate(levels) if t == s]
        mats = []
        for i in indices:
            mat = [0]*9
            for x, block in zip(M[i], blocks):
                if x and len(x)-1+block[3] == s:
                    for idx, v in block[5].items():
                        mat[idx] = self.add(mat[idx], self.mul(x[-1], v))
            mats.append(mat)
        assert not self.kernel(zip(*mats), len(mats))
        A = mats[0]
        i, j = divmod(next(i for i, x in enumerate(A) if x), 3)
        T = [self.mul(A[3*k+j], A[3*i+l]) for k in range(3) for l in range(3)]
        assert len(self.kernel([T[t:t+3] for t in range(0, 9, 3)], 3)) == 2
        aug = [list(row)+[t] for row, t in zip(zip(*mats), T)]
        ker = self.kernel(aug, len(mats)+1)
        assert len(ker) == 1 and ker[0][-1]
        coeff = [self.mul(x, self.neg(self.inv(ker[0][-1]))) for x in ker[0][:-1]]
        out = [[(), (), ()] for _ in range(3)]
        for i, scalar in zip(indices, coeff):
            for pol, block in zip(M[i], blocks):
                b, row = block[:2]
                for k, P in enumerate(row):
                    out[b][k] = self.plus(out[b][k], self.product(pol, P), scalar)
        C = [self.normalize_function(r, blocks[3*b][2]) for b, r in enumerate(out)]
        h = self.fn_ratio(Fn(self.shift_row(C[0].row, 1), C[0].den), C[1])
        assert self.product(self.norm_row(h.row), bottom) == self.product(self.power(h.den, 3), top)
        return dict(weights=weights, levels=levels, reductions=steps, budget=budget,
                    twist=s, extreme=len(indices), entry_degree=max(len(x)-1 for r in M for x in r),
                    norm_solution=self.encode(h))


def run():
    c = Module(F)
    data = json.loads((here/'chains.json').read_text())
    out = []
    for item in data['chains']:
        x = item['x']
        D = c.add_branch(c.zero, x, 1)._replace(inf=(-1, 0, 0))
        rows = []
        for link in item['divisions']:
            check = c.check_lattice(D, x)
            assert check['twist'] == link['twist'] and check['weights'] == link['weights']
            for s, value in link['dimensions']:
                assert sum(max(0, 1+s-u) for u in check['levels']) == value
            rows.append(check)
            D = c.decode_div(link['result'])
        out.append(dict(x=x, lattices=rows))
    # The exact lower extreme is attained by the trivial input.
    neutral = c.check_lattice(c.zero, 0)
    assert neutral['twist'] == -6
    return dict(chains=out, neutral=neutral)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(run(), sort_keys=True, separators=(',', ':')))
