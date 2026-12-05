"""A trajectory check of the four possible states of the left exit's public gateway."""
from collections import Counter
from itertools import product
import json
from random import Random
from r43_probes import Experiment
from r37_certificate import produce


def cut_gate(rules,z):
    seen=set()
    pos,state=0,z
    while True:
        if pos<2 and state==0:return 'physical' if pos==0 else 'internal'
        if (pos,state) in seen:return 'terminal'
        seen.add((pos,state))
        rule=rules.get(('a' if pos<2 else 'b',state))
        if rule is None:return 'terminal'
        state,d=rule;pos+=d
        if not 0<=pos<3:
            assert pos==-1 and state==z
            return 'exit'


def run():
    rng=Random(47461);counts=Counter();full=Counter()
    for s in (3,4,5,6):
        for j in range(128):
            z=j%s
            left=[None,(z,-1)]+list(product(range(s),(0,1)))
            center=[None]+list(product(range(s),(-1,0)))
            t={('a',r):rng.choice(left) for r in range(1,s)}
            t.update({('b',r):rng.choice(center) for r in range(s)})
            t['a',rng.randrange(1,s)]=(z,-1)
            t={k:v for k,v in t.items() if v is not None}
            g=cut_gate(t,z);counts[g]+=1
            e=Experiment('aab',s,t,'a',0)
            for a,move in enumerate(e.actions):
                if move and move[1]==-1 and move[0]!=z:continue
                (end0,_,p),(end1,h,_)=e.profiles[a]
                if g in ('terminal','internal'):assert not end1
                if g=='physical' and end1:
                    assert end0 and not(p&~h)
                if j%16==0:
                    for f in range(1<<s):
                        packet=produce(e.model(a,f))
                        assert e.read(packet)==e.signature(a,f)
                        full[g]+=1
    assert min(counts.values())>0 and len(counts)==4
    return dict(tables=dict(counts),checked_native_packets=dict(full))


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
