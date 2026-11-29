from itertools import permutations,product
from math import comb,factorial
from collections import Counter

def parity(p):return sum(x>y for i,x in enumerate(p) for y in p[i+1:])%2
P=[p for p in permutations(range(6)) if parity(p)==0]
# Independent recurrence for previously published orbit count.
H=[0]*9; B=[0]*9
h={0:1}; b={0:1}
for n in range(9):
    H[n]=sum(h.values());B[n]=sum(b.values())
    nh=Counter();nb=Counter()
    for a,v in h.items():
        nh[a]+=2*a*v
        if a<6:nh[a+1]+=(2 if a==4 else 1)*v
    for a,v in b.items():
        nb[a]+=2*a*v
        if a<6:nb[a+1]+=v
    h,b=nh,nb
assert H==[1,1,3,11,49,258,1570,10900,85312]
assert B==[1,1,3,11,49,257,1539,10298,75848]
# Direct finite orbit traversal on ordered distinct signed suffix axes.
# Fix prefix +e1,...,+ea. Its H stabilizer acts by even permutations
# and independent signs on unused axes; use all such transformations
# to flood each orbit exactly once. Suffix orbit representative is
# +e1,...,+eb (other orientation at b>=5 is tested too).
def expected(a,b,r):
    k=a+b-r
    M=comb(a,r)*comb(b,r)*factorial(r)*2**r
    if max(a,b)<=4:return M*(1+(k>=5))
    if min(a,b)>=5:
        assert M%2==0
        return M//2
    return M

def direct(a,b,orient):
    u=list(range(b))
    if orient:u[0],u[1]=u[1],u[0]
    Y={tuple((p[i]+1)*s for i,s in zip(u,sg)) for p in P for sg in product((-1,1),repeat=b)}
    unused=list(range(a+1,7))
    # Adjacent 3-cycles generate A_n; individual sign flips generate C2^n.
    generators=[]
    for i in unused:generators.append({i:-i})
    for i in range(len(unused)-2):
        x,y,z=unused[i:i+3];generators.append({x:y,y:z,z:x})
    def action(w,g):return tuple((1 if x>0 else -1)*g.get(abs(x),abs(x)) for x in w)
    count=Counter();visited=0
    while Y:
        w=Y.pop();stack=[w];r=sum(abs(x)<=a for x in w);count[r]+=1;visited+=1
        while stack:
            v=stack.pop()
            for g in generators:
                z=action(v,g)
                if z in Y:Y.remove(z);stack.append(z);visited+=1
    for r in range(max(0,a+b-6),min(a,b)+1):assert count[r]==expected(a,b,r),(a,b,r,orient,count[r],expected(a,b,r))
    return sum(count.values()),visited

matrix=[];states=0;cases=0
for a in range(7):
    row=[]
    for b in range(7):
        n,v=direct(a,b,0);row.append(n);states+=v;cases+=1
        if b>=5:
            n2,v=direct(a,b,1);assert n2==n;states+=v;cases+=1
    matrix.append(row)
print('H',H,'B',B)
print('cases',cases,'suffix states traversed',states)
for row in matrix:print(row)
