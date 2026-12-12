"""Exact linear certificate in Q(r), r^4-r^2+1=0. No special functions are evaluated."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import lcm, prod
from pathlib import Path
import json


class K(tuple):
    """Coefficients of 1,r,r^2,r^3, all exact fractions."""

    def __new__(cls, v=0):
        if isinstance(v, cls):
            return v
        if isinstance(v, (int,F)):
            v = (v,0,0,0)
        a = tuple(map(F,v))
        assert len(a) == 4
        return super().__new__(cls,a)

    def __bool__(self):
        return any(self)

    def __add__(self,y):
        return K(a+b for a,b in zip(self,K(y)))

    __radd__ = __add__

    def __neg__(self):
        return K(-v for v in self)

    def __sub__(self,y):
        return self+(-K(y))

    def __rsub__(self,y):
        return K(y)+(-self)

    def __mul__(self,y):
        out = [F(0)]*7
        y = K(y)
        for i,a in enumerate(self):
            if a:
                for j,b in enumerate(y):
                    if b:
                        out[i+j] += a*b
        for j in (6,5,4):
            out[j-2] += out[j]
            out[j-4] -= out[j]
        return K(out[:4])

    __rmul__ = __mul__

    def __pow__(self,n):
        if n < 0:
            return self.inverse()**(-n)
        return prod([self]*n,start=K(1))

    def __truediv__(self,y):
        return self*K(y).inverse()

    def __rtruediv__(self,y):
        return K(y)*self.inverse()

    @lru_cache(None)
    def inverse(self):
        adj = prod(sum(v*R[(k*j)%12] for j,v in enumerate(self)) for k in (5,7,11))
        norm = self*adj
        assert norm[0] and norm == K(norm[0])
        return K(v/norm[0] for v in adj)


r = K((0,1,0,0))
R = [r**j for j in range(12)]
assert r**12 == K(1) and r**6 == K(-1)
units = [1-R[j] for j in (1,3,4)]
weights = {}


def unit(code):
    assert len(code) == 4
    assert all(isinstance(n,int) for n in code) and 0 <= code[3] < 12
    v = R[code[-1]]*prod(a**n for a,n in zip(units,code[:3]))
    assert v not in weights or weights[v] == tuple(code[:3])
    weights[v] = tuple(code[:3])
    return v


def linear(x):
    if not x or not (1-x):
        return (K(),)*3
    return tuple(-x*a-(1-x)*b for a,b in zip(weights[x],weights[1-x]))


def products(x,y,c):
    # Rows are sparse lists of (column, coefficient). A column is either
    # an exact cyclotomic value (D of this argument) or a pair (Qi Qj).
    return [((min(i,j),max(i,j)),c*u*v)
            for i,u in enumerate(linear(x)) for j,v in enumerate(linear(y))]


def depth(x,y):
    assert x and y
    if not (1-y):
        return [(x,-1),(1-x,1)]
    assert 1-y in weights
    v = y*(x-1)/(1-y)
    return [(x*y,-1),(1-x,y),(v,1-y),(y/(y-1),y-1)]


def rule(name,*args):
    if name == "root":
        return [(K(1),1)]
    if name == "dist":
        k,m = args
        assert m in (2,3)
        row = [(R[k*m%12],1)]
        for i in range(m):
            v = R[(k+i*(12//m))%12]
            row.append((v,-m*sum(v**j for j in range(m))))
        return row
    x = unit(args[0])
    assert x and 1-x
    if name == "inv":
        return [(x,1),(1/x,-x)]
    if name == "ref":
        return [(x,2*x),(1-x,2*(1-x))]+products(x,x,1)
    assert name == "five"
    y = unit(args[1])
    assert y and 1-y
    return depth(x,y)+depth(y,x)+[(x*y,1)]+products(x,y,-1)


def target():
    row = []
    for x in R[::4]:
        for y in R:
            row.extend((i,8*(1+x*y)*v) for i,v in depth(x,y))
            row.extend(products(x,y,8*y))
        for y in R[::4]:
            row.extend(products(x,y,-4))
    row.extend((y,24*(1+y)) for y in R)
    row.extend((y,-6) for y in R[::2])
    return row+products(-K(1),-K(1),-1)


def sparse(terms):
    out = {}
    for k,v in terms:
        if isinstance(k,K) and not k:
            continue
        out[k] = out.get(k,K())+v
    return {k:c for k,c in out.items() if c}


def check():
    manifest = json.loads(Path(__file__).with_name('certificate.json').read_text())
    for code in manifest['unit_records']:
        unit(code)
    assert len(weights) == len(manifest['unit_records']) == 76
    goal = sparse(target())
    kinds = Counter()
    columns = set(goal)
    terms = []
    scales = []
    for factor,description in manifest['relations']:
        name = description[0]
        c = K(factor)
        assert c
        scales.extend(t.denominator for t in c)
        kinds[name] += 1
        row = sparse(rule(*description))
        columns.update(row)
        terms.extend((i,c*v) for i,v in row.items())
    assert lcm(*scales) == 3
    assert kinds == dict(root=1,inv=28,ref=23,dist=3,five=9)
    difference = sparse(terms+[(i,-v) for i,v in goal.items()])
    assert not difference
    assert len(weights) == 76
    return dict(unit_codes=len(weights), relations=sum(kinds.values()),
                rules=kinds, factor_denominator_lcm=lcm(*scales),
                D_columns=sum(isinstance(k,K) for k in columns),
                Q_products=sum(not isinstance(k,K) for k in columns),
                nonzero_residual_columns=len(difference))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without Python optimization")
    print(json.dumps(check(),sort_keys=True,indent=2))
