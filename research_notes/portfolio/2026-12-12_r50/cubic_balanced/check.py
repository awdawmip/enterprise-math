"""Exact finite checks of exponent ranges, dyadic factors, and the projection identity."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from math import isqrt
import hashlib
import importlib.util
import json


def need(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


path = Path(__file__).resolve().parent.parent / "cubic_prime" / "check.py"
sha = hashlib.sha256(path.read_bytes()).hexdigest()
need(sha == "5e864a0de8633f621cb0fb3070724efcf0ee523d1747aa8c7b60c98284c6abaa", "source hash")
spec = importlib.util.spec_from_file_location("cubic", path)
ring = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ring)
theta = F(1,100000)
gap = F(1,10000)


def vertices(planes):
    # Each inequality is u*p + v*q <= w.
    points = set()
    for (a,b,c), (d,e,f) in combinations(planes,2):
        den = a*e-b*d
        if den:
            p,q = F(c*e-f*b,den),F(a*f-d*c,den)
            if all(x*p+y*q <= z for x,y,z in planes):
                points.add((p,q))
    need(points, planes)
    return sorted(points)


def ranges():
    base = [(-1,0,0),(0,-1,0),(1,0,F(9,10)),(1,2,F(101,100)),(-1,-2,-theta)]
    band = [(-1,1,gap),(1,-1,gap)]
    extra = {"p": [(-1,1,-gap)], "q": [(1,-1,-gap)],
             "ordinary": band+[(1,2,F(995,1000))],
             "mixed": band+[(-1,-2,F(-995,1000))]}
    answer = {}
    for name, more in extra.items():
        vals, radius = [], []
        for (p,q), z in product(vertices(base+more), (1-4*theta, F(1))):
            t = p+2*q
            common = (2*p+q)/3-z
            if name == "p":
                row = (common, (q-p)/3, (p+q-z)/3)
            elif name == "q":
                row = (common, 2*(p-q)/3, (2*p-z)/3)
            elif name == "ordinary":
                row = (-t/3, 2*(p+q)-z-t/3)
            else:
                radius.append(max(abs(p/z-F(1,3)),abs(q/z-F(1,3))))
                row = (z/4-t/3,)
            vals.append(row)
        gains = [-max(c) for c in zip(*vals)]
        need(min(gains)>0, (name,gains))
        answer[name] = dict(corners=len(vals), margins=list(map(str,gains)))
        if radius:
            need(max(radius)<F(1,200), "mixed range")
            answer[name]["radius"] = str(max(radius))
    margin = min(2*(p+z)/3-max(p,z)-F(1,100)
                 for p,z in product((F(9,10), 1+theta), (1-4*theta, F(1))))
    need(margin > 0, "linear term")
    answer["prefix_linear_term_margin"] = str(margin)
    return answer


def scales():
    # Base-two exponents, with the short support B = 2^60. The identities are
    # homogeneous. Sizes are chosen to sample both orders of P and Z.
    count = transposed = before = after = 0
    for c, e, f, v, k, q, j in product((2,5,9), range(4), range(4), range(13),
                                        range(-5,6),range(3),range(2)):
        for m in range(f+1):
            b = 60
            a = b+c
            y = b-e
            z = y-f-v
            J = k+2*y-a+m-2*f
            p = J-2*q-j
            if min(z,p)<0:
                continue
            count += 1
            transposed += int(z >= p)
            x = max(1+max(p,z), c+min(p,z))
            ell = max(0,c-abs(p-z))
            tilt = min(c,max(0,v-e))
            need(x<=1+a+max(0,k), "epsilon scale")
            need(x<=1+max(p,z)+ell, "prefix scale")
            need(ell<=max(0,k)+tilt, "prefix charge")
            before += int(ell == tilt and ell > 0 and tilt < c)
            after += int(ell == tilt == c)
            # Eq. (13), with all exponents multiplied by 3.
            raw = 3*(a+f-m-y)+J+3*z
            main = 2*(a+y)+k-2*f-2*m-3*v
            need(raw==main, "small conductor factor")
            # Recovering the q, j multiplicities and increasing p to J-2q.
            large = 3*(a+f-m-y)+J-p-2*q+3*q+2*(p+z)
            end = 2*(a+y)+2*k+y-a-3*f-m-2*v-q-j
            need(large==end, "large conductor factor")
    need(0<transposed<count and min(before,after)>0, "both directions and saturation")
    return dict(cases=count, longer_Z=transposed, longer_P=count-transposed,
                tight_below_cap=before, tight_at_cap=after)


def sums():
    cells = 0
    for c,e in product(range(41),range(41)):
        # Six times the exponents, including the number of labels per dyad.
        a = [-2*v+4*min(c,max(0,v-e)) for v in range(101)]
        b = [-3*v+4*min(c,v) for v in range(101)]
        need(max(a)==max(0,2*c-2*e), "first mass")
        need(max(b)==c, "second mass")
        need(all(t-s in (-2,2) for s,t in zip(a,a[1:])), "first slopes")
        need(all(t-s in (-3,1) for s,t in zip(b,b[1:])), "second slopes")
        cells += len(a)
    return dict(dyadic_cells=cells, first_slopes=["-1/3","1/3"], second_slopes=["-1/2","1/6"])


def squarefree(n):
    primes = []
    out = {}
    bound = isqrt((4*n)//3)
    candidates = [(a,b) for a in range(-bound,bound+1) if a%3==1
                  for b in range(-bound,bound+1) if not b%3 and ring.norm((a,b))<=n]
    for z in sorted(candidates,key=lambda x:(ring.norm(x),x)):
        factors = tuple(p for p in primes if ring.congruent(z,(0,0),p))
        if not factors and z!=(1,0):
            primes.append(z)
            factors = (z,)
        if ring.many(factors)==z:
            out[z] = factors
    return out


def projections():
    # Small two-column submatrices with an exact largest eigenvector in Z[omega].
    zero = (0,0)
    plus,times,bar,norm = ring.plus,ring.times,ring.bar,ring.norm
    labels = squarefree(384)
    @lru_cache(None)
    def chi(a,b):
        t = 0
        for p in labels[b]:
            x = ring.local(p,a)
            if x is None:
                return zero
            t += x
        return ring.UNITS[t%3]
    def dot(x,y):
        v = zero
        for a,b in zip(x,y):
            v=plus(v,times(a,bar(b)))
        return v
    def energy(x):
        return sum(norm(z) for z in x)
    cases = checked = entries = 0
    for B in (16,24,32,48):
        X = 4*B
        rows = [a for a in labels if norm(a)<=X]
        cols = [b for b in labels if B<=norm(b)<=2*B]
        table = {b: [chi(a,b) for a in rows] for b in cols}
        for b,c in combinations(cols,2):
            u,v = table[b],table[c]
            d,f,h = energy(u),energy(v),dot(v,u)
            disc = (d-f)**2+4*norm(h)
            t = isqrt(disc)
            if not norm(h) or t*t!=disc:
                continue
            need((d+f+t)%2==0, "integral eigenvalue")
            m = (d+f+t)//2
            x,y = h,(m-d,0)
            out = [plus(times(x,z),times(y,w)) for z,w in zip(u,v)]
            need(dot(out,u)==times(x,(m,0)) and dot(out,v)==times(y,(m,0)), "eigenvector")
            need(energy(out)==m*(norm(x)+norm(y)), "Rayleigh")
            cases += 1
            for e in set(labels[b]) ^ set(labels[c]):
                col,raw,w = (b,u,x) if e in labels[b] else (c,v,y)
                short = ring.many(p for p in labels[col] if p!=e)
                restricted = [times(w,z) for z in raw]
                recovered = [times(w,times(chi(a,e),chi(a,short))) for a in rows]
                need(restricted==recovered, "column restriction")
                need(dot(restricted,out)==(m*norm(w),0), "mass identity")
                need(m*norm(w)**2 <= energy(restricted)*(norm(x)+norm(y)), "Cauchy")
                checked += 1
                entries += len(rows)
    need(cases>0 and checked>0, "nonempty")
    return dict(two_column_matrices=cases, nontrivial_restrictions=checked, restricted_entries=entries)


if __name__=="__main__":
    print(json.dumps(dict(source_sha256=sha, exponent_ranges=ranges(), scales=scales(),
                          divisor_sums=sums(), projections=projections()), indent=2, sort_keys=True))
