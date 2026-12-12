"""Order weights, finite bounds and exact low-order regression checks."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, prod

OLD_TABLE = "56bf2304e4ed95e0a381714e18f47e5118b838288b8f27af0cad7b7e1e754a32"


def multiplicity(n,p):
    k = 0
    while n%p == 0:
        k += 1
        n //= p
    return k


def weight(n):
    w = 0
    j = 2
    while j*j <= n:
        while n%j==0:
            n //= j
            w += j-1
        j += 1
    return w+n-1


def top(R):
    empty = [d for d in range(1,16) if not R["orders"](d,12)]
    assert empty == [i for i in range(1,16) if i not in (11,13)]
    C = R["geometry"]()[1]
    assert [max(Counter(x%g for x in C).values()) for g in (1,5,7,35)] == [13,5,3,1]
    # Remaining m>=8 automatically satisfy the bound by gcd(m,35).
    for m in range(8,201):
        g = gcd(m,35)
        mass = F(max(Counter(x%g for x in C).values())*g,13*m)
        assert mass <= F(5,26)
        if m%2 and g>1 and m!=15:
            assert mass <= F(1,13)
    cutoff = F(315,256)
    rough = [0,2,3,4,4,5,6,7]
    sharp = [0,1,2,3,3,3,5,7]
    rows,possible = [],[]
    for mask in range(8):
        M = prod(p for j,p in enumerate((3,5,7)) if mask>>j & 1)
        x = F(M)*F(2)**(rough[mask]-weight(M))
        y = F(M)*F(2)**(sharp[mask]-weight(M))
        rows.append([M,str(x),str(y)])
        assert x<=F(15,4)
        for i in range(4 if mask%2 else 1):
            if y*F(3,4)**i > cutoff:
                q = M*3**i
                v = weight(q)-sharp[mask]
                assert F(q)*F(2)**(-v-1) <= cutoff or q in (105,315)
                possible.append(q)
    assert sorted(possible)==[3,5,15,45,105,315,945,2835]
    assert F(15,4)*F(3,4)**4 < cutoff
    assert F(15,4)*F(5,16) < cutoff and 2**7*F(11,1024)*F(3,4) < cutoff
    assert F(11,1024)<cutoff and 4*2835<cutoff*2**15
    assert F(4,13)+F(5,26)+F(1,3)<1
    assert F(2,3)+F(5,26)<1
    # Ratio d/2^b from the four constructions.
    high = []
    for d,shift,classes in ((315,7,49),(945,9,25),(45,5,193),(2835,11,19)):
        n = d*2**(15-shift)
        assert F(d,2**shift)>cutoff>=F(d,2**(shift+1))
        high.append([n,classes])
    import json
    source = R["HERE"]/"verification.json"
    tab = json.loads(R["authenticated"](source,OLD_TABLE))
    assert sorted(high)==[[row[0],row[6]] for row in tab["orders"] if row[0]>40320]
    for n in range(9,16):
        for row in tab["orders"]:
            if row[3] <= n:
                assert weight(row[0]) <= n+7
    return dict(mass=rows,odd_parts=sorted(possible),top15=high)


# Products M dividing d. An optional p means that p cannot divide d/M.
# The last entry gives the threshold b >= W(d)-shift.
TYPES = [(5040,0,7),(3465,2,5),(6930,2,6),(13860,2,7),(27720,2,7),
         (6160,3,5),(18480,3,7),(1008,5,3),(720,7,3)]


def primes(n):
    sieve = bytearray([1])*(n+1)
    for p in range(2,isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(2,n+1) if sieve[p]]


def recurrence(n,ps):
    v = [1]*(n+1)
    for p in ps:
        w = p-1
        for z in range(w,n+1):
            v[z] += v[z-w]
    return v


def partial(A,n):
    return A[n] if n>=0 else 0


def count(A,n,M,p):
    i = n-weight(M)
    return partial(A,i)-(partial(A,i-(p-1)) if p else 0)


def poor(n,ps):
    # Cumulative count of W(d)<=n with T(d)<P(d)+19.
    short = n+19
    div = [[] for _ in range(short+1)]
    for j in range(1,short+1):
        for k in range(j,short+1,j):
            div[k].append(j)
    large = [p for p in ps if p>=11]
    full = recurrence(n,large)
    cut = [1]*(n+1)
    acc = 0
    for T in range(1,short+1):
        if T-19 in large:
            w = T-20
            for i in range(w,n+1):
                cut[i] += cut[i-w]
        for a in div[T]:
            for b in div[T//a]:
                for c in div[T//(a*b)]:
                    d = T//(a*b*c)
                    i = n-2*(b-1)-4*(c-1)-6*(d-1)
                    for e in ((0,1) if a==1 else (a,)):
                        if i>=e:
                            acc += full[i-e]-(cut[i-e] if T>=30 else 0)
    return acc


def bounds(b):
    n = b+7
    ps = primes(n+1)
    A = recurrence(n,ps)
    U = A[n]
    V = 0
    for M,p,r in TYPES:
        U -= count(A,n,M,p)-count(A,b+r,M,p)
        V += count(A,b+r,M,p)-count(A,b-11,M,p)
    rare = poor(n,ps)
    L = max(0,partial(A,b-11)+V-rare-420)
    assert 0 <= L <= U <= A[n]
    return [b,L,U,A[n],rare]


def brute(b):
    n = b+7
    ps = primes(n+1)
    all_n = weak = cover = upper = 0
    def visit(d,i,w,largest):
        nonlocal all_n,weak,cover,upper
        all_n += 1
        h = d//gcd(d,2)
        T = prod(1+multiplicity(h,p) for p in (2,3,5,7))
        weak += (T<max(largest,11)+19)
        good = [r for M,p,r in TYPES if d%M==0 and (not p or (d//M)%p)]
        assert len(good)<=1
        if good:
            cover += w <= b+good[0]
            upper += w <= b+good[0]
        else:
            cover += w <= b-11
            upper += 1
        for j in range(i,len(ps)):
            p = ps[j]
            if w+p-1>n:
                break
            visit(d*p,j,w+p-1,p)
    visit(1,0,0,1)
    return [b,max(0,cover-weak-420),upper,all_n,weak]
