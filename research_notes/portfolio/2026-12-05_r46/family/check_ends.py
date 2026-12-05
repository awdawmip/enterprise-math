"""Endpoint theorem, by all public source tables at 3 and 4 states and all masks on selected native tables."""
from itertools import permutations,product
from collections import Counter
from random import Random
import json
from r43_probes import Experiment,Design
from r37_certificate import produce


def classified(a):
    # q=0. A qualifying rooted tree has either s-1 successive ancestors or a chain
    # terminating in exactly two siblings. Construct all its paths directly from a.
    s=len(a)
    parent=[None]
    for op in a[1:]:
        if op is None or op[1]!=0:return False
        parent.append(op[0])
    children=[[] for _ in a]
    for v in range(1,s):
        children[parent[v]].append(v)
    seen=set();v=0
    while v not in seen:
        seen.add(v)
        nxt=children[v]
        if len(nxt)==1:v=nxt[0];continue
        if not nxt:return len(seen)==s
        return len(nxt)==2 and not any(children[u] for u in nxt) and len(seen)+2==s
    return False


def test_word(word,s,a,b,native):
    table={k:v for k,v in zip(product('ab',range(s)),a+b) if v is not None}
    e=Experiment(word,s,table,'a',0)
    d=Design(e)
    fixed=d.fixed()
    assert (len(fixed)==s)==classified(a)
    if len(fixed)==s:assert d.adaptive()[0]==s.bit_length()
    packets=0
    if native:
        for f in range(1<<s):
            patterns={}
            for idx in range(len(e.actions)):
                p=produce(e.model(idx,f));obs=e.signature(idx,f)
                assert e.read(p)==obs
                assert patterns.setdefault(obs,p)==p
                packets+=1
    return len(fixed),packets


def main():
    rng=Random(46273);out={}
    for s in (3,4):
        acts=[None]+list(product(range(s),(-1,0,1)))
        summaries={}
        for word in ('aba','abba'):
            cnt=Counter();raw=0
            for i,rest in enumerate(product(acts,repeat=s-1)):
                a=[None,*rest];b=[rng.choice(acts) for _ in range(s)]
                cost,checked=test_word(word,s,a,b,classified(a) or i%127==0)
                cnt[cost]+=1;raw+=checked
            summaries[word]=dict(fixed_cost_counts=cnt,checked_native_packets=raw)
        out[s]=summaries
    return out


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))
