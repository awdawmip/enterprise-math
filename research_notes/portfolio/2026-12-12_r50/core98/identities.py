"""Exact Laurent identities in Z[P,Q,u,u^-1,t] and dyadic residue checks."""
import json
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("run without -O")


class Poly(dict):
    def __init__(self, a):
        super().__init__({(0,0,0,0):a} if isinstance(a,int) else a)

    def __add__(self, b):
        c = Counter(self)
        c.update(Poly(b))
        return Poly({m:v for m,v in c.items() if v})

    __radd__ = __add__

    def __neg__(self):
        return Poly({m:-v for m,v in self.items()})

    def __sub__(self,b):
        return self + (-b)

    def __rsub__(self,b):
        return b + (-self)

    def __mul__(self,b):
        c = Counter()
        for m,x in self.items():
            for n,y in Poly(b).items():
                c[tuple(i+j for i,j in zip(m,n))] += x*y
        return Poly({m:v for m,v in c.items() if v})

    __rmul__ = __mul__

    def __pow__(self, n):
        assert isinstance(n,int) and n >= 0
        return self*(self**(n-1)) if n else Poly(1)


P,Q,u,t = [Poly({tuple(int(i==j) for i in range(4)):1}) for j in range(4)]
ui = Poly({(0,0,-1,0):1})
S,D,N = P**2+Q**2,P**2-Q**2,P**2*Q**2
f = u-S+N*ui
R,K = u-N*ui,3*u-2*S+N*ui
F,G = t**2+(P+Q)**2,t**2+(P-Q)**2
L,H = R-2*P*t,R-2*Q*t
checks = {}


def check(name,z):
    remainder = Poly({})
    for (a,b,c,d),v in z.items():
        remainder += Poly({(a,b,c,d%2):v})*(f**(d//2))
    assert not remainder,name
    checks[name] = len(z)


check("quartic", R**2-t**4-2*S*t**2-D**2)
check("curve", (t*u)**2-u*(u-P**2)*(u-Q**2))
check("doubling_x", K**2+4*t**2*(S-2*u)-R**2)
check("doubling_y", 8*t**4*u-K*(4*t**2*u-R**2)-R*(D**2-t**4))
check("label_P", (u-P**2)*L-(u-P**2-P*t)**2)
check("label_Q", (u-Q**2)*H-(u-Q**2-Q*t)**2)
check("norm_P", L*(R+2*P*t)-(t**2-D)**2)
check("norm_Q", H*(R+2*Q*t)-(t**2+D)**2)
check("joint", F*L*H-(t*F-(P+Q)*R)**2)
check("branches", F*G-R**2)
check("reciprocal_quartic", D**2*R**2-D**4-2*S*D**2*t**2-D**2*t**4)

# At v2(D)=3 the two short middle valuations n=2 or 4 have one
# possibly cancelling factor. Its unit is not guessed from a truncated root.
dyadic = Counter()
for b,w,r,s in product(range(1,8,2),repeat=4):
    u0 = b*w*w
    # n=2 or 4, b an odd unit, v2(P+Q)=2.
    assert (u0+4*s*s) % 8 == 5*b % 8 and (4*u0+r*r) % 8 == 5
    if b % 4 == 1:
        assert (u0+r*r) % 4 == (u0+s*s) % 4 == 2
    dyadic["odd"] += 1
    # n=3, b denotes the odd part of a parameter of valuation one.
    correction = 3*5**((b-1)//2)
    assert (u0+2*s*s) % 8 == b*correction % 8
    assert (2*u0+r*r) % 8 == correction % 8
    dyadic["even"] += 1
    # v2(D)=4 with z=4w and odd parameter b.
    assert (u0+4*s*s)*(4*u0+r*r)*b % 8 == 1
    dyadic["valuation_four"] += 1

print(json.dumps({"unreduced_terms": checks, "dyadic_residues": dyadic},
                 indent=2, sort_keys=True))
