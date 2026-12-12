"""Six levels, three quadratic nodes, two on each longest-cost path. Python 3.11+."""
import argparse
from collections import Counter
from hashlib import sha1, sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, combinations_with_replacement
import json
from math import gcd
from pathlib import Path


if not __debug__:
    raise RuntimeError("run with assertions enabled")

HERE = Path(__file__).resolve().parent
ANCHORS = ((1, 9, 69), (1, 9, 74))
V = ((2, 0, 83), (0, 1, 0), (2, 34, 83), (4, 49, 185), (58, 679, 2714), (1, 11, 55))
S = (-1, 1, -1, -1, -1, 1)
PAIRS = ((2, 3), (3, 4))


def load(root):
    pins = json.loads((HERE/"inputs.json").read_text())
    modules = []
    for item in pins["groups"]["r2_joint"]:
        path = root/item["path"]
        data = path.read_bytes()
        assert len(data) == item["bytes"] and sha256(data).hexdigest() == item["sha256"]
        assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() == item["blob"]
        if (path.parent.name, path.name) in (("r2", "verify.py"), ("r2_nodes", "check.py")):
            spec = spec_from_file_location(path.parent.name, path)
            mod = module_from_spec(spec)
            spec.loader.exec_module(mod)
            modules.append(mod)
    return modules


def add(*args):
    return tuple(map(sum, zip(*args, strict=True)))


def value(q, x):
    a, b, c, d, e, f = q
    t, y, z = x
    return a*t*t + b*y*y + c*z*z + d*t*y + e*t*z + f*y*z


def polar(q, x, y):
    return value(q, add(x, y)) - value(q, x) - value(q, y)


def disc(q):
    a, b, c, d, e, f = q
    return 4*a*b*c - a*f*f - b*e*e - c*d*d + d*e*f


def vertices(f, old, records):
    result = {}
    for poly in old.polygons(f):
        edges = [(v, poly[(i+1) % len(poly)]) for i, v in enumerate(poly)]
        for vs in [poly]+edges+[(v,) for v in poly]:
            center = add(*vs)
            if min(center) <= 0:
                continue
            sig = tuple((y > 0)-(y < 0) for y in (f.dot(n, center) for n in f.N))
            rays = tuple(sorted(vs))
            assert result.setdefault(sig, rays) == rays
    assert result.keys() == records.keys()
    return result


def shape(tree, f):
    counts = Counter()
    labels = set()

    def visit(node, depth, cost):
        if len(node) == 2:
            mask, term = node
            assert 0 <= mask < 2**len(f.V) and 0 <= term < len(f.T)
            labels.add((mask, term))
            counts["leaves"] += 1
            counts["depth"] = max(counts["depth"], depth)
            counts["path"] = max(counts["path"], cost)
            return
        i, j, h, yes, no = node
        if i == "Q":
            assert j is None and h == 1
            counts["new"] += 1
            quadratic = True
        else:
            assert 0 <= i < 47 and -1 <= j < 47 and h in (-1, 1)
            quadratic = j >= 0
        counts["nodes"] += 1
        counts["total"] += int(quadratic)
        for child in (yes, no):
            visit(child, depth+1, cost+int(quadratic))

    visit(tree, 0, 0)
    assert (counts["depth"], counts["path"], counts["total"], counts["new"]) == (6, 2, 3, 1)
    assert tree[:3] == [27, 13, -1] and tree[3][:3] == [29, -1, 1]
    assert tree[3][3][:3] == [2, 24, -1] and tree[3][4][:3] == ["Q", None, 1]
    return dict(counts, labels=len(labels))


def classify(old, tree, records, rays):
    groups = Counter()
    forced = []
    for s, allowed in records.items():
        if s[27]*s[13] >= 0:
            assert old.apply(tree[4], s) in allowed
            groups["root_false"] += 1
        elif s[29] > 0:
            assert old.apply(tree[3][3], s) in allowed
            groups["linear_true"] += 1
        else:
            t = tree[3][4]
            pos, neg = (old.apply(u, s) in allowed for u in t[3:])
            assert pos or neg
            if pos and neg:
                groups["free"] += 1
            else:
                groups["positive" if pos else "nonpositive"] += 1
                forced.append((rays[s], 1 if pos else -1))
    assert groups == dict(root_false=1048, linear_true=395, free=222, positive=123, nonpositive=137)
    signed = {(v, h) for vs, h in forced for v in vs}
    assert all((x, h) in signed for x in ANCHORS for h in (-1, 1))
    assert set(zip(V, S)) <= signed
    return forced, groups


def lift(u):
    b, c, d, f = u
    return (5106*c-81*b-9*d, b, c, d, -143*c-9*f, f)


BASIS = [lift(tuple(int(i == j) for i in range(4))) for j in range(4)]


def heights(q):
    return tuple(s*value(q, v) for s, v in zip(S, V))


def minors(rows):
    if not rows:
        return 1
    return sum((-1)**j*x*minors([r[:j]+r[j+1:] for r in rows[1:]])
               for j, x in enumerate(rows[0]))


def dimension(rows, n):
    return any(minors([tuple(r[j] for j in ix) for r in subset])
               for subset in combinations(rows, n)
               for ix in combinations(range(4), n))


