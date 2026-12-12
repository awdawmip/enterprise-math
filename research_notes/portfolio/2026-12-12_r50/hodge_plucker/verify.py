"""Integer checks for the polarized isogeny, projection, and Pluecker counts."""
from hashlib import sha256
from itertools import combinations, product, permutations
from math import comb, factorial
import json


class Z:
    def __init__(self, x, y=0):
        if isinstance(x, Z):
            self.r, self.i = x.r, x.i
        else:
            self.r, self.i = x, y

    def __add__(self, b):
        b = Z(b)
        return Z(self.r+b.r,self.i+b.i)

    __radd__ = __add__

    def __neg__(self):
        return Z(-self.r,-self.i)

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return -self + b

    def __mul__(self, b):
        b = Z(b)
        return Z(self.r*b.r-self.i*b.i,self.i*b.r+self.r*b.i)

    __rmul__ = __mul__

    def bar(self):
        return Z(self.r,-self.i)

    def __pow__(self, e):
        assert e >= 0
        z = Z(1)
        for _ in range(e):
            z *= self
        return z

    def __eq__(self, b):
        return self.pair() == Z(b).pair()

    def pair(self):
        return self.r,self.i


i = Z(0,1)
alpha = Z(2,1)
lam = alpha**6


def mul(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]


def scale(m,A):
    return [[m*x for x in r] for r in A]


def tr(A):
    return [list(c) for c in zip(*A)]


def bar(A):
    return [[Z(x).bar() for x in row] for row in A]


def diag(a,b,c):
    return [[a,0,0],[0,b,0],[0,0,c]]


def det(A):
    v = Z(0)
    for perm in permutations(range(3)):
        s = (-1)**sum(perm[a]>perm[b] for a,b in combinations(range(3),2))
        for r in range(3):
            s *= A[r][perm[r]]
        v += s
    return v


def isogeny():
    C = [[1+i,1,0],[-1,1-i,0],[0,0,1]]
    B = [[1-i,-1,0],[1,1+i,0],[0,0,3]]
    W = diag(1,1,3)
    W3 = diag(3,3,1)
    assert mul(B,C) == mul(C,B) == diag(3,3,3)
    assert mul(tr(bar(C)),mul(W,C)) == diag(3,3,3)
    assert mul(tr(bar(B)),B) == scale(3,W)
    assert det(C) == 3 and det(B) == 9 and det(B)*det(C).bar() == 27

    def transform(Z0):
        return mul(mul(B,W3),mul(tr(Z0),bar(B)))

    coeffs = []
    for a,b in product(range(3),repeat=2):
        E = [[int((a,b)==(r,c)) for c in range(3)] for r in range(3)]
        F = transform(E)  # 9 Z'
        assert mul(F,bar(C)) == scale(3,mul(mul(B,W3),tr(E)))
        assert mul(mul(W3,tr(F)),bar(B)) == scale(27,mul(C,E))
        assert transform(F) == scale(81,E)
        coeffs.append([Z(x).pair() for row in F for x in row])
    return dict(det_C=3,det_B=9,period_columns_times_9=coeffs)


def exchange():
    # Fourier coefficient of Q(u)^2 on four distinct labels, with split operations.
    units = [1,i,-1,-i]
    sums = {}
    for u in product(units,repeat=4):
        z = list(map(Z,u))
        wt = z[0].bar()*z[1].bar()*z[2]*z[3]
        for a,b,c,d in product(range(4),repeat=4):
            val = wt*z[a]*z[b].bar()*z[c]*z[d].bar()
            key = tuple(sorted(((a,b),(c,d))))
            sums[key] = sums.get(key,0)+val
    nonzero = {key:v for key,v in sums.items() if v != 0}
    assert nonzero == {((0,2),(1,3)):512,((0,3),(1,2)):512}
    return {str(key):v.pair() for key,v in nonzero.items()}


def poly(roots):
    cs = [Z(1)]
    for root in roots:
        cs = [x-y*root for x,y in zip([0]+cs,cs+[0])]
    assert all(c.i == 0 for c in cs)
    return [c.r for c in cs]


def ev(coeff,z):
    v = Z(0)
    for c in reversed(coeff):
        v = v*z+c
    return v


