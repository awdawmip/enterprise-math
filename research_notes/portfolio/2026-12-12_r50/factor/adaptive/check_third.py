"""Search for certified subtriangles in each first answer of G.
Python 3.9+ without -O. Dependencies are the weak and marks checks.
"""
from collections import Counter
from functools import lru_cache
from check_double import col_queries, row_queries, short_marks
from check_marks import projected, tables


@lru_cache(maxsize=32768)
def probe(tab,B,failed_x,failed_y,paired_x,x_sign,prior):
    hit = projected(tab,B)
    if hit:
        return hit
    ordinary = tuple(x for i,(x,y) in enumerate(tab) if y or i+1==len(tab))
    if failed_x and ordinary.count(7)>=B:
        return "X"
    full = tuple(x for x,y in tab if y==7)
    if failed_y and short_marks(full,1)>=B:
        return "Y1"
    if failed_y and x_sign:
        active = tuple(x for x in full if x&x_sign)
        if len(active)>=B and active[2:].count(7)>=B-2:
            return "Y2"
    if paired_x and len(tab)>=B:
        weak = tuple(x for i,(x,y) in enumerate(tab) if y or i+2>=len(tab))
        if weak.count(7)>=B:
            return "S"
    if prior and full.count(7)>=B-1:
        return "G"
    return ""


def branch(B,g,row,q,on,off,mode,c):
    pure_x = q[0]=="cut"
    pure_y = mode=="cut"
    cut_x = pure_x and q[1]>0
    h = c+int(mode=="pivot")
    cut_y = pure_y and h<len(row)
    for side,tab in enumerate(tables(row,on,off,mode,c)):
        if side in (0,2):
            # Positive: a pure nonempty cut admits a passing failed layer.
            hit = probe(tab,B,cut_x,side==0 and cut_y,False,
                        0 if pure_x else 1,False)
        else:
            end = h if side==1 else c
            # Negative: trap layers survive only under two pure cuts.
            keep_x = cut_x or not any(off[:end])
            keep_y = cut_y or end==len(row)
            hit = probe(tab,B,keep_x,keep_y,cut_x,
                        0 if pure_x else 2,g==2 and pure_x and pure_y)
        if hit:
            return hit
    return ""


def verify(d,g):
    B = 2**(d-2)
    row = (7,)*(2*B-g)
    tally = Counter()
    for q,on,off in row_queries(row):
        for mode,c in col_queries(len(row)):
            hit = branch(B,g,row,q,on,off,mode,c)
            assert hit, (d,g,q,mode,c)
            tally[hit] += 1
    print(d,g,sum(tally.values()),sorted(tally.items()),flush=True)
    probe.cache_clear()
    projected.cache_clear()


def arithmetic():
    def f(e):
        if e<=4:
            return 0
        return 1 if e<=6 else e//3
    for m in range(1,7):
        for eta in (0,1):
            yes = -1 if m<=2 else f(m)
            no = -1 if m+eta<=2 else f(m+eta)
            assert yes+no < m-2
    print("marked_pairs",12)


if __name__ == "__main__":
    arithmetic()
    for d in range(4,8):
        verify(d,1)
        if d>=5:
            verify(d,2)
