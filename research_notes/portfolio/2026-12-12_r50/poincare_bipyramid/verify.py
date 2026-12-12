"""Bipyramid transport and Euler correction on original standard matching matrices."""
from collections import Counter
from hashlib import sha256
from importlib.metadata import version
from itertools import product
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("Run without -O.")

sibling = Path(__file__).resolve().parent.parent/"poincare"
sources = {
    "model.py": "8bc20fced4a0e9659cfaacdd3befb7a270268befb3c0f8a5324ccb930a5ec2d0",
    "surfaces.py": "e817464a7754697a03cc38e2adc36c7830c4f38dc5ffd881d301891fad3602eb",
}
for file, digest in sources.items():
    assert sha256((sibling/file).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(sibling))
import model as M
import surfaces
assert Path(M.__file__).resolve() == sibling/"model.py"
assert Path(surfaces.__file__).resolve() == sibling/"surfaces.py"

a, b, c, U, D, W = range(6)
RIM = (a, b, c)
CYCLE = ((a, b, c), (b, c, a), (c, a, b))
OLD = (((U, a, b, c), 1), ((D, a, b, c), -1))
NEW = tuple(((U, D, j, k), 1) for i, j, k in CYCLE)
EXT = tuple(((s, W, j, k), -1 if s == U else 1) for s in (U, D) for i, j, k in CYCLE)
CENTER = tuple(y for _ in RIM for y in (0, -1, 1))
OLD_EDGE = M.blocks(OLD)
NEW_EDGE = M.blocks(NEW)
assert tuple(NEW_EDGE[U, D]) == CENTER


def project(vec):
    assert M.dot(CENTER, vec) == 0
    y = {}
    for i, j, k in CYCLE:
        y[i, j], y[i, k] = vec[3*i+1:3*i+3]
    r = (0, y[a, b]-y[b, a], y[a, c]-y[c, a])
    H = (r[b]+y[b, c], r[c]+y[c, a], r[a]+y[a, b])
    for (i, j), z in y.items():
        assert z == H[3-i-j]-r[i]
    S = tuple(vec[3*i]+r[i] for i in RIM)
    shift = sum(r)-H[a]
    Q = tuple(v-shift for v in S)+tuple(S[i]+H[i]-H[a] for i in RIM)
    change = {}
    for i, j, k in CYCLE:
        change[i, U] = shift-r[i]
        change[i, D] = H[a]-H[i]-r[i]
        change[i, j] = H[j]+shift-r[i]-S[k]
        change[i, k] = H[k]+shift-r[i]-S[j]
    return Q, change, shift, r, H, S


def inverse(Q, r):
    assert r[a] == 0
    delta = tuple(Q[i]-Q[i+3] for i in RIM)
    H = tuple(2*delta[a]+sum(r)-di for di in delta)
    return tuple(z for i, j, k in CYCLE for z in (
        Q[i]-r[i]-delta[a], H[k]-r[i], H[j]-r[i]))


def parameters(cols):
    pivot = next((j for j in cols if CENTER[j]), None)
    for j in cols:
        if j == pivot:
            continue
        row = list(M.unit(9, j))
        if pivot is not None:
            row[pivot] = -CENTER[pivot]*CENTER[j]
        yield tuple(row)


def raw_check(vec, u, d, Z):
    Q, change, shift, r, H, S = project(vec)
    assert inverse(Q, r) == vec
    assert all(M.dot(vec, NEW_EDGE[e]) == M.dot(Q, OLD_EDGE[e]) for e in OLD_EDGE)
    old_tri = {(0, U): u+shift, (1, D): d}
    new_tri = {}
    for i, j, k in CYCLE:
        new_tri[i, U] = u+r[i]
        new_tri[i, D] = d+r[i]+H[i]-H[a]
        new_tri[i, j] = Z[j]-vec[3*i]
        new_tri[i, k] = Z[k]-vec[3*i]
        old_tri[0, j] = Z[j]+H[j]+shift-S[i]-S[k]
        old_tri[1, j] = Z[j]+H[a]-S[i]-S[k]
    for (i, v), val in new_tri.items():
        assert old_tri[int(v == D), v]-val == change[i, v]

    def raw(tets, triangles, quads):
        faces = {}
        disks = sum(triangles.values())+sum(quads)
        for i, (T, _) in enumerate(tets):
            for h in T:
                f = tuple(sorted(set(T)-{h}))
                for j in f:
                    other = j if h == T[0] else h if j == T[0] else next(x for x in f if x not in (j, T[0]))
                    arc = triangles[i, j]+quads[3*i+T.index(other)-1]
                    key = (f, j)
                    if key in faces:
                        assert faces.pop(key) == arc
                        disks -= arc
                    else:
                        faces[key] = arc
        if tets == NEW:
            inner = [triangles[i, U]+triangles[i, D]+quads[3*i+1]+quads[3*i+2] for i in RIM]
            assert len(set(inner)) == 1
            disks += inner[0]
        return faces, disks

    assert raw(NEW, new_tri, vec) == raw(OLD, old_tri, Q)


