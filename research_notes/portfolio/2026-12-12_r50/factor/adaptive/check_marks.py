"""Finite transition proof for the two mark bounds and the Y obstruction.
Use Python 3.9+ without -O.  The local descriptions are proved in marks.md.
"""
from collections import Counter
from functools import lru_cache
from check_double import row_queries, col_queries, short_marks
from check_weak import impossible


def char(a):
    return int(a%5 in (1,4))


def early():
    # At a nonzero contact of the first question take z1=1.
    # z2 runs over leading digits at the second contact.  Either some
    # higher failures remain failures, or a lower failure can pass.
    for z2 in range(1,5):
        if any(not char(z2*c) for c in (2,3)):
            continue
        assert any((w+c)%5 in (2,3) and (char(w+z2*c) or (w+z2*c)%5 == 0)
                   for w in (1,4) for c in range(1,5))
    # At a unit question v=1,3 both fail, and no unit can let both
    # groups pass. A reflected class admits a failure by lifting v.
    assert all(not char(1+2*v) for v in (1,3))
    for z in range(1,5):
        assert any(not char(z*(z+2*v)) for v in (1,3))
    print("early",4,4)


@lru_cache(maxsize=65536)
def projected(tab,B):
    # A column code is 7 with all leading digits, 1 with one common
    # leading digit, 0 when a root under that digit was specified.
    if B == 2 and len(tab) >= 3:
        if sum(y==7 for x,y in tab[:-1]) >= 2:
            return "early"
        if tab[-1][0] == tab[-2][0] == 7 and tab[-1][1] and tab[-2][1]:
            return "weak_first"
    full = tuple(x for x,y in tab if y==7)
    if short_marks(full,4) > B:
        return "four"
    if short_marks(full,6) > B+1:
        return "six"
    if len(tab)>B and impossible(tuple((x,int(not y)) for x,y in tab),B,False):
        return "W"
    return ""


def tables(row,on,off,mode,c):
    h = c+int(mode=="pivot")
    yield tuple((x,7 if i<c else 0) for i,x in enumerate(on[:h]) if x)
    yield (tuple((x,7) for x in off[:h] if x)
           + tuple((x,7 if mode=="cut" else 1) for x in row[h:]))
    if mode != "cut":
        yield tuple((x,7 if i<c else (0 if i<h else 1))
                    for i,x in enumerate(on) if x)
        if mode=="pivot":
            yield (tuple((x,7) for x in off[:c] if x) + ((row[c],0),)
                   + tuple((x,1) for x in row[h:]))


def failed(row,q,off,h,B):
    # Only a pure column cut is used. The failed Y group stays in no.
    no = tuple(x for x in off[:h] if x)+row[h:]
    if len(no)<B:
        return ""
    if no[1-B:].count(7)==B-1:
        return "Y1"
    sign = row[0]
    keep = (not any(off[:h]) or (q[0]=="cut" and q[1]>0)
            or (q[0]!="cut" and sign==2))
    if keep and no[:2]==(sign,sign) and no[2:].count(7)>=B-2:
        return "Y2"
    return ""


def verify(B,e):
    n = 2*B+e//3
    counts = Counter()
    for ep in ((0,) if e==2 else (0,1)):
        for s in (1,2):
            row = (s,)*(e-ep)+(3,)*ep+(7,)*(n-e)
            for q,on,off in row_queries(row):
                for mode,c in col_queries(n):
                    for tab in tables(row,on,off,mode,c):
                        hit = projected(tab,B)
                        if hit:
                            break
                    if not hit and e==2 and mode=="cut":
                        hit = failed(row,q,off,c,B)
                    assert hit, (B,row,q,mode,c)
                    counts[hit] += 1
    print(B,e,sum(counts.values()),sorted(counts.items()),flush=True)


if __name__ == "__main__":
    early()
    for B in (2,4,8,16):
        for e in (4,6,2):
            verify(B,e)
