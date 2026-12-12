"""Verify finite minimax plans against overlapping covers and local states."""
from fractions import Fraction
from functools import lru_cache
from fixed_labels import Instance, capacity, depth_for, slots


def overlapping(a,d):
    K = len(a)
    blocks = [(sum(1<<i for i in range(l,r+1)),
               3**(2*a[l]+1)*5**(2*r+1))
              for l in range(K) for r in range(l,K)]
    caps = slots(d)
    bad = 1+max((t for w,t in blocks),default=0)

    @lru_cache(None)
    def opt(i,missing):
        if not missing:
            return 0
        if i==len(caps) or bin(missing).count("1")>sum(caps[i:]):
            return bad
        answer = bad
        for w,t in blocks:
            n = bin(w&missing).count("1")
            if t<answer and 1<=n<=caps[i]:
                answer = min(answer,max(t,opt(i+1,missing&~w)))
        return answer
    return opt(0,(1<<K)-1)


def power(p,t):
    assert t>0 and t%p==0
    h = 0
    while t%p==0:
        h += 1
        t //= p
    assert h%2
    return h//2


def inspect(case,d,C):
    intervals = case.layout(d)
    tree = case.tree(intervals)
    height = case.a[0]+2 if case.a else 1
    height = max(case.K,height)
    seen = {0:None}
    max_cost = max((case.cost(l,r) for l,r in intervals),default=0)
    assert sorted(i for l,r in intervals for i in range(l,r+1))==list(range(case.K))

    def traverse(node):
        if isinstance(node,str):
            return 0
        t,no,yes = node
        if t:
            a,b = power(3,t),power(5,t)
            assert max(a,b)<height
            seen[t] = a,b
        return 1+max(traverse(no),traverse(yes))

    assert traverse(tree)<=d
    assert max(seen)==max_cost and len(seen)<=2*case.K-len(intervals)+1

    def local(value,cut):
        if value>=0:
            return (int(value<=cut),)
        # A negative value -2-a permits an arbitrary bit at order 2a+1.
        # The all-fail state -1 covers nonsquare even orders too.
        return (0,1) if value==-2-cut else (0,)

    def outputs(node,x,y):
        if isinstance(node,str):
            return {node}
        t,no,yes = node
        if not t:
            return outputs(yes if min(x,y)>=0 else no,x,y)
        u,v = seen[t]
        bits = {a*b for a in local(x,u) for b in local(y,v)}
        ans = set()
        for bit in bits:
            ans.update(outputs(node[1+bit],x,y))
        return ans

    tests = 0
    for x in range(-height-1,height+1):
        for y in range(-height-1,height+1):
            expected = "F" if min(x,y)<0 or 3**x*5**y<C else "N"
            assert outputs(tree,x,y)=={expected}, (C,d,x,y)
            tests += 1
    return tests,max_cost


def verify():
    small = states = runs = 0
    for K in list(range(13))+[13,16,27,28,58,59]:
        left = 5**max(0,K-1)
        ratios = ([Fraction(1,2),Fraction(1)] if K==0 else
                  [left+Fraction(1,7),3*left,5*left])
        for c in ratios:
            obj = Instance(c)
            assert obj.K==K
            for d in range(depth_for(K),K+2 if K<=9 else depth_for(K)+1):
                runs += 1
                count,cost = inspect(obj,d,c)
                states += count
                if K<=9:
                    assert cost==overlapping(obj.a,d)
                    small += 1
                if K:
                    w = next(i for i in range(1,K+1)
                             if sum(min(i,u) for u in slots(d))>=K)
                    assert 5*c*c*25**(w-1)<=3*cost<45*c*c*25**(w-1)
                    if d==depth_for(K) and d>=4:
                        assert w==max(K-capacity(d-1),(K-capacity(d-2)+1)//2)
                if K in (0,1,2,3,4,5,6,7,8):
                    continue
                if c==5*left and d==depth_for(K):
                    print("K",K,"d",d,"W",w,"bits",cost.bit_length())
    print("plans",runs,"overlap",small,"states",states)


if __name__=="__main__":
    verify()
