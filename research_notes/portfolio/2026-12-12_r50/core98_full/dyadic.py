"""Local residue checks only. A,B are formal odd square units, not global inputs."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json

if not __debug__:
    raise RuntimeError("run without -O")


def square(y):
    if not y:
        return True
    # y times a denominator square is an integer
    n = y.numerator*y.denominator
    while n % 4 == 0:
        n //= 4
    return n % 8 == 1


def vector(A, B, a, b):
    if a == 5:
        return A+4*b, 1, "e4_nonvertical"
    if b % 2:
        V, t = {1: (1,0), 3: (4*a,1), 5: (b+4*A,4), 7: (0,1)}[b]
        return V, t, "odd"
    u = 2 if (A-B) % 16 else 4
    y = (u-F(A-B,b*u))/2
    assert y.denominator % 2 and y.numerator % 2 == 0
    return A+b*y*y, 1, "even"


def residue_test():
    cases, kinds, digest = Counter(), Counter(), sha256()
    for D in range(8,129,8):
        branch = "3" if D % 16 else "4" if D % 32 else "5plus"
        for B in range(1,128,8):
            A = B+D
            tested = set()
            for a in ([1,5] if branch == "4" else [1]):
                for h in ([1] if branch == "4" else [1,2]):
                    for r in (1,3,5,7):
                        b, c = h*r, h*(a*r % 8)
                        V, t, kind = vector(A,B,a,b)
                        sq = [F(V,a), F(V-A*t,b), F(V-B*t,c), F(t)]
                        assert any(sq) and all(map(square,sq))
                        assert a*sq[0] == b*sq[1]+A*t == c*sq[2]+B*t
                        tested.add((a,b,c))
                        cases[branch] += 1
                        kinds[kind] += 1
                        key = [A,B,a,b,c]+[[s.numerator,s.denominator] for s in sq]
                        digest.update((json.dumps(key,separators=(",",":"))+"\n").encode())
            assert len(tested) == 8
    return dict(branch=cases, formulas=kinds, sha256_jsonl=digest.hexdigest())


if __name__ == "__main__":
    print(json.dumps(residue_test(),indent=2,sort_keys=True))
