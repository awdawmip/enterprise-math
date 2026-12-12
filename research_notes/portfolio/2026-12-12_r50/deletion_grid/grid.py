"""Exact template LP. Nonincreasing rows encode all original two-colour words."""
from fractions import Fraction as F
from functools import cache
from hashlib import sha1
from importlib.util import module_from_spec, spec_from_file_location
from math import lcm
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O.")

BASE = Path(__file__).resolve().parents[1] / "deletion" / "verify.py"
source = BASE.read_bytes()
base_sha = sha1(b"blob %d\0" % len(source) + source).hexdigest()
assert base_sha == "6912b1e2f58cecae0cfeb6456d856a896bcf2dce"
spec = spec_from_file_location("template_observer", BASE)
base = module_from_spec(spec)
spec.loader.exec_module(base)

D = range(6)
ONE = tuple(tuple(F(i==j) for i in D) for j in D)
FACE = tuple(F(j,48) for j in (11,6,2,12,6,11))
STAR = base.STAR


def target(e):
    return tuple(a+(b-a)*e for a,b in zip(FACE,STAR))


def state(mu):
    assert len(mu)==6 and min(mu)>=0 and sum(mu)==1
    p = sum(a*j for a,j in zip(mu,(4,3,2,2,1,0)))/4
    h = mu[0]+mu[1]/2
    return F(1),p,h,h+mu[3]/2,h+mu[2]/2,mu[0]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def scales(n):
    return 1,n*n,n**4,n**3,n**3,n**4


def rhs(n,mu):
    return tuple(z*x for z,x in zip(scales(n),state(tuple(map(F,mu)))))


def shift(n,mask):
    assert type(mask) is int and 0<=mask<16
    return (0,0)+tuple(F(u,4*n*n)*s*((mask>>i)&1)
                       for i,(s,u) in enumerate(zip(scales(n)[2:],(2,1,1,2))))


def base_path(path):
    return path[0] if type(path[0]) is tuple else path


def cost(path,scores):
    return scores[sum(base_path(path))]


def column(path):
    if type(path) is int:  # phase I
        return ONE[path]
    if type(path[0]) is tuple:
        p,mask = path
        return tuple(x-e for x,e in zip(column(p),shift(len(p),mask)))
    n = len(path)
    assert all(n>=j>=0 for j in path)
    assert all(x>=y for x,y in zip(path,path[1:]))
    k = sum(path)
    return (1, k, k*k, sum((2*i+1)*j for i,j in enumerate(path)),
            sum(j*j for j in path), sum((2*i+1)*j*j for i,j in enumerate(path)))


def price(n,y,scores,outer=False):
    """Maximum exact reduced cost and a realizing column."""
    d = lcm(*(v.denominator for v in y))
    y0,y1,y2,y3,y4,y5 = (int(v*d) for v in y)
    bits = n.bit_length()
    prev = [{0:(0,0)}]*(n+1)
    for i in range(1,n+1):
        odd = 2*i-1
        best = {}
        curr = [None]*(n+1)
        for j in range(n,-1,-1):
            add = y3*odd*j+(y4+y5*odd)*j*j
            for k,(cost,code) in prev[j].items():
                value = cost+add
                old = best.get(k+j)
                if old is None or value < old[0]:
                    best[k+j] = (value,(code<<bits)+j)
            curr[j] = best.copy()
        prev = curr
    assert len(best) == n*n+1
    delta,code = max((scores[k]*d-y0-y1*k-y2*k*k-cost,code)
                     for k,(cost,code) in best.items())
    path = tuple((code>>(bits*j)) % (1<<bits) for j in range(n-1,-1,-1))
    assert F(delta,d) == scores[sum(path)]-dot(y,column(path))
    if outer:
        bonus,mask = max((dot(y,shift(n,j)),j) for j in range(16))
        return F(delta,d)+bonus,(path,mask)
    return F(delta,d),path


