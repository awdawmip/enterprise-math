"""Positive H5 carriers, exact Hermite coefficients and the six sign chains."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from math import comb, factorial
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("keep assertions enabled")

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent/"brc_h5"/"check.py"
DIGEST = "5b6dea24737e3573b83ee0d9b8a2a1e949acef8873450292725776c830544977"
assert sha256(ORIGINAL.read_bytes()).hexdigest()==DIGEST
sys.path.insert(0,str(ORIGINAL.parent))
import check as base

RHO = (F(-1),F(-1,2),F(0),F(1,2),F(3,4),F(1))
AX = range(6)
KS = range(1,6)
SIGNS = (-1,1)


@lru_cache(None)
def gram(k):
    """d^2 times the six by six Gram matrix for k observed coordinates."""
    d=6-k
    return tuple(tuple(d*d*(6*int(i==j)-1) if min(i,j)<k else k*d
                       for j in AX) for i in AX)


@lru_cache(None)
def information(k):
    d=6-k
    g=gram(k)
    J=F(sum(g[i][j]**3 for i,j in product(AX,repeat=2)),6**3*d**6)
    I=0
    for i,j,u,v in product(AX,repeat=4):
        for a in range(4):
            I += (36*comb(3,a)**2*(g[i][u]*g[j][v])**a*
                  (g[i][v]*g[j][u])**(3-a))
    return J,F(I,72**2*6**4*d**12)


@lru_cache(None)
def score(n,T):
    """n^(3/2) U(H/sqrt n), n^3 B(H/sqrt n). T = (6H_i) observed."""
    k=len(T)
    d=6-k
    g=gram(k)
    t=tuple(x*d for x in T)+(-sum(T),)*d
    w=[]
    for i in AX:
        l,v=t[i],n*g[i][i]
        w.append((1,l,l*l-v,l**3-3*v*l))
    U=F(sum(x[3] for x in w),36*d**3)
    total=0
    for i,j in product(AX,repeat=2):
        total += sum((-n*g[i][j])**a*factorial(a)*comb(3,a)**2*
                     w[i][3-a]*w[j][3-a] for a in range(4))
    B=F(total,72*6**2*d**6)
    if k==5:
        q,s3,s4=(F(sum(x**j for x in t),6**j) for j in (2,3,4))
        assert U==6*s3
        assert B==18*s3*s3-27*n*s4+F(9,2)*n*q*q+6*n*n*q-F(5,3)*n**3
    return U,B


def one_step(k):
    return sum(score(1,tuple(6*int(i==j)-1 for j in range(k)))[1] for i in AX)/6


def direct():
    """For each sign history use actual EffectHistogram.then and evaluate."""
    constants={k:(*information(k),one_step(k)) for k in KS}
    words=axis_paths=checks=0
    words_by_size={}
    for n in (1,2,3):
        same_count={}
        weights=defaultdict(dict)
        for word in product(SIGNS,repeat=n):
            a=word.count(1)
            branch=base.UNIT
            for e in word:
                branch=branch.then(base.STEPS[e])
            full=branch.evaluate(base.ZERO)
            assert sum(b.count for b in full.values())==6**n
            S=sum(word)
            observed={}
            for x,b in full.items():
                assert b.entries==((F(1,6**n),b.count),)
                assert sum(x)==S and all(i.denominator==1 for i in x)
                t=tuple(6*int(i)-S for i in x)
                assert not sum(t) and all((i-n+2*a)%6==0 for i in t)
                assert t not in observed
                observed[t]=b.count
            assert same_count.setdefault(a,observed)==observed
            for k in KS:
                J,I,beta=constants[k]
                u=v=F(0)
                for t,count in observed.items():
                    x,y=score(n,t[:k])
                    u+=x*count
                    v+=y*count
                assert u==J*S*6**n
                assert v==(n*beta+I*(S*S-n))*6**n
                checks+=1
            words+=1
            axis_paths+=6**n
            for rho in RHO:
                wt=F(1,2)
                for s,t in zip(word,word[1:]):
                    wt*=F(1+rho*s*t,2)
                if wt:
                    key=(a,word[-1])
                    weights[rho][key]=weights[rho].get(key,F(0))+wt
        words_by_size[n]=weights
    info={str(k):dict(zip(("cubic","sixth","one_step_bias"),map(str,constants[k]))) for k in KS}
    return {"words":words,"labeled_axis_and_word_paths":axis_paths,"word_coordinate_checks":checks,
            "information":info,"cached_scores":score.cache_info().currsize}, words_by_size


def sign_recurrence(replay):
    """On the terminal word quotient keep (positive count,last sign) and multiplicities."""
    result={}
    for rho in RHO:
        t=(1+rho)/2
        h=t.numerator
        d=t.denominator
        states={(0,-1):(1,1),(1,1):(1,1)}
        den=2
        snapshots=[]
        v=F(0)
        corr=F(0)
        for n in range(1,129):
            corr=rho*(1+corr) if n>1 else F(0)
            v+=1+2*corr
            assert sum(x for x,_ in states.values())==den
            assert sum(y for _,y in states.values())==(2**n if abs(rho)<1 else 2)
            assert sum(x*(2*a-n)**2 for (a,_),(x,_) in states.items())==v*den
            if n in replay:
                assert {z:F(x,den) for z,(x,_) in states.items()}==replay[n][rho]
            if rho!=1:
                assert v==n*(1+rho)/(1-rho)-2*rho*(1-rho**n)/(1-rho)**2
            res=[sum(x for (a,_),(x,_) in states.items() if a%3==r) for r in range(3)]
            if abs(rho)==1:
                supp=({n%3,0} if rho==1 else {n//2%3,((n+1)//2)%3})
                assert {i for i,x in enumerate(res) if x}==supp
            if n in (16,128):
                snapshots.append({"n":n,"S_variance":str(v),
                                  "residue_law":[str(F(x,den)) for x in res]})
            nxt={}
            for (a,s),(m,l) in states.items():
                for u in SIGNS:
                    w=h if u==s else d-h
                    if w:
                        z=(a+int(u==1),u)
                        x,y=nxt.get(z,(0,0))
                        nxt[z]=(x+m*w,y+l)
            states=nxt
            den*=d
        result[str(rho)]=snapshots
    return result


def radial():
    I=information(5)[1]
    A=[1]
    for i in range(6):
        A.append(A[-1]*(5+2*i))
    def contract(x,y):
        return sum(b*c*A[i+j] for i,b in enumerate(x) for j,c in enumerate(y))
    raw=[-A[3],0,0,1]
    opt=[-315,189,-27,1]
    assert all(contract(opt,[0]*i+[1])==0 for i in range(3))
    assert contract(raw,raw)==576450 and contract(opt,opt)==15120
    return {"information_ratio_full_over_raw":str(I*contract(raw,raw)/80**2),
            "information_ratio_full_over_corrected":str(I*contract(opt,opt)/80**2)}


if __name__ == "__main__":
    exact,replay=direct()
    print(json.dumps({"source_sha256":base.PIN,"adapter_sha256":DIGEST,
                      "direct":exact,"radial":radial(),"sign":sign_recurrence(replay)},
                     sort_keys=True,indent=2))
