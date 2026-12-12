"""Exact checks of the four-hit spectrum and the cyclic transfers. Python 3.11+."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha1, sha256
from importlib.util import spec_from_file_location, module_from_spec
from itertools import combinations
import json
from math import isqrt
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("enable Python assertions")

HERE = Path(__file__).resolve().parent
EXCEPTIONS = {(11, 2), (13, 2), (13, 5), (23, 5), (29, 5)}
RESIDUES = {
    (1, 3): [7, 3, 6, 9, 5, 8, 4],
    (1, 5): [11, 16, 10, 4, 9, 14, 8, 13, 7, 12, 6],
    (1, 7): [15, 22, 14, 21, 13, 5, 12, 19, 11, 18, 25, 17, 9, 16, 8],
    (3, 5): [23, 34, 22, 33, 21, 32, 20, 31, 19, 30, 18, 29, 17, 28, 16, 27, 15, 26, 14, 25, 13, 24, 12],
}


def module(path):
    spec = spec_from_file_location(path.stem, path)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load(root):
    pins = json.loads((HERE/"inputs.json").read_text())
    for item in pins["groups"]["trisector_cover"]:
        path = root/item["path"]
        data = path.read_bytes()
        assert len(data) == item["bytes"] and sha256(data).hexdigest() == item["sha256"]
        assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() == item["blob"]
        if path.name == "four.py":
            prior = path
    return module(prior), module(HERE/"cost.py")


def table_value(u, v, q):
    m = (u+1)*(v+1)-1
    delta = RESIDUES[u, v][q % m]
    if (u, v, q) == (1, 7, 5):
        delta = 20
    if (u, v, q) == (1, 7, 16):  # formal recurrence outside the prime input
        delta = 7
    numerator = 2*q*((m+1)//4)+delta
    assert numerator % m == 0
    return numerator//m


def period_checks(sanitize):
    with TemporaryDirectory() as tmp:
        prog = Path(tmp)/"period"
        args = ["-O2", "-std=c++17", "-Wall", "-Wextra"]
        if sanitize:
            args.extend(["-fsanitize=undefined", "-fno-sanitize-recover=all"])
        subprocess.run([os.environ.get("CXX", "g++"), *args, str(HERE/"period.cpp"), "-o", str(prog)],
                       check=True)
        data = subprocess.check_output([str(prog)])
    lines = iter(data.decode().splitlines())
    evidence = []
    for a, b in RESIDUES:
        u, v, start, m, k, entries, limit = map(int, next(lines).split())
        assert (u, v, m) == (a, b, len(RESIDUES[a, b]))
        assert m == (u+1)*(v+1)-1 == 4*k-1
        assert limit == start+u+v+2*m and entries == 4*4**(u+v)
        checked = 0
        for n in range(u+v+1, limit+1):
            t, p, s = map(int, next(lines).split())
            assert n == t
            if n % 2 == 0:
                assert min(p, s)+2 == table_value(u, v, n//2)
                checked += 1
        evidence.append(dict(steps=[u, v], start=start, period=m, increment=k, entries=entries,
                             n_limit=limit, even_checked=checked, residues=RESIDUES[a, b]))
    assert next(lines, None) is None
    return dict(certificate_sha256=sha256(data).hexdigest(), profiles=evidence)


def hit_orbits(q, cost):
    rows = defaultdict(list)
    for r in range(2, 2*q+2):
        rows[(1+(3*r*r+r%2)//2) % q].append(r % (2*q))
    result = Counter()
    for target, values in rows.items():
        if len(values) != 4:
            continue
        a = next(t for t in values if t % 2 == 0)
        b = next(t for t in values if t % 2 == 1)
        assert 3*(a*a-b*b) % q == 1
        d = ((a-b)*pow(a+b, -1, 2*q)) % (2*q)
        assert {((x+a)*pow(a+b, -1, 2*q)) % (2*q) for x in values} == {0, 1, d, d+1}
        rep = cost.orbit(q, d)
        if (q, rep) in EXCEPTIONS:
            assert (q, target) in ((11, 3), (23, 19))
        result[rep] += 1
    return result


def construction(q, u, v):
    n = 2*q
    w = u+v
    if u % 2 == v % 2:
        shape = (0, u, v, w)
        m = (u+1)*(v+1)-1
        pattern = {(i*u+j*v) % m for i in range(0, v, 2) for j in range(0, u, 2)}
        assert len(pattern) == (m+1)//4
        full = Counter((x+f) % m for x in pattern for f in shape)
        assert len(full) == m and full[u*v % m] == 2
        start = min(range(m), key=lambda r: sum((i+r) % m in pattern for i in range((n+w) % m)))
        centers = {i % n for i in range(-w, n) if (i+w+start) % m in pattern}
    else:
        s = u if u % 2 else u+q
        t = v if v % 2 else v+q
        shape = (0, s, t, (s+t) % n)
        centers = {i % n for i in range(-w, q) if i % 2 == 0}
    assert {(x+f) % n for f in shape for x in centers} == set(range(n))
    return shape, sorted(centers)[1:]


def brute(q, d, prior):
    n = 2*q
    step = d if d % 2 else d+q
    shape = (0, 1, step, step+1)
    masks = [sum(1 << ((i+x) % n) for i in shape) for x in range(n)]
    fixed = adaptive = n
    for h in range(1, n):
        for rest in combinations(range(1, n), h-1):
            selected = (0, *rest)
            if h+2 < adaptive:
                left = (1 << n)-1
                for x in selected:
                    left &= ~masks[x]
                if left.bit_count() < 4 or (left.bit_count() == 4 and
                                            any((m & left).bit_count() == 2 for m in masks)):
                    adaptive = h+2
            if h < fixed and len(set(prior.signatures(n, shape, selected))) == n:
                fixed = h
        if max(fixed, adaptive-2) <= h:
            return fixed, adaptive
    raise AssertionError


def small_primes(prior, cost):
    rows = []
    for q in (5, 7, 11):
        for d in range(2, q):
            if cost.orbit(q, d) != d:
                continue
            a = cost.exact(q, d, fixed=False)
            if q <= 7:
                m = cost.exact(q, d, fixed=True)
                assert (m, a) == brute(q, d, prior)
            else:
                m = None
                assert a == (q+3)//2
            rows.append(dict(q=q, d=d, fixed=m, adaptive=a))
    return rows


def worst_cases(prior, cost):
    supply = json.loads((HERE/"supply.json").read_text())
    words = {(q, d): t for q, d, t in supply}
    assert len(words) == len(supply)
    stats = Counter()
    real_ties = []
    equal = set()
    extras = 0
    for q in range(5, 1600, 2):
        if any(q % j == 0 for j in range(2, isqrt(q)+1)):
            continue
        stats["primes"] += 1
        target = (4*q+9)//7
        top = cost.orbit(q, 3)
        assert target == table_value(1, 3, q) == prior.predicted(q)[1]
        actual = hit_orbits(q, cost)
        possible = set()
        for d in range(2, (q+1)//2):
            if cost.orbit(q, d) != d:
                continue
            stats["abstract"] += 1
            if q % 4 == 3 or pow(3*d, (q-1)//2, q) == 1:
                possible.add(d)
            if d == top:
                continue
            options = cost.charts(q, d)
            assert options and all(cost.orbit(q, u*pow(v, -1, q)) == d for u, v in options)
            bound, u, v = min((cost.short_upper(q, u, v), u, v) for u, v in options)
            if q <= 199:
                f, selected = construction(q, u, v)
                depth, count = prior.verify_strategy(2*q, f, selected)
                assert count == 2*q and depth <= bound
                param = cost.odd_parameter(q, d)
                assert param >= 11 and 2*param*bound >= q*(param+1)+4
                stats["constructed"] += 1
            if bound < target:
                stats["automatic"] += 1
                continue
            t = words.pop((q, d))
            assert t == sorted(set(t)) and all(0 <= z < 2*q for z in t)
            step = d if d % 2 else q+d
            depth, count = prior.verify_strategy(2*q, (0, 1, step, step+1), t)
            assert count == 2*q and depth <= len(t)+2 <= target
            stats["witnesses"] += 1
            if (q, d) in EXCEPTIONS:
                if q in (11, 13):
                    assert target == (q+3)//2
                else:
                    assert d == cost.orbit(q, 5) and target == table_value(1, 5, q)
                assert depth == target
                equal.add((q, d))
                if d in possible:
                    real_ties.append([q, d])
                    extras += actual[d]
            else:
                assert len(t)+2 < target
        assert set(actual) == possible and top in actual
        stats["actual_orbits"] += len(possible)
        stats["actual_targets"] += sum(actual.values())
    assert not words and equal == EXCEPTIONS and real_ties == [[11, 2], [23, 5]]
    return dict(counts=stats, abstract_ties=sorted(equal), actual_ties=real_ties, extra_targets=extras)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=HERE.parents[3])
    parser.add_argument("--sanitize", action="store_true")
    args = parser.parse_args()
    prior, cost = load(args.root)
    report = dict(period=period_checks(args.sanitize), small=small_primes(prior, cost),
                  maximum=worst_cases(prior, cost))
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
