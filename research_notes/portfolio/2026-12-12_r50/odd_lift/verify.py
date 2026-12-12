"""Verify every returned lambda-division witness directly.
Uses shared scalar and polynomial arithmetic. No module normal-form solver,
branch-root routines, rank-one extraction, or divisor-addition code is called.
"""
from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from correction import Module, F
from curve import Fn


class Check(Module):
    def formula_norm(self, f):
        # (a+bY+cY^2) has norm a^3+b^3 F+c^3 F^2-3abc F.
        a, b, c = f.row
        v = self.plus(self.power(a, 3), self.product(self.power(b, 3), self.F))
        v = self.plus(v, self.product(self.power(c, 3), self.product(self.F, self.F)))
        abc = self.product(self.product(a, b), c)
        v = self.plus(v, self.product(abc, self.F), self.p-3)
        assert v and f.den and f.den[-1] == 1
        return v, self.power(f.den, 3)

    def check_norm(self, f, G):
        x, y = self.formula_norm(f)
        a, b = G
        assert self.product(x, b) == self.product(y, a)

    def contains(self, mat, row):
        for i in range(3):
            t = self.exact(row[i], mat[i][i])
            row = tuple(self.plus(a, self.product(t, b), self.p-1) for a, b in zip(row, mat[i]))
        assert not any(row)

    def check_div(self, D):
        assert D.den == self.one and len(D.mat) == len(D.inf) == 3
        for i, row in enumerate(D.mat):
            assert row[i][-1] == 1 and not any(row[:i])
            self.contains(D.mat, self.times_row(row, self.identity[1]))
        assert self.degree_D(D) == 0
        assert min(D.inf[1:]) >= 0 and D.inf[0] >= -self.g

    def check_link(self, D, R, h, u):
        # Compare R+h+sigma(u) and D+sigma(R)+u as divisors.
        # At finite places use a single inclusion. The degrees then
        # force equality once the infinity components also agree.
        vh, vu = self.inf_fn(h), self.inf_fn(u)
        assert all(R.inf[i]+vh[i]+vu[i-1] == D.inf[i]+R.inf[i-1]+vu[i] for i in range(3))
        su = self.shift_row(u.row, -1)
        hs = self.times_row(h.row, su)
        prod = self.times_row(self.shift_row(hs, 1), self.shift_row(hs, 2))
        norm = self.times_row(hs, prod)
        assert norm[0] and not norm[1] and not norm[2]
        # r = u / (h sigma(u)). The u denominator cancels.
        t = self.scalar_row(self.times_row(u.row, prod), h.den)
        ratio = self.normalize_function(t, norm[0])
        for a in D.mat:
            z = self.times_row(a, ratio.row)
            for b in R.mat:
                w = self.times_row(z, self.shift_row(b, -1))
                self.contains(R.mat, tuple(self.exact(v, ratio.den) for v in w))

    def away_degree(self, D):
        # Remove all branch factors by a different test from the producer.
        top = self.product(self.product(D.mat[0][0], D.mat[1][1]), D.mat[2][2])
        return len(top)-len(self.gcd(top, self.power(F, self.g)))


def run():
    c = Check(F)
    data = json.loads((here/'chains.json').read_text())
    corr = json.loads((here/'correction.json').read_text())
    assert tuple(data['F']) == F and len(data['chains']) == len(corr['chains']) == 9
    different = 0
    output = []
    for x, (chain, rec) in enumerate(zip(data['chains'], corr['chains'])):
        assert chain['x'] == rec['x'] == x
        assert len(chain['divisions']) == len(rec['lattices']) == 4
        D = c.zero._replace(mat=(((c.neg(x), 1), (), ()),)+c.identity[1:], inf=(-1, 0, 0))
        c.check_div(D)
        support = []
        for link, alt in zip(chain['divisions'], rec['lattices']):
            R = c.decode_div(link['result'])
            c.check_div(R)
            h = Fn(*c.decode(link['norm_solution']))
            k = Fn(*c.decode(alt['norm_solution']))
            G = c.decode(link['G'])
            c.check_norm(h, G)
            c.check_norm(k, G)
            different += c.scalar_row(h.row, k.den) != c.scalar_row(k.row, h.den)
            u = Fn(*c.decode(link['reducing_function']))
            c.check_link(D, R, h, u)
            assert c.away_degree(R) == link['unramified_degree']
            support.append(c.away_degree(R))
            D = R
        output.append(support)
    return dict(links=36, norm_identities=72, genuinely_different_second_solutions=different,
                away_degrees=output, maxima=dict(c.high))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(run(), sort_keys=True, indent=2))
