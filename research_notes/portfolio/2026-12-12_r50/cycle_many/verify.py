"""Exact positive-circle checks for the three homogeneous terms and probes."""
from fractions import Fraction as Q
from itertools import chain
import json
from math import lcm
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Assertions required")

api = run_path(str(Path(__file__).parent/"probes.py"))
Probes, dot, evaluate, beta = (api[k] for k in ("Probes", "dot", "evaluate", "beta"))


def split(lengths, cols, q):
    common = lcm(*q)
    rr, cc = [], []
    for r, c in zip(lengths, cols, strict=True):
        rr.extend([r*(common//q[c])]*q[c])
        cc.extend([c]*q[c])
    return rr, cc


def direct(r, check=False):
    # Prefix power sums in a common integer denominator.
    n = len(r)
    den = sum(r)
    assert min(r) > 0
    xs = [0]
    for u in r[:-1]:
        xs.append(xs[-1]+u)
    X, Y = sum(xs), sum(x*x for x in xs)
    A = B = C = u = v = w = z = 0
    for i, x in enumerate(xs):
        d2 = i*x*x-2*x*u+v
        d3 = i*x**3-3*x*x*u+3*x*v-w
        d4 = i*x**4-4*x**3*u+6*x*x*v-4*x*w+z
        A += 2*(den*den*d2-2*den*d3+d4)
        t = den*(i*x-u+(X-u-x)-(n-1-i)*x)-(n*x*x-2*x*X+Y)
        B += t*t
        C += t
        u += x
        v += x*x
        w += x**3
        z += x**4
    if check:
        K = [[abs(x-y)*(den-abs(x-y)) for y in xs] for x in xs]
        assert A == sum(a*a for row in K for a in row)
        assert B == sum(sum(row)**2 for row in K)
        assert C == sum(map(sum, K))
    return Q(n*n*A-2*n*B+C*C, den**4)


def layers(lengths, cols, q):
    a, b, c = [direct(split(lengths, cols, [s*x for x in q])[0]) for s in (1, 2, 3)]
    f4 = ((c-b)/5-(b-a)/3)/8
    f2 = (b-a)/3-5*f4
    return a-f4-f2, f2, f4


def state(lengths, cols, plan):
    ell = [Q(r, sum(lengths)) for r in lengths]
    k = plan.k
    a = [sum(x*x for x, c in zip(ell, cols) if c == i) for i in range(k)]
    d = [a[i]**2/9-4*sum(x**3 for x, c in zip(ell, cols) if c == i)/15
         for i in range(k)]

    def signed(v):
        start = 0
        ms = []
        for c in cols:
            ms.append(start+Q(v[c], 2))
            start += v[c]
        assert start == 0
        m = dot(ell, ms)
        return -Q(2, 3)*sum(x*((u-m)**2+Q(v[c]**2, 12))
                            for x, u, c in zip(ell, ms, cols))

    diag = [signed(v) for v in plan.v]
    assert all(-plan.H <= x <= Q(-1, 18) for x in diag)
    b = [diag[i] if i == j else
         signed([x+y for x, y in zip(plan.v[i], plan.v[j])])-diag[i]-diag[j]
         for i, j in plan.pairs]
    assert max(map(abs, b)) <= plan.H
    samples = {q: layers(lengths, cols, q) for q in plan.x+plan.y+plan.z}
    p = [samples[q][2]-9*dot(plan.leading(q)[1], b)**2
         for q in plan.x[:len(plan.small)]]
    rhs = [samples[q][1]-dot(plan.leading(q)[1], b) for q in plan.y]
    y = [dot(row, rhs) for row in plan.inverse]
    output = p, b, y, a, d
    assert all(evaluate(plan, output, q) == f for q, f in samples.items())
    # Evaluate the large planned probes by the exact common scalar law.
    values = []
    for rows, scale in ((plan.x, plan.T**2), (plan.y, plan.T), (plan.z, 1)):
        for q in rows:
            a0, a2, a4 = samples[q]
            value = a0+a2*scale**2+a4*scale**4
            assert value == sum(evaluate(plan, output, tuple(scale*x for x in q)))
            values.append(value)
    return output, values


def check(cols):
    k = max(cols)+1
    counts = [cols.count(i) for i in range(k)]
    r = [(7*i*i+3*i+5) % 19+1 for i in range(len(cols))]
    plan = Probes(counts)
    st, values = state(r, cols, plan)
    q = tuple(1+i % 3 for i in range(k))
    u = tuple(1+(i+1) % 3 for i in range(k))
    rr, cc = split(r, cols, q)
    rrr, ccc = split(rr, cc, u)
    product = tuple(x*y for x, y in zip(q, u))
    b1, b2 = beta(plan, st, q), beta(plan, st, product)
    assert b1 == 2*direct(rr, True)/len(rr)**4
    assert b2 == 2*direct(rrr, True)/len(rrr)**4
    assert len(ccc) == dot(counts, product)
    assert evaluate(plan, st, product) == layers(r, cols, product)
    result = {"counts": counts, "word": cols, "resistances": r,
              "groups": [len(x) for x in (plan.x, plan.y, plan.z)],
              "t": plan.t, "T": plan.T, "K": str(plan.K), "U": str(plan.U),
              "minimum_margin": str(plan.margin), "probes": len(values),
              "steps": [q, u], "successive_beta": [str(b1), str(b2)]}
    if k == 3:
        changed = r.copy()
        changed[0] += 1
        changed[1] -= 1
        other, shifted = state(changed, cols, plan)
        ds = max(abs(x-y) for x, y in zip(chain(*st), chain(*other)))
        df = max(abs(x-y) for x, y in zip(values, shifted))
        assert 0 < ds <= 2*plan.K*df
        result["nonzero_secant"] = [str(ds), str(df)]
    return result


if __name__ == "__main__":
    examples = [[0, 0, 1, 0, 1, 1, 1],
                [0, 1, 2, 0, 1, 2, 0, 2],
                [0, 1, 2, 3, 3],
                [0, 3, 4, 1, 2, 4, 3, 3, 2, 4, 1, 3, 4, 2, 4]]
    print(json.dumps([check(word) for word in examples], indent=2))