def extremes():
    assert all(not value(q, x) for q in BASIS for x in ANCHORS)
    forms = list(zip(*map(heights, BASIS)))
    assert dimension(forms, 4)
    result = set()
    for rows in combinations(forms, 3):
        kernel = [(-1)**i*minors([r[:i]+r[i+1:] for r in rows]) for i in range(4)]
        g = gcd(*kernel)
        if g:
            for sign in (-1, 1):
                q = lift(tuple(sign*x//g for x in kernel))
                if min(heights(q)) >= 0:
                    result.add(q)
    assert len(result) == 8 and all(q[2] < 0 < q[5] for q in result)
    mixed = []
    for a, b, c in combinations_with_replacement(sorted(result), 3):
        mixed.append(disc(add(a, b, c))-disc(add(a, b))-disc(add(b, c))
                     -disc(add(a, c))+disc(a)+disc(b)+disc(c))
    assert len(mixed) == 120 and min(mixed) > 0
    return sorted(result), forms, min(mixed)


def check_polarization(forced, rays):
    failures = []
    pairs = 0
    for vs, h in forced:
        coeffs = {p: [h*polar(q, *p) for q in rays] for p in combinations_with_replacement(vs, 2)}
        pairs += len(coeffs)
        for (v, w), coeff in coeffs.items():
            if min(coeff) < 0:
                assert h == -1 and v != w and len(vs) == 3
                failures.append(dict(triangle=vs, edge=sorted((V.index(v), V.index(w)))))
        if h == 1:
            assert all(max(col) > 0 for col in zip(*coeffs.values()))
    assert sorted(tuple(r["edge"]) for r in failures) == list(PAIRS)
    return dict(total_pairs=pairs, exceptional=failures)


def conditions(q):
    h = heights(q)
    pairs = []
    for i, j in PAIRS:
        b = -polar(q, V[i], V[j])
        pairs.append((b, 4*h[i]*h[j]-b*b))
    return h, pairs


def fits(q):
    h, pairs = conditions(q)
    return (any(q) and not any(value(q, x) for x in ANCHORS) and min(h) >= 0
            and all(b >= 0 or delta >= 0 for b, delta in pairs))


def curves(ext, forms):
    inside = (-50700, 1, -100, -51109, 1700, 1400)
    h, mixed = conditions(inside)
    assert fits(inside) and min(h) > 0 and min(b for b, delta in mixed) > 0
    for k, idx in enumerate((2, 4)):
        i, j = PAIRS[k]
        row = tuple(-polar(q, V[i], V[j]) for q in BASIS)
        assert dimension([forms[i], forms[j], row], 3)
        h, mixed = conditions(ext[idx])
        assert h[i] == h[j] == 0 and mixed[k][0] < 0 < mixed[1-k][0]
    return dict(inside=inside, outside_indices=[2, 4])


def reach(f, tree, records, rays, q):
    paths = set()
    for x in [add(*vs) for vs in rays.values()]+[(100, 899, 7150)]:
        terms = [f.dot(n, x) for n in f.N]
        sig = tuple((y > 0)-(y < 0) for y in terms)
        t, path = tree, ""
        while len(t) > 2:
            i, j, s, a, b = t
            z = value(q, x) if i == "Q" else s*terms[i]*(terms[j] if j >= 0 else 1)
            t = a if z > 0 else b
            path += "1" if z > 0 else "0"
        assert tuple(t) in records[sig]
        paths.add(path)
    return len(paths)


def example(q, forced):
    assert fits(q)
    h, pairs = conditions(q)
    polar_min = min(s*polar(q, x, y) for vs, s in forced
                    for x, y in combinations_with_replacement(vs, 2))
    assert all(max(polar(q, x, y) for x, y in combinations_with_replacement(vs, 2)) > 0
               for vs, s in forced if s == 1)
    return dict(q=q, h=h, pairs=pairs, discriminant=disc(q), polar_minimum=polar_min)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=HERE.parents[3])
    args = parser.parse_args()
    f, old = load(args.root)
    rows = f.directions()
    baseline = f.upper(rows)
    records, dimensions = old.atoms(f)
    rays = vertices(f, old, records)
    data = json.loads((HERE/"tree.json").read_text())
    assert data["order"] == ["t^2", "B^2", "D^2", "tB", "tD", "BD"]
    tree = data["tree"]
    size = shape(tree, f)
    forced, groups = classify(old, tree, records, rays)
    ext, forms, mixed_min = extremes()
    polars = check_polarization(forced, ext)
    curved = curves(ext, forms)
    minimum = [(-507, 0, -1, -511, 143-9*j, j) for j in range(1, 512)
               if abs(143-9*j) <= 511 and fits((-507, 0, -1, -511, 143-9*j, j))]
    assert [q[5] for q in minimum] == [12, 13, 14] and data["Q"] == list(minimum[-1])
    assert data["sparse"] == [0, 0, -9, -5106, 0, 143]
    assert not fits((-45954, 0, -9, 0, 0, 143))
    examples = [example(q, forced) for q in minimum+[data["sparse"]]]
    for row in examples:
        row["reached_leaves"] = reach(f, tree, records, rays, row["q"])
        assert row["reached_leaves"] == size["leaves"] == 62
    assert min(x["polar_minimum"] for x in examples[:-1]) >= 0 > examples[-1]["polar_minimum"]
    report = dict(reference=baseline, directions=len(rows), dimensions=dimensions,
                  tree=size, groups=groups, linear_forms=forms, rays=ext,
                  min_mixed_discriminant=mixed_min, polar_checks=polars,
                  curved_boundaries=curved, examples=examples)
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
