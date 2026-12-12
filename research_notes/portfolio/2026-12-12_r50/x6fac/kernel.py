"""Finite positive-path checks under the locked native path and CWM operators."""
from collections import Counter
import hashlib
from itertools import product
import json
from math import comb, gcd, lcm, prod
from pathlib import Path
import runpy
import sys

if not __debug__:
    raise RuntimeError('Assertions required')
ROOT=Path(__file__).resolve().parents[4]
signed=ROOT/'experiments/x6_signed_native_spatial_v16_20260905/signed_brc.py'
weighted=ROOT/'src/enterprise_math/brc_weighted.py'
assert hashlib.sha256(signed.read_bytes()).hexdigest()=='6f0d79a519c53fed1300b3fabf500c34e30aa46cdd63b409fa6ecc115071ecb4'
assert hashlib.sha256(weighted.read_bytes()).hexdigest()=='4f3e356227a1c964d33a3ddae94922463ba28097a43b8d1b8f6cd9ca5615fc9f'
paths=runpy.run_path(str(signed))
sys.path.insert(0,str(ROOT/'src'))
from enterprise_math import brc_weighted as brc
assert Path(brc.__file__).resolve()==weighted
profile=runpy.run_path(str(Path(__file__).with_name('profile.py')))
ZERO=brc.CWM_ZERO
ONE=brc.cwm_edge(1)
count=Counter()


def expand(state):
    new={}
    for pos,w in state.items():
        for i in range(6):
            step=pos[:i]+(pos[i]+1,)+pos[i+1:]
            p=brc.cwm_propagate(w,ONE)
            new[step]=brc.cwm_recoalesce(new.get(step,ZERO),p)
            count['unit_edges']+=1
    return new


def direct(n,s,D):
    x=[1]+[0]*(len(D)-2)
    support=sorted({0,1,s})
    for _ in range(n):
        b=[0]*(len(x)+s)
        for j,v in enumerate(x):
            for k in support:
                b[j+k]+=v
        for j in range(s-1,-1,-1):
            w=b[len(x)+j]
            for k,v in enumerate(D):
                b[j+k]-=w*v
        x=[t%n for t in b[:len(x)]]
    return x


def paths_to_rows(n,state):
    for s in (1,2,3):
        for r in (4,9,10,12,15):
            fine=[ZERO]*r
            for pos,w in state.items():
                if any(pos[2 if s==1 else 3:]):
                    continue
                j=(pos[1]+s*pos[2])%r
                fine[j]=brc.cwm_recoalesce(fine[j],w)
            a=[w.count%n for w in fine]
            assert sum(w.count for w in fine)==(2 if s==1 else 3)**n
            for d in profile['divs'](r):
                b=[sum(a[i::d])%n for i in range(d)]
                assert b==direct(n,s,[-1]+[0]*(d-1)+[1])
                row=profile['rows'](d)
                # Signs label distinct output ports, not negative path weights.
                signed=[]
                for weights in row:
                    c=[ZERO,ZERO]
                    for j,w in enumerate(fine):
                        z=weights[j%d]
                        if z:
                            t=brc.cwm_propagate(w,brc.cwm_edge(abs(z)))
                            c[z<0]=brc.cwm_recoalesce(c[z<0],t)
                    signed.append(int(c[0].total-c[1].total)%n)
                assert signed==direct(n,s,profile['phi'](d))
                count['paired_quotients']+=1


def lucas(n,p):
    z=1
    while n:
        n,d=divmod(n,p)
        z*=comb(d+5,5)
    return z


def x6():
    state={(0,)*6:ONE}
    for n in range(1,12):
        state=expand(state)
        for pos,m in state.items():
            assert paths['shortest_event_count'](pos)==n
            assert paths['shortest_path_multiplicity'](pos)==m.count==m.total
            assert m.dominant==1 and brc.is_positive_path_realizable(m)
            count['endpoints']+=1
        assert sum(w.count for w in state.values())==6**n
        assert sum(2**sum(x>0 for x in p) for p in state)*15==4*n*(2*n**4+20*n*n+23)
        assert sum(2**sum(x>0 for x in p)*m.count for p,m in state.items())==sum(
            (-1)**(6-j)*comb(6,j)*2**j*j**n for j in range(1,7))
        for p in (2,3,5,7,11):
            assert sum(bool(w.count%p) for w in state.values())==lucas(n,p)
        if n>1:
            paths_to_rows(n,state)
    for n in range(2,257):
        h=0
        z=1
        for j in range(1,n+1):
            z=lcm(z,j)
            h=gcd(h,comb(n,j))
            assert h==n//gcd(n,z)
            count['prefix']+=1


def counterexample():
    a=(0,0,1,1,2,2)
    c=(0,2,1,0,2,1)
    b=(0,0,0,0,1,2)
    def conv(x):
        return [sum(x[i]*b[(j-i)%6] for i in range(6))%3 for j in range(6)]
    def corr(x,k):
        return [sum(x[j]*prod(x[(j+i)%6] for i in t) for j in range(6))%3
                for t in product(range(6),repeat=k-1)]
    assert sorted(a)==sorted(c)
    for k in (2,3):
        assert corr(a,k)==corr(c,k)
    x,y=conv(a),conv(c)
    assert (0 in x)!=(0 in y)
    return x,y


if __name__=='__main__':
    x6()
    print(json.dumps({'counts':count,'conv':counterexample()},sort_keys=True))
