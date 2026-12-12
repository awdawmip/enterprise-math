"""Exhaustive extension to 63 cycles. Compile only in a temporary directory."""
from collections import Counter
from hashlib import sha256
import json
from math import comb, isqrt
from pathlib import Path
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Run without -O")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from decks import forced_divisor, schur_rows, convolution, separation
from check import witness, BASE

SCALE = 1 << 24


def rows(n, s, use_stronger):
    factors, g = forced_divisor(n, s)
    if use_stronger and s >= 5 and 5 not in factors:
        cap = (n + 4) // 5
        effective = 5 * (cap // 5)
        if (5 * effective**2)**2 < 5**s:
            g = convolution(g, [1] * 5)
            factors.append(5)
    dim = n + 1 - len(g)
    assert 1 <= dim <= n < 64 and n * SCALE**2 < 2**62
    inv = [1]
    for j in range(1, dim):
        inv.append(-sum(g[r] * inv[j-r] for r in range(1, min(j+1, len(g)))))
    assert convolution(g, inv)[:dim] == [1] + [0] * (dim-1)
    conv_bound = sum(map(abs, inv)) * sum(map(abs, g))
    assert conv_bound < 2**61
    lines = [[n, dim, SCALE], g]
    bound = 0
    for j, (row, num, den) in enumerate(schur_rows(g, dim)):
        c = [sum(row[r]*inv[r-i] for r in range(i, j+1)) for i in range(j+1)]
        fixed = [isqrt(t*t*num*SCALE*SCALE // den) * (-1 if t < 0 else 1) for t in c]
        for t, b in zip(c, fixed):
            assert b*b*den <= t*t*num*SCALE**2 < (abs(b)+1)**2 * den
        bound = max(bound, sum(map(abs, fixed)))
        assert bound < 2**61
        lines.append(fixed)
    source = "".join(" ".join(map(str, row)) + "\n" for row in lines)
    metadata = {"n": n, "multiplicity": s, "primes": sorted(factors),
                "dimension": dim, "convolution_bound": conv_bound,
                "row_bound": bound, "input_sha256": sha256(source.encode()).hexdigest()}
    return source, metadata


def compile_kernel(work):
    binary = Path(work) / "candidate_filter"
    subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror",
                    str(HERE / "kernel.cpp"), "-o", str(binary)], check=True)
    return binary


def batch(binary, n, s, h, *, use_stronger=True):
    source, stats = rows(n, s, use_stronger)
    out = subprocess.check_output([str(binary), str(h)], input=source, text=True)
    examples = {}
    pairs = []
    reports = {}
    for line in out.splitlines():
        name, *args = line.split()
        if name == "pair":
            k, a, b = map(int, args)
            assert 1 <= k <= n and max(a, b) < 2**k
            u, v = [format(t, f"0{k}b")[::-1] for t in (a, b)]
            assert u[0] == "1" and v[0] == "0" and u[-1] != v[-1]
            pairs.append((k, u, v))
        elif name == "example":
            k, word = args
            k = int(k)
            assert k == len(word) and word[0] == "+" and word[-1] != "0"
            c = ["-0+".index(x) - 1 for x in word]
            assert all(sum(z * comb(i, r) for i, z in enumerate(c)) == 0
                       for r in range(s))
            examples[k] = word
        else:
            assert name in ("hits", "counts", "nodes", "halves") and name not in reports
            reports[name] = list(map(int, args))
    candidates = {i: a for i, a in enumerate(reports["hits"]) if a}
    survivors = {i: a for i, a in enumerate(reports["counts"]) if a}
    assert set(candidates) == set(examples)
    assert len(reports["nodes"]) == stats["dimension"] + 1
    assert reports["nodes"][0] == 1 and sum(candidates.values()) <= reports["nodes"][-1]
    assert len(pairs) == len(set(pairs)) and Counter(k for k, _, _ in pairs) == survivors
    digest = sha256("".join(f"{a} {b}\n" for _, a, b in sorted(pairs)).encode()).hexdigest()
    stats.update({"pair_test_degree": h, "hits": candidates, "examples": examples,
                  "survivors": survivors, "pairs_sha256": digest,
                  "nodes": reports["nodes"], "halves": reports["halves"]})
    return stats, sorted(pairs)


def solve():
    batches = []
    best = {}
    with tempfile.TemporaryDirectory() as work:
        binary = compile_kernel(work)
        for n, s, h in ((48, 7, 4), (63, 8, 5), (63, 9, 0),
                        (63, 10, 0), (63, 11, 0)):
            record, pairs = batch(binary, n, s, h)
            if h:
                # Do not infer equality from a hash or from the two-D test.
                counts = Counter()
                for k, u, v in pairs:
                    found = separation(u, v, 2*s+3)
                    assert found is not None
                    degree = found[0]
                    counts[k, degree] += 1
                    if degree >= 16:
                        best[degree] = min(best.get(degree, (k, u, v)), (k, u, v))
                record["first_difference"] = [[k, d, a] for (k, d), a in sorted(counts.items())]
            batches.append(record)
    assert [min(t["hits"], default=None) for t in batches] == [31, 42, 49, 62, None]
    assert {d: n for d, (n, _, _) in best.items()} == {16: 46, 17: 48, 18: 62}
    checked = {d: witness(u, v, d) for d, (_, u, v) in best.items()}
    return {"kernel_pin": BASE, "coefficient_scale": SCALE,
            "batches": batches, "verified_witnesses": checked}


if __name__ == "__main__":
    print(json.dumps(solve(), indent=2, sort_keys=True))
