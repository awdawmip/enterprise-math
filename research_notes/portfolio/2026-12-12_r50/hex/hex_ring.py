"""Exact arithmetic on the external hexagon, with separate original identities."""
from dataclasses import dataclass
from itertools import product

from count import height, mul, star


def vector(p):
    x, y = p
    if type(x) is not int or type(y) is not int:
        raise TypeError("integer coordinates required")
    return x, y


def centered(x, k):
    return (x + k//2) % k - k//2


@dataclass(frozen=True)
class HexRing:
    m: int

    def __post_init__(self):
        if type(self.m) is not int or self.m < 4 or self.m % 3 != 1:
            raise ValueError("need m = 3a+1 with a >= 1")

    @property
    def s(self):
        return self.m - 1

    @property
    def K(self):
        return self.m*self.s + 1

    def ell(self, p):
        x, y = vector(p)
        return (x + self.m*y) % self.K

    def other(self, p):
        return self.ell(star(vector(p)))

    def representative(self, x):
        """One row division after centering, then at most one lattice correction."""
        if type(x) is not int:
            raise TypeError("integer residue required")
        d = centered(x, self.K)
        s = self.s
        r = (2*d+s)//(2*s+1)
        q = d-self.m*r
        if height((q, r)) <= s:
            return q, r
        sign = 1 if d > 0 else -1
        if sign*(2*q+r) <= 1:
            return q+sign*s, r-sign*self.m
        return q-sign, r-sign*s

    def reduce(self, z):
        return self.representative(self.ell(z))

    def reduce_by_adjugate(self, z):
        """Independent four candidates from (mI-W)^(-1)."""
        q, r = vector(z)
        i = (self.s*q-r)//self.K
        j = (q+self.m*r)//self.K
        hits = []
        for a, b in product((i, i+1), (j, j+1)):
            p = (q-self.m*a-b, r+a-self.s*b)
            if height(p) <= self.s:
                hits.append(p)
        if len(hits) != 1:
            raise ArithmeticError("wrong section cardinality")
        return hits[0]

    def add(self, z, w):
        a, b = vector(z)
        x, y = vector(w)
        return self.reduce((a+x, b+y))

    def multiply(self, z, w):
        return self.reduce(mul(vector(z), vector(w)))

    def J(self, x):
        return self.other(self.representative(x))

    def recover_product(self, xy, jxjy):
        """Centered lift of paired residues. Exact on raw binary products in H*H."""
        if type(xy) is not int or type(jxjy) is not int:
            raise TypeError("integer residues required")
        k = self.K
        b = centered((xy-jxjy)*pow(2*self.m-1, -1, k), k)
        return centered(xy-self.m*b, k), b

    @property
    def digits(self):
        b = self.m.bit_length()-1
        if self.m != (1 << b) or b % 2:
            raise ValueError("the original quaternary identity requires m = 4^t")
        return b

    def identity(self, z):
        """Original n of a coordinate class modulo m, including boundary ports."""
        q, r = vector(z)
        q, r = q % self.m, r % self.m
        n = 0
        for i in range(self.digits):
            a, b = q % 2, r % 2
            n |= (a+2*b) << (2*i)
            q, r = (q-a)//2, (r-b)//2
            q, r = q+r, -q
        return n

    def ports(self, n):
        """Never reduce the raw encoding modulo K to guess a retained point."""
        k = self.digits
        if type(n) is not int or not (0 <= n < self.m**2):
            raise ValueError("original identity out of range")
        q = r = 0
        for i in range(k-1, -1, -1):
            d = (n >> (2*i)) & 3
            q, r = -2*r + d % 2, 2*q + 2*r + d//2
        q, r = q % self.m, r % self.m
        sites = sorted(p for p in product((q, q-self.m), (r, r-self.m))
                       if height(p) <= self.m)
        interior = len(sites) == 1 and height(sites[0]) <= self.s
        boundary = len(sites) == 2 and all(height(z) == self.m for z in sites)
        if not interior and not boundary:
            raise ArithmeticError("unexpected port list")
        return dict(n=n, status="retained" if interior else "boundary",
                    sites=[dict(q=q, r=r, ell=self.ell((q, r))) for q, r in sites])

    def dual_label(self, x):
        """A point in H has one original identity and one quotient residue."""
        q, r = self.representative(x)
        return dict(n=self.identity((q, r)), q=q, r=r, ell=x % self.K)
