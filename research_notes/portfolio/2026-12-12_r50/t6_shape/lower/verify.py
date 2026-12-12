"""Run the 5^2, 3^3, 2^5 and exact divisors-of-5040 checks in order."""
import json
from math import factorial, prod
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

import kernel

if not __debug__:
    raise RuntimeError("Assertions required")

BASE = Path(__file__).resolve().parent
C, L = 2331, 30240


def build(tmp, program, reverse):
    target = Path(tmp) / program
    opts = ["-DALTERNATE"] if reverse else []
    run(["g++", "-O3", "-std=c++17", "-Wall", "-Wextra", "-Wpedantic", *opts,
         str(BASE / (program + ".cpp")), "-o", str(target)], check=True)
    return run([str(target)], check=True, capture_output=True, text=True)


def vp(x, p):
    assert x > 0
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def sig(xs, p, t):
    return [sum(prod(x - i * p**t for i in range(k)) for x in xs)
            % p**(t * k + vp(factorial(k), p)) for k in range(1, 7)]


def dp(ds):
    f = [1] + [0] * C
    for d in sorted(ds, reverse=True):
        for j in range(d - 1, C + 1):
            f[j] += f[j - d + 1]
    for j in range(1, C + 1):
        f[j] += f[j - 1]
    return f


def cost(ds):
    return sum(d - 1 for d in ds)


def square(proc):
    stats = json.loads(proc.stdout)
    allowed = sorted({2**a * 3**b * 7**c for a in range(7) for b in range(5)
                      for c in range(3) if 25 * 2**a * 3**b * 7**c <= C + 1})
    assert stats == {"atoms": len(allowed), "profiles": dp([25 * x for x in allowed])[C],
                     "repeated_keys": 2, "pairs": 2, "disjoint": 1}
    rows = sorted(sorted(map(int, line.split()[1:])) for line in proc.stderr.splitlines())
    assert rows == [[2, 2, 2, 9, 9, 14, 27, 27], [4, 4, 12, 12, 12, 12, 12, 24]]
    ordinary, improved = [], []
    for row in rows:
        assert set(row) <= set(allowed) and cost([25 * b for b in row]) == 2292
        ordinary.append([sum(pow(b, -j, 5**j) for b in row) % 5**j for j in range(1, 7)])
        improved.append(sig([pow(b, -1, 5**7) for b in row], 5, 1))
    assert ordinary[0] == ordinary[1] and improved[0] != improved[1]
    return {**stats, "all_cofactors": allowed, "pair": rows, "mass_each": 2292,
            "ordinary": ordinary[0], "enhanced": improved}


def tiers(proc):
    assert proc.stderr == ""
    records = iter(proc.stdout.splitlines())
    data = []
    for scale, steps, sizes in ((30240, [27, 32, 16, 9], [8, 4, 1, 0]),
                                 (10080, [32, 16, 9, 8], [14, 9, 1, 0])):
        D = {d for d in range(2, C + 2) if scale % d == 0}
        seen = set()
        pairs = [([], [])]
        for index, (q, expected) in enumerate(zip(steps, sizes)):
            tag, *meta = next(records).split()
            sc, div, num, initial, profiles, raw, count = map(int, meta)
            assert tag == "layer" and (sc, div, count) == (scale, q, expected)
            p = 2 if q % 2 == 0 else 3
            t = vp(L, p) - vp(q, p) + 1
            labels = {d for d in D if d % q == 0}
            D -= labels
            assert all(sig([L // d], p, t) == [0] * 6 for d in D)
            assert num == len(labels) and initial == len(pairs) and raw >= count
            F = dp(labels)
            assert profiles == (F[C] if index == 0 else
                                sum(F[C - cost(s)] for row in pairs for s in row))
            new = []
            for _ in range(count):
                tag, *tokens = next(records).split()
                assert tag == "pair"
                k = tokens.index("0")
                a = list(map(int, tokens[:k]))
                b = list(map(int, tokens[k + 1:]))
                assert (a or b) and (index or a < b)
                assert not set(a) & set(b)
                assert all(s == sorted(s) and set(s) <= seen | labels and cost(s) <= C
                           for s in (a, b))
                assert tuple([d for d in s if d in seen] for s in (a, b)) in pairs
                assert sig([L // d for d in a], p, t) == sig([L // d for d in b], p, t)
                assert not new or new[-1] < (a, b)
                new.append((a, b))
            data.append({"start": scale, "q": q, "t": t, "labels": sorted(labels),
                         "parents": initial, "profiles": profiles, "raw": raw,
                         "survivors": count, "rows": new})
            pairs = new
            seen |= labels
        assert not pairs
    assert next(records, None) is None
    return data


def main():
    result = {}
    with TemporaryDirectory() as tmp:
        for name, decode in (("square5", square), ("tiers", tiers)):
            a = decode(build(tmp, name, False))
            b = decode(build(tmp, name, True))
            assert a == b
            result[name] = a
    result["kernel"] = kernel.run()
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
