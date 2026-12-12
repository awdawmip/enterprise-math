"""Interval anchor, root and derivative calculation on a binary grid."""
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import comb, factorial, lcm, prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("run without -O")

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "r6/data.json"
CACHE = "25bb953fc37efb231b79bcfaf4f6acba7295ac3b142dd7943aa5d39e97fc33c7"
REC = "cd27dacff0697fa1a63a464270731312ae1250943a836829a1dc73478433a1d5"
BITS = 6500
S = 1 << BITS
DEG = 8000
NR = 1970
NP = 2910
TARGET = 1050


def up(a, b):
    assert b > 0
    return -((-a)//b)


class I:
    """All quantities are in [(c-r)/2^BITS,(c+r)/2^BITS]."""
    __slots__ = ("c", "r")

    def __init__(self, c, r=0):
        assert isinstance(c, int) and isinstance(r, int) and r >= 0
        self.c = c
        self.r = r

    @staticmethod
    def raw(a, b):
        assert a <= b
        return I((a+b)//2, (b-a+1)//2)

    @staticmethod
    def exact(x):
        if isinstance(x, int):
            return I(x*S)
        return I(x.numerator*S)//x.denominator

    def __add__(a, b):
        if isinstance(b, int):
            return I(a.c+b*S, a.r)
        return I(a.c+b.c, a.r+b.r)

    __radd__ = __add__

    def __neg__(a):
        return I(-a.c, a.r)

    def __sub__(a, b):
        return a + (-b)

    def __rsub__(a, b):
        return -a+b

    def __mul__(a, b):
        if isinstance(b, int):
            return I(a.c*b, a.r*abs(b))
        rad = abs(a.c)*b.r + abs(b.c)*a.r + a.r*b.r
        return I((a.c*b.c) >> BITS, (rad >> BITS)+2)

    __rmul__ = __mul__

    def __floordiv__(a, n):
        assert isinstance(n, int) and n != 0
        if n < 0:
            return (-a)//(-n)
        c, s = divmod(a.c,n)
        return I(c,up(a.r+s,n))

    def __truediv__(a, b):
        if isinstance(b, int):
            return a//b
        return a*b.reciprocal()

    def __rtruediv__(a, b):
        return a.reciprocal()*b

    def __pow__(a, n):
        assert n >= 0
        x = I(S)
        for _ in range(n):
            x = x*a
        return x

    def reciprocal(a):
        assert abs(a.c) > a.r
        lo, hi = a.c-a.r, a.c+a.r
        return I.raw(S**2//hi, -((-S**2)//lo))

    def intersect(a, b):
        return I.raw(max(a.c-a.r, b.c-b.r), min(a.c+a.r, b.c+b.r))

    def endpoints(a, digits):
        return [(a.c-a.r)*10**digits//S, up((a.c+a.r)*10**digits,S)]

    def mag(a):
        return abs(a.c)+a.r


def recurrence():
    assert sha256(BASE.read_bytes()).hexdigest() == CACHE
    rec = json.loads(BASE.read_bytes())["recurrence"]
    assert sha256(json.dumps(rec,indent=2).encode()).hexdigest() == REC
    ps = [[[Q(x) for x in row] for row in p] for p in rec["ps"]]
    qs, es = [list(map(Q,rec[key])) for key in ("qs","es")]
    V = [list(map(Q,row)) for row in rec["V"]]
    pbound = sum(max(sum(map(abs,row)) for row in a) for a in ps[1:])
    qbound = sum(map(abs,qs[1:]))
    assert max(sum(map(abs,row)) for row in V) == 4
    assert qbound < 1 and (pbound+(NR+3)*qbound)/(NR-1)<1
    assert es == [-3,-2,-1,0,Q(1,2),1,2]
    assert len(ps)==len(qs)==4 and qs[0]==1
    assert all(x == int(i==j)*es[i] for i,row in enumerate(ps[0]) for j,x in enumerate(row))
    all_numbers = qs + [x for p in ps+[V] for row in p for x in row]
    B = lcm(*(x.denominator for x in all_numbers))

    def matrix(a):
        return [[(j,int(v*B)) for j,v in enumerate(row) if v] for row in a]
    return B, list(map(matrix,ps)), [int(v*B) for v in qs], [int(2*v) for v in es], matrix(V), rec["nums"]


B, PS, QS, ES, V, NUMS = recurrence()
RANGE = range(7)


def branch(ix):
    a = ES[ix]
    w = [[Q(int(l==ix)) for l in RANGE]]
    previous = [Q(0)]*7
    for n in range(NP+1):
        # Keep the first three terms exact through all resonances.
        if n == 3:
            w = [[I.exact(v) for v in row] for row in w]
            previous = [I.exact(v) for v in previous]
        if n:
            row = []
            for i in RANGE:
                rhs = 0
                for k in range(1,min(3,n)+1):
                    r = w[-k]
                    rhs += (2*sum(r[j]*u for j,u in PS[k][i])
                            - r[i]*((2*n+a-2*k)*QS[k]))
                den = B*(2*n+a-ES[i])
                if den:
                    row.append(rhs/den)
                else:
                    assert n <= 2 and rhs == 0
                    row.append(Q(0))
            w.append(row)
            w = w[-3:]
        z = [sum(w[-1][j]*u for j,u in row)/(B<<n) for row in V]
        h = []
        for j,v in enumerate((-z[2]*2, z[0]*2-z[1]*12-previous[2]+previous[3]*4)):
            den = a+2*n-2*j
            if den:
                h.append(v/den)
            else:
                assert n <= 2 and not v
                h.append(Q(0))
        previous = z
        row = z+h
        if n < 3:
            assert all(isinstance(v,Q) for v in row)
            row = list(map(I.exact,row))
        tail = max(v.mag() for r in w for v in r) if n in (NR,NP) else None
        yield row, tail


def integrals(raw):
    b = I(raw["edge"],1)
    arr = [I(x,1) for x in raw["integrals"]]
    assert b.c > b.r and b.mag() <= S//10**1160
    for h in range(4,2*NR+12):
        den = 4*DEG**2-(h+2)**2
        assert den>0
        z = (70*b - 37*h*(h+1)*arr[-2] + 36*h*(h-2)*arr[-4])//den
        assert z.c>=-z.r and z.c-z.r<S
        arr.append(z)
    return b, arr


def construct(raw):
    assert raw["bits"] == BITS and raw["n"] == DEG
    edge, arr = integrals(raw)
    zero = I(0)
    polys, tails = [], []
    matrix = [[zero]*6 for _ in range(6)]
    matrix[4][4], matrix[5][5] = arr[2],arr[4]
    diagnostic = {"integral_max_radius_bits": max(v.r for v in arr).bit_length(),
                  "branches": []}
    for ix in range(3,7):
        j = ix-3
        a = ES[ix]
        poly = [zero]*(2*(NP+12)+1)
        for n,(row,T) in enumerate(branch(ix)):
            power = a+2*n
            if n<=NR:
                for r in range(4):
                    matrix[r][j] += row[0]*arr[power+2*r]
                for r in (4,5):
                    matrix[r][j] += row[r+3]*arr[power+2]
                if n==NR:
                    anchor_tail = up(64*T, 1<<NR)
                    for r in range(6):
                        matrix[r][j] += I(0, anchor_tail)
            for v, weights in zip(row, NUMS):
                for k,w in enumerate(weights):
                    if w:
                        poly[power+2*k] += v*w
        p = a+2*(NP+1)
        assert 127**2*(p+22)**4*10 < 9*2*100**2*(p+20)**4
        U = sum(sum(map(abs,row)) for row in NUMS)
        point_tail = up(640*T*U*(p+20)**4*127**(p+20), (1<<(NP+1))*100**(p+20))
        diagnostic["branches"].append({"twice_exponent": a,
             "anchor_tail_bits": anchor_tail.bit_length(), "point_tail_bits": point_tail.bit_length()})
        polys.append(poly)
        tails.append(point_tail)
    for r in (0,1):
        poly = [zero]*(2*(NP+12)+1)
        for j,v in enumerate(NUMS[7+r]):
            poly[2*(j+r)] = I.exact(v)
        polys.append(poly)
        tails.append(0)
    rhs = [I(z, 1+edge.mag()*cost) for z,cost in
           zip(raw["observations"], (1,36,36**2,36**3,18,72))]
    return matrix,rhs,polys,tails,diagnostic


def solve(matrix,rhs):
    a = [row[:]+[v] for row,v in zip(matrix,rhs)]
    pivots = []
    for j in range(6):
        pivot = a[j][j]
        assert abs(pivot.c)>pivot.r
        pivots.append(pivot.endpoints(28))
        for i in range(j+1,6):
            r = a[i][j]/pivot
            for k in range(j+1,7):
                a[i][k] -= r*a[j][k]
    ans = [I(0)]*6
    for j in reversed(range(6)):
        ans[j]=(a[j][6]-sum(a[j][i]*ans[i] for i in range(j+1,6)))/a[j][j]
        assert ans[j].mag()<S
    return ans,pivots


def polynomial(data):
    matrix,rhs,polys,tails,diagnostic = construct(data)
    coeff, pivots = solve(matrix,rhs)
    diagnostic["pivots_grid_28"] = pivots
    diagnostic["anchor_radius_bits"] = [z.r.bit_length() for z in coeff]
    diagnostic["anchor_grid_1050"] = [z.endpoints(TARGET) for z in coeff]
    joint = [sum(a*p for a,p in zip(coeff,values)) for values in zip(*polys)]
    return joint, sum(tails), diagnostic


def evaluate(poly, tail, t, j):
    assert t.c>t.r and 100*t.mag()<=127*S
    z = I(0)
    for k in range(len(poly)-1, j-1, -1):
        z = z*t+poly[k]*prod(range(k-j+1,k+1))
    return z+I(0,tail)


def root(poly,tail):
    x,y = Q(6800006737,5368709120),Q(3400003369,2684354560)
    left, right = I.exact(x), I.exact(y)
    a, b = evaluate(poly,tail,left,0), evaluate(poly,tail,right,0)
    assert a.c>a.r and b.c < -b.r
    t = I.raw(left.c-left.r, right.c+right.r)
    records = []
    for _ in range(15):
        slope = evaluate(poly,tail,t,1)
        assert slope.c+slope.r<0
        mid = I(t.c)
        new = mid-evaluate(poly,tail,mid,0)/slope
        t = t.intersect(new)
        records.append([slope.endpoints(6),t.r.bit_length()])
        if t.r*10**(TARGET+30)<S:
            break
    assert t.r*10**(TARGET+30)<S
    return t,records


def compose(poly,tail,t):
    # Jets in x where t^2=36*x. Constants cancel in the derivative ratios.
    F = [evaluate(poly,tail,t,j) for j in range(5)]
    assert abs(F[0].c)<=F[0].r
    F[0] = I(0)

    def mult(a,b):
        return [sum(a[k]*b[i-k] for k in range(i+1)) for i in range(5)]

    def bh(j):
        return prod(Q(1,2)-k for k in range(j))/factorial(j)

    r = t*t
    h = [I(0)] + [t*I.exact(bh(j))*(36/r)**j for j in range(1,5)]
    power, g = [I(S)]+[I(0)]*4, [I(0)]*5
    for i in range(5):
        g = [a+F[i]*b/factorial(i) for a,b in zip(g,power)]
        power = mult(power,h)
    J = [comb(3,i)*36**i*r**(3-i) for i in range(4)] + [I(0)]
    for k in (4,16):
        J = mult(J,[comb(i+2,2)*36**i/(k-r)**(i+3) for i in range(5)])
    z = mult(J,g)
    assert z[1].c+z[1].r<0
    r2,r3,r4 = [z[i]*factorial(i)/z[1] for i in (2,3,4)]
    b = r/36
    rho = 1/b-1
    v, L = b*(1-b), 1-2*b
    A = -v*r2/2
    c = (1-A)/b-2
    d = -(c+2)*A+r2/2*(A*L-(c+3)*v+A*A)+r3/6*v*(2*L+3*A)+r4/8*v*v
    # Check the intercept via the earlier affine-transfer formula, too.
    D0 = 198/r+216/(4-r)+216/(16-r)
    alpha = 36/r-2+(1-r/36)*D0/2
    beta = 9/t-t/4
    check = c-(alpha+beta*F[2]/F[1])
    assert abs(check.c)<=check.r
    return {"t":t, "rho":rho, "c":c, "d":d}


def details(data):
    poly,tail,d = polynomial(data)
    t,records = root(poly,tail)
    d["slope_grid_6_and_root_radius_bits"] = records
    actual = compose(poly,tail,t)
    d["parameters"] = {k:v.endpoints(TARGET) for k,v in actual.items()}
    d["parameter_radius_bits"] = {k:v.r.bit_length() for k,v in actual.items()}
    d["grid_digits"] = TARGET
    d["recurrence_sha256"] = REC
    d["binary_digits"] = BITS
    d["orders"] = {"kernel":DEG,"integrals":NR,"point":NP}
    for lo,hi in d["parameters"].values():
        assert hi-lo==1
    old = HERE.parents[2] / "portable_direct/2026-11-27_r6_prefix1117_root_8800_result.json"
    assert sha256(old.read_bytes()).hexdigest() == "367ed5c982ef92405623cfe6633aa29ce1449bfa2e1cb2e355fd8692d84355a9"
    box = json.loads(old.read_bytes())
    for k in ("rho","c","d"):
        lo,hi = map(int,box[k])
        left,right = d["parameters"][k]
        assert lo*10**(TARGET-85)<left<right<hi*10**(TARGET-85)
    return d


if __name__ == "__main__":
    print(json.dumps(details(json.loads((HERE/"raw.json").read_bytes())),sort_keys=True,indent=2))
