"""Subtable checks in junction.md.  Python 3.9+ without -O."""
from collections import Counter
from check_frontier import (col_queries, columns, failed_y, improved,
                            row_queries, rows, sub, tables, three)
from check_third import branch


def violates(tab,B):
    return three(tab) if B==4 else improved(tab,B)


def failed_x(tab,B,paired=False):
    # A pure failed group permits only the final column to be weak.
    last = 2 if paired else 1
    return sum(x==7 and (bool(y) or i+last>=len(tab))
               for i,(x,y) in enumerate(tab))>=B


def old(n,g):
    B = (n+g)//2
    row = (7,)*n
    tally = Counter()
    for q,on,off in row_queries(row):
        for mode,c in col_queries(n):
            hit = branch(B,g,row,q,on,off,mode,c)
            if not hit and B==4 and mode!="cut":
                alt = tuple(tables(row,on,off,mode,c))[2]
                if three(alt):
                    hit = "three"
            assert hit, (B,g,q,mode,c)
            assert g==2 or hit!='S'
            tally[hit] += 1
    print("G",B,g,sum(tally.values()),sorted(tally.items()),flush=True)


def jx(B):
    n = 2*B-1
    row = (1,)+(7,)*(n-1)
    tally = Counter()
    for q,on,off in rows(row):
        cut_x = q[0]=="cut" and q[1]>0
        # The high failed X is available only for sign 1.
        up = int(q[0]!="cut" and q[-1]==1)
        down = int(cut_x or (q[0]!="cut" and q[-1]==2))
        for mode,c in col_queries(n):
            hit = ""
            cut_y = mode=="cut" and c<n
            for side,tab in enumerate(tables(row,on,off,mode,c)):
                if violates(tab,B):
                    hit = "triangle"
                    break
                if side in (0,2):
                    if cut_x and failed_x(tab,B):
                        hit = "X"
                        break
                    if cut_y and failed_y(tab,B,up):
                        hit = "Y+"
                        break
                else:
                    end = c+int(side==1 and mode=="pivot")
                    if (cut_y or end==n) and failed_y(tab,B,down):
                        hit = "Y-"
                        break
            if not hit and failed_y(tuple((x,7) for x in off if x),B,down):
                hit = "shut"
            assert hit, (B,q,mode,c)
            tally[hit] += 1
    print("JX",B,sum(tally.values()),sorted(tally.items()),flush=True)


def jy(B,k):
    n = 2*B-1
    row = (7,)*n
    ys = (7,)*k+(0,)+(1,)*(n-k-1)
    tally = Counter()
    for q,on,off in rows(row):
        if q[-1]!=1:
            continue
        cut_x = q[0]=="cut" and q[1]>0
        for cq,yo,yc in columns(ys):
            hit = ""
            mode,c = cq[:2]
            cut_y = mode=="cut" and c<n
            for h,tab in sub(row,on,off,ys,yo,yc):
                if violates(tab,B):
                    hit = "triangle"
                    break
                if h==-1:
                    if cut_x and failed_x(tab,B):
                        hit = "X"
                        break
                    if cut_y and failed_y(tab,B,1 if q[0]!="cut" else 0):
                        hit = "Y+"
                        break
                else:
                    if (cut_x or not any(off[:h])) and failed_x(tab,B,True):
                        hit = "S"
                        break
                    if (cut_y or h==n) and failed_y(tab,B,2 if q[0]!="cut" else 0):
                        hit = "Y-"
                        break
            if not hit and mode!="cut" and 0<c<k:
                # Use a favorable leading digit just in the free prefix.
                alt = tuple((x,7 if i<c else
                             (0 if i==c and mode=="pivot" else 1))
                            for i,x in enumerate(on[:k]) if x)
                if violates(alt,B) or (cut_x and failed_x(alt,B)):
                    hit = "free"
            if not hit and cut_x and q[1]>=B-1:
                hit = "G"
            if not hit and B>=8:
                shut = tuple((x,y) for x,y in zip(off,ys) if x)
                if violates(shut,B):
                    hit = "shut"
                if not hit and cut_x:
                    m = q[1]
                    need = B-1-m
                    if need<=0 or (need<=2 and k-max(m,c)>=need):
                        hit = "prior"
            assert hit, (B,k,q,cq)
            tally[hit] += 1
    print("JY",B,k,sum(tally.values()),sorted(tally.items()),flush=True)


if __name__=="__main__":
    old(3,1)
    old(6,2)
    for B in (4,8,16):
        jx(B)
        jy(B,2*B-2)
        jy(B,2*B-3)
