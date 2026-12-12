"""Exact Gaussian rational checks for a Weil sixfold and its diagonal graph packets."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
import json


@dataclass(frozen=True)
class G:
    a: F = F(0)
    b: F = F(0)

    def __add__(self, other):
        o = scalar(other)
        return G(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __neg__(self):
        return G(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-scalar(other))

    def __rsub__(self, other):
        return scalar(other) + (-self)

    def __mul__(self, other):
        o = scalar(other)
        return G(self.a*o.a - self.b*o.b, self.a*o.b + self.b*o.a)

    __rmul__ = __mul__

    def bar(self):
        return G(self.a, -self.b)

    def norm(self):
        return self.a*self.a + self.b*self.b

    def __truediv__(self, other):
        o = scalar(other)
        c = self*o.bar()
        return G(F(c.a, o.norm()), F(c.b, o.norm()))

    def __pow__(self, n):
        v = ONE
        x = self if n >= 0 else ONE/self
        for _ in range(abs(n)):
            v *= x
        return v

    def __bool__(self):
        return bool(self.a or self.b)

    def integral(self):
        assert self.a == int(self.a) and self.b == int(self.b)
        return [int(self.a), int(self.b)]


def scalar(x):
    return x if isinstance(x, G) else G(F(x))


ZERO, ONE, I = G(), G(F(1)), G(b=F(1))
UNITS = tuple(I**i for i in range(4))
FIFTH = G(2, 1) / G(2, -1)
CUBE = list(product(range(-1, 2), repeat=3))


def eigenvalues():
    alpha = G(2, 1)
    lookup = {(u, v): alpha**u * alpha.bar()**v
              for u, v in product(range(7), repeat=2)}
    exceptional = {(6, 0), (0, 6)}
    assert len(set(lookup.values())) == 49
    roots = {x for a, x in lookup.items() if a not in exceptional}
    assert len(roots) == 47 and {x.bar() for x in roots} == roots
    lam = lookup[6, 0]
    assert lam**2 + 234*lam + 15625 == ZERO
    value = prod(lam-x for x in roots)
    assert value
    eigenspaces = {}
    negative = set()
    for c, p in product(range(7), repeat=2):
        total = 0
        for a, b in product(range(4), repeat=2):
            if 0 <= c-a <= 3 and 0 <= p-b <= 3:
                powers = (a+b, c+p-a-b)
                multiplicity = comb(3, a)*comb(3, c-a)*comb(3, b)*comb(3, p-b)
                total += multiplicity
                if powers in exceptional:
                    assert c == p == 3 and multiplicity == 1
                    eigenspaces[str(powers)] = [c, p, multiplicity]
                if c < p:
                    assert lookup[powers] in roots
                    negative.add(powers)
        assert total == comb(6, c)*comb(6, p)
    assert len(eigenspaces) == 2
    # Number of filtration quotients giving an exponent for H(f*).
    hh = {n: sum(max(0, p+n+1) for p in range(7)) for n in range(-6, 0)}
    exponent = sum(hh[n] for n in (-1, -3, -5)) + 2*sum(hh[n] for n in (-2, -4, -6))
    assert exponent == 78
    return dict(alpha6=lam.integral(), L_low_first=[15625, 234, 1], H_degree=len(roots),
                H_at_alpha6=value.integral(), exceptional_c_p_multiplicity=eigenspaces,
                negative_range_c_lt_p=sorted(negative), relative_H_power_bound=exponent)


def rank(rows):
    a = [row[:] for row in rows]
    r = 0
    for j in range(9):
        i = next((k for k in range(r, len(a)) if a[k][j]), None)
        if i is None:
            continue
        a[i], a[r] = a[r], a[i]
        for k in range(r+1, len(a)):
            if a[k][j]:
                z = a[k][j]/a[r][j]
                a[k] = [x-z*y for x, y in zip(a[k], a[r])]
        r += 1
    return r


def constraint(m, j, nu, q):
    row = [ZERO]*9
    row[3*j + nu] += G(F(1, q if nu == 2 else 1))
    row[3*nu + j] -= m[nu]*m[j].bar()
    return row


def summarize(n, expected, lift_rank):
    assert all(n.values())
    assert all(z.norm() == 1 for m in n for z in m)
    w = {m: a*prod(5 if z == FIFTH else 1 for z in m) for m, a in n.items()}
    moments = {}
    for h in CUBE:
        s = sum(w[m]*prod(z**e for z, e in zip(m, h)) for m in n)
        if s:
            moments[str(h)] = s.integral()
            assert h in [(-1, -1, -1), (1, 1, 1)] and s == G(expected)
    assert len(moments) == 2
    distances = [0]*4
    for a, b in combinations(n, 2):
        distances[sum(x != y for x, y in zip(a, b))] += 1
    nonzero_lines = [0]*3
    ranks = {}
    for q in [3, 7]:
        disjoint = []
        trace = []
        for j in range(3):
            lines = {}
            for m, val in w.items():
                lines.setdefault(m[:j]+m[j+1:], []).append((m, val))
            nonzero_lines[j] = sum(sum(val for m, val in terms) != 0 for terms in lines.values())
            for terms in lines.values():
                for nu in range(3):
                    atomic = [(m[j], val, constraint(m, j, nu, q)) for m, val in terms]
                    disjoint.extend(row for phase, val, row in atomic)
                    for power in range(1 if j == nu else 2):
                        trace.append([sum(val*(phase**power)*row[k] for phase, val, row in atomic)
                                      for k in range(9)])
        ranks[q] = dict(all_individual_graphs=rank(disjoint), joint_weighted_trace=rank(trace))
        assert ranks[q]['joint_weighted_trace'] == lift_rank
        assert ranks[q]['all_individual_graphs'] == (6 if FIFTH in {m[0] for m in n} else 7)
    assert lift_rank == 5 + int(nonzero_lines[2] != 0) + int(len(n) != 15)
    return dict(size=len(n), nonzero_moments=moments, pair_histogram=distances,
                nonzero_line_sums=nonzero_lines, rank_by_q=ranks)


def unit_packet(rows):
    data = {tuple(UNITS[k] for k in m): v for m, v in rows if v}
    assert len(data) == sum(v != 0 for m, v in rows)
    return data



# Exterior basis (a, b, bar a, bar b), each block length three.
def add_term(out, indices, weight):
    if len(set(indices)) < len(indices):
        return
    inversions = sum(x > y for i, x in enumerate(indices) for y in indices[i+1:])
    key = tuple(sorted(indices))
    total = out.get(key, 0) + (-1)**inversions*weight
    if total:
        out[key] = total
    else:
        out.pop(key, None)


def wedge(x, y):
    out = {}
    for a, s in x.items():
        for b, t in y.items():
            add_term(out, a+b, s*t)
    return out


def derivative(form, row, col):
    out = {}
    for key, t in form.items():
        if row in key:
            add_term(out, tuple(6+col if i == row else i for i in key), t)
    return out


def span_rank(columns):
    pivots = {}
    for col in columns:
        v = {i: F(a) for i, a in col.items()}
        while v:
            key = min(v)
            if key not in pivots:
                pivots[key] = {i: a/v[key] for i, a in v.items()}
                break
            z = v[key]
            for i, a in pivots[key].items():
                v[i] = v.get(i, 0) - z*a
                if not v[i]:
                    del v[i]
    return len(pivots)


def transverse(q):
    h = {(i, i+6): q if i == 5 else 1 for i in range(6)}
    h3 = wedge(wedge(h, h), h)
    det = {}
    for off in [0, 3]:
        add_term(det, tuple(i for j in range(3) for i in (j+off, j+9-off)), 1)
    assert not wedge(h, det)
    plus = {0, 1, 2, 9, 10, 11}
    dim = {}
    for name, form, allowed in [('polarization_cube', h3, {2, 3, 4}),
                                 ('two_determinants', det, {1, 5}),
                                 ('full', {**h3, **det}, {1, 2, 3, 4, 5})]:
        columns = [derivative(form, a, b) for a, b in product(range(6), repeat=2)]
        assert {len(plus.intersection(w)) for v in columns for w in v} == allowed
        dim[name] = span_rank(columns)
        for i, j in product(range(3), repeat=2):
            x, y = columns[6*i+3+j], columns[6*(3+j)+i]
            assert all((q if j == 2 else 1)*x.get(w, 0)+y.get(w, 0) == 0
                       for w in set(x) | set(y))
    assert [dim[name] for name in ('polarization_cube', 'two_determinants', 'full')] == [15, 18, 27]
    return dim


def run():
    p16 = unit_packet([((x, y, (x+y) % 4), (-1)**(x+y))
                       for x, y in product(range(4), repeat=2)])
    p14 = unit_packet([
        ((0, 0, 0), 1), ((2, 2, 2), -1), ((0, 2, 2), 1), ((2, 0, 0), -1),
        ((2, 0, 2), -1), ((0, 2, 0), 1), ((2, 2, 0), 1), ((0, 0, 2), -1),
        ((0, 1, 1), -2), ((2, 3, 3), 2), ((1, 2, 3), -2), ((3, 0, 1), 2),
        ((3, 3, 0), -2), ((1, 1, 2), 2)])
    p32 = unit_packet([(k, int((I**sum(k)).a)) for k in product(range(4), repeat=3)])
    weight = [[-6, 24, -18], [9, -6, -3], [-24, 36, -12], [-4, -4, 8], [25, -50, 25]]
    p15 = {(u, u, v): a*(1 if u == FIFTH else 25)
           for u, row in zip([ONE, -ONE, I, -I, FIFTH], weight)
           for v, a in zip([ONE, I, -ONE], row)}
    assert tuple(map(len, [p14, p16, p32, p15])) == (14, 16, 32, 15)
    return dict(eigenvalues=eigenvalues(), transverse_by_q={q: transverse(q) for q in [3, 7]},
                packets={
        'unit14': summarize(p14, 16, 7), 'unit16': summarize(p16, 16, 7),
        'unit32': summarize(p32, 32, 6), 'rational15': summarize(p15, 2400, 5)})


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    print(json.dumps(run(), sort_keys=True, indent=2))
