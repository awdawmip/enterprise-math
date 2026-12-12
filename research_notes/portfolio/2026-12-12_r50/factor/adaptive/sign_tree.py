"""Finite fixed-integer trees using the high 3-adic sign.
Usage: python3 -B sign_tree.py C [--tree]
C is the positive rational 2*lambda/15. Nodes are [offset,no,yes].
"""
from argparse import ArgumentParser
from fractions import Fraction
from json import dumps

from fixed_labels import Instance, depth_for, slots


def signed_shapes(K,d):
    # L ordinary indices per terminal subtree, plus two guards.
    for z in range(d-1):
        Q = 1<<z
        e = d-1-z
        L = (1<<(e-1))-2*e-4
        h = Q*L
        m = 2*h-K
        w = K-h
        if e>=4 and 1<=m<h<K and L<=w:
            yield z,e,L,h,m


def odd_layout(case,d):
    if case.K<=64:
        return case.layout(d)
    caps = slots(d)
    lo,hi = 1,caps[0]
    while lo<hi:
        mid = (lo+hi)//2
        if sum(min(mid,c) for c in caps)>=case.K:
            hi = mid
        else:
            lo = mid+1
    plan = []
    left = 0
    for c in caps:
        if left>=case.K:
            break
        end = min(case.K,left+min(c,lo))
        plan.append((left,end-1))
        left = end
    assert left==case.K
    return plan


def local_layout(e,m,indices):
    """Assign the two ordered pieces to different binary slots."""
    left = [j for j in indices if j<m]
    right = [j for j in indices if j>=m]
    target = (len(left)+e+3)//4*4
    plan = []
    for c in slots(e)[:-2]:
        rows = left if target&(c+1) else right
        if not rows:
            continue
        end = min(c,len(rows))
        assert rows[end-1]==rows[0]+end-1
        plan.append((rows[0],rows[end-1]))
        del rows[:end]
    assert not left and not right
    return plan+[(m-1,m-1),(m,m)]


def signed_tree(case,shape):
    z,e,L,h,m = shape
    am,ah = case.a[m],case.a[h]
    assert am>=1 and am>ah

    def branch(sign,indices):
        gate = sign*3**(2*(am if sign>0 else ah+1))

        def part(pos,count):
            if count==1:
                block = indices[pos*L:(pos+1)*L]
                return case.tree(local_layout(e,m,block))
            mid = pos+count//2
            j = indices[mid*L-1]
            return [gate*case.y[j],part(mid,count//2),part(pos,count//2)]
        return part(0,1<<z)

    first = 3**(2*am+2)*case.y[h-1]
    negative = list(range(m))+list(range(h,case.K))
    positive = list(range(h))
    assert len(negative)==len(positive)==h
    return [first,branch(-1,negative),branch(1,positive)]


def complexity(node):
    if isinstance(node,str):
        return (0,0)
    left,right = map(complexity,node[1:])
    return 1+max(left[0],right[0]),max(abs(node[0]),left[1],right[1])


def choices(case):
    d = depth_for(case.K)
    ordinary = case.tree(odd_layout(case,d))
    height,cost = complexity(ordinary)
    assert height==d
    yield cost,dict(method="odd"),ordinary
    for shape in signed_shapes(case.K,d):
        node = signed_tree(case,shape)
        height,cost = complexity(node)
        z,e,L,h,m = shape
        assert height==d
        yield cost,dict(method="sign",rounds=z,subdepth=e,block_size=L,
                        h=h,m=m,w=case.K-h),node


def summary(C,tree=False):
    case = Instance(C)
    cost,shape,node = min(choices(case),key=lambda item:item[0])
    out = dict(K=case.K,depth=depth_for(case.K),max_offset=cost,
               sufficient_e=max(case.K,case.a[0]+2 if case.a else 1),**shape)
    if tree:
        out["tree"] = node
    return out


if __name__=="__main__":
    import sys
    if hasattr(sys,"set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)  # Local CLI may print very large offsets.
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("C",type=Fraction)
    parser.add_argument("--tree",action="store_true")
    print(dumps(summary(**vars(parser.parse_args())),separators=(",",":")))
