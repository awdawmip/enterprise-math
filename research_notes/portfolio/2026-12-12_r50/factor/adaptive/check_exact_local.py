"""Independent residue-set, strict-boundary and upper-tree checks.
Only integer arithmetic. Python 3.9+ without -O.
"""
from bisect import bisect_left, bisect_right


def order(p,a):
    if not a:
        return 100
    s = 0
    while a%p==0:
        s += 1
        a //= p
    return s


def pair():
    p = 5
    modulus = p**7
    squares = {i*i%modulus for i in range(modulus)}
    count = split = 0
    for v0 in range(1,p):
        w = 2*v0+p
        z = next(a for a in range(1,2*p,2) if -a*w%p in (1,4))
        cols = [((w-rho)//2,-rho*w) for rho in (z*p**4,z*p**5)]
        assert all(v%p==v0 and (v*v-d)%p for v,d in cols)
        assert [(d%modulus in squares) for v,d in cols]==[True,False]
        for t in range(modulus):
            s = order(p,t)
            if s in (4,5):
                continue
            a,b = ((d+t*(2*v+t))%modulus in squares for v,d in cols)
            if s<4:
                assert a==b
                if s:
                    assert a==(s%2==0 and (2*v0*(t//p**s))%p in (1,4))
                elif (t+2*v0)%p:
                    assert a==(t*(t+2*v0)%p in (1,4))
            else:
                assert a and not b
                assert (p**2+t*(2*v0+t))%modulus in squares
                split += 1
            count += 1
    print("Y_pair",modulus,count,split)


def queries(p):
    modulus = p**5
    squares = {i*i%modulus for i in range(modulus)}
    cut = contact = 0
    for v in range(1,p):
        roots = []
        for rho in range(p*p,modulus,p*p):
            d = -rho*(2*v+rho)
            if order(p,d)==2 and d%modulus in squares:
                roots.append(d)
        for t in range(p,modulus,p):
            s = order(p,t)
            c = t*(2*v+t)
            if s in (1,3):
                d = p**(s+1)-c
                assert order(p,d)==s and d%modulus not in squares
                assert (d+c)%modulus in squares and (v*v-d)%p
                if s==3:
                    for t0 in range(p,p*p,p):
                        assert (d+t0*(2*v+t0))%modulus not in squares
                cut += 1
            if s==2:
                seen = {(d+c)%modulus in squares for d in roots if (d+c)%modulus}
                if p==3 and 2*v*(t//9)%3==1:
                    assert seen=={False}
                else:
                    assert seen=={False,True}
                contact += 1
    print("odd_and_contact",p,cut,contact)


def thresholds():
    # The exact C is represented as half of an integer, including ties.
    powers3 = [3**a for a in range(600)]
    powers5 = [5**b for b in range(600)]
    count = ties = strict = 0
    for d in range(2,10):
        n = 2**(d-1)-d+2
        left,right = powers5[n-1:n+1]
        samples = {2*left+1,2*right,2*powers5[n+2]}
        for b in range(n):
            z = powers5[b]
            start = bisect_right(powers3,left//z)
            end = bisect_right(powers3,right//z)
            for a in range(start,end):
                for shift in (-1,0,1):
                    x = 2*powers3[a]*z+shift
                    if 2*left<x<=2*right:
                        samples.add(x)
        for x in sorted(samples):
            prev = None
            for i in range(n):
                u = powers5[i]
                a = bisect_left(powers3,(x+2*u-1)//(2*u))-1
                assert a>=0 and (prev is None or prev>a)
                prev = a
                base = 2*powers3[a]*u
                assert base<x<=3*base<5*base
                if i==0:
                    A = 1+max(a,n-1)
                    assert 2*powers5[A+1]>x
                ties += x==3*base
                strict += 1
            count += 1
    print("odds",count,"critical",ties,"strict_rows",strict)


def cap(d):
    return 0 if d==1 else 2**(d-1)-d+1


def locate(K,depth,valid,b):
    # b=K means the true upper tail, or no spurious pass if invalid.
    lo = used = 0
    while lo<K and depth-used>=3:
        h = min(K-1,lo+2**(depth-used-2)-2)
        used += 1
        if not (b<=h if valid else b==h):
            lo = h+1
            continue
        # Search lo,...,h,star. A split at h queries the origin.
        hi = h+1
        while lo<hi:
            mid = (lo+hi)//2
            used += 1
            if valid and b<=mid:
                hi = mid
            else:
                lo = mid+1
        if lo>h:
            assert not valid
            return None,used
        assert valid and lo==b
        return lo,used+1
    used += 1  # origin
    if lo==K:
        return ("near" if valid else None),used
    assert lo+1==K
    if not valid:
        return None,used
    assert b>=lo
    return (lo if b==lo else "near"),used+1


def upper():
    trials = 0
    for K in range(301):
        d = 1
        while cap(d)<K:
            d += 1
        worst = 0
        for valid in (False,True):
            for b in range(K+1):
                decision,used = locate(K,d,valid,b)
                expected = (b if b<K else "near") if valid else None
                assert decision==expected and used<=d
                worst = max(worst,used)
                trials += 1
        assert worst==d
    print("upper_K",0,300,"cases",trials)


if __name__=="__main__":
    pair()
    queries(3)
    queries(5)
    thresholds()
    upper()
