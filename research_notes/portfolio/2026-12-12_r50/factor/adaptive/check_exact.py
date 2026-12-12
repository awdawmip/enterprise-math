"""Finite part of exact.md, independent of the earlier branch generators.
Python 3.9+ without -O. No integer-offset bound is imposed.
"""
from collections import Counter
from functools import lru_cache


def f(p):
    return (p+1)//2


def psi(p):
    return min(p//3,max(0,(p-7)//2))


def rowcases(row,p):
    # Tags give the cut index, opening sign (0 for pure) and row at contact.
    # Row masks: 0 absent, 1 or 2 one sign, 3 both signs, 7 unrestricted.
    n = len(row)
    for m in range(n+1):
        yield (m,0,"cut"),(0,)*m+row[m:],row[:m]+(0,)*(n-m)
        for sign in (1,2):
            lo = 3-sign
            yes = tuple(x&sign for x in row[:m])
            no = tuple(x&lo for x in row[:m])
            if m:
                yield (m,sign,"even"),yes+row[m:],no+(0,)*(n-m)
            if m<n:
                if m>=p:
                    opts = ((lo,3),)
                elif sign==1:
                    opts = ((0,1),)
                else:
                    opts = ((0,1),(1,0))
                for a,b in opts:
                    yield ((m,sign,(a,b)),yes+(a,)+row[m+1:],
                           no+(b,)+(0,)*(n-1-m))


def colcases(n):
    # h is the length of the opening prefix. Contact, if present, is h-1.
    for h in range(n+1):
        yield "cut",h
        if h<n:
            yield "even",h
            yield "pivot",h+1


def subtables(row,on,off,mode,h):
    # Columns: 7 complete, 1 fixed leading digit, 0 fixed root.
    pivot = mode=="pivot"
    c = h-int(pivot)
    yield "prefix+",tuple((x,7 if i<c else 0)
                          for i,x in enumerate(on[:h]) if x)
    yield "prefix-",(tuple((x,7) for x in off[:h] if x)
                     +tuple((x,7 if mode=="cut" else 1) for x in row[h:]))
    if mode!="cut":
        # A different choice of leading digit passes all higher columns.
        yield "open+",tuple((x,7 if i<c else (0 if i<h else 1))
                            for i,x in enumerate(on) if x)
        if pivot:
            yield "closed-",(tuple((x,7) for x in off[:c] if x)
                             +((row[c],0),)+tuple((x,1) for x in row[h:]))


@lru_cache(maxsize=16384)
def scores(xs):
    # For each division choose one sign in the head, full rows in the tail.
    # Return the best scores for J, the ordinary triangle, and 1,5,8 marks.
    j = tri = y1 = t5 = t8 = xs.count(7)
    for sign in (1,2):
        a,b = 0,xs.count(7)
        for x in xs:
            b -= x==7
            if not x&sign:
                continue
            a += 1
            j = max(j,a//2+b)
            tri = max(tri,a-a//3+b)
            y1 = max(y1,1+b)
            t5 = max(t5,min(a,5)+b)
            t8 = max(t8,min(a,8)+b)
    return j,tri,y1,t5,t8


def prior(xs,B,d):
    return len(xs)>B-d+2 and scores(xs)[0]>B-d+2


@lru_cache(maxsize=32768)
def ordinary(tab,B):
    if len(tab)<=B:
        return False
    regular = tuple(x for i,(x,y) in enumerate(tab) if y or i+1==len(tab))
    if scores(regular)[1]>B:
        return True
    xs = tuple(x for x,y in tab if y==7)
    if len(xs)<=B:
        return False
    if B==2 or scores(xs)[3 if B==4 else 4]>B:
        return True
    return bool(xs[0]&xs[1]&3) and xs[3:].count(7)>=B-2


def has_pair(tab,B):
    if len(tab)<B:
        return False
    assert sum(y==0 for x,y in tab)<=1
    if sum(x==7 for x,y in tab)>=B:
        return True
    regular = tuple(x for i,(x,y) in enumerate(tab) if y or i+1==len(tab))
    return scores(regular)[1]>=B


def test(row,q,on,off,mode,h,B,d):
    m,sign,kind = q
    cut_y = mode=="cut" and h<len(row)
    shut = tuple(x for x in off if x)
    if prior(shut,B,d):
        return "J_rows"
    if cut_y:
        if sign:
            a = tuple(3-sign for x in off[:h] if x&(3-sign))
        else:
            a = tuple(x for x in off[:h] if x)
        if prior(a+row[h:],B,d):
            return "J_suffix"
    for side,tab in subtables(row,on,off,mode,h):
        if ordinary(tab,B):
            return "true"
        if side=="prefix+":
            if cut_y and scores(tuple(x for x,y in tab))[2]>=B:
                return "Y1"
            if kind=="cut" and m and sum(x==7 for x,y in tab)>=B:
                return "X"
        else:
            if has_pair(tab,B):
                return "P+" if side=="open+" else "P-"
            if B==4 and mode=="cut" and len(tab)>=4:
                return "P4"
    raise AssertionError((B,row,q,mode,h))


def check(d,p):
    B = 2**(d-2)
    n = 2*B-d+2+f(p)
    assert n>=p
    row = (1,)*p+(7,)*(n-p)
    counts = Counter()
    for q,on,off in rowcases(row,p):
        for mode,h in colcases(n):
            hit = test(row,q,on,off,mode,h,B,d)
            counts[hit] += 1
    assert sum(counts.values())==(5*n+1+p)*(3*n+1)
    print(d,p,n,sum(counts.values()),sorted(counts.items()),flush=True)
    return counts


def arithmetic():
    def g(x):
        return 0 if x<=1 else 1+psi(x)
    for p in range(512):
        assert 6*(f(p)-psi(p))>=p
        assert p<3 or 2+psi(p)<=f(p)
        for r in range(p+1):
            assert f(p-r)+g(r)<=f(p)
        for z in range(1,513):
            if p>0:
                assert g(p+z)+f(z+1)<=f(p)+z
            if z==2:
                assert g(2)+f(p+2)<=f(p)+2
                assert f(p+3)<=f(p)+2
            else:
                assert g(z)+f(p+z+1)<=f(p)+z
    print("arithmetic",512,512)


if __name__=="__main__":
    total = Counter()
    for d in range(3,7):
        counts = Counter()
        for p in range(6*(d-2)+1):
            if f(p)-psi(p)<d-1:
                counts.update(check(d,p))
        print("subtotal",d,sum(counts.values()))
        total.update(counts)
    print("total",sum(total.values()),sorted(total.items()))
    arithmetic()
