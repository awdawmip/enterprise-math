"""Stress test for fourth.md.  Python 3.9+ without -O."""
from collections import Counter
from check_frontier import (col_queries, failed_y, improved, psi,
                            row_queries, tables)
from check_third import branch


def check(row,B,q,on,off,mode,c):
    n = len(row)
    # g=3 disables the previous G_1 shortcut.  All selected witnesses
    # here have both high rows available before the first query.
    hit = branch(B,3,row,q,on,off,mode,c)
    if hit:
        return hit
    pure = mode=="cut"
    kind,m = q[:2]
    for side,tab in enumerate(tables(row,on,off,mode,c)):
        if improved(tab,B):
            return "frontier"
        if pure and c<n:
            sign = (1 if side==0 else 2) if kind!="cut" else 0
            if failed_y(tab,B,sign):
                return "Y+"
    if kind=="cut":
        if m>=B-1:
            return "G1"
        if pure and n-max(0,c-m)>=B-2:
            return "G2"
        need = B-1-m
        if not pure and need in (1,2) and n-max(m,c)>=need:
            return "JY"
    if (pure and 0<c<n and (kind,m) in (("pivot",0),("even",1))
            and off[0]&2 and 1+n-c>=B-1):
        return "JX"
    if improved(tuple((x,7) for x in off if x),B):
        return "shut"
    return ""


def verify(d):
    B = 2**(d-2)
    row = (7,)*(2*B-3)
    counts = Counter()
    for q,on,off in row_queries(row):
        for mode,c in col_queries(len(row)):
            hit = check(row,B,q,on,off,mode,c)
            assert hit, (B,q,mode,c)
            counts[hit] += 1
    print(d,len(row),sum(counts.values()),sorted(counts.items()),flush=True)


if __name__=="__main__":
    for m in range(2,10):
        for eta in (0,1):
            yes = -1 if m<=3 else psi(m)
            no = -1 if m+eta<=3 else psi(m+eta)
            assert yes+no < m-3
    print("costs",16)
    for d in (5,6,7):
        verify(d)
