"""Two sorts of leaves on a short cycle, followed by one global reversal."""
from collections import Counter
from math import comb, gcd, factorial
from functools import lru_cache
import json

BOUND = 10
DIV = (1, 2, 3, 6)


@lru_cache(None)
def stars(n, k):
    return comb(n+k-1,k-1) if k else int(n == 0)


@lru_cache(None)
def parts(n, singles, pairs):
    return sum(stars(n-2*j, singles)*stars(j, pairs) for j in range(n//2+1))


def terms(visible):
    def entry(individual, pairs):
        d = individual + 2*pairs
        for a in range(BOUND+1):
            if (visible and a < d) or (not visible and a):
                continue
            for b in range(BOUND+1):
                if not visible and b < d:
                    continue
                x = parts(a-d, individual, pairs) if visible else 1
                y = parts(b if visible else b-d, individual, pairs)
                yield (a,b), x*y
    n, r = Counter(), Counter()
    for d in DIV:
        rot, ref = Counter(), Counter()
        for j in range(d):
            copies = gcd(d, j)
            k = d//copies
            for (a,b), v in entry(copies,0):
                if max(k*a,k*b) <= BOUND:
                    rot[k*a,k*b] += v
            singles = sum((2*i-j) % d == 0 for i in range(d))
            for ex, v in entry(singles,(d-singles)//2):
                ref[ex] += v
        for terms_, bag in ((rot,n),(ref,r)):
            for ex, v in terms_.items():
                assert v % d == 0
                bag[ex] += v//d
    return n,r


def insert(p, a, b, count):
    if not count or max(a,b) > BOUND:
        return p
    assert a+b > 0 and count > 0
    q = Counter(p)
    for (i,j),v in p.items():
        k = 1
        while max(i+k*a, j+k*b) <= BOUND:
            q[i+k*a,j+k*b] += v*stars(k,count)
            k += 1
    return q


def coefficients():
    u,v = terms(True)
    h,k = terms(False)
    u.update(h)
    v.update(k)
    op = Counter({(a,b):1 for a in range(BOUND+1) for b in range(BOUND+1)})
    fix = op.copy()
    for (a,b), cnt in sorted(u.items()):
        r = v[a,b]
        assert 0 <= r <= cnt and (cnt-r)%2 == 0
        op = insert(op,a,b,cnt)
        fix = insert(fix,a,b,r)
        fix = insert(fix,2*a,2*b,(cnt-r)//2)
    assert not v-u
    both = {}
    for key,val in op.items():
        assert (val+fix[key])%2==0
        both[key]=(val+fix[key])//2
    assert [p[3,3] for p in (op,fix,both)] == [256,254,255]
    return op,fix,both


@lru_cache(None)
def perm(n):
    if n == 0:
        return 1
    return sum(perm(n-d)*factorial(n-1)//factorial(n-d) for d in DIV if d<=n)


def labelled(t,h):
    return sum(comb(h,c)*perm(c)*(1+t+c)**(h-c) for c in range(h+1))


def census():
    op,fix,both = coefficients()
    answer = []
    for n in range(BOUND+1):
        total = sum(comb(n,t)*perm(t)*(1+t)**(n-t)*labelled(t,n)
                    for t in range(n+1))
        answer.append(dict(each=n,labelled=total,oriented=op[n,n],
                           self_reversing=fix[n,n],unoriented=both[n,n]))
    assert answer[3]["labelled"]==3901
    return answer


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    print(json.dumps(census(),indent=2))
