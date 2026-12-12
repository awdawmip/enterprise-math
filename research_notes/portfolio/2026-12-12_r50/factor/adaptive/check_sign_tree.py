"""Bitset verification of all square layers for actual signed trees."""
from functools import lru_cache
from sign_tree import (Instance, complexity, depth_for, local_layout,
                       signed_shapes, signed_tree, slots, summary)


def residues(p,q,j,limit):
    # q**j == 1 (mod M). The dictionary only proposes p-adic orders,
    # which are then checked by exact integer multiplication.
    M = q**j-1
    result = {}
    x = 1
    for k in range(limit):
        for b in range(j):
            result[x*q**b%M] = k
        x = x*p%M
    assert len(result)==limit*j
    return M,result


def verify(case,shape,integer_C):
    K = case.K
    node = signed_tree(case,shape)
    d,cost = complexity(node)
    z,e,L,h,m = shape
    assert d==depth_for(K)
    upper = 45*integer_C**2*25**(K-h-1)
    assert cost<upper
    # a=0,...,a0+1 and b=0,...,K, the last values folding in all
    # larger valuations and zero. Duplicate a=0 for both signs.
    H = case.a[0]+1
    all_x = (1<<(2*(H+1)))-1
    plus = all_x//3
    @lru_cache(None)
    def read(t):
        t = abs(t)
        u,v = ox[t%mx],oy[t%my]
        assert 0<u<=2*H+1 and 0<v<2*K and v%2==1
        assert t==powers3[u]*powers5[v]
        return u,v

    def square(node,X,lo,hi):
        if not X or lo>hi:
            return 0
        if isinstance(node,str):
            def far(j):
                return 0 if j==K else (1<<(2*case.a[j]+2))-1
            if node=="F":
                assert not X&~far(hi)
            else:
                assert node=="N" and not X&far(lo)
            return X.bit_count()*(hi-lo+1)
        t,no,yes = node
        if t==0:
            return square(yes,X,lo,hi)
        u,v = read(t)
        if u%2:
            opening = (1<<(u+1))-1
            closing = all_x^opening
        else:
            sign = plus if t>0 else all_x^plus
            low,equal = (1<<u)-1,3<<u
            # Allow both answers unconditionally on a contact.
            opening = low|equal|sign
            closing = (all_x^low)&(equal|(all_x^sign))
        last = min(hi,v//2)
        return (square(yes,X&opening,lo,last)+square(no,X&closing,lo,last)
                +square(no,X,max(lo,last+1),hi))

    def failed(node,side,required=None):
        if isinstance(node,str):
            assert node=="F"
            return 1
        t,no,yes = node
        paths = failed(no,side,required)
        if t:
            u,v = read(t)
            s = (u,v)[side]
            if u%2==0:  # Grant both outputs on every routing query.
                paths += failed(yes,side,required)
            elif required is None or required==s:
                paths += failed(yes,side,s)
        return paths

    count = square(node,all_x,0,K)
    base = all_x.bit_count()*(K+1)
    assert count>=base
    return base,count,failed(node,0)+failed(node,1)


def allocations():
    total = 0
    for e in range(4,13):
        L = (1<<(e-1))-2*e-4
        for m in range(L+1):
            indices = list(range(1,m+1))+list(range(m+20,L+20))
            plan = local_layout(e,m+1,indices)
            assigned = [i for l,r in plan[:-2] for i in range(l,r+1)]
            assert sorted(assigned)==indices
            assert len(plan)<=e-1
            assert all(r-l+1<=c for (l,r),c in zip(plan,slots(e)))
            total += 1
    return total


if __name__=="__main__":
    mx,ox = residues(3,5,11,7600)
    my,oy = residues(5,3,13,5000)
    powers3 = [3**j for j in range(7600)]
    powers5 = [5**j for j in range(5000)]
    print("allocations",allocations())
    totals = [0,0,0]
    plans = 0
    for K in (249,257,271,290,310,367,510,513,556,582,617,661,735,
              1017,1025,1171,1289,1410,1611,1774,2041,2121,2457):
        for integer_C in (5**K,5**(K-1)+1):
            case = Instance(integer_C)
            assert case.K==K
            for shape in signed_shapes(K,depth_for(K)):
                values = verify(case,shape,integer_C)
                totals = [a+b for a,b in zip(totals,values)]
                plans += 1
    print("signed trees",plans,"square states",totals[0],
          "with contact branches",totals[1],"failure paths",totals[2])
    out = summary(5**1025)
    cost = out.pop("max_offset")
    print("C=5^1025",out,"max_offset_bits",cost.bit_length())
