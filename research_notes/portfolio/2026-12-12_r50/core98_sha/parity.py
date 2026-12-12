"""Exhaustive parity check on up to six vertices, then larger Legendre cuts."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("run without -O")


def exhaustive(n):
    edges = {t:1<<j for j,t in enumerate(combinations(range(n),2))}
    terms = []
    for S in combinations(range(n),n//2):
        bit_tests = []
        for dest in permutations([j for j in range(n) if j not in S]):
            mask = value = 0
            for i,j in zip(S,dest):
                bit = edges[min(i,j),max(i,j)]
                mask |= bit
                if i < j:
                    value |= bit
            bit_tests.append((mask,value))
        terms.append(bit_tests)
    hist = Counter()
    for graph in range(1 << len(edges)):
        good = 0
        for cut in terms:
            parity = 0
            for mask,value in cut:
                parity ^= (graph & mask) == value
            good += parity
        assert good % 2 == 1
        hist[str(good)] += 1
    return hist


if __name__ == "__main__":
    M = runpy.run_path(str(Path(__file__).with_name("split.py")))
    out = {str(n):exhaustive(n) for n in (2,4,6)}
    checks = {}
    for m in (1,2,4,8,16,32,64,128):
        primes = M["primes_3mod4"](2*m+3)[3:]
        assert min(primes) > 17
        A,B = M["cut"](primes)
        assert len(A) == len(B) == m
        rows = [sum(1<<j for j,q in enumerate(B) if pow(q,(p-1)//2,p) == p-1) for p in A]
        assert M["rank"](rows) == m
        checks[str(m)] = sha256(json.dumps([A,B,rows],separators=(",",":")).encode()).hexdigest()
    print(json.dumps(dict(tournaments=out,cut_sha256=checks),indent=2,sort_keys=True))
