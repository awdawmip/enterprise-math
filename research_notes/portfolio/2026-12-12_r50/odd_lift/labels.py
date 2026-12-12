"""Sum the actual lifts, descend, then compute the label gcds.
Also force the last layer by replacing the first lift compatibly.
"""
from pathlib import Path
import json
import sys
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from correction import Module, F
from curve import Fn


class Labels(Module):
    def formal_sum(self, Ds):
        # Product in O[Z] of the three HNF basis rows as coefficients.
        acc = [self.identity[0]]
        den = self.one
        inf = [0, 0, 0]
        direct = self.zero
        for D in Ds:
            inf = [x+y for x, y in zip(inf, D.inf)]
            den = self.product(den, D.den)
            out = [((), (), ())]*(len(acc)+2)
            for i, row in enumerate(acc):
                for j, g in enumerate(D.mat):
                    out[i+j] = tuple(self.plus(v, u) for v, u in
                                     zip(out[i+j], self.times_row(row, g)))
            acc = out
            direct = self.sum_D(direct, D)
        formal = self.hermite(acc, den, tuple(inf))
        assert direct == formal
        return formal

    def weights(self):
        vals = [(-9, 9, 0)]
        for i in range(5):
            v = vals[-1]
            w = (0, v[1], v[1]+v[2])
            a, rem = divmod(sum(w), 3)
            if i == 4:
                assert rem
                break
            assert not rem
            vals.append(tuple(t-a for t in w))
            assert self.lam(self.zero._replace(inf=vals[-1])) == self.zero._replace(inf=v)
        return vals

    def zero_class(self, D):
        assert self.degree_D(D) == 0
        rows, den, sizes = self.reduced_basis(D)
        for row, (w, _, _) in zip(rows, sizes):
            if w == 0:
                f = self.normalize_function(row, den)
                assert self.sum_D(D, self.principal(f)) == self.zero
                return f
        raise ArithmeticError('expected a principal divisor')

    def known_classes(self, D):
        out = [D]
        for _ in range(4):
            D, _ = self.reduce_D(self.lam(D))
            out.append(D)
        return out[::-1]

    def label(self, D, W):
        Z = self.lam(D)
        Z = Z._replace(inf=tuple(x-y for x, y in zip(Z.inf, W)))
        f = self.zero_class(Z)
        # f=1/h. At every branch v(f)=0, hence the a=0 term gives the value.
        a = self.residue(f.row[0], f.den, self.F)
        cube = self.power(a, 3, self.F)
        assert len(cube) == 1
        gamma = self.root((self.inv(cube[0]),), self.X)
        values = ()
        for H, w in self.groups(*self.push(D)):
            other = self.exact(self.F, H)
            mask = self.product(other, self.reciprocal(other, H), self.F)
            values = self.plus(values, mask, pow(self.zeta, w % 3, self.p))
        values = self.product(values, self.product(a, gamma, self.F), self.F)
        assert self.power(values, 3, self.F) == self.one
        factors = [self.gcd(self.F, self.plus(values, (self.neg(z),)))
                   for z in (1, 3, 9)]
        assert all(all(v < self.p for v in H) for H in factors)
        assert self.product(factors[0], self.product(factors[1], factors[2])) == self.F
        return dict(W=W, D=self.div_obj(D), reciprocal=self.encode(f), labels=self.encode(values),
                    factors=factors, split=any(1 < len(H) < len(F) for H in factors))

    def separate(self, D):
        out = []
        for E, W in zip(self.known_classes(D), self.weights()):
            row = self.label(E, W)
            out.append(row)
            if row["split"]:
                return out
        raise ArithmeticError('no separation')


def run():
    c = Labels(F)
    data = json.loads((here/'chains.json').read_text())
    Ds = [c.decode_div(row['divisions'][-1]['result']) for row in data['chains']]
    formal = c.formal_sum(Ds)
    D, u = c.reduce_D(formal)
    steps = c.separate(D)
    # Desired sum E=P_0-infinity_1 satisfies lambda E=W_5.
    target = c.add_branch(c.zero, 0, 1)._replace(inf=(0, -1, 0))
    assert c.lam(target) == c.zero._replace(inf=c.weights()[-1])
    replacement, _ = c.reduce_D(c.sum_D(Ds[0], c.sum_D(target, c.opposite(D))))
    test = c.known_classes(replacement)
    start = c.add_branch(c.zero, 0, 1)._replace(inf=(-1, 0, 0))
    c.zero_class(c.sum_D(test[0], c.opposite(start)))
    # Sum class after replacement is computed from the already verified sum.
    late, _ = c.reduce_D(c.sum_D(D, c.sum_D(replacement, c.opposite(Ds[0]))))
    c.zero_class(c.sum_D(late, c.opposite(target)))
    forced = c.separate(late)
    assert len(forced) == 5
    return dict(formal=c.div_obj(formal), reducing_function=c.encode(u),
                original=steps, replacement=c.div_obj(replacement), late=forced,
                maxima=dict(c.high))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(run(), sort_keys=True, separators=(',', ':')))
