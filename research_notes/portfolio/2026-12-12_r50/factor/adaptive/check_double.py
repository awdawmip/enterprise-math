"""Project each first answer to known triangle and terminal obstructions.
Rows use 1,2 for one sign, 3 for one representative per sign and 7
for full choice. Columns use 7 for full, 1 for a common sign of v
and 0 for a specified root under that sign. Python 3.9+.
"""
from collections import Counter
from functools import lru_cache


def row_queries(row):
    n = len(row)
    for m in range(n+1):
        # An odd cut, including a completely open or closed axis.
        yield ("cut",m), (0,)*m + row[m:], row[:m] + (0,)*(n-m)
        top = tuple(x & 1 for x in row[:m])
        bottom = tuple(x & 2 for x in row[:m])
        if m:
            yield ("even",m), top + row[m:], bottom + (0,)*(n-m)
        if m < n:
            x = row[m]
            # At contact the negative sign of a full row admits both bits.
            possibilities = ((0,1) if x in (2,3) else (None,))
            for bit in possibilities:
                op = x & 2 if bit != 0 else 0
                cl = x & 3 if bit != 1 else x & 1
                yield (("pivot",m,bit), top + (op,) + row[m+1:],
                       bottom + (cl,) + (0,)*(n-m-1))


def col_queries(n):
    for h in range(n+1):
        yield "cut",h
    for c in range(n):
        yield "even",c
        yield "pivot",c


def weight(row):
    # Maximum of 3n - marks over subsequences that can be marked in order.
    a = b = tail = 0
    for x in row:
        if x == 7:
            tail = max(a,b,tail)+3
        elif x == 3:
            tail = max(tail,a+2,b+2)
        a += 2*bool(x & 1)
        b += 2*bool(x & 2)
    return max(a,b,tail)


def short_marks(row, bound):
    # Longest subsequence requiring at most 'bound' initial marks.
    a = b = tail = 0
    for x in row:
        if x == 7:
            tail = max(a,b,tail)+1
        elif x == 3:
            tail = max(tail, min(bound-1,max(a,b))+1)
        a = min(bound,a+bool(x & 1))
        b = min(bound,b+bool(x & 2))
    return max(a,b,tail)


@lru_cache(maxsize=32768)
def excludes(table, B, tx, ty):
    if not table:
        return ""
    # Any weak column is only used as a final column in the ordinary bound.
    ordinary = tuple(x for i,(x,y) in enumerate(table) if y or i+1 == len(table))
    if weight(ordinary) > 3*B:
        return "triangle"
    # Last column retained only as an extra high near column.
    for sign in (1,2):
        if 2*sum(bool(x & sign) and bool(y) for x,y in table[:-1]) >= 3*B:
            return "extra"
    full = tuple(x for x,y in table if y == 7)
    if short_marks(full,3) > B:
        return "three"
    if ty and short_marks(full,1) >= B:
        return "failed_Y"
    if tx and ordinary.count(7) >= B:
        return "failed_X"
    if len(table) > B:
        start = table[-(B+1):]
        if all(y for x,y in start[:-2]) and all(x == 7 for x,y in start[1:]):
            if start[0][0] == 7 or (B == 2 and start[0][0] == 3):
                return "last_two"
    return ""


def check(kind, row, q, on, off, col, B):
    ty = kind in "YG"
    tx = kind == "G"
    mode,c = col
    n = len(row)
    pivot = int(mode == "pivot")
    h = c+pivot
    full = mode == "cut"
    red_x = tx and q[0] == "cut" and q[1] > 0
    red_y = ty and full and h < n
    pos = tuple((x,7 if i < c else 0) for i,x in enumerate(on[:h]) if x)
    hit = excludes(pos,B,red_x,red_y)
    if hit:
        return "prefix_yes_"+hit
    neg = (tuple((x,7) for x in off[:h] if x)
           + tuple((x,7 if full else 1) for x in row[h:]))
    # X is available if all retained columns are closed or the odd cut
    # closes the upper terminal. Y is available by the symmetric condition.
    hit = excludes(neg,B,red_x or (tx and not any(off[:h])),red_y or (ty and h == n))
    if hit:
        return "prefix_no_"+hit
    if not full:
        # Try the other leading class of v in all positive columns.
        alt = tuple((x,7 if i < c else (0 if i < h else 1))
                    for i,x in enumerate(on) if x)
        hit = excludes(alt,B,False,False)
        if hit:
            return "other_yes_"+hit
        if pivot:
            # Put the pivot in the no side by specifying a failing root.
            end = (tuple((x,7) for x in off[:c] if x) + ((row[c],0),)
                   + tuple((x,1) for x in row[h:]))
            hit = excludes(end,B,False,False)
            if hit:
                return "other_no_"+hit
    return ""


def profiles(kind, B):
    if kind == "A":
        for ep in (0,1):
            for sign in (1,2):
                yield (sign,)*(3-ep) + (3,)*ep + (7,)*(2*B-2)
    if kind == "Y":
        for sign in (1,2):
            yield (sign,) + (7,)*(2*B-1)
    if kind == "G":
        yield (7,)*(2*B-1)


def verify(kind,d):
    B = 2**(d-2)
    tally = Counter()
    failed = []
    for row in profiles(kind,B):
        for q,on,off in row_queries(row):
            for col in col_queries(len(row)):
                answer = check(kind,row,q,on,off,col,B)
                tally[answer] += 1
                if not answer and len(failed) < 8:
                    failed.append((row[:4],q,col))
    assert not failed, (kind,d,failed)
    print(kind,d,sum(tally.values()),"unresolved",tally[""],flush=True)


if __name__ == "__main__":
    for task in "AYG":
        for d in range(5 if task == "G" else 3,8):
            verify(task,d)
