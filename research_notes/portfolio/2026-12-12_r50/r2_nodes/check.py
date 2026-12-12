"""Whole-tree and path counts for the fixed six-pair observer, Python 3.11+."""
import argparse
from collections import Counter
from hashlib import sha1, sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("run with assertions enabled")
HERE = Path(__file__).resolve().parent


def reference(root):
    pins = json.loads((HERE/"inputs.json").read_text())
    for item in pins["groups"]["r2_nodes"]:
        p = root/item["path"]
        data = p.read_bytes()
        assert len(data) == item["bytes"] and sha256(data).hexdigest() == item["sha256"]
        assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() == item["blob"]
        if p.name == "verify.py":
            path = p
    spec = spec_from_file_location("r2_original", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def apply(node, signs):
    while len(node) != 2:
        i, j, s, a, b = node
        assert 0 <= i < 47 and -1 <= j < 47 and s in (-1, 1)
        node = a if s*signs[i]*(signs[j] if j >= 0 else 1) > 0 else b
    return tuple(node)


def polygons(f):
    cells = [f.AXES]
    for n in f.N:
        result = []
        for vertices in cells:
            s = [f.dot(n, v) for v in vertices]
            if min(s) >= 0 or max(s) <= 0:
                result.append(vertices)
                continue
            for side in (1, -1):
                new = []
                for i, a in enumerate(s):
                    j = (i+1) % len(vertices)
                    b = s[j]
                    if side*a >= 0:
                        new.append(vertices[i])
                    if a*b < 0:
                        v = tuple(abs(b)*x+abs(a)*y for x, y in zip(vertices[i], vertices[j]))
                        new.append(tuple(x//gcd(*v) for x in v))
                result.append(new)
        cells = result
    return cells


def atoms(f):
    records = {}
    dimensions = {}
    tree = f.DATA["tree"]
    for vertices in polygons(f):
        pairs = [(v, vertices[(i+1) % len(vertices)]) for i, v in enumerate(vertices)]
        for vs in [vertices]+pairs+[(v,) for v in vertices]:
            p = tuple(map(sum, zip(*vs)))
            if min(p) <= 0:
                continue
            sig = tuple((a > 0)-(a < 0) for a in (f.dot(n, p) for n in f.N))
            mask, h = apply(tree, sig)
            k, g = f.T[h]
            options = tuple((mask, z) for z, (l, v) in enumerate(f.T)
                            if all(g*f.dot(f.C[l], x) == v*f.dot(f.C[k], x) for x in vs))
            assert (mask, h) in options
            assert records.setdefault(sig, options) == options
            dim = min(len(vs)-1, 2)
            assert dimensions.setdefault(sig, dim) == dim
    assert len(records) == 1925
    return records, Counter(dimensions.values())


def sign_first(coefficients):
    for x in coefficients:
        if x:
            return 1 if x > 0 else -1
    raise ValueError("identically zero germ")


def wall_pairs(f, records):
    edge_rows = []
    for a, b, k in f.E:
        edge_rows.extend([(a, b, k), (b, a, k)])
    for a, b, e in f.DATA["extra"]:
        edge_rows.append((a, b, f.E[e][2]))
    assert len(edge_rows) == 125
    for a, b, k in edge_rows:
        signs = []
        for n in (f.N[k], f.neg(f.N[k])):
            word = tuple(sign_first((f.dot(v, f.P[a]), f.dot(v, f.P[b]), f.dot(v, n)))
                         for v in f.N)
            assert len(records[word]) == 1
            signs.append(word)
        x, y = signs
        assert records[x] != records[y] and {i for i in range(47) if x[i] != y[i]} == {k}
        yield x, y, k


def build(f, records):
    labels = sorted({x for q in records.values() for x in q},
                    key=lambda x: (-sum(q == (x,) for q in records.values()), x))
    keys = sorted(records, key=lambda k: (len(records[k]), labels.index(records[k][0])))
    assert len(labels) == 58
    text = [f"{len(keys)} {len(labels)}"]
    text.extend(f"{x} {y}" for x, y in labels)
    for word in keys:
        mask = sum(1 << labels.index(l) for l in records[word])
        text.append(" ".join(map(str, (mask, *word))))
    for x, y, k in wall_pairs(f, records):
        text.append(f"{keys.index(x)} {keys.index(y)} {k}")
    return ("\n".join(text)+"\n").encode()


def check_tree(tree, records):
    counts = Counter()
    signatures = Counter()

    def walk(node, active, depth=0, price=0):
        assert active
        if len(node) == 2:
            pair = tuple(node)
            assert all(pair in records[s] and apply(tree, s) == pair for s in active)
            counts["leaves"] += 1
            counts["depth"] = max(counts["depth"], depth)
            counts["path"] = max(counts["path"], price)
            signatures[price] += len(active)
            return
        i, j, sign, yes, no = node
        counts["nodes"] += 1
        counts["quadratic"] += int(j >= 0)
        y = {s for s in active if sign*s[i]*(s[j] if j >= 0 else 1) > 0}
        walk(yes, y, depth+1, price+int(j >= 0))
        walk(no, active-y, depth+1, price+int(j >= 0))

    walk(tree, set(records))
    assert sum(signatures.values()) == 1925 and counts["depth"] == 6
    return dict(counts, atoms_by_path=signatures)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=HERE.parents[3])
    parser.add_argument("--sanitize", action="store_true")
    args = parser.parse_args()
    f = reference(args.root)
    rows = f.directions()
    baseline = f.upper(rows)
    records, dimensions = atoms(f)
    data = build(f, records)
    flags = ["-O2", "-fsanitize=undefined", "-fno-sanitize-recover=all"] if args.sanitize else ["-O3"]
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/"solve"
        subprocess.run([os.environ.get("CXX", "g++"), "-Wall", "-Wextra", "-std=c++17",
                        *flags, str(HERE/"library.cpp"), "-o", str(exe)], check=True)
        tests = json.loads(subprocess.check_output([str(exe)], input=data))
    assert [(r["path"], r["total"], r["tree"] is not None) for r in tests] == [
        (1, 63, False), (3, 2, False), (3, 3, True), (2, 4, False), (2, 5, True)]
    for r in tests:
        if r["tree"] is not None:
            r["verified"] = check_tree(r["tree"], records)
            assert (r["path"], r["total"]) == (r["verified"]["path"], r["verified"]["quadratic"])
    result = dict(fixed_directions=len(rows), reference=baseline, dimensions=dimensions,
                  labels_by_size=Counter(map(len, records.values())),
                  atoms_input_sha256=sha256(data).hexdigest(), tests=tests)
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
