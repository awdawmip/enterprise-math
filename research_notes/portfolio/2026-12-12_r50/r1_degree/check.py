"""R284 rational budget and algebraic-degree companion checks."""
from fractions import Fraction as F
from hashlib import sha256
import json
from math import comb, factorial, lcm
from pathlib import Path
import runpy
import sys

if not __debug__:
    raise RuntimeError("run without -O")
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import jets
import shape
import small
import tail


def digest(x):
    return sha256(json.dumps(x,separators=(",",":")).encode()).hexdigest()


def catalan(a):
    return comb(2*a,a)//(a+1)


def place(v,p):
    if not v:
        return 10**9
    a,b = v.as_integer_ratio()
    h = 0
    while a%p == 0:
        h += 1
        a //= p
    while b%p == 0:
        h -= 1
        b //= p
    return h


def direct_tests(tab):
    old = HERE.parent/"r1"/"arithmetic.py"
    if sha256(old.read_bytes()).hexdigest() != "1c6ac9ae7b8e265d3e72a1d108b9272717230477dfa3d10840933238e1cee947":
        raise ValueError("different arithmetic source")
    original = runpy.run_path(str(old))["original"]
    n0 = n1 = n2 = n3 = n4 = 0
    for d in range(1,18):
        series = []
        for j,row in enumerate(tab):
            p = 0
            for x in row:
                p = p*d+x
            c,r = divmod(p*4**j,jets.G)
            assert r == 0
            series.append(c)
        factors = [4*d,4*d+2,2*d+1]
        factors += [k*(d+i+3) for k in (4,2) for i in range(d)]
        for a in factors*2:
            series = [series[0]]+[x+a*y for x,y in zip(series[1:],series)]
        assert not any(series[4*d+10:])
        for q in (F(1,3),F(64),F(5*d*d+1,7),F(19*d*d,13)):
            t = 1/(4*q)
            f = sum(c*t**i for i,c in enumerate(series))
            for a in factors:
                f /= (1+a*t)**2
            assert f*q**3 == original(q,d)[-1]
            n0 += 1

    for a in range(1,129):
        for j in range(1,130):
            if j <= a:
                c = F(j*comb(2*a,a+j),a)
                assert c == comb(2*a-1,a+j-1)-comb(2*a-1,a+j)
                n1 += 1
            else:
                c = F(j,a*(j-a)*comb(a+j,2*a))
                b = F(catalan(a)*j*factorial(a-1)*factorial(j-a-1)*factorial(a+1),
                      factorial(a+j))
                assert c == b and lcm(*range(1,a+j+1))%c.denominator == 0
                n2 += 1
    for d in range(3,129):
        for r in range(1,d//3+1):
            a,b,j = d+1-r,d+1-2*r,d+1
            cat = catalan(a)*catalan(b)
            ep = F((2*d+3)*catalan(b-1), 2*a*(2*a-1)*comb(a+j,2*a))
            raw = F(cat*factorial(a-1)*factorial(r-1)*factorial(a+1)*r*(2*d+3)*(b+1),
                    factorial(a+j)*2*(2*a-1)*(4*b-2))
            assert raw == ep and lcm(*range(1,2*d+3))%ep.denominator == 0
            n3 += 1
            if d > 20:
                continue
            old_values = original(-r,d)
            for prime in (2,3,5,7,11,17,23,37,53,101):
                g = 0
                while prime**(g+1) <= 2*d+2:
                    g += 1
                w = place(comb(2*(a+b),a+b+d+2),prime)
                v = g+w+1
                new_values = original(-r+prime**v,d)
                for i,(u,y) in enumerate(zip(old_values,new_values)):
                    delta = (u-y)*cat**(1+(i==4))
                    assert place(delta,prime) >= v-g
                n4 += 1
    return dict(packed=n0,integer_ballot=n1,crossing=n2,endpoint=n3,perturbations=n4)


def main():
    tab = jets.interpolate()
    co = shape.root(tab)
    ver = shape.verify(tab,jets.G,co)
    def estimate(d):
        a,b = shape.point(co,d,small.scale(d))
        return a//b
    signs = small.signs()
    ends, fallback = small.brackets(estimate)
    return dict(jets_sha256=digest(tab),coefficients=co,shape=ver,
                initial=dict(signs=signs,count=len(ends),fallback=fallback,sha256=digest(ends),
                             first=ends[0],last=ends[-1]),
                middle=shape.grid(co,small.scale),tail=tail.envelope(),
                direct=direct_tests(tab))


if __name__ == "__main__":
    print(json.dumps(main(),separators=(",",":"),sort_keys=True,indent=2))