def pivot(mat,direction,i):
    chosen = tuple(z/direction[i] for z in mat[i])
    return tuple(chosen if j==i else tuple(a-direction[j]*b for a,b in zip(row,chosen))
                 for j,row in enumerate(mat))


def inverse(paths):
    aug = [list(x)+list(row) for x,row in zip(zip(*(column(p) for p in paths)),ONE)]
    for i in D:
        k = next(j for j in range(i,6) if aug[j][i])
        aug[k],aug[i] = aug[i],aug[k]
        aug = list(pivot(aug,tuple(F(row[i]) for row in aug),i))
    return tuple(row[6:] for row in aug)


def solve(n,mu,scores,warm=None,outer=False):
    """Two-phase revised simplex with lexicographic ratio comparisons."""
    assert n>=2 and len(scores)==n*n+1
    r = rhs(n,mu)
    paths = list(range(6)) if warm is None else list(warm)
    inv = ONE if warm is None else inverse(paths)
    steps = [0,0]

    def costs(phase):
        return [-int(type(p) is int) if phase==0 else cost(p,scores) for p in paths]

    def weights():
        return tuple(dot(row,r) for row in inv)

    def dual(phase):
        c = costs(phase)
        return tuple(dot(c,col) for col in zip(*inv))

    assert min(weights())>=0
    for phase in ([0,1] if warm is None else [1]):
        lex = ONE
        pay = (0,)*(n*n+1) if phase==0 else scores
        while True:
            y = dual(phase)
            best,path = price(n,y,pay,outer)
            if best <= 0:
                break
            direction = tuple(dot(row,column(path)) for row in inv)
            w = weights()
            i = min((i for i in D if direction[i] > 0),
                    key=lambda i: tuple(a/direction[i] for a in (w[i],)+lex[i]))
            inv = pivot(inv,direction,i)
            lex = pivot(lex,direction,i)
            paths[i] = path
            steps[phase] += 1
            assert min(weights()) >= 0

        if phase == 0:
            if dot(y,r) < 0:
                return {"feasible": False, "separator": y, "iterations": steps}
            assert dot(y,r)==0
            # Replace zero artificial basics without changing the represented point.
            for i in D:
                if type(paths[i]) is not int:
                    continue
                assert weights()[i] == 0
                for sign in (1,-1):
                    delta,path = price(n,tuple(sign*v for v in inv[i]),pay,outer)
                    if delta > 0:
                        break
                else:
                    raise ArithmeticError("template columns have deficient rank")
                direction = tuple(dot(row,column(path)) for row in inv)
                inv = pivot(inv,direction,i)
                paths[i] = path
            assert min(weights())>=0

    value = dot(weights(),costs(1))
    assert value == dot(r,y)
    return {"feasible": True, "basis": tuple(paths), "weights": weights(),
            "dual": y, "value": value, "iterations": steps}


def refine(paths,factor):
    """Replicate every original position in both colours."""
    return tuple(tuple(factor*j for j in p for _ in range(factor)) for p in paths)


@cache
def root_arithmetic(bits):
    """Instantiate the checked integer unit-root functions at a finer grid."""
    ph = base.pinned_module(base.OLD+"check_phase2.py")
    ph.S = 1 << (6*bits+64)
    ph.ONE = (ph.S,ph.S)
    ph.ZERO = (0,0)
    ph.root.cache_clear()
    return ph


def score_intervals(x,bits):
    if bits<=90:
        c,s = base.U(abs(x))
        return c,s,base.SCALE
    ph = root_arithmetic(bits)
    steps = bits+16
    j = (abs(x)*(1<<steps))//1
    c,s = ph.cpow(ph.root(steps+3),j)
    err = ph.S >> steps
    return (c[0]-err,c[1]+err),(s[0]-err,s[1]+err),ph.S


