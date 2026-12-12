"""Finite parts of frontier.md.  Standard library, Python 3.9+ without -O."""
from collections import Counter
from functools import lru_cache
from check_double import row_queries, col_queries, short_marks
from check_weak import impossible_one
from check_marks import tables, projected


def rows(row):
    # Keep the original sign names in both children.
    for sign in (1,2):
        def rotate(xs):
            return tuple(3-x if sign==2 and x in (1,2) else x for x in xs)
        for q,on,off in row_queries(rotate(row)):
            if q[0]=="cut" and sign==2:
                continue
            yield q+(sign,),rotate(on),rotate(off)


def columns(ys):
    # 7 unrestricted, 1 common leading digit, 0 specified root, None absent.
    n = len(ys)
    for h in range(n+1):
        yield ("cut",h),ys[:h]+(None,)*(n-h),(None,)*h+ys[h:]
    for j,y in enumerate(ys):
        for contact in (0,1):
            start = j+contact
            tail = tuple(min(a,1) for a in ys[start:])
            blank = (None,)*len(tail)
            for high in (0,1):
                for bit in ((0,1) if contact and y==0 else (None,)):
                    op = ((0 if bit!=0 else None),) if contact else ()
                    cl = ((0 if bit!=1 else None),) if contact else ()
                    yield (("pivot" if contact else "even",j,high,bit),
                           ys[:j]+op+(tail if high else blank),
                           (None,)*j+cl+(blank if high else tail))


def sub(row,on,off,ys,yo,yc):
    # -1 labels the yes table. Every other value h is a no table:
    # rows shut before h, columns shut at or after h.
    yield -1,tuple((x,y) for x,y in zip(on,yo) if x and y is not None)
    for h in range(len(row)+1):
        yield h,(tuple((x,y) for x,y in zip(off[:h],ys[:h]) if x)
                 +tuple((x,y) for x,y in zip(row[h:],yc[h:]) if y is not None))


@lru_cache(maxsize=32768)
def one(tab):
    return impossible_one(tuple((x,int(y==0)) for x,y in tab))


@lru_cache(maxsize=32768)
def two(tab):
    if len(tab)<3:
        return False
    if sum(y==7 for x,y in tab[:-1])>=2:
        return True
    row = tuple(x for x,y in tab)
    ys = tuple(min(y,1) for x,y in tab)
    for q,on,off in rows(row):
        for cq,yo,yc in columns(ys):
            if not any(one(t) for side,t in sub(row,on,off,ys,yo,yc)):
                return False
    return True


@lru_cache(maxsize=32768)
def three(tab):
    if len(tab)<=4:
        return False
    full = tuple(x for x,y in tab if y==7)
    if short_marks(full,5)>4 or projected(tab,4):
        return True
    # A reflected unit column may consume the freedom in v.  Drop
    # index 0, leaving only positive heights, all with one common v.
    if not two(tuple((x,min(1,y)) for x,y in tab[1:])):
        return False
    row = tuple(x for x,y in tab)
    ys = tuple(y for x,y in tab)
    for q,on,off in rows(row):
        for cq,yo,yc in columns(ys):
            if not any(two(t) for side,t in sub(row,on,off,ys,yo,yc)):
                return False
    return True


