"""Finite, exact replay for the continued-fraction and budget arguments."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from math import gcd
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
SPEC = spec_from_file_location("bound", ROOT / "winding" / "frontier.py")
old = module_from_spec(SPEC)
SPEC.loader.exec_module(old)


def atoms(b, a, end):
    """Rotate after each multiplication, retaining an unwrapped turn count."""
    x, y, j = 1, 0, 0
    out = []
    for m in range(1, end + 1):
        x, y = b*x - a*y, a*x + b*y
        if y > x:
            x, y = x+y, y-x
            j += 1
        h = gcd(x, y)
        x, y = x//h, y//h
        assert 0 < y < x
        d = gcd(x + y, x - y)
        upper = ((x+y)//d, (x-y)//d, -1)
        out.append({j: (x, y, 1), j+1: upper})
    return out


def nearest(rows):
    signed = [None]
    price = [None]
    width = [None]
    for row in rows:
        j = min(row, key=lambda j: F(row[j][1], row[j][0]))
        x, y, _ = row[j]
        signed.append(j)
        price.append(F(y, x))
        width.append(x.bit_length())
    return signed, price, width


def det(a, b, j):
    return abs(a*j[b] - b*j[a])


def records(values):
    high, prev = [0], [0]
    for r in range(1, len(values)):
        q = high[-1]
        if not q or values[r] < values[q]:
            high.append(r)
            prev.append(q)
        else:
            high.append(q)
            prev.append(prev[-1])
    return high, prev


def classify(labels, err, stats, width=None):
    """Either retain a case in the theorem, or verify a strict dominator."""
    high, prev = records(err)
    for m in range(2, len(labels)):
        if gcd(m, labels[m]) != 1:
            continue
        for k in range(1, m):
            if gcd(k, m) != 1 or gcd(k, labels[k]) != 1:
                continue
            d = det(k, m, labels)
            if d % 2 == 0:
                continue
            q = high[m]
            a = prev[m]
            if q < k or q == k:
                r = k if q < k else m
                if q == k and d == 1:
                    stats["last_low"] += 1
                    continue
                u = det(r, q, labels)
                assert u >= 1
                i = next(i for i in range(u) if not (r+i*q) % u and
                         not (labels[r] + i*labels[q]) % u)
                left, right = q, (r+i*q)//u
                assert labels[right] == (labels[r] + i*labels[q])//u
                kind = "lattice"
            elif q < m:
                if k >= a or m >= a+q:
                    left, right, kind = a, q, "previous"
                else:
                    left, right, kind = prev[a], a, "two_previous"
            elif d == 1:
                assert k == a or k == m-a
                stats["last_high"] += 1
                continue
            else:
                left, right, kind = min(a, m-a), m, "skip"
                if k < left:
                    stats["bit_exception_possible"] += 1
            assert 1 <= left <= m and 1 <= right <= m
            assert det(left, right, labels) == 1
            v = sorted((err[left], err[right]))
            w = sorted((err[k], err[m]))
            assert v[0] <= w[0] and v[1] <= w[1] and v != w
            if width:
                new, orig = width[left] + width[right], width[k] + width[m]
                assert 2*new <= 3*orig
                if new > orig:
                    assert kind == "skip" and k < left
                    stats["bit_increase_this_replacement"] += 1
            stats[kind] += 1


def cells(bound=32):
    # All nearest-label changes and all pairwise order changes have
    # rational breakpoint denominator <= 2*bound.
    marks = sorted(set(F(i, j) for j in range(1, 2*bound+1)
                       for i in range(j+1)))
    total = Counter()
    for f, g in zip(marks, marks[1:]):
        u = f.numerator + g.numerator
        v = f.denominator + g.denominator
        assert v > 2*bound
        j = [(2*r*u+v)//(2*v) for r in range(bound+1)]
        err = [abs(r*u - v*j[r]) for r in range(bound+1)]
        assert len(set(err)) == len(err)
        classify(j, err, total)
    return dict(M=bound, open_cells=len(marks)-1, counts=dict(total))


def root_check():
    total = Counter()
    roots = 0
    for b in range(2, 33):
        for a in range(1+(b % 2), b, 2):
            if gcd(a, b) == 1:
                roots += 1
                j, err, width = nearest(atoms(b, a, 64))
                classify(j, err, total, width)
    return dict(M=64, roots=roots, counts=dict(total))


def historical():
    changes = json.loads((ROOT / "winding" / "frontier.json").read_text())["changes"]
    hits = Counter()
    for e in changes:
        b, a, k, p, m, j = e["key"]
        rows = atoms(b, a, m)
        x, y, s = rows[k-1][p]
        z, w, t = rows[m-1][j]
        assert max(x,z) == e["height"]
        assert x.bit_length()+z.bit_length() == e["bits"]
        assert (e["coefficients"][0]*s*k + e["coefficients"][1]*t*m) == 0
        assert -(e["coefficients"][0]*s*p + e["coefficients"][1]*t*j) == 1
        if e["height"].bit_length() < 5:
            hits["small"] += 1
            continue
        labels, err, _ = nearest(rows)
        high, prev = records(err)
        assert labels[k] == p and labels[m] == j
        if high[m] == m:
            assert k in (prev[m], m - prev[m])
            hits["last_high"] += 1
        else:
            assert high[m] == k
            hits["last_low"] += 1
    return dict(steps=len(changes), counts=dict(hits))


def line():
    H = 228982689359573021308751
    assert 61**27 > 2 * H*H
    rows = atoms(6, 5, 26)
    all_atoms = [(r, j, x, y) for r, row in enumerate(rows, 1)
                 for j, (x, y, sg) in row.items() if x <= H]
    feasible = []
    for p, q in combinations(all_atoms, 2):
        k, i, x, y = p
        m, j, z, w = q
        d = abs(k*j-m*i)//gcd(k, m)
        if d % 2 == 0:
            continue
        key = (6, 5, k, i, m, j)
        item = old.describe(key)
        assert item["bits"] == x.bit_length()+z.bit_length()
        assert item["height"] == max(x,z)
        assert abs(item["lift"]) == (1 if d == 1 else
                                      abs((d + 4) % 8 - 4) * d)
        l, u = old.price(x, y)
        r, v = old.price(z, w)
        assert item["grid"] == [l+r, u+v]
        feasible.append(item)

    def best(subset):
        win = min(subset, key=lambda z: z["grid"][1])
        assert all(z is win or z["grid"][0] > win["grid"][1] for z in subset)
        return win

    small = [z for z in feasible if z["bits"] <= 82]
    zero = [z for z in feasible if z["lift"] == 1]
    end, main = best(small), best([z for z in zero if z["bits"] <= 82])
    assert end["key"] == (6,5,1,1,26,23) and end["lift"] == 9
    assert main["key"] == (6,5,9,8,17,15)
    improve = min((z for z in zero if z["grid"][1] < end["grid"][0]),
                  key=lambda z: z["bits"])
    assert improve["bits"] == 103
    assert improve["key"] == (6,5,8,7,26,23)
    assert all(z["grid"][0] > end["grid"][1]
               for z in zero if z["bits"] < 103)
    outside = old.describe((2,1,17,10,22,13))
    assert outside["bits"] == 47 and outside["height"] < H
    assert outside["grid"][1] * 1000 < old.Q * 497
    assert outside["grid"][1] < end["grid"][0]
    return dict(H=H, atoms=len(all_atoms), endpoint=len(feasible), main=len(zero),
                endpoint_82=end, main_82=main, first_improvement=improve,
                different_root=outside, grid_denominator=old.Q)


def benchmarks():
    assert (old.price(3,1)[1] + old.price(7,1)[1] < old.price(2,1)[0])
    assert (old.price(7,1)[1] + old.price(11,2)[1] < old.price(100,41)[0])
    assert 141**2 < 2 * 100**2
    out = []
    for h in [1024, 2048, 4096, 8192, 16384]:
        s = h.bit_length()
        t = s*s
        b = 1 << t
        n = (h-t-3)//(t+1)
        lo, hi = 1, b
        while lo+1 < hi:
            a = (lo+hi)//2
            if old.floor_label(b, a, n) < 1:
                lo = a
            else:
                hi = a
        assert old.floor_label(b, lo, n) == 0
        assert old.floor_label(b, hi, n) >= 1
        parts = atoms(b, lo, n)
        x, y, s1 = parts[0][0]
        z, w, s2 = parts[n-1][1]
        assert s1 == 1 and s2 == -1
        assert x.bit_length() + z.bit_length() < h
        # Recompute the diagonal via direct signed Gaussian multiplication.
        a1, a2 = 1, 0
        for _ in range(n):
            a1, a2 = a1*x-a2*y, a1*y+a2*x
        assert a1*z-a2*w == a1*w+a2*z > 0
        out.append(dict(h=h, low_atom=[x,y], coefficient=n,
                        total_bits=x.bit_length()+z.bit_length(),
                        high_atom_sha256=sha256((hex(z)+" "+hex(w)).encode()).hexdigest()))
    return out


def main():
    assert __debug__
    anchors = ["winding/frontier.py", "winding/frontier.json",
               "winding/compression.md", "winding/certificate.md"]
    result = dict(sha256={f: sha256((ROOT / f).read_bytes()).hexdigest()
                          for f in anchors}, cells=cells(), roots=root_check(),
                  line=line(), earlier=historical(), examples=benchmarks())
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