def local():
    dimensions, checked = Counter(), 0
    for mask in range(512):
        cols = [j for j in range(9) if mask >> j & 1]
        basis = tuple(parameters(cols))
        dimensions[len(basis)] += 1
        assert len(basis) == len(cols)-int(any(CENTER[j] for j in cols))
        for v in basis:
            assert all(x == 0 or j in cols for j, x in enumerate(v))
            raw_check(v, 0, 0, (0, 0, 0))
            checked += 1
    for i in range(5):
        x = M.unit(5, i)
        raw_check((0,)*9, x[0], x[1], x[2:])
    for i in range(6):
        x = M.unit(6, i)
        assert project(inverse(x, (0, 0, 0)))[0] == x
    return dict(masks=512, dimension_histogram=dimensions, checked_basis=checked,
                standard_triangle_directions=5, section_directions=6)


def old_root(i, v):
    return i-1 if i >= 3 else int(v == D)


def roots_check(old, new):
    basis = tuple(M.integral_basis(new.B.values()))
    assert len(basis) == 18 and len(tuple(M.integral_basis(old.B.values()))) == 16
    t0 = {j: h[0] for j, h in old.gauges.items()}
    t1 = {j: h[0] for j, h in new.gauges.items()}
    labels = tuple(product(*(new.gauges[j] for j in range(6))))
    offset_essential = set()
    for v in basis:
        assert not any(M.dot(row, v) for row in new.B.values())
        Q, offset, shift, *_ = project(v[:9])
        Q = Q+v[9:]
        assert not any(M.dot(row, Q) for row in old.B.values())
        chi1, tri1 = new.read(v, t1)
        chi0, tri0 = old.read(Q, t0)
        for tau in labels:
            current = chi1-2*sum(tri1[i, j] for j, i in enumerate(tau))
            previous = chi0-2*sum(tri0[old_root(i, j), j] for j, i in enumerate(tau))
            delta = sum(offset[i, j] for j, i in enumerate(tau) if i < 3)
            assert current == previous+2*delta
            if delta:
                offset_essential.add(tau)
    return dict(roots=len(labels), basis=len(basis), checks=len(labels)*len(basis),
                uncorrected_wrong_for_some_basis=len(offset_essential))


def restricted(row, cols):
    return tuple(row[j] for j in cols)


def branch_check(old, new):
    # Internal roots at U,D and three waist vertices. W remains external.
    roots = {U: a, D: b, a: b, b: c, c: a, W: 3}
    previous = {j: old_root(i, j) for j, i in roots.items()}
    d0, d1 = old.row(previous), new.row(roots)
    count = Counter()
    hist = Counter()
    outside = tuple(M.indices(m) for m in product(M.SINGLE, repeat=6))
    for masks in product(M.SINGLE, repeat=3):
        active = M.indices(masks)
        P = tuple(parameters(active))
        local = [project(v) for v in P]
        reduced = [tuple(M.dot(row[:6], z[0]) for z in local) for row in old.B.values()]
        corrected = tuple(M.dot(d0[:6], z[0])+2*sum(z[1][i, j] for j, i in roots.items() if i < 3)
                          for z in local)
        for ext in outside:
            first = active+tuple(j+9 for j in ext)
            second = tuple(j+6 for j in ext)
            A = [restricted(row, first) for row in new.B.values()]
            B = [v+restricted(row, second) for row, v in zip(old.B.values(), reduced)]
            actual = restricted(d1, first)
            mapped = corrected+restricted(d0, second)
            _, dim, g, dead = M.arithmetic(A, actual)
            assert M.arithmetic(B, mapped)[1:] == (dim, g, dead)
            count["labels"] += 1
            count["killed_3"] += int(dead[0])
            count["killed_5"] += int(dead[1])
            count["killed_integer"] += int(g not in (1, 2))
            hist[g] += 1
    return dict(roots=roots, counts=count, g_histogram=hist)


