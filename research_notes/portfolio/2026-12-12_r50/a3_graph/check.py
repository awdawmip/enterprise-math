"""Exact tests for the graph reduction, extremal couplings and depth formulas."""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha1, sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations_with_replacement, product
import json
from math import ceil, factorial, floor, isqrt, lcm, prod
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("assertions must be enabled")


def module(name, path):
    spec = spec_from_file_location(name, path)
    result = module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


g = module("graph", HERE/"graph.py")


def sources(root):
    paths = {}
    for record in json.loads((HERE/"inputs.json").read_text())["groups"]["a3_graph"]:
        p = root/record["path"]
        data = p.read_bytes()
        assert len(data) == record["bytes"]
        assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() == record["blob"]
        assert sha256(data).hexdigest() == record["sha256"]
        paths[p.name] = p
    return module("shell", paths["verify.py"])


def broken(bits,n):
    return {r for r in range(n) if bits >> r & 1}


def masks(data):
    n = len(data[2])
    return tuple(int(g.succeeds(data,broken(w,n))) for w in range(1 << n))


def physical(old):
    # Each unbroken state contains a red point on the pointer. In a broken
    # state the point is moved to a non-fixed position of the same shell.
    stats = Counter()
    def test(reps, supports, edges):
        data = g.compile_graph(old,reps,supports,edges)
        n = len(reps)
        stats["graphs"] += 1
        stats["impossible"] += data[0]
        stats["with_forced_rows"] += bool(data[1])
        stats["with_conflicts"] += any(
            not g.succeeds(data,{i,j})
            for i in range(n) for j in range(i)
            if not data[0] and i not in data[1] and j not in data[1])
        layers = []
        for i,a in enumerate(reps,1):
            p = old.pointer(a,i)
            inv = old.inv[a]
            t = old.mul(inv,old.mul(old.h,a))
            assert old.rotate(a,p) == old.target(i)
            assert old.rotate(t,p) == p
            red = next(x for x in old.shell(i) if old.rotate(t,x) != x)
            layers.append([(old.singleton(p),old.singleton(r)) for r in (p,red)])
        # All comparisons truncate below the last shell.
        for bits in range(1 << (n-1)):
            f = tuple(row[bits >> i & 1] for i,row in enumerate(layers))
            yes = True
            for i,j in edges:
                pair = old.routes(f,i,j,reps[i-1],reps[j-1],supports[i-1],supports[j-1])
                yes &= bool(old.witnesses(pair))
                stats["route_pairs"] += 1
            assert yes == g.succeeds(data,broken(bits,n))
            stats["inputs"] += 1

    # Exhaust every legal pointer/representative pair and every support
    # pattern at the two scales of the original frozen counterexample.
    for a,b,M,P in product(old.G,old.G,(2,3),range(4,8)):
        test([old.e,a,b],[1,M,P],[(2,3)])
    rng = Random(3342951)
    for sample in range(300):
        n = 6
        reps = [rng.choice(old.G if sample % 3 == 0 else old.H) for _ in range(n)]
        if sample % 3 == 1:
            reps[0] = reps[1] = old.s
        supports = [rng.randrange(1 << i,2 << i) for i in range(n)]
        edges = [(i,j) for j in range(2,n+1) for i in range(1,j) if rng.randrange(3)==1]
        test(reps,supports,edges)
    return dict(stats)


