"""Degree certificate for the physical-coordinate derivative on a regular branch."""
from fractions import Fraction
from itertools import product

def multiply_support(a, b):
    return {tuple(x + y for x, y in zip(i, j)) for i in a for j in b}

a = multiply_support({(6, 42)}, {(9, 0), (0, 9)})
a = multiply_support(a, {(0, 0), (15, 0)})
b = multiply_support({(0, 0), (51, 9)}, {(0, 0), (66, 9)})
cleared = {p + q for p in a for q in b} | {q + p for p in a for q in b}
degree = lambda support: max(sum(e) for e in support)
assert (degree(a), degree(b), degree(cleared)) == (72, 135, 207)
j = degree(cleared) - 1
det = 2*j
qdeg = det + 6
component = max(det + 3, j + (3 + j))
increment = component - 1
dy, ddy, dq = 4 + increment, 4 + 2*increment, qdeg + increment
eqn = max(1 + 3*qdeg, qdeg + ddy, dy + dq)
bound = degree(cleared)**2 * eqn * 4**2
assert (det, qdeg, component, dy, ddy, dq, eqn, bound) == (
    412, 418, 415, 418, 832, 832, 1255, 860407920)

# Toy chart F1=u²-rs=0, F2=v-s²=0.  Then u⁴=sqrt(xy) with x=r⁴, y=s⁴.
checked = 0
for i, k, w1, w2 in product(range(1, 5), range(1, 5), range(-2, 3), range(-2, 3)):
    if not (w1 or w2):
        continue
    r, s, u = i*i, k*k, i*k
    q = 8*r**3*s**3*u
    dr, ds, du = 2*w1*s**3*u, 2*w2*r**3*u, w1*s**4+w2*r**4
    ddu = 4*(w1*s**3*ds+w2*r**3*dr)
    dy = 4*u**3*du
    ddy = 12*u*u*du**2 + 4*u**3*ddu
    dq = 8*(3*r**2*dr*s**3*u+3*s**2*ds*r**3*u+r**3*s**3*du)
    actual = Fraction(q*ddy-dy*dq, q**3)
    expected = -Fraction(u**4, 4)*(Fraction(w1, r**4)-Fraction(w2, s**4))**2
    assert actual == expected
    checked += 1
print(f"degree bound {bound}; {checked} exact directional curvature tests")
