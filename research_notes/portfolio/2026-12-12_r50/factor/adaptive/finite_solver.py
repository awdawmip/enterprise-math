"""Exact finite decision procedure for R50. Python 3.9+.

C is the rational value 2*lambda/15. A tree node is (a3,a5,no,yes).
For the actual scale use offset(a3,a5,e) at every node, even if two
different nodes share only one of their local representatives.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product


F, N = 1, 2


def offset(a3, a5, e):
    m3, m5 = 3**(2*e), 5**(2*e)
    return a3 + m3 * (((a5-a3)*pow(m3,-1,m5)) % m5)


def threshold(p, C, strict):
    h, power = 0, 1
    while power < C or (not strict and power == C):
        h += 1
        power *= p
    return h


def upper(K):
    d = 1
    while K > (0 if d == 1 else 2**(d-1) - (d-1)):
        d += 1
    return d


def square(r, p):
    return r % p in ((1,) if p == 3 else (1,4))


def candidates(p, R, probes):
    """One representative in each empty child of the occupied prefix tree."""
    occupied = set(probes)
    assert 0 in occupied
    if len(occupied) == 1:
        # Multiplication by a common local unit also preserves all labels.
        return (0,) + tuple(p**j for j in range(R))
    out = sorted(occupied)
    step = 1
    for _ in range(R):
        parents = {u % step for u in occupied}
        children = {u % (step*p) for u in occupied}
        for prefix in sorted(parents):
            for digit in range(p):
                t = prefix + digit*step
                if t not in children:
                    out.append(t)
        step *= p
    return tuple(out)


def root_masks(p, R, H, probes, residue, other):
    """Contributions from the one root with this first digit."""
    todo = tuple(i for i, t in enumerate(probes) if t % p == residue)
    stack = [(1, p, todo, 0, None)]
    found = set()
    while stack:
        j, step, group, mask, color = stack.pop()
        if not group:
            found.add((mask,color))
            continue
        if j == R:
            flag = sum(1 << i for i in group)
            # Each hit in this group is the same local probe.
            found.add((mask, -1 if flag & 1 else color))
            found.add((mask | flag, H if flag & 1 else color))
            continue
        digits = {i: (probes[i] // step) % p for i in group}
        for z in range(p):
            keep = []
            bits, level = mask, color
            for i, u in digits.items():
                if u == z:
                    keep.append(i)
                    continue
                yes = j % 2 == 0 and square((u-z)*(residue-other),p)
                if yes:
                    bits |= 1 << i
                if i == 0:
                    level = min(H,j//2) if yes else -1
            stack.append((j+1,step*p,tuple(keep),bits,level))
    return found


@lru_cache(maxsize=2048)
def states(p, R, H, probes):
    """All (answer mask, color) pairs on one prime. Probe 0 is the origin."""
    assert probes[0] == 0 and R >= 2*max(1,H) and R % 2 == 0
    assert all(0 <= t < p**R for t in probes)
    result = set()
    for v, u in product(range(p),range(1,p)):
        if square(u,p):
            continue
        mask = sum(1 << i for i,t in enumerate(probes)
                   if square((v+t)**2-u,p))
        result.add((mask,0 if mask & 1 else -1))
    for a,b in combinations(range(p),2):
        common = sum(1 << i for i,t in enumerate(probes)
                     if t % p not in (a,b) and square((t-a)*(t-b),p))
        left = root_masks(p,R,H,probes,a,b)
        right = root_masks(p,R,H,probes,b,a)
        for (x,h),(y,k) in product(left,right):
            level = h if h is not None else k
            if level is None:
                level = 0 if common & 1 else -1
            result.add((common | x | y,level))
    return frozenset(result)


def leaf(bits):
    assert bits != F | N
    return "N" if bits == N else "F"


class Problem:
    def __init__(self,C,d):
        self.C = Fraction(C)
        assert self.C > 0 and d >= 0
        self.d = d
        self.K = threshold(5,self.C,True)
        H = self.H = {p: threshold(p,self.C,False) for p in (3,5)}
        self.R = {p: 2*(max(1,H[p])+2**d-1) for p in (3,5)}
        self.need = {}
        for a,b in product(range(-1,H[3]+1),range(-1,H[5]+1)):
            if min(a,b) < 0:
                self.need[a,b] = F
            else:
                w = 3**a*5**b
                self.need[a,b] = F if w < self.C else N if w > self.C else 0
        self.visited = 0

    def local(self,p,history):
        return states(p,self.R[p],self.H[p],history)

    def labels(self,xs,ys,path):
        """Bit zero of the masks is unobserved unless actually queried."""
        result = 0
        for x,a in xs:
            if path & ~(x >> 1):
                continue
            for y,b in ys:
                if (x & y) >> 1 == path:
                    result |= self.need[a,b]
                    if result == F | N:
                        return result
        return result

    def solve(self):
        """Blind search. No numerical table of optimal depths is used."""
        return self._solve((0,),(0,),0,self.d)

    def _solve(self,xs,ys,path,left):
        self.visited += 1
        need = self.labels(self.local(3,xs),self.local(5,ys),path)
        if need != F | N:
            return leaf(need)
        if left == 0:
            return None
        X = candidates(3,self.R[3],xs)
        Y = candidates(5,self.R[5],ys)
        hit = 1 << (len(xs)-1)
        if left == 1:
            # At the final query equal sets of local outcomes are interchangeable.
            last_x = {self.local(3,xs+(x,)):x for x in X}
            last_y = {self.local(5,ys+(y,)):y for y in Y}
            for a,b in product(last_x,last_y):
                no = self.labels(a,b,path)
                if no == F | N:
                    continue
                yes = self.labels(a,b,path | hit)
                if yes != F | N:
                    return (last_x[a],last_y[b],leaf(no),leaf(yes))
            return None
        previous = set(zip(xs[1:],ys[1:]))
        for x,y in product(X,Y):
            if (x,y) in previous:
                continue
            no = self._solve(xs+(x,),ys+(y,),path,left-1)
            if no is None:
                continue
            yes = self._solve(xs+(x,),ys+(y,),path | hit,left-1)
            if yes is not None:
                return (x,y,no,yes)
        return None

    def verify(self,tree):
        """Check both children at every node against all local completions."""
        def visit(node,xs,ys,path):
            if node in ("F","N"):
                need = self.labels(self.local(3,xs),self.local(5,ys),path)
                return not (need & (N if node == "F" else F))
            if len(xs) > self.d or node is None:
                return False
            x,y,no,yes = node
            if not (0 <= x < 3**self.R[3] and 0 <= y < 5**self.R[5]):
                return False
            hit = 1 << (len(xs)-1)
            return (visit(no,xs+(x,),ys+(y,),path)
                    and visit(yes,xs+(x,),ys+(y,),path | hit))
        return visit(tree,(0,),(0,),0)

    def binary_tree(self):
        """An independent upper-bound witness, checked by verify()."""
        K = self.K
        assert self.d >= upper(K)

        def final(j):
            if j == K:
                return "F"
            a = threshold(3,self.C/5**j,True) - 1
            t = 3**(2*a+1)*5**(2*j+1)
            return (t % 3**self.R[3], t % 5**self.R[5], "N", "F")

        def locate(items,top):
            if len(items) == 1:
                return final(items[0])
            mid = len(items)//2
            j = items[mid-1]
            return (0,0 if j == top else 5**(2*j+1),
                    locate(items[mid:],top),locate(items[:mid],top))

        def run(L,d):
            if L == K:
                return (0,0,"F","N")
            if d == 2:
                assert L+1 == K
                return (0,0,"F",final(L))
            h = min(K-1,L+2**(d-2)-2)
            return (0,5**(2*h+1),run(h+1,d-1),locate(list(range(L,h+1))+[K],h))

        return run(0,upper(K))


def lower(K):
    """Optional shortcut from double.md and five.md."""
    if K <= 1:
        return K+1
    return max(1+(K+1).bit_length(),5 if K >= 6 else 0)


def minimum(C, use_bounds=True):
    C = Fraction(C)
    K = threshold(5,C,True)
    cap = upper(K)
    start = lower(K) if use_bounds else 0
    for d in range(start,cap+1):
        problem = Problem(C,d)
        tree = problem.binary_tree() if d == cap else problem.solve()
        if tree is not None:
            if not problem.verify(tree):
                raise ArithmeticError("invalid tree")
            return problem,tree
    raise ArithmeticError("upper bound failed")


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("C",type=Fraction,help="positive rational, e.g. 13/2")
    parser.add_argument("--depth",type=int,help="direct search for one depth")
    parser.add_argument("--blind",action="store_true",help="skip known lower bounds")
    parser.add_argument("--tree",action="store_true",help="also print the tree")
    args = parser.parse_args()
    if args.C <= 0 or (args.depth is not None and args.depth < 0):
        parser.error("need C > 0 and depth >= 0")
    if args.depth is None:
        instance,witness = minimum(args.C,not args.blind)
    else:
        bound = upper(threshold(5,args.C,True))
        instance = Problem(args.C,min(bound,args.depth))
        witness = (instance.binary_tree() if args.depth > bound
                   else instance.solve())
        if witness is not None and not instance.verify(witness):
            raise ArithmeticError("invalid tree")
    report = {"C":str(args.C),"K":instance.K,"depth":instance.d,
              "feasible":witness is not None,"R":instance.R}
    if args.depth is None:
        report["lower_bound_used"] = 0 if args.blind else lower(instance.K)
    else:
        report["requested_depth"] = args.depth
    if args.tree:
        report["tree"] = witness
    print(json.dumps(report,sort_keys=True))
