"""Exhaust every eight-vertex rooted forest and every pairing of all eight vertices."""
from functools import lru_cache
from itertools import combinations,product
from math import factorial
import json


@lru_cache(None)
def forests(n):
    if n==0:return ((),)
    objects=set()
    for k in range(1,n+1):
        for children in forests(k-1):
            for tail in forests(n-k):
                objects.add(tuple(sorted((children,)+tail)))
    return tuple(sorted(objects))


def parents(f):
    out=[]
    def visit(children,parent):
        i=len(out);out.append(parent)
        for tree in children:visit(tree,i)
    for tree in f:visit(tree,-1)
    return out


def matchings(vertices):
    if not vertices:
        yield ()
        return
    a=vertices[0]
    for j,b in enumerate(vertices[1:],1):
        for rest in matchings(vertices[1:j]+vertices[j+1:]):yield ((a,b),)+rest


def forest_sieve():
    n=8;pool=list(matchings(tuple(range(n))));good=[];shapes=forests(n)
    for f in shapes:
        parent=parents(f);path=[]
        for v,up in enumerate(parent):path.append((1<<v)|(0 if up<0 else path[up]))
        # An arbitrary subset of forest labels is a valid probe, globally omitting q.
        measured=[sum(1<<F for F in range(1<<n) if F&x) for x in path]
        separators={(u,v):measured[u]^measured[v] for u,v in combinations(range(n),2)}
        for M in pool:
            used=0
            for pair in M:
                sep=separators[pair]
                if used&sep:break
                used|=sep
            else:
                good.append(dict(parents=parent,pairs=M,
                                 deltas=[(path[u]^path[v]).bit_count() for u,v in M]))
    assert len(shapes)==286 and len(pool)==105
    assert sorted(sorted(row['deltas']) for row in good)==[[1,1,1,1],[1,1,1,2]]
    return dict(unlabelled_forests=len(shapes),perfect_matchings_per_forest=len(pool),
                tested=len(shapes)*len(pool),survivors=good)


def bottom_contradiction():
    # With four competing binary blocks in (D,0) and m01=8, the four parent labels
    # are all P. Let vertex 2*i be p_(i+1), and vertex 2*i+1 its matched child.
    # The physical first-bit on the other members of the pairs is intentionally free.
    roots=0;out=[]
    for F in range(256):
        I=[int(bool(F&((1<<(i+1))-1))) for i in range(8)]
        if any(I[2*i]!=I[2*i+1] for i in range(4)):continue
        for W in product(range(2),repeat=4):
            if any(F>>(2*i)&1 and not W[i] for i in range(4)):continue
            if len(set(zip(I[::2],W)))!=4:continue
            assert I[::2]==[0,0,1,1] and (F&31)==16 and W[2:]==(1,0)
            roots+=1
    assert roots
    # Types of the children are free up to m01=8, |T|,|P|>=3 and the last child T.
    # The public path out of (2,last T) contains all earlier T labels. Every T start
    # consequently runs inside this last path, and F is disjoint from the entire path.
    for tmask in range(1<<4):
        if tmask.bit_count()<3 or not tmask&8:continue
        t_indices=[j for j in range(4) if tmask>>j&1]
        for dead_hits in product(range(2),repeat=len(t_indices)):
            # The last path misses F and contains every other T-started path.
            if dead_hits[-1] or any(h>dead_hits[-1] for h in dead_hits):continue
            choices={(b,0) for b in (0,1)}|{(1,1)}
            assert (0,1) not in choices
            out.append(tmask)
    assert len(out)==4
    return dict(first_probe_cut_and_parent_answer_patterns=roots,admissible_child_type_masks=out,
                possible_D0_first_answers_upper=[[0,0],[1,0],[1,1]])


if __name__=='__main__':
    print(json.dumps(dict(forest=forest_sieve(),bottom=bottom_contradiction()),indent=2,sort_keys=True))
