"""Exact checks on classical HXPI coordinates. No third-party dependencies."""
from collections import Counter
from itertools import combinations, product
from math import gcd
from random import Random


def height(z):
    q, r = z
    return max(abs(2*q+r), abs(q+2*r), abs(q-r))


def norm(z):
    q, r = z
    return q*q+q*r+r*r


def rotate(z):
    q, r = z
    return -r, q+r


def mirror(z):
    q, r = z
    return q+r, -r


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def sub(x, y):
    return x[0]-y[0], x[1]-y[1]


def read(z, m):
    return (z[0]+m*z[1]) % (m*m-m+1)


def sites(s):
    # Rows in r; derive all integer q intervals directly from the three normals.
    for r in range(-2*s//3-1, 2*s//3+2):
        lo = max(-((s+r)//2), -s-2*r, r-s)
        hi = min((s-r)//2, s-2*r, r+s)
        for q in range(lo, hi+1):
            yield q, r


def canonical(y, m):
    k = m*m-m+1
    p = ((m-1)*y[0]-y[1])//k
    q = (y[0]+m*y[1])//k
    out = []
    for i, j in product((p, p+1), (q, q+1)):
        z = sub(y, (m*i+j, -i+(m-1)*j))
        if height(z) <= m-1:
            out.append(z)
    assert len(out) == 1
    return out[0]


def zero_count(a):
    num = 189*a**4 + 126*a**3 + 63*a**2 + 6*a + 4
    assert num % 4 == 0
    return num//4


def carrying(a):
    m = 3*a+1
    k = m*m-m+1
    H = list(sites(3*a))
    reps = {read(z,m):z for z in H}
    assert len(H) == len(reps) == k
    J = [read(mirror(reps[x]),m) for x in range(k)]
    assert all(J[J[x]] == x for x in range(k))
    carry_counts = Counter()
    defects = Counter()
    for x in range(k):
        z = reps[x]
        for y in range(k):
            w = reps[y]
            e = (x+y)%k
            delta = sub(add(z,w), reps[e])
            defect = (J[x]+J[y]-J[e]) % k
            assert defect == read(mirror(delta),m)
            carry_counts[delta] += 1
            defects[defect] += 1
    cnt = zero_count(a)
    assert (k*k-cnt)%6 == 0
    one = (k*k-cnt)//6
    marks = {(0,0):cnt}
    v = (m,-1)
    for i in range(6):
        marks[v] = one
        v = rotate(v)
    assert carry_counts == marks
    assert defects == {read(mirror(v),m):count for v,count in marks.items()}
    assert sorted([x for x in defects if x]) == sorted((2*m-1)*pow(m,i,k)%k for i in range(6))
    return k*k


def affine(a):
    m = 3*a+1
    k = m*m-m+1
    H = list(sites(m-1))
    J = {read(z,m):read(mirror(z),m) for z in H}
    best = set()
    lin_max = 0
    for b in range(k):
        agreement = Counter((y-b*x)%k for x,y in J.items())
        assert max(agreement.values()) <= m
        best.update((b,c) for c,n in agreement.items() if n == m)
        lin_max = max(lin_max,agreement[0])
    expected = set()
    for i in range(3):
        mult = pow(m,-2*i,k)
        for r in range(-a,a+1,2):
            expected.add((mult,(1-2*m)*r*pow(m,-i,k)%k))
    assert best == expected and len(best) == m+2
    assert lin_max == 2*((m-1)//2)+1
    return k*k


def direct_zero(a):
    H = set(sites(3*a))
    return sum(add(z,w) in H for z,w in product(H, repeat=2))


def independent_numerics():
    first = [direct_zero(a) for a in range(5)]
    assert first == [1,97,1075,4825,14371]
    # Check polynomial identification by exact finite differences.
    table = [first]
    while len(table[-1])>1:
        table.append([y-x for x,y in zip(table[-1],table[-1][1:])])
    assert [row[0] for row in table] == [1,96,882,1890,1134]
    # Double area is affine in any one vertex. All twenty vertex triples.
    corners = [(2,-1),(1,1),(-1,2),(-2,1),(-1,-1),(1,-2)]
    areas = Counter()
    for x,y,z in combinations(corners,3):
        p,q = sub(y,x),sub(z,x)
        areas[abs(p[0]*q[1]-p[1]*q[0])] += 1
    assert areas == {3:6,6:12,9:2}
    return first


def multi():
    seeds=[]
    for a in range(10):
        H=list(sites(3*a))
        sums=Counter(add(z,w) for z,w in product(H,repeat=2))
        n=sum(v*v for v in sums.values())
        value=333*a**6+333*a**5+223*a**4+71*a**3+29*a**2+7*a+1
        assert value == n
        seeds.append(n)
    assert seeds[:7] == [1,997,36235,343939,1767085,6392761,18431287]
    for a in [*range(1,65), (4**64-1)//3]:
        s,m=3*a,3*a+1
        k=m*m-m+1
        pair=((s//2,0),(s//2,0)) if s%2==0 else (((s-1)//2,1),((s+1)//2,-1))
        assert all(height(y)<=s for y in pair) and add(*pair)==(s,0)
        total=(m*s,0)
        rep=canonical(total,m)
        delta=sub(total,rep)
        assert 2*m*s<2*k<=(2*m+1)*s
        assert rep==(-1,0) and delta==(k,0) and read(mirror(delta),m)==0
    return len(seeds)


def large():
    rng = Random(39016)
    count = 0
    for t in [1,2,3,4,8,16,48,128,512]:
        m = 4**t
        k = m*m-m+1
        assert gcd(2*m-1,k) == 1 and pow(m,3,k) == k-1
        for _ in range(40):
            x, y = [rng.randrange(-k*k,k*k) for _ in range(2)]
            z,w,r = (canonical((v,0),m) for v in (x,y,x+y))
            delta = sub(add(z,w),r)
            assert delta == (0,0) or norm(delta)==k
            defect = (read(mirror(z),m) + read(mirror(w),m) - read(mirror(r),m)) % k
            assert defect == read(mirror(delta),m)
            assert ((read(mirror(delta),m)==0) == (delta==(0,0)))
            count += 1
    return count


if __name__ == '__main__':
    first=independent_numerics()
    carr=sum(carrying(a) for a in range(1,9))
    aff=sum(affine(a) for a in range(1,12))
    big=large()
    ternary=multi()
    s=3
    m=s+1
    k=m*m-m+1
    t=canonical((1,0),m)
    u=canonical((1+1,0),m)
    assert (t,u)==((1,0),(-2,1))
    assert (2*read(mirror(t),m)-read(mirror(u),m))%k == 7
    print(f'PASS seed_counts={first} carry_ordered_pairs={carr} all_affine_maps={aff} '
          f'large_exact_samples={big} largest_t=512 m4_witness=(1,1,7) '
          f'ternary_scales={ternary} first_hidden_arity_examples=65')