def psi(e):
    return min(e//3,max(0,(e-7)//2))


def failed_y(tab,B,sign):
    # A complete failed Y group is present. 'sign' is the leading
    # digit of an available higher failed X, or zero if none is used.
    full = tuple(x for x,y in tab if y==7)
    if short_marks(full,1)>=B:
        return True
    if not sign:
        return False
    for i in range(len(full)-B+1):
        if full[i]&sign and full[i+2:].count(7)>=B-2:
            return True
        if (B>=4 and all(x&sign for x in full[i:i+3])
                and full[i+3:].count(7)>=B-3):
            return True
    return False


def small(row,B,with_y=False):
    bound = two if B==2 else three if B==4 else lambda t: improved(t,B)
    count = Counter()
    for q,on,off in rows(row):
        for mode,c in col_queries(len(row)):
            hit = ""
            for side,tab in enumerate(tables(row,on,off,mode,c)):
                if bound(tab):
                    hit = "triangle"
                    break
                if with_y and side==1 and mode=="cut":
                    keep = (not any(off[:c]) or (q[0]=="cut" and q[1]>0)
                            or (q[0]!="cut" and q[-1]!=row[0]))
                    if failed_y(tab,B,row[0] if keep else 0):
                        hit = "failed"
                        break
            if not hit and with_y:
                keep = ((q[0]=="cut" and q[1]>0)
                        or (q[0]!="cut" and q[-1]!=row[0]))
                shut = tuple((x,7) for x in off if x)
                if failed_y(shut,B,row[0] if keep else 0):
                    hit = "failed"
            assert hit, (row,q,mode,c,B)
            count[hit] += 1
    print("Y" if with_y else "T",B,len(row),row.count(1),row.count(2),
          sum(count.values()),count["failed"],flush=True)


def mixed_ten():
    row,ys = (1,)*8+(7,7),(7,)*8+(1,1)
    count = 0
    for q,on,off in rows(row):
        for cq,yo,yc in columns(ys):
            assert any(three(t) for side,t in sub(row,on,off,ys,yo,yc)), (q,cq)
            count += 1
    print("mixed",count,flush=True)


def unmarked(tab,B):
    # One exceptional column and possibly the last column are weak.
    if len(tab)<=B:
        return False
    for i in range(len(tab)-B):
        rest = tuple(y for x,y in tab[i+1:] if x==7)
        if len(rest)<B:
            continue
        if all(rest[:-1]):
            return True
        if tab[i]==(7,7) or tab[i]==(7,1):
            if sum(not y for y in rest[:-1])<=1:
                return True
    return False


@lru_cache(maxsize=65536)
def improved(tab,B):
    if len(tab)<=B:
        return ""
    if projected(tab,B):
        return "old"
    if unmarked(tab,B):
        return "U"
    full = tuple(x for x,y in tab if y==7)
    if len(full)>B and full[2:].count(7)>=B-1:
        return "mixed_two"
    for p in range(8,19,2):
        if short_marks(full,p)>B+psi(p):
            return "T"
    if B==8 and len(tab)>=10:
        for j in range(8,len(tab)-1):
            if tab[j] not in ((7,1),(7,7)):
                continue
            first = tuple(x for x,y in tab[:j] if y==7)
            if (short_marks(first,8)>=8
                    and any(x==7 and y for x,y in tab[j+1:])):
                return "mixed"
    return ""


def larger(B,p):
    row = (1,)*p+(7,)*(2*B+psi(p)+1-p)
    hits = Counter()
    for q,on,off in rows(row):
        for mode,c in col_queries(len(row)):
            for tab in tables(row,on,off,mode,c):
                hit = improved(tab,B)
                if hit:
                    break
            assert hit, (B,p,q,mode,c)
            hits[hit] += 1
    print("large",B,p,sum(hits.values()),sorted(hits.items()),flush=True)


if __name__=="__main__":
    small((1,)*5,2)
    small((1,2)+(7,)*3,2)
    small((1,)*3+(7,),2,True)
    small((1,2,7,7),2,True)
    small((1,)*8+(7,),4)
    small((1,)*9+(7,),4)
    small((1,)*10,4)
    small((1,2)+(7,)*7,4)
    small((1,)*3+(7,)*5,4,True)
    small((1,2)+(7,)*6,4,True)
    mixed_ten()
    for B in (8,16):
        for p in range(8,19,2):
            larger(B,p)
        small((1,2)+(7,)*(2*B-1),B)
        small((1,)*3+(7,)*(2*B-3),B,True)
        small((1,2)+(7,)*(2*B-2),B,True)
