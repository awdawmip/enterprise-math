"""Classify actual two-pivot escapes by public walks. Exercise both positive and negative cases."""
from collections import Counter,defaultdict
from itertools import product
from random import Random
import json
from check import TABLES
from r37_certificate import Segment


def public_summary(s,rules):
    def tag(pos,r):
        visited=set()
        while True:
            if pos==1 and r==0:return 'pivot'
            assert pos in (1,2)
            if (pos,r) in visited:return 'dead'
            visited.add((pos,r))
            op=rules.get(('a' if pos==1 else 'b',r))
            if op is None:return 'dead'
            r,d=op;pos+=d
            if pos==3:return 'escape'
    def first_advance(r):
        path=[]
        while r!=0 and r not in path:
            path.append(r)
            action=rules.get(('a',r))
            if action is None:break
            r,d=action
            if d==1:return r,path
            assert d==0
        return None,path
    A=[tag(1,r) for r in range(s)]
    B=[tag(2,r) for r in range(s)]
    return A,B,[first_advance(r)[0] for r in range(s)]


def full_walk(m,pos):
    r=0;visited=set();states=set();moved=False
    while True:
        if moved:states.add(r)
        if (pos,r) in visited:return False,states
        visited.add((pos,r))
        action=m.rules.get((m.word[pos],r))
        if action is None:return False,states
        r,d=action;pos+=d;moved=True
        if pos==3:return True,states
        assert pos>=0


def audit(s,rules):
    A,B,advance=public_summary(s,rules)
    P={i for i in range(s) if B[i]=='escape'};T={i for i in range(s) if A[i]=='escape'}
    condition=all(A[r]=='dead' for r in P)
    endpoints={};positive={}
    for r,d in product(range(s),(0,1)):
        data=dict(rules);data['a',0]=r,d
        model=Segment('aab',s,data,frozenset())
        (e0,h0),(e1,h1)=(full_walk(model,j) for j in (0,1))
        endpoints[r,d]=e0,e1
        positive[r,d]=(h0,h1)
    for r in range(s):
        exp1=B[r]=='escape'
        assert endpoints[r,1]==(A[r]=='escape' or (A[r]=='pivot' and exp1),exp1)
        assert endpoints[r,0]==((False,False) if advance[r] is None else endpoints[advance[r],1])
    assert condition==all(not(x and y) for x,y in endpoints.values())
    if not condition:return None
    assert P.isdisjoint(T) and 0 not in P|T
    forest={}
    for pos,region in [(1,T),(2,P)]:
        for r in region:
            t,d=rules['a' if pos==1 else 'b',r]
            if pos+d==3:forest[r]=None
            else:
                assert t in (T if pos+d==1 else P)
                forest[r]=t
    def ancestors(r):
        path=set()
        while r is not None:
            assert r not in path
            path.add(r);r=forest[r]
        return path
    escape_masks=[positive[r,1][1] for r in sorted(P)]+[positive[r,0][1] for r in sorted(T)]
    labels=sorted(P)+sorted(T)
    assert all(mask==ancestors(r) for mask,r in zip(escape_masks,labels))
    assert len(set(map(frozenset,escape_masks)))==len(T)+len(P)
    m1=len(T)+len(P);m0=len(T)+sum(t in T for t in advance)
    sizes=Counter(endpoints.values());sizes[False,False]+=1
    assert sizes[False,True]==m1 and sizes[True,False]==m0 and sizes[False,False]==2*s+1-m1-m0
    max_panel=1+min(4,sizes[False,False]//2)+min(4,len(P)+1,m1//2)+min(4,len(T)+1,m0//2)
    u=s-len(P)-len(T)
    sharp_large_bound=1+min(4,u+1,sizes[False,False]//2)+min(4,len(P)+1,m1//2)+min(4,len(T)+1,m0//2)
    # Each base is an inward action. A stay with its first public movement to that
    # base simply prepends a stationary chain to each of its positive supports.
    for key in range(s):
        group=[(key,1)]+[(r,0) for r,u in enumerate(advance) if u==key]
        for f in range(1<<s):
            F={i for i in range(s) if f>>i&1}
            bits=lambda act:(bool(positive[act][0]&F),bool((positive[act][1]|{0})&F))
            base=bits((key,1))
            assert all(bits(a) in (base,(True,True)) for a in group)
    return dict(T=sorted(T),P=sorted(P),forest_parent=forest,
                active_class_counts=[sizes[k] for k in [(False,False),(False,True),(True,False)]],
                depth_two_conditional_fixed_upper=max_panel,sharp_s_ge_8_upper=sharp_large_bound)


def main():
    examples={}
    for s,codes in sorted(TABLES.items()):
        actions=[None]+list(product(range(s),(-1,0,1)))
        rules={k:actions[v] for k,v in zip(product('ab',range(s)),codes) if v}
        examples[s]=audit(s,rules)
        assert examples[s] is not None
    rng=Random(48031);counts=Counter()
    for s in range(3,8):
        for j in range(64):
            z=rng.randrange(s)
            a=[None]+list(product(range(s),(0,1)))
            b=[None,(z,1)]+list(product(range(s),(-1,0)))
            table={('a',r):rng.choice(a) for r in range(1,s)}
            table.update({('b',r):rng.choice(b) for r in range(s)})
            table['b',rng.randrange(s)]=(z,1)
            rules={k:v for k,v in table.items() if v is not None}
            counts['no_joint' if audit(s,rules) else 'has_joint']+=1
    return dict(witnesses=examples,random_public_right_exit_tables=counts)


if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
