"""Direct face checks, independent bounded fibre enumeration and Regina controls."""
from collections import Counter, defaultdict
from importlib.metadata import version
from itertools import product

from model import D, E, F, V, W, edge, opposite, dot


def star_vector(t, m, a, z, L):
    # Old nonzero quad, if any, avoids edge 0a and its opposite.
    assert all(L[0, j]+L[opposite(0, j)] == m*int(j == a) for j in F[0])
    q = tuple(L[edge(i, j)]+z[j] for i, j in D)
    T = tuple(t[j]+L[opposite(i, j)]-z[j] for i, j in D)
    return q, tuple(z), T


def lifts(t, m, a):
    # Each old word uses a=1 as its standard labelling when m=0.
    for u in range(m+1):
        L = dict.fromkeys(E, 0)
        L[0, a], L[opposite(0, a)] = u, m-u
        yield star_vector(t, m, a, [0]*4, L)
    for j in V:
        for h in range(1, t[j]+1):
            L = dict.fromkeys(E, 0)
            L[(0, a) if j in (0, a) else opposite(0, a)] = m
            z = [0]*4
            z[j] = h
            yield star_vector(t, m, a, z, L)


def direct_lifts(k):
    """Enumerate q' only; all triangle coordinates are lifted by raw face equations."""
    choices = [(0, 0, 0)]+[tuple(x*int(j == a) for j in range(3))
                           for a in range(3) for x in range(1, k+1)]
    for words in product(choices, repeat=4):
        row = sum(words, ())
        q = dict(zip(D, row))
        z = [0]+[q[0, i]-q[i, 0] for i in F[0]]
        z = tuple(v-min(z) for v in z)
        if any(z[i]+q[i, j] != z[j]+q[j, i] for i, j in E):
            continue
        raw = {}
        for j in V:
            anchor = F[j][0]
            raw[anchor, j] = 0
            for i in F[j][1:]:
                l = next(v for v in V if v not in (i, j, anchor))
                raw[i, j] = q[anchor, l]-q[i, l]
            shift = min(raw[i, j] for i in F[j])
            for i in F[j]:
                raw[i, j] -= shift
        if any(raw[i, j]+q[i, l] != raw[h, j]+q[h, l]
               for i, h in E for j, l in (opposite(i, h), opposite(i, h)[::-1])):
            continue
        # The old tetrahedron has at most 4k boundary arcs in the tested domain.
        budget = (4*k-sum(row)-sum(raw.values()))//3
        for add in product(range(budget+1), repeat=4):
            if sum(add) > budget:
                continue
            T = tuple(raw[i, j]+add[j] for i, j in D)
            boundary = dict(zip(D, (x+y for x, y in zip(T, row))))
            t = tuple(min(boundary[i, j] for i in F[j]) for j in V)
            Q = {(i, j): boundary[i, j]-t[j] for i, j in D}
            assert all(Q[i, j] == Q[j, i] == Q[opposite(i, j)] for i, j in E)
            nz = [j for j in F[0] if Q[0, j] != 0]
            assert len(nz) <= 1
            a = nz[0] if nz else 1
            m = Q[0, a]
            if sum(t)+m <= k:
                yield (t, m, a), (row, z, T)


def census(k):
    direct = defaultdict(set)
    for word, lift in direct_lifts(k):
        assert lift not in direct[word]
        direct[word].add(lift)
    count = Counter()
    for t in product(range(k+1), repeat=4):
        for m in range(k-sum(t)+1):
            for a in (F[0] if m else (1,)):
                N = sum(t)+m
                predicted = set(lifts(t, m, a))
                assert len(predicted) == N+1 and predicted == direct.pop((t, m, a))
                assert sum(z.count(0) for q, z, T in predicted) == 4*(m+1)+3*sum(t)
                for r in V:
                    assert sum(z[r] == 0 for q, z, T in predicted) == N+1-t[r]
                count[N] += 1
    assert not direct
    return dict(limit=k, q_assignments=(1+3*k)**4, disk_histogram=count,
                old_fillings=sum(count.values()), stars=sum((n+1)*v for n, v in count.items()))


