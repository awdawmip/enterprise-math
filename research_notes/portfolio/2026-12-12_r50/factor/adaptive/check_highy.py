"""High column pairs and three signed rows.  Python 3.9+ without -O."""
from collections import Counter
from functools import lru_cache
from check_double import weight
from check_frontier import col_queries, columns, rows, sub, tables, three, two


def opposite(B):
    # The finite bases of the mixed sign assertion.
    row = (1,1,2)+(7,)*(2*B-2)
    test = two if B==2 else three
    tally = Counter()
    for q,on,off in rows(row):
        for mode,c in col_queries(len(row)):
            for side,tab in enumerate(tables(row,on,off,mode,c)):
                if test(tab):
                    tally[side] += 1
                    break
            else:
                raise AssertionError((B,q,mode,c))
    print("opposite",B,sum(tally.values()),sorted(tally.items()),flush=True)


@lru_cache(maxsize=65536)
def block(tab,B,pair):
    limit = B-int(pair)
    if len(tab)<=limit:
        return False
    # At most the last column weak, and any allowable initial signs.
    ordinary = tuple(x for i,(x,y) in enumerate(tab) if y or i+1==len(tab))
    if weight(ordinary)>3*limit:
        return True
    # One arbitrary weakness and possibly the last one.
    full = tuple(y for x,y in tab if x==7)
    if len(full)-max(0,full[:-1].count(0)-1)>limit:
        return True
    # U also allows a mark at the very first position.
    return len(tab)>B and all(x==7 for x,y in tab[1:]) and all(
        y for x,y in tab[1:-1])


def stress(B,p,k):
    n = 2*B+p//3
    row = (1,)*p+(7,)*(n-p)
    # The final column may always be weak.  k = -1 denotes no other
    # weakness.  A terminal marked row is tested even if it is removable.
    cols = tuple(int(i!=k and i+1<n) for i in range(n))
    count = Counter()
    for q,on,off in rows(row):
        if p==0 and q[-1]==2:
            continue
        for cq,yo,yc in columns(cols):
            up = cq[0]!="cut" and cq[2]==1
            down = cq[1]<n if cq[0]=="cut" else cq[2]==0
            for h,tab in sub(row,on,off,cols,yo,yc):
                pair = up if h==-1 else down or h==n
                if block(tab,B,pair):
                    count[h==-1,pair] += 1
                    break
            else:
                raise AssertionError((B,p,k,q,cq))
    return count


if __name__=="__main__":
    for B in (2,4):
        opposite(B)
    for B in (2,4,8):
        count = Counter()
        for p in range(3*B+1):
            count.update(stress(B,p,-1))
        for k in range(2*B-1):
            count.update(stress(B,0,k))
        print("stress",B,sum(count.values()),sorted(count.items()),flush=True)
