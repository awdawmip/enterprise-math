"""Exact checks for the two-colour observer. Run in a complete source checkout."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from hashlib import sha1
from itertools import combinations, product
from math import comb, lcm, prod
from pathlib import Path
from types import ModuleType
import json

if not __debug__:
    raise RuntimeError("Run without -O.")

ROOT = Path(__file__).resolve().parents[4]
TASK = "RS-X6-DELETION-FIXED-TABLE-PHASE-RANGE"
OLD = "research_notes/public_math_intake_20261116/craig_path_restriction/"
PREV = "research_notes/portable_direct/"
KERNEL = "experiments/x6_signed_native_spatial_v16_20260905/signed_brc.py"
PINS = {
    f"research_tasks/{TASK}.md": "b726757b04a7a9967447e8732b47aa64c297a6ad",
    f"research_task_records/{TASK}/TP2-D94CA0E6326E7518919F.json": "9fe73c37d1fad2ca3574c566fdc97ad09ca4b4d4",
    OLD + "boundary3.md": "c66ef13d011eee332b2754f824f6f6d58bcaa7e8",
    OLD + "identification3.md": "0ff9531a6547dd1e297745bfc8ad7fe9262d9bfb",
    OLD + "phase2.md": "57f1b3afde20ef2d175db06ddee674867472d84f",
    OLD + "witness3.md": "2aa97671598b197ef127c163bfc6e60252cf8fe6",
    OLD + "check_witness3.py": "b861491845c30ff78e4918e453ed41ea11dcdcf0",
    OLD + "check_phase2.py": "0d2958032f66b0b80be71c0c2cb794760dd0bf35",
    KERNEL: "300a96e3dc24bf6fff73743037a0347a8bc83176",
    PREV + "20261118_fair_queue_6b0fba/deletion.md": "6519f0314a32297fc8d4008cfe00ae4ae962622e",
    PREV + "2026-12-01_r1_x6_deletion_fixed_table_exact_tangent_width.md": "3d31bfcc6e209df1ce3aa87ac37a076cb32f5a16",
    PREV + "2026-12-02_onhour_x6_deletion_fixed_table_radial_and_diameter_cf6c9193.md": "df718cbd3ce9c021136799dfaa826e6ab4ddde53",
    PREV + "2026-12-03_r2_x6_near_radial_support_393963b7.md": "3c3324fcc6d039be283d05471d1c14fb8d6332eb",
}


def check_bytes(path):
    content = (ROOT / path).read_bytes()
    assert sha1(b"blob %d\0" % len(content) + content).hexdigest() == PINS[path]
    return content


def pinned_module(path):
    module = ModuleType(Path(path).stem)
    exec(compile(check_bytes(path), path, "exec"), module.__dict__)
    return module


for filename in PINS:
    check_bytes(filename)
brc = pinned_module(KERNEL)
ph = pinned_module(OLD + "check_phase2.py")
WORDS = ("XXYY", "XYXY", "XYYX", "YXXY", "YXYX", "YYXX")
HALF = F(1, 2)
V = F(1, 6)
STAR = tuple(F(j, 12) for j in (3, 1, 3, 1, 1, 3))
TEST_T = tuple(F(j, 4) for j in range(-2, 3))


def table(m, v, g, d, h):
    a, b = g * ((1-g)*d+h), g * ((1-g)*d-h)
    return ((1+2*m+v)/4-a, 2*a, (1-v)/2-2*g*d, 2*g*g*d, 2*b, (1-2*m+v)/4-b)


def parameters(mu):
    assert min(mu) >= 0 and sum(mu) == 1
    p = sum(a*j for a, j in zip(mu, (4, 3, 2, 2, 1, 0))) / 4
    m = 2*p-1
    v = 4*mu[0]+2*mu[1]-4*p+1
    loss = (1-v)/2-mu[2]
    g = mu[3]/loss
    d, h = loss/(2*g), (mu[1]-mu[4])/(4*g)
    assert table(m, v, g, d, h) == mu
    return m, v, g, d, h


def bounds(m, v, g):
    assert m*m <= v < 1 and F(1,4) <= g <= F(2,3)
    M = min(F(2,5), v*(1-v)+(1-v)**2*abs(m))
    return (15*(1-v)/64-M/8,
            (15*g/256-abs(3*g-1)/160)*(1-v)-(1-g)*M/4)


def blocks(x, g, t):
    c = (1-g)*x+g*t*(1-x*x)/2
    p = (1+x)/2-t*(1-x*x)/4
    lo = (1-g+c)/2
    assert 0 <= p <= 1 and 0 <= lo <= lo+g <= 1
    assert lo+g*p == (1+x)/2
    return lo, p, c


@cache
def raw_table(x, g, t):
    """Sort individual named assignments, including repeated block labels."""
    lo, p, c = blocks(x, g, t)
    prob = (lo, 1-p, g, p, 1-lo-g)
    out = defaultdict(F)
    for picks in product((0,2,4), (0,2,4), (1,3), (1,3)):
        word = "".join("XY"[j % 2] for j in sorted(picks))
        out[word] += prod(prob[j] for j in picks)
    mu = tuple(out[w] for w in WORDS)
    D = p*(1-p)
    assert mu == table(x, x*x, g, D, c*D)
    return mu


def check_identities():
    count = 0
    for x, g, t in product((F(j,4) for j in range(-4,5)), (F(1,4), HALF, F(2,3)), TEST_T):
        assert sum(raw_table(x, g, t)) == 1
        count += 1
    assert parameters(STAR) == (0, V, HALF, V, 0)
    assert 3*F(1,2)**2*F(1,32) == F(3,128)
    assert F(13,128)-F(3,80)-F(15,64)*F(13,80) == F(133,5120)
    return {"grid_points": count, "ordered_assignments": 36*count}


@cache
def words(a, b):
    return tuple("".join("X" if j in pos else "Y" for j in range(a+b))
                 for pos in combinations(range(a+b), a))


@cache
def deletion(w):
    positions = [[j for j, u in enumerate(w) if u == colour] for colour in "XY"]
    n = len(w)//2
    counts = defaultdict(int)
    for i, j in product(*(combinations(pos, 2) for pos in positions)):
        counts["".join(w[k] for k in sorted(i+j))] += 1
    assert sum(counts.values()) == comb(n,2)**2
    return tuple(F(counts[z], comb(n,2)**2) for z in WORDS)


def layers(n, x, g, t, mode):
    dist = defaultdict(F)
    if mode == "interleaved":
        for k in range(n+1):
            mass = comb(n,k)*abs(x)**k*(1-abs(x))**(n-k)/comb(2*n-k,n)
            for w in words(n-k,n):
                dist["X"*k+w if x >= 0 else w+"X"*k] += mass
    elif mode == "constant":
        p = (1+x)/2
        for k in range(n+1):
            dist["X"*k+"Y"*n+"X"*(n-k)] += comb(n,k)*p**k*(1-p)**(n-k)
    else:
        lo, p, _ = blocks(x, g, t)
        for j in range(n+1):
            for k in range(n-j+1):
                a = comb(n,j)*comb(n-j,k)*lo**j*g**k*(1-lo-g)**(n-j-k)
                for l in range(n+1):
                    w = "X"*j+"Y"*(n-l)+"X"*k+"Y"*l+"X"*(n-j-k)
                    dist[w] += a*comb(n,l)*p**l*(1-p)**(n-l)
    assert min(dist.values()) >= 0 and sum(dist.values()) == 1
    return dist


def check_deletion():
    count = controls = 0
    for n in range(2,7):
        assert len(words(n,n)) == brc.shortest_path_multiplicity((n,n,0,0,0,0)) == comb(2*n,n)
        count += len(words(n,n))
        unif = tuple(sum(deletion(w)[i] for w in words(n,n))/comb(2*n,n) for i in range(6))
        assert unif == (V,)*6
        for x in (F(-1), -F(4,7), F(0), F(2,3), F(1)):
            for g, t, mode in ((HALF, F(1,4), "five"), (F(2,3), -HALF, "five"),
                               (HALF, F(0), "constant"), (HALF, F(0), "interleaved")):
                dist = layers(n, x, g, t, mode)
                coarse = tuple(sum(z*deletion(w)[i] for w, z in dist.items()) for i in range(6))
                base = layers(2,x,g,t,mode)
                assert coarse == tuple(base[w] for w in WORDS)
                if mode == "five":
                    assert coarse == raw_table(x,g,t)
                if mode == "interleaved":
                    lower = (1-abs(x))**n/comb(2*n,n)
                    assert all(dist[w] >= lower for w in words(n,n))
                controls += 1
    for sign in (-1, 1):
        a = layers(2,F(sign), HALF,F(0),"constant")
        b = layers(2,F(-sign,3),HALF,F(0),"constant")
        assert tuple(V/2+a[w]/8+3*b[w]/8 for w in WORDS) == STAR
    return {"levels": [2,6], "balanced_words": count, "deletion_controls": controls,
            "old_full_support_witnesses": 2}


def horner(c, x):
    a = F(0)
    for z in reversed(c):
        a = a*x+z
    return a


def bracket(c, bits=104):
    """Return ordered rational endpoints with opposite weak signs."""
    l = lcm(*(z.denominator for z in c))
    a, b, d, e = (int(z*l) for z in c)
    q = 1 << bits

    def sign(j):
        return ((e*j+d*q)*j+b*q*q)*j+a*q**3

    lo, hi = -q//2, q//2
    assert sign(lo) <= 0 <= sign(hi)
    while hi-lo > 1:
        j = (lo+hi)//2
        if sign(j) <= 0:
            lo = j
        else:
            hi = j
    pair = F(lo,q), F(hi,q)
    assert horner(c,pair[0]) <= 0 <= horner(c,pair[1])
    return pair


def digits(pair, k=24):
    assert pair[0] <= pair[1]
    scale = 10**k
    a = pair[0]*scale
    b = pair[1]*scale
    out = [a//1, -((-b)//1)]
    assert out[1]-out[0] <= 2
    return out


def moments(law, m, v):
    assert all(abs(x) <= 1 and y > 0 for x, y in law)
    seq = tuple(sum(x**j*y for x, y in law) for j in range(7))
    assert seq[:3] == (1,m,v)
    return seq


def verify_law(law, params):
    m, v, g, d, h = params
    _, _, _, u, r, s, z = moments(law, m, v)
    dlo, hlo = bounds(m,v,g)
    assert 0 < d <= dlo and abs(h) <= 4*hlo*d
    target = table(*params)
    assert parameters(target) == params
    W = 1-v
    XW = m-u
    W2 = 1-2*v+r
    XW2 = m-2*u+s
    W3 = 1-3*v+3*r-z
    D = (W/4, XW/4, -W2/16, F(0))
    K = ((1-g)*XW/4, g*W/8+(2-3*g)*(v-r)/8,
         (3*g-1)*XW2/16, -g*W3/32)
    P = tuple(a-(h/d)*b for a, b in zip(K,D))
    assert horner(K, HALF) >= hlo and horner(K, -HALF) <= -hlo
    # Compare all coefficients via 5 evaluations (degree at most 4).
    base = table(m,v,g,F(0),F(0))
    for t in TEST_T:
        total = horner(D,t)
        assert dlo <= total <= F(1,4)
        raw = [raw_table(x,g,t) for x, _ in law]
        mu = tuple(sum(z*a for (_,z), a in zip(law,row)) for row in zip(*raw))
        residual = tuple(d*(a-b)-total*(goal-b) for a,b,goal in zip(mu,base,target))
        assert residual == tuple(g*d*horner(P,t)*j for j in (-1,2,0,0,-2,1))
    tl, th = bracket(P)
    mid = (th+tl)/2
    err = F(13,80)*(th-tl)/2
    lo, hi = horner(D,mid)-err, horner(D,mid)+err
    assert 0 < lo <= hi
    return {"area_law": law, "poly_ascending": P, "root": digits((tl,th)),
            "five_block_probability": digits((d/hi, min(F(1),d/lo)))}


def grid_laws(m, v):
    grid = [F(i,12) for i in range(-12,13)]
    for x,y in combinations(grid,2):
        if x < m < y and v == m*(x+y)-x*y:
            yield ((x,(y-m)/(y-x)), (y,(m-x)/(y-x)))
    for x,y,z in combinations(grid,3):
        def weight(a,b,c):
            return (v-(b+c)*m+b*c)/((a-b)*(a-c))
        law = ((x,weight(x,y,z)), (y,weight(y,x,z)), (z,weight(z,x,y)))
        if all(q > 0 for _,q in law):
            yield law


def compensation_box():
    delta = F(1,1000)
    lmin, lmax = V-delta, V+delta
    qmin, qmax = V/2-delta, V/2+delta
    gmin, gmax = qmin/lmax, qmax/lmin
    dmin, dmax = lmin*lmin/(2*qmax), lmax*lmax/(2*qmin)
    hmax = delta/(2*gmin)
    hlo = min(bounds(F(0),V,g)[1] for g in (gmin,gmax))
    assert F(1,4) < gmin < gmax < F(2,3)
    assert 0 < dmin <= dmax < bounds(F(0), V, HALF)[0]
    assert hmax < 4*hlo*dmin
    return {"g": (gmin,gmax), "d": (dmin,dmax), "max_abs_h": hmax,
            "min_allowed_abs_h_cap": 4*hlo*dmin, "mix_weight": delta/(1+delta)}


def check_laws():
    base = parameters(STAR)
    small = F(1,20)
    cases, examples = [], []
    for m,v,g,sign in ((F(0),V,HALF,0), (small,F(1,8),F(3,5),1), (-small,F(1,8),F(3,5),-1)):
        d0,h0 = bounds(m,v,g)
        params = base if sign == 0 else (m,v,g,d0,sign*4*h0*d0)
        count = [0,0]
        for law in grid_laws(m,v):
            sample = verify_law(law,params)
            count[len(law)-2] += 1
            if count == [0,1] or (m == 0 and len(law)==2 and law[0][0] == -1):
                examples.append(sample)
        assert sum(count)
        cases.append({"parameters": params, "two_points": count[0], "three_points": count[1]})
    for m, g in ((F(0), F(1,4)), (F(1,4), F(2,3))):
        d0,h0 = bounds(m,m*m,g)
        verify_law(((m,F(1)),), (m,m*m,g,d0,4*h0*d0))
    asymmetric = ((F(-1), F(1,9)), (F(0), F(2,3)), (HALF,F(2,9)))
    examples.append(verify_law(asymmetric,base))
    mix = [layers(2,x,HALF,F(0),"interleaved") for x,_ in asymmetric]
    mid = tuple(sum(y*component[w] for (_,y),component in zip(asymmetric,mix)) for w in WORDS)
    corrected = tuple((1001*u-v)/1000 for u,v in zip(STAR,mid))
    params = parameters(corrected)
    assert params[:2] == (0,V)
    cert = verify_law(asymmetric,params)
    return {"grid": cases, "point_law_checks": 2, "samples": examples,
            "corrected_table": corrected, "corrected_law_certificate": cert}


# Inherited finite unit roots. Interval endpoints are in units 2^-384.
SCALE = ph.S
BITS = 113
SBITS = 96
ERR = SCALE // (2 << BITS)
a0, a1 = ph.scale(ph.root(BITS+3)[1], 1 << BITS)
ALPHA = (a0-ERR, a1+ERR)
C1, S1 = ph.root(3)


def real(x):
    y = SCALE*x
    return y//1, -((-y)//1)


def enlarged(a, e):
    margin = real(e)[1]
    return a[0]-margin, a[1]+margin


def endpoints(a):
    return F(a[0], SCALE), F(a[1], SCALE)


def show(a):
    return digits(endpoints(a))


@cache
def U(x):
    # Replace x by a dyadic below it, then use |U'| <= 1.
    assert 0 <= x <= 1
    j = (x*(1 << BITS))//1
    c, s = ph.cpow(ph.root(BITS+3), j)
    return enlarged(c, F(1,1<<BITS)), enlarged(s, F(1,1<<BITS))


def tau(c):
    u,w = U(c)
    return ph.ratio(w,u)


def psi(y):
    assert y > 0
    c,s = U(y)
    den, twice = real(1-y*y), real(2*y)
    num = ph.sub(ph.mul(den,ph.mul(ALPHA,s)), ph.mul(twice,ph.sub(c,C1)))
    div = ph.add(ph.mul(den,ph.sub(ph.mul(ALPHA,c),S1)),
                 ph.mul(twice,ph.sub(s,ph.mul(real(y),S1))))
    return ph.ratio(num,div)


def solve_slope(f, boundary, slope):
    lo, hi = F(0), boundary
    assert endpoints(f(hi))[0] > slope > 0
    for _ in range(SBITS):
        q = (lo+hi)/2
        left, right = endpoints(f(q))
        if left > slope:
            hi = q
        else:
            assert right < slope
            lo = q
    assert endpoints(f(lo))[1] < slope < endpoints(f(hi))[0]
    return lo, hi


def angular_check():
    v, slope = V, F(1,50)
    cv, sv = U(v)
    tangent = ph.ratio(ph.scale(ph.sub(sv,ph.mul(real(v),S1)),2),real(1+v))
    wl, wh = endpoints(tangent)
    assert F(21728677752503435682738,10**24) < wl <= wh < F(21728677752503435682743,10**24)
    # Recompute the universal control using the pinned source's input precision.
    fl,dl = ph.evaluate(ph.r0)
    fr,dr = ph.evaluate(ph.r0+1)
    assert fl[0] > 0 > fr[1]
    universal = (max(dl[0],dr[0]),dl[1]+ph.up(2*fl[1],ph.den))
    assert digits(endpoints(universal),22) == [388424244518264034044,388424244518264034045]
    assert wh < endpoints(universal)[0]
    boundary = (1-v)/2
    top = psi(v)
    bottom = tau(boundary)
    assert 0 < top[0] < top[1] < bottom[0] < bottom[1] < SCALE

    # Maximum for the nonradial direction (1,1/50).
    yl,yh = solve_slope(psi,v,slope)
    c,s = U(yl)
    q = ph.ratio(ph.sub(c,C1),real(1-yl*yl))
    r = ph.ratio(ph.sub(s,ph.mul(real(yl),S1)),real(1-yl*yl))
    maximum = ph.add(C1, ph.mul(real(1-v),ph.add(q,ph.mul(real(slope),r))))
    maximum = enlarged(maximum, yh-yl)

    # Minimum C(sqrt(v+c*c))/C(c), with derivative magnitude below 4.
    cl,ch = solve_slope(tau,boundary,slope)
    rlo,rhi = endpoints(ph.sqrt_interval(real(v+cl*cl)))
    val = enlarged(U(rlo)[0],rhi-rlo)
    minimum = enlarged(ph.ratio(val,U(cl)[0]),4*(ch-cl))
    assert minimum[1] < maximum[0]
    return {"interval_unit": "1e-24", "width_tangent": show(tangent),
            "maximum_slope_transition": show(top), "minimum_slope_transition": show(bottom),
            "slope_1_over_50": {"maximizer_y": digits((yl,yh)), "minimizer_c": digits((cl,ch)),
                               "minimum": show(minimum), "maximum": show(maximum),
                               "width": show(ph.sub(maximum,minimum))},
            "all_tables_diameter_unit_1e-22": digits(endpoints(universal),22)}


if __name__ == "__main__":
    report = {
        "source_blobs": PINS, "word_order": WORDS, "fixed_table": STAR,
        "polynomial_identity": check_identities(), "deletion": check_deletion(),
        "Delta_and_H_at_star": bounds(F(0), V, HALF),
        "full_support_compensation": compensation_box(),
        "roots_and_probabilities_unit": "1e-24",
        "cubic": check_laws(), "angular_certificate": angular_check(),
    }
    print(json.dumps(report, indent=2, sort_keys=True, default=str))
