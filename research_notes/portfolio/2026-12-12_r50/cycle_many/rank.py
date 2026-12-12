"""Four exact modular rank witnesses for arbitrary inherited colours."""
from math import comb
import json

if not __debug__:
    raise RuntimeError("Assertions required")

P = 11
SEEDS = {2: 9, 3: 14, 4: 4, 5: 5}


def dimension(k):
    return comb(k+2, 3)+comb(k+1, 2)+k*comb(k, 2)+2*k


def data(k):
    state = SEEDS[k]

    def take(m):
        nonlocal state
        state = (1664525*state+1013904223) % (2**32)
        return (state >> 8) % m

    d = dimension(k)
    points = [0]+[1+take(P-1) for _ in range(d)]+[0]
    cols = [take(k) for _ in range(d+1)]
    probes = [[1+take(7) for _ in range(k)] for _ in range(d)]
    lengths = [(b-a-1) % P+1 for a, b in zip(points, points[1:])]
    assert min(lengths) > 0 and sum(lengths) % P == 0
    assert len(set(cols)) == k and len(set(map(tuple, probes))) == d
    return lengths, cols, probes


def positions(lengths, cols, probe):
    xs, x = [], 0
    for r, c in zip(lengths, cols, strict=True):
        q = probe[c]
        step = r*pow(q, -1, P) % P
        xs.extend((x+j*step) % P for j in range(q))
        x = (x+r) % P
    return xs


def moments(xs):
    n = len(xs)
    X, Y, Z = sum(xs), sum(x*x for x in xs), sum(x**3 for x in xs)
    left = C = CR = 0
    for i, x in enumerate(xs):
        s = 2*i+1-n
        r = (s*x-(2*left+x-X)-(n*x*x-2*x*X+Y)) % P
        C += r
        CR += r*x
        left += x
    return tuple(v % P for v in (n, X, Y, Z, C, CR))


def tangent(lengths, cols, probe):
    # The actual word repeats the short piece P times and finishes in A,B.
    # Positive resistances are lengths * P (list repetition), then 1, P.
    # Their sum is 1 modulo P.
    piece = positions(lengths, cols, probe)
    last = positions([1, P], [0, 1], probe)
    total = moments(last)
    assert moments(piece*P+last) == total
    n, X, Y, Z, C, CR = total
    A = B = R = 0
    grad = []
    for i, x in enumerate(piece):
        s = 2*i+1-n
        sx = 2*A+x-X
        sy = 2*B+x*x-Y
        r = (s*x-sx-(n*x*x-2*x*X+Y)) % P
        sd = n*x-X
        ssd2 = s*x*x-2*x*sx+sy
        sd3 = n*x**3-3*x*x*X+3*x*Y-Z
        g = (n*n*(sd-3*ssd2+2*sd3)+(C-n*r)*(s-2*sd)
             -n*(2*R+r-C-2*x*C+2*CR))
        grad.append(4*g % P)
        A += x
        B += x*x
        R += r
    result = [0]*(len(cols)+1)
    i = 0
    for j, c in enumerate(cols):
        q = probe[c]
        inv = pow(q, -1, P)
        for t in range(q):
            result[j] += grad[i]*(q-t)*inv
            result[j+1] += grad[i]*t*inv
            i += 1
    assert i == len(piece)
    return [x % P for x in result[1:-1]]


def direct(xs):
    # Sum the polynomial K^2 over earlier vertices using four prefix powers.
    n = len(xs)
    X, Y = sum(xs), sum(x*x for x in xs)
    A = B = C = u = v = w = z = 0
    for i, x in enumerate(xs):
        d2 = i*x*x-2*x*u+v
        d3 = i*x**3-3*x*x*u+3*x*v-w
        d4 = i*x**4-4*x**3*u+6*x*x*v-4*x*w+z
        A += 2*(d2-2*d3+d4)
        r = i*x-u+(X-u-x)-(n-1-i)*x-(n*x*x-2*x*X+Y)
        B += r*r
        C += r
        u += x
        v += x*x
        w += x**3
        z += x**4
    return (n*n*A-2*n*B+C*C) % P


def audit(lengths, cols, probe, h):
    # A check via a fourth-degree coefficient, no tangent formulas.
    fixed = positions(lengths, cols, probe)*(P-1)+positions([1, P], [0, 1], probe)
    direction = [0]+h+[0]

    def f(t):
        varied = [r+t*(b-a) for r, a, b in zip(lengths, direction, direction[1:])]
        return direct(positions(varied, cols, probe)+fixed)

    return ((f(-2)-8*f(-1)+8*f(1)-f(2))*pow(12, -1, P)) % P


def determinant(rows):
    a = [r[:] for r in rows]
    det = 1
    for i in range(len(a)):
        j = next(j for j in range(i, len(a)) if a[j][i] % P)
        if j != i:
            det = -det
            a[i], a[j] = a[j], a[i]
        det = det*a[i][i] % P
        inv = pow(a[i][i], -1, P)
        for j in range(i+1, len(a)):
            c = a[j][i]*inv % P
            if c:
                a[j] = [(x-c*y) % P for x, y in zip(a[j], a[i], strict=True)]
    return det


def check(k):
    lengths, cols, probes = data(k)
    rows = [tangent(lengths, cols, q) for q in probes]
    det = determinant(rows)
    assert det
    d = dimension(k)
    h = [(j*j+3*j+1) % P for j in range(d)]
    audits = []
    for i in (0, d//2, d-1):
        val = audit(lengths, cols, probes[i], h)
        assert sum(x*y for x, y in zip(rows[i], h, strict=True)) % P == val
        audits.append(val)
    return {"k": k, "seed": SEEDS[k], "dimension": d,
            "edges": P*len(cols)+2, "total_resistance": P*sum(lengths)+1+P,
            "colour_counts": [P*cols.count(i)+(i < 2) for i in range(k)],
            "det_mod_11": det, "four_point_checks": audits,
            "piece_lengths": lengths, "piece_colours": cols}


def single():
    lengths = [4, 6, 7, 9]
    a = []
    inv = pow(sum(lengths), -1, P)
    for q in (1, 2, 3):
        row = []
        for i in range(3):
            def f(h):
                r = lengths[:]
                r[i] += h
                r[-1] -= h
                assert min(r) > 0
                return direct([x*inv % P for x in positions(r, [0]*4, [q])])

            row.append(((f(-2)-8*f(-1)+8*f(1)-f(2))*pow(12, -1, P)) % P)
        a.append(row)
    assert determinant(a) == 4
    return {"k": 1, "lengths": lengths, "rows": a, "det_mod_11": 4}


if __name__ == "__main__":
    print(json.dumps([single()]+[check(k) for k in SEEDS], indent=2))
