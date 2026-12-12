"""Independent finite stress checks of the weighted one-sign table proof."""
from functools import lru_cache


def rows(n):
    base = (1<<n)-1
    # X-on suffix, or single X-off at a strictly positive position.
    for j in range(n+1):
        yield base^((1<<j)-1)
    for j in range(1,n):
        yield base^(1<<j)


def pairable(S,W):
    spare = 0
    while S:
        x = S&-S
        spare += 1 if W&x else -1
        if spare<0:
            return False
        S ^= x
    return True


def size_bad(S,W,B):
    n = S.bit_count()
    return n>B or (n==B and not pairable(S,W))


def check_pairs(d):
    n = 1<<d
    B = n//2
    all_ = (1<<n)-1
    cases = 0
    for W in range(1<<n):
        if pairable(all_,W):
            continue
        for x in rows(n):
            off = all_^x
            for h in range(n+1):
                y = (1<<h)-1
                pos = x&y
                neg = all_^pos
                weak = W|((y+1)>>1)
                # The very last opening column may be a contact.
                assert size_bad(pos,weak,B) or size_bad(neg,W,B)
                cases += 1
            for j in range(n):
                bit = 1<<j
                # All Y open, except j which may be forced closed.
                if off&bit:
                    pos = x
                    neg = off
                elif not (off>>j):
                    pos = x^bit
                    neg = off|bit
                elif not W&bit:
                    # The exception can also open using one weak root.
                    pos = x
                    neg = off
                else:
                    pos = x^bit
                    neg = off
                neg_weak = W if off&bit else W|bit
                assert size_bad(pos,W|bit,B) or size_bad(neg,neg_weak,B)
                cases += 1
    return cases


@lru_cache(None)
def cuts(n):
    return [(1<<k)-1 for k in range(n+1)]


def children_bad(S,F,W,B):
    return (S.bit_count()+(S&F).bit_count()>B or size_bad(S,W,B))


def check_weighted(d):
    B = 1<<(d-1)
    tested = 0
    for n in range(B+1,2*B):
        a = 2*B+1-n
        full = (1<<a)-1
        all_ = (1<<n)-1
        weak = all_^full
        columns = []
        for h in range(n+1):
            first = (1<<h)-1
            columns.append((first,all_^first,full,weak))
        for j in range(a,n):
            bit = 1<<j
            columns.append((all_^bit,bit,full,weak))
        for c in range(a):
            first = (1<<c)-1
            for high in (0,1):
                Y = all_ if high else full
                Z = full^first if high else all_^first
                columns.append((Y,Z,first,weak|(1<<c)))
        for x in rows(n):
            off = all_^x
            for Y,Z,F,W in columns:
                tested += 1
                if children_bad(x&Y,F,W,B):
                    continue
                # At a cut t retain all closed X before it, all closed Y after.
                for t in cuts(n):
                    S = off&t|Z&~t
                    if children_bad(S,full&t|F&~t,weak&t|W&~t,B):
                        break
                else:
                    raise AssertionError((d,n,a,x,Y,Z,F,W))
    return tested


def check_root():
    count = 0
    for d in range(4,10):
        B = 1<<(d-2)
        for n in range(B+1,2*B-d+2):
            for a in range(n+1):
                # Necessary relations of the two active sides.
                if n-2<=B+a//3 and n-2+a<=2*B:
                    assert 4*n<=5*B+8
                count += 1
    return count


if __name__=="__main__":
    print("unpairable masks with first questions",
          [check_pairs(d) for d in (2,3)])
    print("weighted splits",[check_weighted(d) for d in (3,4,5,6)])
    print("root inequalities",check_root())
