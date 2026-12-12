"""Check whether the first new level can descend to the preceding field."""
from pathlib import Path
import sys
import json
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from labels import Labels, F


class Descent(Labels):
    def frobenius(self, D, exponent):
        def transform(poly):
            return tuple(self.exp(x, self.p**exponent) for x in poly)
        return D._replace(mat=tuple(tuple(transform(x) for x in row) for row in D.mat),
                          den=transform(D.den))

    def check(self, D, exponent):
        conjugate = self.frobenius(D, exponent)
        delta = self.sum_D(conjugate, self.opposite(D))
        assert self.degree_D(delta) == 0
        _, _, basis = self.reduced_basis(delta)
        smallest = min(t[0] for t in basis)
        assert smallest >= 0
        row = self.label(delta, (0, 0, 0))
        assert (smallest > 0) == row['split']
        return dict(RR_min=smallest, **row)


def run():
    c = Descent(F)
    data = json.loads((here/'chains.json').read_text())
    out = []
    for row in data['chains']:
        checks = []
        degrees = []
        for i, link in enumerate(row['divisions']):
            D = c.decode_div(link['result'])
            degree = next(a for a in (1, 3, 9) if c.frobenius(D, a) == D)
            degrees.append(degree)
            if i in (0, 2):
                checks.append(c.check(D, i+1))
        out.append(dict(x=row['x'], coefficient_degrees=degrees, obstructions=checks))
    return out


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(run(), sort_keys=True, separators=(',', ':')))
