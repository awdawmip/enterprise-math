"""Finite bases and stress tests for two possible weak final columns."""
from collections import Counter
from functools import lru_cache
from check_double import row_queries, weight


def profiles(n):
    for h in range(n+1):
        yield (1,)*h+(0,)*(n-h)
        if 0 < h <= n-2:
            yield (1,)*(h-1)+(2,)+(0,)*(n-h)
    for j in range(n-1):
        yield (1,)*j+((2 if j<n-2 else 0),)+(1,)*(n-j-1)


def impossible_one(table):
    if len(table) >= 3:
        return True
    if len(table) < 2:
        return False
    (a,weak),(b,_) = table
    return not weak or a in (3,7) or b == 7


@lru_cache(maxsize=65536)
def impossible(table,B,terminal):
    if B == 1:
        return impossible_one(table)
    if not table:
        return False
    n = len(table)
    full = tuple(x for i,(x,w) in enumerate(table) if not w or i+1 == n)
    if weight(full) > 3*B:
        return True
    weak = tuple(x for i,(x,w) in enumerate(table) if not w or i+2 >= n)
    if weight(weak) > 3*B+1:
        return True
    if len(weak)>B and weak[-B] in (3,7) and weak[1-B:].count(7) == B-1:
        return True
    for s in (1,2):
        if 2*sum(bool(x&s) and not w for x,w in table[:-1]) >= 3*B:
            return True
    return terminal and weak.count(7) >= B


def branch(row,q,on,off,col,B,pair):
    n = len(row)
    yes = tuple((x,int(i>=n-2 or a==2)) for i,(x,a) in enumerate(zip(on,col)) if x and a)
    if impossible(yes,B,False):
        return "yes"
    # A closed row admits a free extra high column.
    if B >= 2:
        for s in (1,2):
            if 2*sum(bool(x&s) for x in off[:-2]) >= 3*B:
                return "extra"
        if B == 2 and n >= 4 and all(off[:3]):
            return "extra_two"
    # The selected no-side entries begin with closed rows. Later selected
    # columns are all forced closed, possibly by specifying a single root.
    for end in [-1]+[i for i,a in enumerate(col) if a]:
        no = tuple((c if i<=end else x,int(i>=n-2 or a==2 and i>end))
                   for i,(x,c,a) in enumerate(zip(row,off,col))
                   if (i<=end and c) or (i>end and a!=1))
        high = pair and ((q[0]=="cut" and q[1]>0) or not any(off[:end+1]))
        if impossible(no,B,high):
            return "no"
    return ""


def check(rows,B,pair=False):
    out = Counter()
    for row in rows:
        for q,on,off in row_queries(row):
            for col in profiles(len(row)):
                why = branch(row,q,on,off,col,B,pair)
                assert why, (B,row,q,col,pair)
                out[why] += 1
    return out


def marked(n,e,ep):
    for s in ((1,2) if e>ep else (1,)):
        yield (s,)*(e-ep) + (3,)*ep + (7,)*(n-e)


def bases():
    for e,ep in [(0,0),(1,0),(1,1),(2,1)]:
        yield from marked(3,e,ep)
    for e in range(5):
        for ep in range(1+int(e>0)):
            yield from marked(4,e,ep)


def boundary(B):
    for e in range(3*B+3):
        n = 2*B+1+(e+1)//3
        if e <= n:
            for ep in range(1+int(e>0)):
                yield from marked(n,e,ep)
    yield from marked(2*B+1,2,1)


if __name__ == "__main__":
    print("two", sorted(check(bases(),1).items()))
    for d in range(3,6):
        B = 2**(d-2)
        print(d, "weighted", sorted(check(boundary(B),B).items()),flush=True)
        print(d, "high", sorted(check([(7,)*(2*B)],B,True).items()),flush=True)
