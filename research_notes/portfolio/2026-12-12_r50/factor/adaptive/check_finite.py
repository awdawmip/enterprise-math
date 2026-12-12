"""Arithmetic and search checks for finite.md. Python 3.9+."""
from fractions import Fraction
from itertools import product
from math import gcd

from finite_solver import Problem, candidates, offset, states, threshold, upper


def exponent(x,p):
    assert x
    h = 0
    while x % p == 0:
        x //= p
        h += 1
    return h


def direct(p,R,H,probes):
    # Directly complete polynomial zeros, independently of the root trie.
    m = p**R
    squares = {t*t % m for t in range(m)}
    found = set()
    for v in range(m):
        base = [(v+t)**2 % m for t in probes]
        for u in range(1,m):
            if u % p == 0:
                continue
            flag, unknown = 0, {}
            for i,t in enumerate(probes):
                f = (base[i]-u) % m
                if not f:
                    unknown[t] = unknown.get(t,0) | (1 << i)
                elif f in squares:
                    flag |= 1 << i
            assert len(unknown) <= 2
            orig = (base[0]-u) % m
            for choices in product((0,1),repeat=len(unknown)):
                mask = flag
                for bit,group in zip(choices,unknown.values()):
                    if bit:
                        mask |= group
                h = min(H,exponent(orig,p)//2) if orig else H
                found.add((mask,h if mask & 1 else -1))
    return found


def check_states():
    for p,R,ts in [(3,2,tuple(range(9))), (5,2,tuple(range(25))),
                   (3,4,(0,0,1,3,9,12,27,28,54,80)),
                   (5,4,(0,1,1,4,5,25,50,125,250,624))]:
        got = states(p,R,R//2,ts)
        assert got == direct(p,R,R//2,ts)
        print("direct",p,R,len(got))


def check_lifts(p):
    # All classes mod p^2, every residue used as a probe, plus lifts
    # that disagree only beyond the two empty levels.
    m = p*p
    total = 0
    for v,u in product(range(m),repeat=2):
        if not u % p:
            continue
        t = [i for i in range(m) if ((v+i)**2-u) % m == 0]
        if not t:
            continue
        assert len(t) == 2
        a,b = t
        c,d = [((v+i)**2-u)//m for i in t]
        det = 2*(a-b)
        assert gcd(det,m) == 1
        for x,y in product((1,p),repeat=2):
            r = ((x-y-c+d)*pow(det,-1,m)) % m
            s = (c+2*(v+a)*r-x) % m
            V,U = v+m*r,u+m*s
            for j,target in ((a,x),(b,y)):
                for probe in (j,j+m*m,j-2*m*m):
                    assert ((V+probe)**2-U) % (m*m) == target*m
            total += 1
    return total


def check_candidates(p):
    R,H = 2,1
    m = p**R
    n = 0
    for ts in [(0,), (0,1,p), (0,1,1,2*p)]:
        options = candidates(p,R,ts)
        for t in range(m):
            if t in options:
                continue
            if len(ts) == 1:
                a = p**exponent(t,p)
                z = pow(t//a,-1,m)
                transform = lambda x: (z*x) % m
            else:
                j = next(k for k in range(1,R+1)
                         if all((x-t) % p**k for x in ts))
                a = t % p**j
                transform = lambda x: (x+a-t) % m if x % p**j == a else x
            assert a in options and transform(t) == a
            assert all(transform(x) == x for x in ts)
            for later in range(m):
                left = states(p,R,H,ts+(t,later))
                right = states(p,R,H,ts+(a,transform(later)))
                assert left == right
                n += 1
    return n


def check_search():
    cases = [(Fraction(1,2),1),(1,1),(2,2),(5,2),(6,3),(15,3),(25,3)]
    solved = []
    for C,d in cases:
        assert Problem(C,d-1).solve() is None
        winner = Problem(C,d)
        tree = winner.solve()
        assert tree is not None and winner.verify(tree)
        solved.append((str(C),d))
    print("blind_adjacent",solved)
    for C in (26,125,126,3125,3126,5**12,5**13,5**14,5**15,5**32):
        K = threshold(5,C,True)
        p = Problem(C,upper(K))
        assert p.verify(p.binary_tree())
        print("binary_tree_verified",K,p.d)
    for e in (3,7,20):
        for a,b in product(range(9),range(25)):
            t = offset(a,b,e)
            assert t % 3**(2*e) == a
            assert t % 5**(2*e) == b


if __name__ == "__main__":
    check_states()
    print("lifts",check_lifts(3),check_lifts(5))
    print("translations_or_scalings",check_candidates(3),check_candidates(5))
    check_search()
