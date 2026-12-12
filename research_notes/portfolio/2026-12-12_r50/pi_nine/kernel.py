"""Two exact minors (python-flint) and full p-adic row saturations (C++17)."""
from fractions import Fraction
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

import flint
from finite import ratio

HERE = Path(__file__).resolve().parent
flint.ctx.threads = 1


def falling(x):
    r = [1]
    for i in range(14):
        r.append(r[-1]*(x-i))
    return r


def small_row(m):
    v = [Fraction(1)]
    for q in range(m):
        v.append(v[-1]*ratio(m, q))
    den = lcm(*(x.denominator for x in v))
    w = [int(den*x) for x in v]
    a = [falling(i) for i in range(m+1)]
    moment = [sum(c*r[j] for c, r in zip(w, a)) for j in range(15)]
    row = [a[m][i]*moment[d-i] for d in range(15) for i in range(d+1)]
    return row


def determinants():
    a = [small_row(m) for m in range(121)]
    dets = [int(flint.fmpz_mat(a[i:i+120]).det()) for i in (0, 1)]
    g = gcd(*dets)
    assert g
    factors = {}
    for p in range(2, 102):
        while g % p == 0:
            factors[p] = factors.get(p, 0)+1
            g //= p
    assert g == 1
    data = [dict(bits=abs(t).bit_length(), sha256_hex=sha256(hex(t).encode()).hexdigest())
            for t in dets]
    return dict(minors=data, gcd=factors)


def saturations(primes):
    config = {3: (330, 14), 5: (240, 9), 7: (240, 6), 11: (240, 5),
              13: (240, 5), 17: (250, 5), 19: (280, 5), 23: (330, 5),
              29: (180, 3), 31: (180, 3)}
    cases = [(p, *config.get(p, (140, 2))) for p in primes if p > 2]
    source = "".join(f"{p} {n} {h}\n" for p, n, h in cases)
    with TemporaryDirectory() as folder:
        prog = Path(folder)/"saturate"
        run(["g++", "-O3", "-std=c++17", HERE/"saturate.cpp", "-o", prog], check=True)
        raw = run([prog], input=source, text=True, capture_output=True, check=True).stdout
    data = []
    for line in raw.splitlines():
        values = list(map(int, line.split()))
        if len(values) == 4:
            p, n, h, columns = values
            assert (p, n, h) == cases[len(data)]
            saved = []
            data.append(dict(p=p, n=n, h=h, columns=columns, saved=saved))
        else:
            stage, index, pivot = values
            assert 0 <= stage < h and 0 <= index < n and 0 <= pivot < columns
            saved.append(values)
    assert len(data) == len(cases)
    for d in data:
        rows = d.pop("saved")
        assert len({r[1] for r in rows}) == len(rows)
        pivots = {r[2] for r in rows}
        assert len(pivots) == len(rows) and set(range(120)) <= pivots
        d["count"] = len(rows)
        d["by_stage"] = [sum(r[0] == k for r in rows) for k in range(d["h"])]
        d["trace_sha256"] = sha256(repr(rows).encode()).hexdigest()
    return data


def kernel():
    result = determinants()
    result["saturations"] = saturations(result["gcd"])
    return result
