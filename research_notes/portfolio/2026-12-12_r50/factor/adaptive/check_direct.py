"""Optional checks for direct.md. Independent of the earlier tree programs."""
from collections import Counter
from itertools import product


def profiles(n):
    # Fixed X sign.  A nonunit either closes a head, or one row only.
    for m in range(n+1):
        yield (0,)*m+(1,)*(n-m)
    for j in range(1,n):
        yield (1,)*j+(0,)+(1,)*(n-1-j)


def columns(n,weak):
    # Bit masks 1 and 2 are shut and open.  Both bits mean a split.
    for h in range(n+1):
        yield (2,)*h+(1,)*(n-h)
    for j in range(n):
        for bit in ((1,2) if j==weak else (3,)):
            for high in (1,2):
                yield (2,)*j+(bit,)+(high,)*(n-j-1)


def hit_one(rows,cols,weak,full):
    # Here rows are masks too.  The last row is full only for the first
    # three-row base.  If split by this question it loses that status.
    n = len(rows)
    yes = [(i==full and x==2,i!=weak and y==2)
           for i,(x,y) in enumerate(zip(rows,cols)) if x&2 and y&2]

    def hit(a):
        return len(a)>2 or (len(a)==2 and (a[0][1] or a[1][0]))
    if hit(yes):
        return True
    for k in range(n+1):
        no = ([(i==full and x==1,i!=weak)
               for i,x in enumerate(rows[:k]) if x&1]
              +[(i==full,i!=weak and cols[i]==1)
                for i in range(k,n) if cols[i]&1])
        if hit(no):
            return True
    return False


def bases():
    a = b = c = 0
    # At a nonunit the last full X may open entirely or split; a full
    # shutdown there entails a full shutdown of all earlier rows.
    for i,j,k in product((1,2),repeat=3):
        rows = (i,j,k+1)
        for cols in columns(3,-1):
            assert hit_one(rows,cols,-1,2)
            a += 1
    for weak in range(-1,4):
        for row in profiles(4):
            masks = tuple(1+x for x in row)
            for cols in columns(4,weak):
                assert hit_one(masks,cols,weak,-1)
                b += 1
    for row in profiles(5):
        for h in range(6):
            yes = sum(row[:h])
            no = 5-yes
            closed = h-yes
            # Positive prefix of length 3, negative with three entries
            # including two free early columns, or a common-sign witness.
            assert (yes>=3 or (no>=3 and closed>=2) or no>=4
                    or sum(row)>=4)
            c += 1
    print("short",a,b,c)


def phi(p):
    return 0 if p<=4 else 1 if p<=6 else p//3


def f(p):
    return (p+1)//2


def g(p):
    return 0 if p<=1 else 1+phi(p)


def marks():
    counts = Counter()
    for d in range(4,13):
        B = 2**(d-2)
        for p,j,sizes in ((2,1,(1,)),(3,1,(1,2)),(4,1,(0,4)),(6,2,(0,6))):
            n = 2*B+j
            for a,u in product(sizes,(0,1)):
                for z in range(n-p-u+1):
                    s,b = a+z+u,p-a+z
                    if z:
                        assert phi(s)+phi(b)<=j-1+z
                        counts["pure"] += 1
                    tail = n-p-z-u
                    cap = 4 if B==4 else 3*B//2
                    assert s>cap or tail>B or tail+b-1-b//3>B
                    counts["even"] += 1
    print("marks",sorted(counts.items()))


def inequalities():
    counts = Counter()
    for d in range(3,13):
        B = 2**(d-2)
        R = B-d+2
        limit = 1 if d==3 else 3*B//2-3
        assert limit<=2*R-1
        for p in range(6*(d-3)+1):
            n = B+R+f(p)
            assert p<=2*B-2 and n>p
            for h in range(p+1):
                assert n-h>R+f(p-h)
                assert g(h)+f(p-h)<=f(p)
                # An opening tail of n-p full rows and h marks.
                assert p-h>limit or n-p+h-h//3>B
                counts["small"] += 1
            assert not p or p<=2 or 2+phi(p)<=f(p)
            for z in range(n-p+1):
                for u in (0,1):
                    if p+z+u>n:
                        continue
                    tail = n-p-z-u
                    for a in set((0,p)):
                        # a is the number of original shut marks.
                        s,b = a+z+u,p-a+z
                        if not z and u and not b:
                            b = 1  # use the pivot in both branches
                        assert s>limit or tail+b-b//3>B
                        counts["closed"] += 1
                        if not z:
                            continue
                        if u and z==2 and a==p:
                            assert 1+f(s)<=f(p)+z+1
                        else:
                            assert g(b)+f(s)<=f(p)+z
                        counts["repeated"] += 1
    print("J",sorted(counts.items()))


if __name__=="__main__":
    bases()
    marks()
    inequalities()
