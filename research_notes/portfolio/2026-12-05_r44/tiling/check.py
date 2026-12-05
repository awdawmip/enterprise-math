"""Independent difference witnesses, deletion thresholds and mixed face bounds using integer bit sets."""
from collections import Counter
from itertools import combinations, product
from math import prod
from pathlib import Path
import json

FOUR="0571073125054001037043065231414226327663476723504661553465211662"


def tile(m):
    points=[]
    state=44
    for index,r in enumerate(product(range(m),repeat=3)):
        state ^= (state<<13)&0xffffffff
        state ^= state>>17
        state ^= (state<<5)&0xffffffff
        digit=int(FOUR[index]) if m==4 else state>>29
        points.append(tuple(x+m*((digit>>j)&1) for j,x in enumerate(r)))
    return points


def directions(m):
    return [v for v in product(range(-m,m+1),repeat=3)
            if v>(0,0,0) and any(x%m for x in v)]


def difference_resilience(m,points,dirs):
    # Balanced differences smaller than this stride cannot alias distinct vectors.
    stride=4*m
    encode=lambda x:(stride*x[0]+x[1])*stride+x[2]
    bits=sum(1<<encode(x) for x in points)
    min_edges=min_cut=len(points)
    witness=None
    for v in dirs:
        s=encode(v)
        assert s>0
        consecutive=bits & (bits>>s)
        min_edges=min(min_edges,consecutive.bit_count())
        sign=1
        matched=0
        while consecutive:
            matched+=sign*consecutive.bit_count()
            consecutive &= consecutive>>s
            sign=-sign
        if matched<min_cut:
            min_cut=matched
            witness=v
    return dict(min_edges=min_edges,minimum_deletion_cut=min_cut,cut_direction=list(witness))


def face(points,m,j,free):
    # Direct convolution of sites in each finite tangential coordinate; no interval search heuristic.
    axes=sorted(set(range(3))-{j}-set(free))
    counts=Counter()
    for x in points:
        for diffs in product(range(m),repeat=len(axes)):
            key=(x[j],)+tuple(x[a]+v for a,v in zip(axes,diffs))
            counts[key]+=1
    score=max(counts.values())
    key=min(k for k,c in counts.items() if c==score)
    return score,key


def analyze(m):
    points=tile(m)
    ds=directions(m)
    certificate=difference_resilience(m,points,ds)
    bounds={}
    for j in range(3):
        for size in range(3):
            for free in combinations(sorted(set(range(3))-{j}),size):
                bounds[(j,free)]=face(points,m,j,free)
    faces=[bounds[(j,())][0] for j in range(3)]
    expected=next(d for d in json.loads(Path(__file__).with_name('robust.json').read_bytes()) if d['m']==m)
    assert dict(m=m,points=len(points),unsigned_directions=len(ds),face_scores=faces,**certificate)==expected
    if m==4:
        marks={0,3,14,18,31}
        surviving=set(points)-{points[i] for i in marks}
        for v in ds:
            assert any(tuple(a+b for a,b in zip(x,v)) in surviving for x in surviving)
        mark_scope=dict(explicit_indices=sorted(marks),check='all signed differences survive')
        k=5
    else:
        k=certificate['minimum_deletion_cut']-1
        mark_scope=dict(any_mark_set_size_at_most=k)
    free=set(); sequence=[]
    while len(free)<3:
        ordering=sorted(set(range(3))-free,key=lambda j:(-bounds[j,tuple(sorted(free))][0],j))
        j=ordering[0]
        score,key=bounds[j,tuple(sorted(free))]
        assert score>k
        sequence.append(dict(axis=j,already_free=sorted(free),count=score,
                             anchor_normal_then_finite_tangent=key))
        free.add(j)
    return dict(m=m,k=k,marker_scope=mark_scope,axis_sequence=sequence,**certificate)


def finite_torus():
    # Independently count every tile voxel of a multi-type covering, then break a single label.
    m=4
    n=3
    length=m*n
    points=tile(m)
    marked=[0,3,14,18,31]
    shifts=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(-1,0,1)]
    def flags(x):
        a,b,c=x
        return [(b+c)%3==0,(a-c)%3==1,(a+b)%3==2,(a-b)%3==0,(a+c)%3==1]
    cover=Counter()
    for x in product(range(n),repeat=3):
        switches=dict(zip(marked,zip(flags(x),shifts)))
        for i,t in enumerate(points):
            move,h=switches.get(i,(False,(0,0,0)))
            y=tuple((m*a+b+(m*c if move else 0))%length for a,b,c in zip(x,t,h))
            cover[y]+=1
    assert len(cover)==length**3 and set(cover.values())=={1}
    for j,i in enumerate(marked):
        orig=points[i]
        dest=tuple((t+m*c)%length for t,c in zip(orig,shifts[j]))
        assert orig!=dest and cover[orig]==cover[dest]==1
        # Reverse exactly one switch at the zero center.
        old,new=(dest,orig) if flags((0,0,0))[j] else (orig,dest)
        cover[old]-=1;cover[new]+=1
        assert Counter(cover.values())=={0:1,2:1,1:length**3-2}
        cover[old]+=1;cover[new]-=1
    return dict(centers=n**3,voxels=length**3,individual_switches_detected=len(marked))


if __name__=='__main__':
    print(json.dumps(dict(transversals=[analyze(4),analyze(16)],mixed_torus=finite_torus()),indent=2))