def summary(n):
    assert n > 0
    raw = n.to_bytes((n.bit_length()+7)//8, 'big')
    return dict(bits=n.bit_length(),sha256=sha256(raw).hexdigest())


def projection():
    roots = {(a,b):alpha**a*alpha.bar()**b for a,b in product(range(7),repeat=2)}
    assert len({z.pair() for z in roots.values()}) == 49
    assert lam == Z(-117,44)
    other = [z for label,z in roots.items() if label not in ((6,0),(0,6))]
    H = poly(other)
    # The reflected factor has odd degree, hence negative leading coefficient.
    P = [-v for v in poly(other+[-234-z for z in other])]
    assert len(H) == 48 and len(P) == 95
    c = ev(H,lam)*ev(H,lam).bar()
    assert c.i == 0 and c.r > 0
    projected = {}
    for label,z in roots.items():
        f = ev(P,z)
        assert f == ev(H,z)*ev(H,-234-z)
        assert f == (c if label in ((6,0),(0,6)) else 0)
        projected[label] = f
    # In (9), the index choice per factor is diagonal-first, diagonal-second,
    # input-to-output, output-to-input.
    alive = []
    for choices in product(range(4),repeat=6):
        a = b = 0
        for j,k in enumerate(choices):
            if k == 1 or (k == 3 and j < 3) or (k == 2 and j >= 3):
                a += 1
            if k == 1 or (k == 2 and j < 3) or (k == 3 and j >= 3):
                b += 1
        if projected[a,b] != 0:
            alive.append((choices,(a,b)))
    assert alive == [((2,2,2,3,3,3),(0,6)),((3,3,3,2,2,2),(6,0))]
    # Swap each of the three disjoint right-label pairs, then sum conjugates.
    mat = [[-(u*v+u.bar()*v.bar()) for v in (Z(1),-i)] for u in (Z(1),i)]
    assert mat == [[-2,0],[0,-2]]
    assert 2**6*512 == 2**15 and 2*512 == 2**10
    assert 2**10 * 32 == 2**15
    # f^* in D,S order, g^* in the realized rational plane.
    F = [[-117,-44],[44,-117]]
    G = [[27,0],[0,-27]]
    assert mul(F,F) == [[-234*F[r][k]-15625*(r==k)
                         for k in range(2)] for r in range(2)]
    assert mul(G,G) == [[3**6,0],[0,3**6]]
    assert mul(G,F) == mul(tr(F),G)
    norm = sum(map(abs,P))
    d1 = 36*(len(P)-1)+1
    W1 = 28*2**30*norm**36
    constant = 12*(3*5**d1*W1+1)
    return dict(H=H,P_l1=norm,extremal_value=c.r,
                surviving_terms=alive,word_length=d1,weight=summary(W1),
                constant=summary(constant),output_multiple_per_a=summary(
                    54*2**15*c.r**35))


# Arithmetic in Z[r,s]/(r,s)^3, coefficient order 1,r,s,r^2,rs,s^2.
def times(u,v):
    a,b,c,d,e,f = u
    x,y,z,t,h,j = v
    return (a*x,a*y+b*x,a*z+c*x,a*t+b*y+d*x,
            a*h+b*z+c*y+e*x,a*j+c*z+f*x)


def plucker():
    # A two-parameter deformation of a Vandermonde quotient.
    def entry(k,x):
        return (x**k,(k+x)**3+2*k,(2*k+1)**(x%3)+x,
                (k*x%11)-3,(x+3*k)%7,(x**2*k)%23)

    cols = tuple(range(1,13))
    one = (1,0,0,0,0,0)
    minors = {():one}
    for r in range(1,7):
        for J in combinations(cols,r):
            value = [0]*6
            for j,x in enumerate(J):
                v = times(minors[J[:j]+J[j+1:]],entry(r-1,x))
                sign = (-1)**(r-1-j)
                for k in range(6):
                    value[k] += sign*v[k]
            minors[J] = tuple(value)
    assert all(minors[J][0] for J in combinations(cols,6))
    # Ordered minors p_{J,x} with x appended on the right.
    blocks = []
    for J in combinations(cols,5):
        block = {}
        for x in cols:
            if x not in J:
                sign = (-1)**sum(t>x for t in J)
                block[x] = tuple(sign*a for a in minors[tuple(sorted(J+(x,)))])
        blocks.append(block)
    count = 0
    for K in combinations(cols,7):
        tail = [(x,tuple((-1)**j*c for c in minors[K[:j]+K[j+1:]]))
                for j,x in enumerate(K)]
        for block in blocks:
            a=b=c=d=e=f=0
            for x,p in tail:
                if x in block:
                    z = times(p,block[x])
                    a += z[0]
                    b += z[1]
                    c += z[2]
                    d += z[3]
                    e += z[4]
                    f += z[5]
            assert not (a or b or c or d or e or f)
            count += 1
    assert count == comb(12,5)*comb(12,7)
    return dict(plucker_relations=count,coordinates=comb(12,6),
                example=minors[(1,3,5,7,9,11)])


def bounds():
    rows = []
    for m in (3,6,9):
        rank = factorial(6)*3*m**6
        for s in (1,2,3,5,7,8,10,100):
            l = min(s,7)
            L = 3*(m*l)**6
            raw = L*comb(s-l+6,6)
            reduced = 3*(m*s)**6
            assert raw >= reduced and 2*l+2*(s-l) == 2*s
            variables = comb(12,6)*reduced
            assert variables == comb(12,6)*3*m**6*s**6
            rows.append(dict(m=m,s=s,finite_rank=rank,l=l,preselection=raw,
                             per_coordinate=reduced,M_minus_b=variables))
    return rows


if __name__ == "__main__":
    print(json.dumps(dict(isogeny=isogeny(),exchange=exchange(),
                          projection=projection(),bounds=bounds(),
                          plucker=plucker()),sort_keys=True,indent=2))
