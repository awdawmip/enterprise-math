"""Exact reconstruction, local branches and elliptic exceptions. Python 3.10+."""
from collections import defaultdict
from fractions import Fraction as Q
from math import gcd, isqrt
import json


def cell(a, b):
    n = a*a + b*b
    c = n - a*b
    return n, c, n*c


def decode(n, c):
    """Positive non-diagonal primitive cell, canonical order a>b."""
    u2, v2 = 3*n-2*c, 2*c-n
    if not (c > 0 and n > c and v2 > 0 and gcd(n, c) == 1):
        return None
    u, v = isqrt(u2), isqrt(v2)
    if u*u != u2 or v*v != v2:
        return None
    a, b = (u+v)//2, (u-v)//2
    assert a > b > 0 and gcd(a, b) == 1 and cell(a, b)[:2] == (n, c)
    return a, b


def centred(z, h):
    return (z+h//2) % h - h//2


def branch(n, c, r):
    h = n*c
    assert (r*r+1) % n == 0 and (r*r+r+1) % c == 0
    return centred((n-c)*(r-pow(r, -1, h)), h)


def phase(a, b, h):
    return (-a*pow(b, -1, h)) % h


def test_root(h, r):
    """True exactly for the original positive, primitive, non-diagonal pointed phase."""
    r %= h
    n, c = gcd(r*r+1, h), gcd(r*r+r+1, h)
    if n*c != h or decode(n, c) is None:
        return False
    delta2 = n*n-4*(n-c)**2
    return branch(n, c, r)**2 == delta2


def roots_sieve(limit):
    """Multiplicative root counts for all fused moduli, via a least-factor sieve."""
    spf = list(range(limit+1))
    for i in range(2, isqrt(limit)+1):
        if spf[i] == i:
            for j in range(i*i, limit+1, i):
                if spf[j] == j:
                    spf[j] = i
    rows = [[0]*(limit+1) for _ in range(3)]
    for r in rows:
        r[1] = 1
    for n in range(2, limit+1):
        p = spf[n]
        k = n//p
        while k % p == 0:
            k //= p
        g = int(n == 2*k) if p == 2 else 2*int(p % 4 == 1)
        e = int(n == 3*k) if p == 3 else 2*int(p % 3 == 1)
        for r, f in zip(rows, (g, e, g+e)):
            r[n] = r[k]*f
    return rows


def direct_small(limit):
    gaussian, eisenstein, fused = roots_sieve(limit)
    pairs = defaultdict(list)
    for a in range(2, isqrt(isqrt(2*limit))+1):
        for b in range(1, a):
            n, c, h = cell(a, b)
            if gcd(a,b) == 1 and h <= limit:
                pairs[h].extend([phase(a,b,h), phase(b,a,h)])
    press = []
    cells = branches = all_roots = 0
    for h in range(1, limit+1):
        ordered = defaultdict(list)
        all_h, real = [], []
        ng = ne = 0
        for r in range(h):
            f = r*r+1
            g = f+r
            ng += f % h == 0
            ne += g % h == 0
            if f*g % h:
                continue
            n, c = gcd(f,h), gcd(g,h)
            assert n*c == h
            assert gcd(-r-pow(r,-1,h), h) == n
            assert gcd(-r-pow(r,-1,h)-1, h) == c
            all_h.append(r)
            ordered[n,c].append(r)
            if test_root(h,r):
                real.append(r)
        assert (ng, ne, len(all_h)) == (gaussian[h], eisenstein[h], fused[h])
        assert sorted(pairs[h]) == real
        all_roots += len(all_h)
        for (n,c), R in ordered.items():
            assert len(R) == gaussian[n]*eisenstein[c]
            if (ab := decode(n,c)) is None:
                continue
            a,b = ab
            delta = a*a-b*b
            assert gcd(delta,h) == gcd(6,h)
            lifts = {r: branch(n,c,r) for r in R}
            assert len(set(lifts.values())) == len(R)
            assert sorted(lifts.values()) == sorted(centred(z,h) for z in range(h)
                                                    if (z*z-delta**2) % h == 0)
            genuine = sorted([phase(a,b,h),phase(b,a,h)])
            assert sorted(r for r in R if abs(lifts[r]) == delta) == genuine
            smaller = sorted(r for r in R if abs(lifts[r]) < delta)
            gap = delta**2-h
            assert (len(smaller) == 2) == (gap > 0 and isqrt(gap)**2 == gap)
            assert len(smaller) in (0,2)
            if h in (91, 221) or smaller:
                press.append(dict(a=a,b=b,n=n,c=c,H=h,all=all_h,oriented=R,
                                  pointed=genuine,delta=delta,centred=lifts,shorter=smaller))
            cells += 1
            branches += len(R)
    return dict(H_max=limit, residues=limit*(limit+1)//2, full_roots=all_roots,
                recovered_pairs=cells, oriented_after_cell_filter=branches, examples=press)


def point_add(P, R):
    if P is None:
        return R
    if R is None:
        return P
    x,y = P
    u,v = R
    if x == u:
        if y == -v:
            return None
        f = (3*x*x-8*x+1)/(2*y)
    else:
        f = (v-y)/(u-x)
    z = f*f+4-x-u
    w = -y+f*(x-z)
    assert w*w == z*(z*z-4*z+1)
    return z,w


def first_exceptions(count):
    G, T = (Q(4),Q(2)), (Q(0),Q(0))
    U = None
    rows = []
    pairs = set()
    largest = 0
    for i in range(1,count+1):
        U = point_add(U,G)
        x,y = U
        assert x > 1 and point_add(U,T)[0] == 1/x
        a,b = x.numerator, x.denominator
        n,c,h = cell(a,b)
        delta = a*a-b*b
        lo = abs(y)*b*b
        assert lo.denominator == 1
        lo = int(lo)
        assert lo*lo == delta**2-h and h > largest
        assert isqrt(a)**2 == a and isqrt(b)**2 == b
        x2 = point_add(U,U)[0]
        assert x2.numerator == delta**2 and x2.denominator == 4*lo**2
        largest = h
        pairs.add((a,b))
        rows.append(dict(i=i, a=a if i<=6 else None, b=b if i<=6 else None,
                         H=h if i<=6 else None, true_magnitude=delta if i<=6 else None,
                         smaller_magnitude=lo if i<=6 else None, H_bits=h.bit_length()))
    return pairs, rows


def exhaustive_exception(bound):
    # The parity and square restriction follows from the curve proof.
    ans = []
    cap = isqrt(bound)
    for u in range(2,cap+1):
        a = u*u
        for v in range(1,u):
            if gcd(u,v) > 1:
                continue
            b = v*v
            d = a*a-4*a*b+b*b
            if d > 0 and isqrt(d)**2 == d:
                ans.append((a,b))
    return ans


def log_bounds(u):
    """For rational 1<=u<=2 by the atanh expansion."""
    assert 1 <= u <= 2
    v = (u-1)/(u+1)
    n = 20
    t = 2*sum(v**(2*j+1)/(2*j+1) for j in range(n))
    return t, t+2*v**(2*n+1)/((2*n+1)*(1-v*v))


def scaled_bounds(lo,hi,scale=10**9):
    return [int(lo*scale), -((-hi*scale)//1), scale]


def height_bounds(k):
    a,b = 4,1
    for _ in range(k):
        a,b = (a*a-b*b)**2,4*a*b*(a*a-4*a*b+b*b)
        assert a > b > 0
    nu = a.bit_length()-1
    mantissa = a >> (nu-64)
    ll,lh = log_bounds(Q(2))
    lo = (nu*ll+log_bounds(Q(mantissa,2**64))[0]-Q(1,12))/4**k
    hi = (nu*lh+log_bounds(Q(mantissa+1,2**64))[1])/4**k
    # B(X) ~ (1/(2 sqrt(height))) sqrt(log X).
    scale = 10**9
    cl = isqrt(int(scale**2 / (4*hi)))
    ch = isqrt(int(scale**2 / (4*lo)))+1
    return dict(doublings=k, top_bits=nu+1,
                height_scaled=scaled_bounds(lo,hi), coefficient_scaled=[cl,ch,scale])


def full_counts(limit):
    g,e,r = roots_sieve(limit)
    out = []
    for X in (100, 1000, 10000, 100000, limit):
        cells = oriented = all_in_cells = doubled = 0
        for a in range(2,isqrt(isqrt(2*X))+1):
            for b in range(1,a):
                n,c,h = cell(a,b)
                if h > X or gcd(a,b) != 1:
                    continue
                cells += 1
                oriented += g[n]*e[c]
                all_in_cells += r[h]
                doubled += g[n]*e[c] == 2
        out.append(dict(X=X, full=sum(r[:X+1]), true_ordered=2*cells, cell_pairs=cells,
                        oriented_sum=oriented, full_sum_per_cell=all_in_cells, two_only=doubled))
    return out



def collision():
    # h >= a^4/2 for a>b>0 gives a rigorous finite range.
    cap = 2950935
    pairs = defaultdict(list)
    for a in range(2,isqrt(isqrt(2*cap))+1):
        for b in range(1,a):
            n,c,h = cell(a,b)
            if h <= cap and gcd(a,b) == 1:
                phases = [phase(a,b,h),phase(b,a,h)]
                assert all(test_root(h,r) for r in phases)
                pairs[h].append(dict(a=a,b=b,n=n,c=c,phases=phases))
    assert [h for h, cells in pairs.items() if len(cells)>1] == [cap]
    assert len(pairs[cap]) == 2
    return dict(H=cap, primitive_pairs=sum(map(len,pairs.values())), witnesses=pairs[cap])


def local_counts():
    rows = []
    for p in range(5,84,2):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        g=e=0
        for a in range(p):
            for b in range(p):
                if a==b==0:
                    continue
                n,c,h = cell(a,b)
                assert not (n%p==0 and c%p==0)
                g += n%p==0
                e += c%p==0
        assert g == 2*(p-1)*(p%4==1)
        assert e == 2*(p-1)*(p%3==1)
        rows.append(dict(prime=p, nonzero=p*p-1, gaussian=g, eisenstein=e))
    return rows


def main():
    pairs,rows = first_exceptions(20)
    B = 10**6
    direct = exhaustive_exception(B)
    assert direct == sorted(x for x in pairs if x[0] <= B)
    sample = direct_small(2048)
    assert [p["H"] for p in sample["examples"]] == [91,221]
    print(json.dumps(dict(small=sample, multiples=rows, a_max=B,
                          square_scan=direct, height=height_bounds(9),
                          populations=full_counts(300000), modulus_collision=collision(),
                          local=local_counts()),indent=2))


if __name__ == "__main__":
    main()