@cache
def objective(n,a,b,bits=None):
    """Lower integer scores for |a|+|b|<=1, rounded outward at most twice."""
    a,b = F(a),F(b)
    assert 0 < abs(a)+abs(b) <= 1
    if bits is None:
        bits = max(64,(n*n).bit_length())
    assert bits>=8
    den = 1<<bits
    values = []
    for j in range(n*n+1):
        x = F(2*j,n*n)-1
        c,s,scale = score_intervals(x,bits)
        bb = b if x>=0 else -b
        lower = min(a*c[0],a*c[1])+min(bb*s[0],bb*s[1])
        upper = max(a*c[0],a*c[1])+max(bb*s[0],bb*s[1])
        z = (lower*den)//scale
        assert upper*den <= (z+2)*scale
        values.append(z)
    # c''(theta) = -4 alpha^2 c(theta). Enclose an upper bound for 2 alpha^2 c.
    C1 = base.endpoints(base.C1)
    alpha = base.endpoints(base.ALPHA)
    mx = (a if a>=0 else a*C1[0])+abs(b)*C1[1]
    kappa = 2*mx*(alpha[1] if mx>=0 else alpha[0])**2
    return tuple(values),den,kappa


def positive(x):
    return max(F(0),x)


def outer_scores(n,a,b):
    scores,den,kappa = objective(n,a,b)
    k = -((-kappa*den)//1)
    return tuple(n**4*v+k*j*j for j,v in enumerate(scores)), n**4*den, F(k,den)


def certify(n,mu,a,b,result,outer=False):
    """Check primal and dual independently. Requires tuple paths and exact numbers."""
    scores,den,kappa = outer_scores(n,a,b) if outer else objective(n,a,b)
    r = rhs(n,mu)
    if not result["feasible"]:
        y = result["separator"]
        assert dot(y,r) < 0 and price(n,y,(0,)*(n*n+1),outer)[0] <= 0
        return None
    paths,w,y = (result[k] for k in ("basis","weights","dual"))
    assert len(paths)==len(w)==len(y)==6 and min(w)>=0
    for path in paths:
        p = base_path(path)
        assert (p is not path)==outer
        assert len(p)==n and all(type(j) is int for j in p)
    assert tuple(dot(w,row) for row in zip(*(column(p) for p in paths))) == r
    assert price(n,y,scores,outer)[0] <= 0
    value = dot(w,(cost(p,scores) for p in paths))
    assert value==dot(y,r)==result["value"]
    if outer:
        return value/den + F(2*n**4,den) - kappa*state(tuple(map(F,mu)))[2]
    z = tuple(s*t/den for s,t in zip(scales(n),y))
    extra = (2*positive(z[2]+kappa)+positive(z[3])+positive(z[4])+2*positive(z[5]))/(4*n*n)
    return value/den,(value+2)/den+extra


def support_bounds(n,mu,a,b):
    """A posteriori bounds at finite n for the maximum of aR+bT."""
    mu,a,b = tuple(map(F,mu)),F(a),F(b)
    norm = abs(a)+abs(b)
    if not norm:
        raise ValueError("Provide a nonzero direction.")
    a,b = a/norm,b/norm
    full = solve(n,mu,objective(n,a,b)[0])
    relaxed = solve(n,mu,outer_scores(n,a,b)[0],outer=True)
    pair = certify(n,mu,a,b,full)
    hi = certify(n,mu,a,b,relaxed,outer=True)
    if hi is None:
        assert pair is None
        return {"incompatible":True,"outer_witness":relaxed}
    lo = None
    if pair is not None:
        lo = pair[0]
        hi = min(hi,pair[1])
        assert lo<=hi
    return {"lower":None if lo is None else lo*norm,"upper":hi*norm,
            "grid_witness":full,"outer_witness":relaxed}


def enclose_interior(mu,a,b,tolerance):
    """For an interior table. No termination promise for boundary tables."""
    tolerance = F(tolerance)
    if tolerance<=0:
        raise ValueError("Positive absolute tolerance required.")
    n = 2
    while True:
        answer = support_bounds(n,mu,a,b)
        if answer.get("incompatible") or (answer["lower"] is not None and
                                           answer["upper"]-answer["lower"]<=tolerance):
            return n,answer
        n *= 2