def control(old, new):
    import regina as R
    assert version("regina") == "7.4.1"
    first, second = (surfaces.regina_model(m, R) for m in (old, new))
    trial = R.Triangulation3(first)
    assert trial.pachner(trial.tetrahedron(0).triangle(0)) and trial.isoSig() == second.isoSig()
    trial = R.Triangulation3(second)
    assert trial.pachner(trial.tetrahedron(0).edge(0)) and trial.isoSig() == first.isoSig()
    matrix = R.makeMatchingEquations(second, R.NS_STANDARD)
    raw = [[matrix.entry(i, j).pythonValue() for j in range(matrix.columns())]
           for i in range(matrix.rows())]
    examples = []
    for apex in (U, D):
        vec = sum((surfaces.control(T, (apex, a), 1) for T in new.tets), ())
        q = sum((vec[i+4:i+7] for i in range(0, len(vec), 7)), ())
        assert all(M.dot(row, vec) == 0 for row in raw)
        s = R.NormalSurface(second, R.NS_STANDARD, list(vec))
        assert s.embedded() and s.isConnected() and s.isOrientable()
        assert not s.isVertexLinking() and s.eulerChar().pythonValue() == 2
        roots = {j: next(i for i in choices if i >= 3 and vec[7*i+new.tets[i].index(j)] == 0)
                 for j, choices in new.gauges.items()}
        if apex == D:
            roots[D] = b
        assert all(vec[7*i+new.tets[i].index(j)] == 0 for j, i in roots.items())
        old_roots = {j: old_root(i, j) for j, i in roots.items()}
        d0, d1 = old.row(old_roots), new.row(roots)
        cols = tuple(j for j, x in enumerate(q) if x)
        rows = [restricted(row, cols) for row in new.B.values()]
        unit = tuple(1 for _ in cols)
        assert tuple(M.integral_basis(rows)) == (unit,)
        assert len(unit) == 4 and M.arithmetic(rows, restricted(d1, cols)) == (3, 1, 2, (False, False))
        Q, diff, shift, *_ = project(q[:9])
        base = M.dot(d0, Q+q[9:])
        correction = 2*sum(diff[i, j] for j, i in roots.items() if i < 3)
        assert base+correction == M.dot(d1, q) == 2
        if apex == U:
            naive = tuple(y+shift for y in Q[:3])+Q[3:]
            wrong = M.dot(d0, naive+q[9:])
            assert wrong == 3 and not correction
        else:
            wrong = base
            assert wrong == 0 and correction == 2
        examples.append(dict(edge=[apex, a], vector=vec, roots=roots, old_roots=old_roots,
                             old_local=Q, old_readout=base, correction=correction,
                             c=shift, wrong=wrong, selected_columns=cols,
                             restricted_euler=restricted(d1, cols), selected_B=rows,
                             edge_rows=list(new.B)))
    return dict(regina=version("regina"), signatures=[first.isoSig(), second.isoSig()],
                both_moves_checked=True, examples=examples)


def sharp_regina():
    from width_check import prior, sharp
    import regina as R

    small, large = [prior.oriented(t) for t in sharp()]
    t13, t14 = [surfaces.regina_model(M.Closed([(v, 1) for v in t]), R) for t in (small, large)]
    signs = [t13.isoSig(), t14.isoSig()]
    trial = R.Triangulation3(t13)
    face = trial.tetrahedron(11).triangle(small[11].index(0))
    assert trial.pachner(face) and trial.isoSig() == signs[1]
    assert large[0] == (0, 1, 2, 3)
    edge = t14.tetrahedron(0).edge(1)
    assert edge.degree() == 3 and t14.pachner(edge) and t14.isoSig() == signs[0]
    return dict(signatures=signs, vertices=7, both_moves_checked=True)


def main():
    old, new = M.Closed(OLD+EXT), M.Closed(NEW+EXT)
    result = dict(star_sources=sources, local=local(), closed=control(old, new),
                  sharp=sharp_regina(), gauges=roots_check(old, new),
                  branches=branch_check(old, new))
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