def forest_checks(old,n):
    # Parent pointers point strictly to the right. n denotes a common dummy root.
    # A forced row has parent -1, and is never a parent of a free row.
    outcomes = set()
    routes = configs = counts = 0
    for removed in range(1 << n):
        marked = broken(removed,n)
        options = [([-1] if i in marked else [j for j in range(i+1,n+1) if j not in marked])
                   for i in range(n)]
        for parent in product(*options):
            ancestors = []
            for i in range(n):
                v,word = i,set()
                while 0 <= v < n:
                    word.add(v)
                    v = parent[v]
                ancestors.append(word)
            reps = [old.h]*(n+1)+[old.s,old.h,old.h]
            supp = [1]
            for i in range(n):
                dif = sum(1 << j for j in range(i+1) if i in ancestors[j])
                supp.append((1 << (i+1))|(supp[-1]^dif))
            supp.extend([1 << (n+1),(1 << (n+2))|removed,(1 << (n+2))|(1 << (n+3))])
            edges = [(i,i+1) for i in range(1,n+1)]+[(n+3,n+4)]
            data = g.compile_graph(old,reps,supp,edges)
            assert not data[0] and data[1] == marked
            layers = []
            for i,a in enumerate(reps,1):
                p0 = old.pointer(a,i)
                red = next(x for x in old.shell(i) if old.rotate(old.h,x) != x)
                layers.append([(old.singleton(p0),old.singleton(r)) for r in (p0,red)])
            pattern = []
            for mask in range(1 << n):
                bad = broken(mask,n)
                expected = (marked.isdisjoint(bad) and
                            (not bad or ancestors[min(bad)] >= bad))
                assert g.succeeds(data,bad) == expected
                f = tuple(row[mask >> i & 1] for i,row in enumerate(layers))
                yes = True
                for i,j in edges:
                    pair = old.routes(f,i,j,reps[i-1],reps[j-1],supp[i-1],supp[j-1])
                    yes &= bool(old.witnesses(pair))
                    routes += 1
                assert yes == expected
                pattern.append(yes)
                counts += 1
            assert tuple(pattern) not in outcomes
            outcomes.add(tuple(pattern))
            configs += 1
    assert configs == sum(factorial(n)//factorial(j) for j in range(n+1))
    return dict(n=n,functions=configs,columns=counts,routes=routes)


def realize_triangular(old,n,bits):
    # Edge i compares adjacent scales i and i+1. Prescribe all triangular
    # bits by a recurrence for the next support, with all representatives h.
    reps = [old.h]*(n+1)
    supp = [1]
    pos = 0
    codes = [[] for _ in range(n)]
    for i in range(1,n+1):
        dif = (bits >> pos) & ((1 << i)-1)
        pos += i
        supp.append((1 << i) | (supp[-1] ^ dif))
        for j in range(i):
            codes[j].insert(0,(dif>>j)&1)
    data = g.compile_graph(old,reps,supp,[(i,i+1) for i in range(1,n+1)])
    assert not data[0] and not data[1]
    assert data[2] == tuple(tuple(v) for v in codes)+((),)
    return data[2][:-1]


def endpoints(data,q,k):
    bounds = g.bounds(data,q,k)
    a,b = g.fractional(data,q,k)
    assert bounds == (ceil(a),floor(b))
    for f,want in zip((g.minimize,g.maximize),bounds):
        w = f(data,q,k)
        assert g.score(data,q,k,w) == want
    return bounds,a,b


def exhaust(old,n,k):
    # Deduplicate whole Boolean functions on the set of broken rows.
    shapes = {}
    triangle = 1 << (n*(n+1)//2)
    for b in range(triangle):
        w = realize_triangular(old,n,b)
        data = (False,frozenset(),w)
        shapes[masks(data)] = w
    functions = {}
    for w in shapes.values():
        for forced in range(1 << n):
            data = (False,frozenset(broken(forced,n)),w)
            functions[masks(data)] = data
    # Independent enumeration by unordered lists of all columns.
    columns = []
    for items in combinations_with_replacement(range(1 << n),k):
        row = tuple(sum(t >> i & 1 for t in items) for i in range(n))
        columns.append((row,items))
    tests = low_round = high_round = 0
    for allowed,data in functions.items():
        exact = {}
        for row,items in columns:
            exact.setdefault(row,set()).add(sum(allowed[x] for x in items))
        assert len(exact) == (k+1)**n
        for row,possible in exact.items():
            (lo,hi),a,b = endpoints(data,row,k)
            assert set(range(lo,hi+1)) == possible
            num = sum(prod((row[i] if bits >> i & 1 else k-row[i]) for i in range(n))
                      for bits,ok in enumerate(allowed) if ok)
            assert g.product_probability(data,row,k) == Fraction(num,k**n)
            tests += 1
            low_round += int(a != lo)
            high_round += int(b != hi)
    return dict(n=n,k=k,triangle=triangle,conflict_graphs=len(shapes),
                success_functions=len(functions),columns_per_function=len(columns),
                rows=tests,rounded_low=low_round,rounded_high=high_round)


def p(r):
    return Fraction(1,8*r*r+1)


def critical(m):
    return (1+isqrt(1+4*m))//2


def terms(m,d):
    # Exact clique and tail costs. A singleton early clique gives no bound.
    f,h = [],[]
    sums = Fraction()
    for t in range(1,m+1):
        sums += p(m-t+1)
        if t >= 2:
            f.append(sums/(t-1))
        if d > t:
            h.append((sums+p(m+d-t))/t)
    return f,h


def independent(m,d):
    den = prod(8*i*i+1 for i in range(1,m+1))
    return (1+sum(8*i*i*prod((p(r) for r in range(m+1,i+d)),start=Fraction(1))
                  for i in range(1,m+1)))/den


def fraction(x):
    return [x.numerator,x.denominator]


def depth(old,m,d):
    n = m+d-1
    reps = [old.h]*(n+1)
    supp = [old.mask(i,min(d,i)) for i in range(1,n+2)]
    edges = [(i,i+1) for i in range(d,n+1)]
    data = g.compile_graph(old,reps,supp,edges)
    k = lcm(*(16*r*r+2 for r in range(1,n+1)))
    q = [int(k*(1-p(r))) for r in range(1,n+1)]+[0]
    (lo,hi),a,b = endpoints(data,q,k)
    f,h = terms(m,d)
    assert g.product_probability(data,q,k) == independent(m,d)
    assert b/k == min([Fraction(1)]+f+h)
    if m >= 2:
        assert f.index(min(f))+2 == critical(m)
    if n == 1:
        assert lo == k
    elif m == 1 or (m,d) == (2,1):
        assert lo == k*p(1)
    elif (m,d) == (2,2):
        assert lo == k*p(2)
    else:
        assert lo == 0
    if d == 2:
        assert b/k == (p(m)+p(m+1) if m <= 11 else f[critical(m)-2])
    if n <= 11:
        # Independent product law directly over all broken sets.
        mass = Fraction()
        for bits in range(1 << n):
            bad = broken(bits,n)
            if g.succeeds(data,bad):
                mass += prod(1-p(i+1) if i in bad else p(i+1) for i in range(n))
        assert mass == independent(m,d)
    return dict(m=m,d=d,total=k,low=lo,high=hi,probability=fraction(b/k),
                independent=fraction(independent(m,d)),
                rounded_loss=fraction(b-hi))


def thresholds():
    # Recompute the two rational-polynomial bounds for the crossing.
    # Degree at most seven. Checking eight points determines each identity.
    a,z = Fraction(1,8),Fraction(1,2)
    for t in range(8):
        r = t*t
        lower = t*(r*r+a)*(r+3*z)-(t-1)*(r+t+z)*((r+1)**2+a)
        assert 16*lower == 8*t**4+16*t**2+12*t+9
        r -= 1
        upper = t*(r*r+a)*(r+t-z)-(t-1)*(r+z)*((r+t)**2+a)
        assert 16*upper == -(8*t**4+8*t**3-28*t**2+2*t+9)
    first = {}
    crossing_checks = 0
    for m in range(2,401):
        f,h = terms(m,2)
        t = critical(m)
        assert min(f) == f[t-2]
        assert all(x > y for x,y in zip(f[:t-2],f[1:t-1]))
        assert all(x < y for x,y in zip(f[t-2:],f[t-1:]))
        assert (min(f)<h[0]) == (m >= 12)
        if m == 12:
            assert f[1] < h[0]
        # Independently compare the single crossing in F_d(m+1)
        # against all admissible tail terms, including some very large d.
        target = min(f)
        next_f,_ = terms(m+1,1)
        d0 = next(d for d in range(2,t+1) if next_f[d-2] < target)
        first[m] = d0
        prefix = [Fraction()]
        for k in range(1,m+1):
            prefix.append(prefix[-1]+p(m-k+1))
        for d in list(range(2,t+2))+[m+3,2*m+1,m*m+1]:
            values = [(prefix[k]+p(m+d-k))/k for k in range(1,min(m,d-1)+1)]
            assert (min(values) < target) == (d >= d0)
            turning = next((i for i in range(len(values)-1)
                            if p(m-i-1)+p(m+d-i-2)-p(m+d-i-1) >= values[i]),
                           len(values)-1)
            assert turning == values.index(min(values))
            crossing_checks += 1
    return dict(leading_sizes_checked=399,crossing_checks=crossing_checks,
                first_depth_with_better_tail={str(m):first[m] for m in (12,19,32,50,100,200,400)})


def main():
    arg = argparse.ArgumentParser()
    arg.add_argument("--root", type=Path, default=HERE.parents[3])
    old = sources(arg.parse_args().root)
    cases = [(m,d) for m in range(1,12) for d in range(1,8)]
    cases += [(12,2),(19,2),(20,2),(30,2),(50,6),(50,25),(50,60),(100,2)]
    measurements = [depth(old,m,d) for m,d in cases]
    report = dict(regression=old.regression(),actual=physical(old),
                  exhaustive=[exhaust(old,n,k) for n,k in [(3,5),(4,3),(5,2)]],
                  forests=[forest_checks(old,n) for n in (3,4,5)],
                  depth_cases=len(measurements),selected_depths=measurements[-8:],
                  thresholds=thresholds())
    print(json.dumps(report,sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