def regina_model(model, R):
    tri = R.Triangulation3()
    for _ in model.tets:
        tri.newTetrahedron()
    for face, pair in model.faces.items():
        (a, i), (b, j) = pair
        left, right = model.tets[a], model.tets[b]
        perm = [right.index(j if k == i else k) for k in left]
        tri.tetrahedron(a).join(left.index(i), tri.tetrahedron(b), R.Perm4(*perm))
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    mat = R.makeMatchingEquations(tri, R.NS_QUAD)
    assert mat.columns() == 3*model.n and mat.rows() == len(model.B)
    for e in tri.edges():
        local = e.front()
        tet = model.tets[local.simplex().index()]
        key = edge(tet[local.vertices()[0]], tet[local.vertices()[1]])
        row = [mat.entry(e.index(), i).pythonValue() for i in range(mat.columns())]
        assert row == model.B[key] or row == [-x for x in model.B[key]]
    return tri


def control(tet, side, k):
    marked = set(tet) & set(side)
    if len(marked) > 2:
        marked = set(tet)-marked
    row = [0]*7
    if len(marked) == 1:
        row[tet.index(next(iter(marked)))] = k
    if len(marked) == 2:
        if tet[0] not in marked:
            marked = set(tet)-marked
        other = next(j for j in marked if j != tet[0])
        row[3+tet.index(other)] = k
    return tuple(row)


def packed(lift):
    q, z, T = lift
    return sum(((z[i],)+T[3*i:3*i+3]+q[3*i:3*i+3] for i in V), ())


def regina_cases(old, new):
    import regina as R
    assert version("regina") == "7.4.1"
    t0, t1 = regina_model(old, R), regina_model(new, R)
    sig = (t0.isoSig(), t1.isoSig())
    change = R.Triangulation3(t0)
    assert change.pachner(change.tetrahedron(0)) and change.isoSig() == sig[1]
    reverse = R.Triangulation3(t1)
    center = reverse.tetrahedron(0).vertex(0)
    assert reverse.pachner(center) and reverse.isoSig() == sig[0]
    raw = {}
    for model, tri in ((old, t0), (new, t1)):
        mat = R.makeMatchingEquations(tri, R.NS_STANDARD)
        raw[model] = [[mat.entry(i, j).pythonValue() for j in range(mat.columns())]
                      for i in range(mat.rows())]

    def check(model, tri, vector):
        assert all(dot(row, vector) == 0 for row in raw[model])
        surface = R.NormalSurface(tri, R.NS_STANDARD, list(vector))
        assert surface.embedded() and surface.isOrientable()
        assert surface.eulerChar().pythonValue() == 2*k
        assert surface.isConnected() == (k == 1)
        roots = {j: tuple(i for i in choices if not vector[7*i+model.tets[i].index(j)])
                 for j, choices in model.gauges.items()}
        return roots

    counts = Counter()
    witness = None
    for mask in range(1, 16):
        side = [i for i in V if mask >> i & 1]
        for k in range(1, 6):
            u = sum((control(t, side, k) for t in old.tets), ())
            roots0 = check(old, t0, u)
            counts["old"] += 1
            m = sum(u[4:7])
            a = u[4:7].index(k)+1 if m else 1
            for lift in lifts(u[:4], m, a):
                v = packed(lift)+u[7:]
                roots1 = check(new, t1, v)
                counts["new"] += 1
                if all(roots0.values()):
                    assert all(roots1.values())
                if all(roots1.values()) and not all(roots0.values()):
                    counts["canonical_only_after"] += 1
                    if k == 1:
                        counts["connected_canonical_only_after"] += 1
                        if mask == 1:
                            witness = dict(before=u, after=v, old_zero_positions=roots0,
                                           new_zero_positions=roots1)
    assert witness is not None
    return dict(package=version("regina"), signatures=sig, move_checked_both_ways=True,
                samples=counts, canonical_witness=witness)
