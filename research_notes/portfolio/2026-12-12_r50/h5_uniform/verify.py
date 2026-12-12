"""Exact checks on positive BRC packets, run distributions and parity characters."""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import comb
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("keep assertions enabled")

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent/"brc_h5"/"check.py"
DIGEST = "5b6dea24737e3573b83ee0d9b8a2a1e949acef8873450292725776c830544977"
assert sha256(ORIGINAL.read_bytes()).hexdigest()==DIGEST
sys.path.insert(0,str(ORIGINAL.parent))
import check as base


def packets():
    tests=0
    for n in range(1,4):
        for a in range(n+1):
            branch=base.UNIT
            for s in [1]*a+[-1]*(n-a):
                branch=branch.then(base.STEPS[s])
            full=branch.evaluate(base.ZERO)
            assert sum(z.count for z in full.values())==6**n
            for pair in combinations(range(4),2):
                i,j=pair
                k,l=(u for u in range(4) if u not in pair)
                plain,extra=defaultdict(int),defaultdict(int)
                for x,weight in full.items():
                    assert weight.entries==((F(1,6**n),weight.count),)
                    y=[int(v)-a//3 for v in x]
                    assert sum(x)==2*a-n
                    signs=[1-2*(v%2) for v in y]
                    count=weight.count*(signs[i]+signs[j])
                    w=y[i]+y[j]
                    plain[w]+=count
                    extra[w]+=count*signs[k]*signs[l]
                assert {w:v for w,v in plain.items() if v}=={-2*(a//3):2*(-1)**(a//3)*4**n}
                assert not any(extra.values())
                tests+=1
    categories={}
    for e in product((-1,1),repeat=4):
        norm=0
        for i,j in combinations(range(4),2):
            k,l=(u for u in range(4) if u not in (i,j))
            norm+=F(abs(e[i]+e[j]),2)*(1-F(e[k]*e[l],3))
        r=min(e.count(1),e.count(-1))
        assert categories.setdefault(r,norm/6)==norm/6
    assert categories=={0:F(2,3),1:F(2,3),2:F(2,9)}
    return {"pair_tests":tests,"four_weights":[str(categories[i]) for i in range(3)]}


def witness():
    table={base.ZERO:[1,0]}
    result=[]
    for m in range(1,9):
        n=3*m
        table=base.triple(table)
        assert sum(e for e,o in table.values())==sum(o for e,o in table.values())==432**m//2
        ratios=[]
        for k in range(1,6):
            obs=defaultdict(int)
            for y,(e,o) in table.items():
                assert sum(y)==-n
                for z in combinations(y,k):
                    obs[z]+=e-o
            ratios.append(F(sum(map(abs,obs.values())),comb(6,k)*128**m))
        assert all(u<=v for u,v in zip(ratios,ratios[1:]))
        assert ratios[0]>=1 and ratios[3]>=F(3,2)
        assert ratios[-1]==F(sum(abs(e-o) for e,o in table.values()),128**m)
        result.append({"n":n,"orbits":len(table),"normalized_tv":[str(x) for x in ratios]})
    return result


def flips(old):
    new=defaultdict(int)
    for (a,s,r),count in old.items():
        for z in (-1,1):
            new[a+int(z==1),z,r+int(z!=s)]+=count
    return new


def cosine(s):
    return F((2,1,-1,-2,-1,1)[s%6],2)


def check_signs():
    paths={(1,1,0):1,(0,-1,0):1}
    tested=rows=0
    for n in range(2,49):
        paths=flips(paths)
        assert sum(paths.values())==2**n
        by_flip=[[0]*(n+1) for _ in range(n)]
        for (a,last,r),count in paths.items():
            by_flip[r][a]+=count
        Q=[]
        for r,y in enumerate(by_flip):
            j=(r+1)//2
            assert sum(y)==2*comb(n-1,r)
            actual=[F(c,sum(y)) for c in y]
            if r==0:
                assert actual[0]==actual[n]==F(1,2)
            else:
                expected=[F(0)]*(n+1)
                for a in range(j,n-j+1):
                    expected[a]=F(comb(a-1,j-1)*comb(n-a-1,j-1),comb(n-1,2*j-1))
                assert actual==expected
            if j==len(Q):
                Q.append(actual)
            assert Q[j]==actual
            rows+=1
        V=[sum(x*(2*a-n)**2 for a,x in enumerate(row)) for row in Q]
        assert V==[F(n*(n-2*j),2*j+1) for j in range(len(Q))]
        for j in range(1,len(Q)):
            b=n-2*j
            gain=V[j-1]-V[j]
            assert gain==F(2*n*(n+1),(2*j-1)*(2*j+1))
            assert sum(abs(x-y) for x,y in zip(Q[j],Q[j-1]))<=4*gain/(b+1)
            if j>1:
                for a,(x,y) in enumerate(zip(Q[j-1],Q[j])):
                    assert (x-y)*((b+2)**2-V[j-1])==x*((2*a-n)**2-V[j-1])
        if n not in (2,3,4,5,6,12,23,24,47,48):
            continue
        for t in (F(0),F(1,97),F(1,4),F(1,2),F(3,4),F(1)):
            p=[F(0)]*(n+1)
            dt=[F(0)]*(n+1)
            for r,y in enumerate(by_flip):
                b=n-1-r
                wt=t**b*(1-t)**r/2
                der=((b*t**(b-1)*(1-t)**r if b else 0)-
                     (r*t**b*(1-t)**(r-1) if r else 0))/2
                for a,v in enumerate(y):
                    if v:
                        p[a]+=v*wt
                        dt[a]+=v*der
            assert sum(p)==1 and sum(dt)==0
            alt=[F(0)]*(n+1)
            for b in range(n%2,n-1,2):
                j=(n-b)//2
                w=(n-1)*comb(n-2,b)*t**b*(1-t)**(n-2-b)
                for a in range(n+1):
                    alt[a]+=w*(Q[j-1][a]-Q[j][a])
            assert dt==alt
            M,N,dM,dN=F(1),F(1,2),F(0),F(0)
            for _ in range(n-1):
                M,N,dM,dN=N,t*N+(1-2*t)*M,dN,N-2*M+t*dN+(1-2*t)*dM
            assert N==sum(cosine(2*a-n)*x for a,x in enumerate(p))
            assert dN==sum(cosine(2*a-n)*x for a,x in enumerate(dt))
            assert all(3*sum(p[r::3])==1+2*cosine(n-2*r)*N for r in range(3))
            tested+=1
    return {"maximum_n":48,"conditional_flip_rows":rows,"transition_derivative_tests":tested}


if __name__=="__main__":
    print(json.dumps({"source_sha256":base.PIN,"adapter_sha256":DIGEST,
                      "packets":packets(),"witness":witness(),"signs":check_signs()},
                     sort_keys=True,indent=2))
