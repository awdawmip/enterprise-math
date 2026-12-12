"""Minimax integer labels with positive odd valuations at 3 and 5.
Usage: python3 -B fixed_labels.py C [depth] [--tree]
C is the positive rational 2*lambda/15. Nodes are [offset,no,yes].
"""
from argparse import ArgumentParser
from fractions import Fraction
from json import dumps


def capacity(d):
    return 0 if d<=1 else (1<<(d-1))-d+1


def slots(d):
    return tuple(max(1,(1<<k)-1) for k in reversed(range(d-1)))


def depth_for(K):
    d = 1
    while capacity(d)<K:
        d += 1
    return d


def widths(C):
    if C<=0:
        raise ValueError("C must be positive")
    x = y = 1
    a = 0
    while 3*x<C:
        a += 1
        x *= 3
    out = []
    while y<C:
        while x*y>=C:
            a -= 1
            x //= 3
        out.append(a)
        y *= 5
    return tuple(out)


class Instance:
    def __init__(self,C):
        self.a = widths(C)
        self.K = len(self.a)
        self.x = tuple(3**(2*h+1) for h in self.a)
        self.y = tuple(5**(2*j+1) for j in range(self.K))

    def cost(self,left,right):
        # Intervals are inclusive. Empty slots have zero cost.
        return 0 if right<left else self.x[left]*self.y[right]

    def layout(self,d):
        K = self.K
        if d<1 or capacity(d)<K:
            raise ValueError("insufficient depth")
        if d>=K+1:
            return [(i,i) for i in range(K)]
        caps = slots(d)
        end = (1<<len(caps))-1
        dp = [[0]]

        def choices(mask,j):
            for i,limit in enumerate(caps):
                if not mask>>i&1:
                    continue
                arr = dp[mask^(1<<i)]
                left = max(0,j+1-len(arr))
                right = min(limit,j)
                if left>right:
                    continue
                # Cost of the last u items increases; the optimum on
                # the previous j-u items decreases. Check both neighbors.
                a,b = left,right+1
                while a<b:
                    u = (a+b)//2
                    if self.cost(j-u,j-1)>=arr[j-u]:
                        b = u
                    else:
                        a = u+1
                for u in (a-1,a):
                    if left<=u<=right:
                        yield max(self.cost(j-u,j-1),arr[j-u]),i,u

        for mask in range(1,end+1):
            size = min(K,sum(c for i,c in enumerate(caps) if mask>>i&1))
            dp.append([0]+[min(choices(mask,j))[0] for j in range(1,size+1)])
        plan = [None]*len(caps)
        j,mask = K,end
        while j:
            cost,i,u = min(choices(mask,j))
            if u:
                plan[i] = (j-u,j-1)
            j -= u
            mask ^= 1<<i
        result = [p for p in plan if p is not None]
        assert max(self.cost(*p) for p in result)==dp[end][K]
        return result

    def tree(self,plan):
        def block(left,right):
            def split(lo,hi):
                if lo==hi:
                    if lo==left or lo>right:
                        return "F"
                    return [self.cost(lo,lo),"N","F"]
                j = (lo+hi)//2
                offset = 0 if j==right else 9*self.cost(left,j)
                return [offset,split(j+1,hi),split(lo,j)]
            return split(left,right+1) if left<right else "F"

        node = [0,"F","N"]
        for left,right in reversed(plan):
            node = [self.cost(left,right),node,block(left,right)]
        return node


def summary(C,depth=None,tree=False):
    case = Instance(C)
    d = depth if depth is not None else depth_for(case.K)
    plan = case.layout(d)
    result = dict(K=case.K,depth_limit=d,blocks=plan,
                  max_offset=max((case.cost(*x) for x in plan),default=0),
                  sufficient_e=max(case.K,case.a[0]+2 if case.a else 1))
    if tree:
        result["tree"] = case.tree(plan)
    return result


if __name__=="__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("C",type=Fraction)
    parser.add_argument("depth",nargs="?",type=int)
    parser.add_argument("--tree",action="store_true")
    args = parser.parse_args()
    print(dumps(summary(args.C,args.depth,args.tree),separators=(",",":")))
