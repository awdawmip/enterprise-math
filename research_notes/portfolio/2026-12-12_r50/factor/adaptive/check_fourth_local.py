"""Direct integer checks of the local choices; no decision-tree helpers."""
from fractions import Fraction
from itertools import combinations_with_replacement


def val(p,x):
    if x==0:
        return 10**6
    e = 0
    while x%p==0:
        e += 1
        x //= p
    return e


def square(p,x):
    if x==0:
        return True
    e = val(p,x)
    return e%2==0 and pow(x//p**e,(p-1)//2,p)==1


def shifted(v,d,t):
    return d+t*(2*v+t)


def zero_split():
    outcomes = []
    for v,d0 in ((0,-504),(0,529),(1,25),(1,100)):
        assert square(5,d0) and (v*v-d0)%5
        outcomes.append(int(square(5,shifted(v,d0,23))))
    assert outcomes==[1,0,1,0]
    print("two_contacts",outcomes)


def reflected():
    # Higher digits may be arbitrary when a nonzero digit is seen by 3^2.
    count = 0
    units = [t for t in range(27) if t%3]
    for s in (1,2):
        rho = 9*s
        good = []
        for v in range(s,27,3):
            d = -rho*(2*v+rho)
            assert square(3,d) and (v*v-d)%3
            good.append({t for t in units if val(3,shifted(v,d,t))<=2
                         and not square(3,shifted(v,d,t))})
        for length in range(1,5):
            for ts in combinations_with_replacement(units,length):
                assert any(set(ts)<=supports for supports in good)
                count += 1
    print("reflected",count)


def contacts(p):
    count = 0
    for v in range(1,p*p):
        if v%p==0:
            continue
        roots = [p*p*r for r in range(1,p**3)
                 if r%p and square(p,-r*(2*v+p*p*r))]
        for z in range(1,p**3):
            if z%p==0:
                continue
            t = p*p*z
            active = square(p,2*v*z)
            seen = set()
            for rho in roots:
                d = -rho*(2*v+rho)
                assert square(p,d) and (v*v-d)%p
                x = shifted(v,d,t)
                if val(p,x)<=4:
                    seen.add(square(p,x))
                later = -p*p*rho*(2*v+p*p*rho)
                assert square(p,later)
                assert square(p,shifted(v,later,t))==active
            assert seen==({False} if p==3 and active else {False,True})
            count += 1
    print("contact",p,count)


def pair():
    count = 0
    w = 5
    inputs = [((w-r)//2,-r*w) for r in (3**4,3**5)]
    assert [square(3,d) for v,d in inputs]==[True,False]
    for t in range(3**7):
        s = val(3,t)
        if s in (4,5):
            continue
        a,b = (square(3,shifted(v,d,t)) for v,d in inputs)
        if s<4:
            assert a==b
            if s%2:
                assert not a
        else:
            assert a and not b and square(3,shifted(1,9,t))
        count += 1
    print("pair",count)


def ratios():
    count = ties = 0
    for d in range(5,9):
        n = 2**(d-1)-3
        left,right = 5**(n-1),5**n
        samples = {Fraction(left)+Fraction(1,17),Fraction(right)}
        for j in range(n):
            z = 5**j
            while z<=left:
                z *= 3
            while z<=right:
                samples.add(Fraction(z))
                z *= 3
        for c in sorted(samples):
            assert left<c<=right
            a = []
            for j in range(n):
                h = 0
                while 3**(h+1)*5**j<c:
                    h += 1
                a.append(h)
                assert 3**h*5**j<c<3**h*5**(j+1)
                ties += int(c==3**(h+1)*5**j)
            assert all(i>j for i,j in zip(a,a[1:]))
            A = 1+max(a[0],n-1)
            assert c<3**(A+1)
            count += 1
    print("strict",count,"adjacent_ties",ties)


if __name__=="__main__":
    zero_split()
    reflected()
    contacts(3)
    contacts(5)
    pair()
    ratios()
