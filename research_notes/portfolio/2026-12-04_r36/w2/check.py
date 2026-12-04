"""Certificates for the R=64, W=30 full rational divisor chart."""
from array import array
from functools import cache
from math import gcd, isqrt, lcm

P = 1000003
DS = tuple(d for d in range(1, 65) if d != 30)
WHEEL = {2: 1, 3: 1, 5: 1, 6: -1, 10: -1, 15: -1, 30: 1}
PERIOD = lcm(30, *DS)


@cache
def source(n):
    return tuple(int(n % d == 0 and gcd(n, 30) != 1) for d in DS)


def det(matrix, p=P):
    rows = [list(row) for row in matrix]
    assert len(rows) == len(rows[0])
    result = 1
    for j, row in enumerate(rows):
        h = next((i for i in range(j, len(rows)) if rows[i][j] % p), None)
        if h is None:
            return 0
        if h != j:
            rows[j], rows[h] = rows[h], rows[j]
            row = rows[j]
            result = -result
        result = result * row[j] % p
        inv = pow(row[j], -1, p)
        for i in range(j+1, len(rows)):
            delta = rows[i][j] * inv % p
            rows[i][j:] = [(a-delta*b) % p for a,b in zip(rows[i][j:], row[j:])]
    return result


def stencil(k, residue, p=P):
    terms = [(k, 2, residue), (2*k, -3, residue), (4*k, 1, residue)]
    for j in (-1, 1):
        terms += [(4*k+2*j, 1, 2*residue+j), (2*k+j, -3, 2*residue+j)]
    for j in (-3,-1,1,3):
        terms.append((4*k+j, 4-abs(j), 4*residue+j))
    weights = [(source(n), a*pow(b, -1, p)) for n,a,b in terms]
    return [sum(f[i]*w for f,w in weights) % p for i in range(len(DS))]


def bridge_starts(N):
    a = 65
    while a < N-1:
        h = 2*a - (len(DS)-1)
        yield a, h
        a = h+1


def column_expansions():
    result = []
    for d in DS:
        terms = {}
        for w, sign in WHEEL.items():
            t = lcm(w,d)
            terms[t] = terms.get(t,0) + sign
        result.append([(t,s) for t,s in terms.items() if s])
    return result


def harmonic_data(end):
    assert end < P
    inv = array('I', [0]) * (end+1)
    harm = array('I', [0]) * (end+1)
    inv[1] = 1
    for i in range(1,end+1):
        if i > 1:
            inv[i] = -(P//i)*inv[P%i] % P
        harm[i] = (harm[i-1]+inv[i]) % P
    return inv,harm


def raw_row(k, expansions, inv, harm):
    vals = {}
    for group in expansions:
        for t,_ in group:
            if t in vals:
                continue
            a,b,c = k//t, 2*k//t, 4*k//t
            vals[t] = (3*b-2*a-c + k*inv[t]*(-2*(harm[b]-harm[a])+4*(harm[c]-harm[b]))) % P
    return [sum(s*vals[t] for t,s in group) % P for group in expansions]


def verify():
    assert all(P % m for m in range(2,isqrt(P)+1))
    periods = {lcm(30,d) for d in DS}
    orders = {e for t in periods for e in range(1,t+1) if t%e == 0}
    root_count = sum(gcd(i,e)==1 for e in orders for i in range(1,e+1))
    N = 7*root_count+2
    assert (len(orders),root_count,N) == (190,18480,129362)
    starts = list(bridge_starts(N))
    inv,harm = harmonic_data(4*(starts[-1][1]+62))
    expansions = column_expansions()
    residues = []
    for a,h in starts:
        assert h+62 == 2*a
        matrix = [raw_row(k, expansions, inv, harm) for k in range(h,h+63)]
        value = det(matrix)
        assert value
        residues.append(value)
    k = 101
    direct = [sum((2*n-2*k if n<=2*k else 4*k-n)*inv[n]*source(n)[j]
                  for n in range(k+1,4*k))%P for j in range(len(DS))]
    assert raw_row(k, expansions, inv, harm) == direct
    u,v,w = [raw_row(t, expansions, inv, harm) for t in (k-1,k,k+1)]
    assert [(x-2*y+z)%P for x,y,z in zip(u,v,w)] == stencil(k,k)
    print('shared witnesses (first/last)',starts[0],starts[-1])
    print('full-window minor residues',residues)
    verify_lifts(expansions)


def verify_lifts(expansions):
    p, b, order = 997, 10, 480720240
    assert all(p%m for m in range(2,isqrt(p)+1))
    assert pow(p,order,PERIOD) == 1
    B = b*p
    slope = [sum((-2 if m<=2*b else 4)*pow(m,-1,p)*source(m)[j]
                 for m in range(b+1,4*b+1))%p for j in range(len(DS))]
    intercept = [sum(s*(3*(2*B//t)-2*(B//t)-4*B//t) for t,s in group)%p
                 for group in expansions]
    H = [None]+[stencil(B+i, i, p) for i in range(1,249)]
    # An independent evaluation of the original 250 hats over Z/(p^2).
    # Common scaling p keeps denominators integral; it also retains one spare digit.
    q = p*p
    end = 4*(B+249)
    assert end < q
    norm_harm = [0]*(end+1)
    for i in range(1,end+1):
        v = pow(i//p,-1,q) if i%p == 0 else p*pow(i,-1,q)
        norm_harm[i] = (norm_harm[i-1]+v)%q
    divisors = {t for group in expansions for t,_ in group}
    hats = []
    for k in range(B,B+250):
        vals = {}
        for t in divisors:
            a,h,c = k//t,2*k//t,4*k//t
            vals[t] = (p*(3*h-2*a-c) + k*pow(t,-1,q)*
                       (4*(norm_harm[c]-norm_harm[h])-2*(norm_harm[h]-norm_harm[a])))%q
        hats.append([sum(s*vals[t] for t,s in group)%q for group in expansions])

    def unscale(v):
        assert v%p == 0
        return (v%q)//p

    residues = []
    for r in range(188):
        if r:
            intercept = [(v-r*w)%p for v,w in zip(intercept,H[r])]
        raw_slope = [(y-x)%q for x,y in zip(hats[r],hats[r+1])]
        assert [v%p for v in raw_slope] == slope
        assert [(unscale(v-r*w)-b*h)%p for v,w,h in zip(hats[r],raw_slope,slope)] == intercept
        matrix = [intercept,slope]+H[r+1:r+62]
        residues.append(det(matrix,p))
    for i in range(1,249):
        assert [unscale(a-2*b+c) for a,b,c in zip(hats[i-1],hats[i],hats[i+1])] == H[i]
    assert all(residues) and (residues[0],residues[31],residues[-1]) == (684,5,708)
    print('188 minimal lift prefixes; base X=9970..10157; residues 684, 5 (X=10001), 708.')


if __name__ == '__main__':
    verify()
