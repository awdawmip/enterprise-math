"""Finite checks for the three-region address slice. Python 3.11+, standard library."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha1, sha256
from importlib.util import spec_from_file_location, module_from_spec
from itertools import product
import json
from math import comb, factorial
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable Python assertions")

HERE = Path(__file__).resolve().parent
STEP = ((1, 0), (-1, 0), (0, 1), (0, -1))


def load(root):
    pins = json.loads((HERE/"inputs.json").read_text())
    for item in pins["groups"]["cell_extremal"]:
        path = root/item["path"]
        data = path.read_bytes()
        assert len(data) == item["bytes"] and sha256(data).hexdigest() == item["sha256"]
        assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() == item["blob"]
        if path.name == "summary.py":
            source = path
    spec = spec_from_file_location("cell_summary", source)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, json.loads((source.parent/"results.json").read_text())["census"]


def address(x, y):
    return max(0, x, x-y), max(0, y, y-x+1), max(0, 1-x, 1-y)


def sector(x, y):
    return 1 if x <= 0 and y >= x else 2 if y <= 0 and x >= y+1 else 4


def crossing(x, y):
    return abs(x-y) + 2*max(0, min(x, y), 1-max(x, y))


def free(n, dx, dy):
    def binom(j):
        return comb(n, (n+j)//2) if abs(j) <= n and (n+j) % 2 == 0 else 0
    return binom(dx+dy)*binom(dx-dy)


def census(m, reference, nmax):
    full, stats = [], []
    for n, table in enumerate(m.layers(nmax)):
        row = reference[n]
        top = max(table.values())
        assert (n, len(table), sum(table.values()), top) == (
            row["H"], row["summaries"], row["total"], row["largest"])
        triples = {}
        offsets = Counter()
        for state, size in table.items():
            if state[7] != 128:
                continue
            assert state[6] == 128
            start = tuple(-v for v in state[3:6])
            end = tuple(a+b for a, b in zip(start, state[:3]))
            x, y = m.decode_raw_slice(m.address(start))
            z, w = m.decode_raw_slice(m.address(end))
            assert (start, end) == (address(x, y), address(z, w))
            dist = crossing(x, z)+crossing(y, w)
            assert dist <= n and (dist-n) % 2 == 0
            assert (x, y, z, w) not in triples
            triples[x, y, z, w] = size
            offsets[z-x, w-y] += 1
        assert len(triples) == n*n*(n*n-1)//3
        for dx, dy in product(range(-n, n+1), repeat=2):
            a, b = abs(dx), abs(dy)
            k = (n-a-b)//2
            expected = 0
            if k >= 0 and n-a-b == 2*k:
                expected = a*b + 2*k*(a+b) + 2*k*(k-1)
            assert offsets[dx, dy] == expected
        full.append(triples)
        stats.append(dict(n=n, largest=top, two_or_fewer=max(v for s, v in table.items() if s[7] != 128),
                          full_count=len(triples), full_largest=max(triples.values(), default=0),
                          full_sum=sum(triples.values()), language=sum(table.values()),
                          full_winners=sorted(k for k, v in triples.items() if v == top)))
    return full, stats


def brute_ends(full, limit):
    # Direct DP of ordinary ordered steps. No address words or summary recurrence.
    masks = {(x, y): sector(x, y) for x, y in product(range(1-2*limit, 2*limit+1), repeat=2)}
    counts = [0]*(limit+1)
    for x, y in product(range(1-limit, limit+1), repeat=2):
        rows = {(x, y, masks[x, y]): 1}
        for n in range(1, limit+1):
            new = defaultdict(int)
            for (a, b, mask), count in rows.items():
                for i, j in STEP:
                    key = a+i, b+j
                    new[a+i, b+j, mask | masks[key]] += count
            rows = new
            for (a, b, mask), count in rows.items():
                if mask == 7:
                    assert full[n][x, y, a, b] == count
                    counts[n] += 1
    assert counts == [len(row) for row in full[:limit+1]]
    return sum(counts)


def sample_cone(full, nmax):
    # Avoid A, start (1,u), end (-v,-1-v). If u=0 use the actual pair in the B complement.
    selected = {}
    checked = 0
    for u in range(4):
        row = {(1, u): 1}
        for n in range(1, nmax+1):
            new = defaultdict(int)
            for (x, y), count in row.items():
                for i, j in STEP:
                    a, b = x+i, y+j
                    if a > 0 or a > b:
                        new[a, b] += count
            row = new
            for v in range(-1 if u else 0, 3):
                total = free(n, -v-1, -1-v-u)
                miss = row.get((-v, -1-v), 0)
                through = total - miss
                assert through >= 0
                if n < len(full):
                    if u > 0:
                        assert through == full[n].get((1, u, -v, -1-v), 0)
                        checked += 1
                    if v >= 0:
                        assert through == full[n].get((u+1, 1, -v, -v), 0)
                        checked += 1
                if n in (15, 16, 31, 32, 63, 64, 127, 128) and total:
                    selected.setdefault(n, []).append([u, v, total, miss, through])
    return checked, selected


def constants():
    for u in range(5):  # both cleared numerators have degree at most four
        assert F(1+u, 1+3*u) == F(1, 3)+F(2, 3*(1+3*u))
        f = F((1+6*u+u*u)*(1-u)**2, (1+u)*(1+10*u+5*u*u)*(1+3*u))
        assert f == F(1, 15)-F(2, 1+u)+F(4, 3*(1+3*u))+F(8*(5*u+1), 5*(5*u*u+10*u+1))

    def bound(x):
        return F(x), F(x)+F(1, 10**len(x.split(".")[1]))

    def atan(z, n):
        return sum(F((-1)**j, (2*j+1)*z**(2*j+1)) for j in range(n+1))

    pl, ph = bound("3.141592653589793")
    assert pl < 16*atan(5, 15)-4*atan(239, 4)
    assert ph > 16*atan(5, 16)-4*atan(239, 5)
    a, b = bound("1.414213562373095")
    c, d = bound("1.732050807568877")
    e, f = bound("2.236067977499789")
    assert a*a < 2 < b*b and c*c < 3 < d*d and e*e < 5 < f*f
    i, j = bound("1.37638192047117")
    k, l = bound("0.32491969623290")
    assert i*i < 1+2/f < 1+2/e < j*j
    assert k*k < 1-2/e < 1-2/f < l*l
    cl, ch = bound("0.8768714655")
    assert cl < 14/(15*ph) + F(16, 25)*(i+2*k) + 20/(9*d) - 2
    assert ch > 14/(15*pl) + F(16, 25)*(j+2*l) + 20/(9*c) - 2

    def gamma(n):
        return sum(F(5*(-1)**z*2**(4+5*z), (4+5*z)*factorial(z)) for z in range(n+1))

    gl, gh = bound("1.164229713725")
    assert gl < gamma(149) < gamma(150)+F(3, 8)**32 < gh
    bl, bh = 4*F(4, 5)**2/(b*gh), 4*F(4, 5)**2/(a*gl)
    ul, uh = bound("0.36849138053")
    assert ul**12 < (bl/(5*(2+b)))**5 < (bh/(5*(2+a)))**5 < uh**12
    kl, kh = bound("2.781612317")
    assert kl < 6*(2+a)*ul**2 < 6*(2+b)*uh**2 < kh
    return {key: [str(x), str(y)] for key, x, y in
            (("language", cl, ch), ("gamma", gl, gh), ("radius", ul, uh), ("deficit", kl, kh))}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=HERE.parents[3])
    args = parser.parse_args()
    m, reference = load(args.root)
    intervals = constants()
    for x, y in product(range(-18, 19), repeat=2):
        assert m.encode_raw_slice((x, y)).coordinates[:3] == address(x, y)
        assert 1 << address(x, y).index(0) == sector(x, y)
    full, stats = census(m, reference, 16)
    compared = brute_ends(full, 10)
    checked, cone = sample_cone(full, 128)
    report = dict(census=stats, endpoint_pairs_compared=compared, candidate_comparisons=checked,
                  wedge_counts=cone, constant_intervals=intervals)
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
