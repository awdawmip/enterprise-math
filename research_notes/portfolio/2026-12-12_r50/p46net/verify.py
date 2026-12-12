"""Integral identities for the P46 net of conics. No numerical approximation."""
from itertools import product
import json


class Cubic:
    def __init__(self, a=0, b=0, c=0):
        self.v = (a, b, c)

    def __eq__(self, z):
        return self.v == (z.v if isinstance(z, Cubic) else (z, 0, 0))

    def __mul__(self, z):
        a, b, c = self.v
        d, e, f = z.v if isinstance(z, Cubic) else (z, 0, 0)
        h = b*f+c*e+6*c*f
        return Cubic(a*d-36*h, b*d+a*e-36*c*f, c*d+b*e+a*f+6*h)

    __rmul__ = __mul__

    def __add__(self, z):
        a, b, c = self.v
        d, e, f = z.v if isinstance(z, Cubic) else (z, 0, 0)
        return Cubic(a+d, b+e, c+f)

    __radd__ = __add__

    def __neg__(self):
        return Cubic(*(-x for x in self.v))

    def __sub__(self, z):
        return self+(-z)

    def __rsub__(self, z):
        return (-self)+z

    def __pow__(self, n):
        assert n >= 0
        return Cubic(1) if n == 0 else self*(self**(n-1))


class Pair:
    # Adjoin t^2 = 12 only for the two inverse-residue quadrics.
    def __init__(self, a, b=0):
        self.a, self.b = a, b

    def __eq__(self, z):
        return self.a == z.a and self.b == z.b

    def __mul__(self, z):
        z = z if isinstance(z, Pair) else Pair(z)
        return Pair(self.a*z.a+12*self.b*z.b, self.b*z.a+self.a*z.b)

    __rmul__ = __mul__

    def __add__(self, z):
        z = z if isinstance(z, Pair) else Pair(z)
        return Pair(self.a+z.a, self.b+z.b)

    __radd__ = __add__

    def __neg__(self):
        return Pair(-self.a, -self.b)

    def __sub__(self, z):
        return self+(-z)

    def __rsub__(self, z):
        return (-self)+z


r = Cubic(0, 1)
B, C = 3*r-6, 3*r*r-12*r
A, M, four_D = 36-C, C-18, -3*(r-6)*(r-3)


def check_quadrics():
    t = Pair(0, 1)
    e = Pair(r)-t
    for u, v, w in product(range(3), repeat=3):
        V24 = (36*(r-6)*u*u+12*(r*r-18)*u*v
               + 2*(r*r-6*r+6)*v*v-2*r*v*w-w*w)
        P = v*(w+B*v+C*u)
        # 2(r-t)^2 times L_t with the y^2 term removed.
        old = (-e*e*(w+e*v)*(w+e*v)
               + (e*u+v)*(e*u+v)*C*(r*r-12)+2*t*12*(t-3)*v*v)
        new = e*e*(2*t*P+V24)
        assert old == new
        x1, x3 = v+r*u, w+2*r*v+r*r*u
        Q1 = u*x3-x1*x1
        Q2 = -x1*x3+6*u*x3-36*u*u
        assert Q1 == u*w-v*v
        assert Q2+(r-6)*Q1 == -P
    # Polar of V24 between (1,-x,C), (1,-x',C), with x+x'=B, xx'=C.
    polar = (72*(r-6)-12*(r*r-18)*B+4*(r*r-6*r+6)*C
             + 2*r*B*C-2*C*C)
    assert polar == 0


def coeff24(a, c):
    alpha = 24*C*a+36*(r-4)*(r-6)*c
    beta = -24*B*a*a-6*(5*r*r-36*r+72)*c*c
    gamma = (24*a**3-2*(r*r-6*r+6)*a*a*c-2*C*a*c*c
             + 3*(r-4)*(r-6)*c**3)
    return alpha, beta, gamma


def check_cubic():
    for a, b, c in product(range(4), repeat=3):
        # The symmetric matrix is 48 times that of aQ+bP+cV.
        d, e, f = 72*(r-6)*c, 24*C*b+12*(r*r-18)*c, 24*a
        g, h, i = 48*(B*b-a)+4*(r*r-6*r+6)*c, 24*b-2*r*c, -2*c
        det = d*(g*i-h*h)-e*(e*i-f*h)+f*(e*h-f*g)
        alpha, beta, gamma = coeff24(a, c)
        assert det == 1152*(alpha*b*b+beta*b+gamma)
    for a, c in product(range(5), repeat=2):
        alpha, beta, gamma = coeff24(a, c)
        assert beta*beta-4*alpha*gamma == 144*(4*A*a**4+4*M*a*a*c*c+four_D*c**4)
    assert A*C*C == -3888
    assert A*four_D == 324
    assert M*M-324 == -A*C
    assert M*M == -36*(r+3)*(2*r-9)
    # 16(mu+12)^3/(mu-4)^2 with mu=M^2/81.
    assert (M*M+12*81)**3 == 36*(M*M-4*81)**2*(250*r*r-1725*r+2718)


def sign_product():
    # V24(1,x,x^2) reduced modulo x^2+Bx+C, then its quadratic norm.
    terms = [36*(r-6), 12*(r*r-18), 2*(r*r-6*r+6), -2*r, -1]
    u, v = Cubic(), Cubic()
    for a in reversed(terms):
        u, v = a-C*v, u-B*v
    norm = u*u-B*u*v+C*v*v
    total = -36*(r-6)*norm
    assert total == 1296**2
    assert 36*(r-6) == C*(r*r-12)
    return dict(remainder=[u.v, v.v], norm=norm.v, product_V24=total.v)


def main():
    check_quadrics()
    check_cubic()
    return dict(field="r^3-6*r^2+36=0, basis 1,r,r^2",
                quadratic_grid=3**3, cubic_grid=4**3, quartic_grid=5**2,
                quartic_A_M_4D=[z.v for z in (A, M, four_D)],
                A_C_squared=(A*C*C).v, A_D=81, M_squared=(M*M).v,
                nine_j=(64*(250*r*r-1725*r+2718)).v, sign=sign_product())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print(json.dumps(main(), ensure_ascii=False, sort_keys=True, indent=2))
