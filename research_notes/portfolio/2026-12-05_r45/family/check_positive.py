"""Native byte and literal six-channel checks of the length-three witness and the parameter family."""
from collections import defaultdict
from itertools import combinations,product
from math import comb
import json
from r37_certificate import produce,verify,entry_width
from r43_probes import Experiment,Design


def walk(model,pos,r,b):
    reached=set();seen=set()
    while (pos,r,b) not in seen:
        seen.add((pos,r,b))
        if r in model.accepting:reached.add(('A',b))
        act=model.rules.get((model.word[pos],r))
        if act is None:break
        r,d=act;pos+=d;b=1
        if not 0<=pos<len(model.word):
            reached.add(('X',int(pos>=len(model.word)),r,1));break
    return reached


def literal(m):
    s=m.states;n=len(m.word);h=(s*n+7)//8
    data=bytearray(2*h)
    for v in range(s*n):
        ans=walk(m,*divmod(v,s),0)
        if any(z[0]=='X' for z in ans):data[v//8]|=1<<(v%8)
        if ans & {('A',0),('A',1)}:data[h+v//8]|=1<<(v%8)
    entries={}
    for side,r,b in product((0,1),range(s),(0,1)):
        ans=walk(m,side*(n-1),r,b);entries[('I',side,r,b)]=ans
        if not b:
            e=next((1+z[1]*s+z[2] for z in ans if z[0]=='X'),0)
            v=4*e+2*int(('A',0) in ans)+int(('A',1) in ans)
            data.extend(v.to_bytes(entry_width(s),'little'))
    return bytes(data),entries


def all_packets(e):
    out=[]
    for i in range(len(e.actions)):
        row=[]
        for f in range(1<<e.s):
            m=e.model(i,f);packet=produce(m);ind,expected=literal(m)
            assert packet==ind
            v=verify(m,packet)
            assert all(v.outputs(key)==val for key,val in expected.items())
            assert e.read(packet)==e.signature(i,f)
            row.append(packet)
        out.append(row)
    return out


def short_witness(s):
    if s == 5:
        pub={('a',1):(3,0),('a',2):(1,1),('a',3):(2,1),('a',4):(1,-1),
             ('b',1):(0,0),('b',2):(2,1),('b',4):(1,-1)}
        pairs=((0,2),(5,11),(5,15),(6,8),(9,11))
        first=2
    else:
        assert s==6
        pub={('a',1):(5,1),('a',2):(4,1),('a',3):(2,1),('a',5):(0,1),
             ('b',0):(3,-1),('b',2):(4,0),('b',4):(3,1),('b',5):(1,-1)}
        pairs=((3,11),(5,18),(8,15),(9,11),(0,14),(3,17))
        first=1
    e=Experiment('aab',s,pub,'a',0);rows=all_packets(e)
    groups=defaultdict(list)
    for i,row in enumerate(rows):groups[tuple(row)].append(i)
    assert list(groups.values())==e.classes
    constraints=[];used=set()
    for a,b in pairs:
        seps={f for f in range(1<<s) if rows[a][f]!=rows[b][f]}
        assert seps and not used.intersection(seps)
        used.update(seps);constraints.append([a,b,sorted(seps)])
    panel=[1<<i for i in range(s)]
    assert len({tuple(r[f] for f in panel) for r in rows})==len(groups)
    by_packet=defaultdict(list)
    for i,r in enumerate(rows):by_packet[r[first]].append(i)
    tree=[]
    for p,cands in sorted(by_packet.items()):
        classes={e.class_of[i] for i in cands}
        branch=dict(packet=p.hex(),actions=cands)
        if len(classes)>1:
            probe=next(f for f in range(1<<s) if len({rows[i][f] for i in cands})==len(classes))
            second=defaultdict(list)
            for i in cands:second[rows[i][probe].hex()].append(i)
            branch.update(second_F=probe,second_packets=dict(second))
        tree.append(branch)
    d=Design(e);assert len(d.fixed())==s and d.adaptive()[0]==2
    # For five states, replay every smaller fixed panel directly against the stored pairs.
    challenged=0
    for n in range(s if s==5 else 0):
        for P in combinations(range(1<<s),n):
            a,b=next((a,b) for a,b,allowed in constraints if not set(P).intersection(allowed))
            assert all(rows[a][f]==rows[b][f] for f in P);challenged+=1
    return dict(word='aab',states=s,public_table=[[c,i,*v] for (c,i),v in sorted(pub.items())],actions=e.actions,
                classes=e.classes,disjoint_probe_requirements=constraints,fixed_panel_masks=panel,
                first_F=first,tree=tree,packets=len(rows)*(1<<s),individually_replayed_smaller_panels=challenged,smaller_panels_covered=sum(comb(1<<s,k) for k in range(s)),
                raw_cells=len(rows)*(1<<s)*e.N,named_entries=len(rows)*(1<<s)*4*s)


def parameter(s):
    m=s-1; q=m;G=(1<<m)-1
    rules={(c,i):((i+1)%m,1) for c,i in product('ab',range(m))};rules['b',q]=(0,-1)
    e=Experiment('aba'+'b'*(m-3),s,rules,'a',q);rows=all_packets(e)
    assert len({tuple(r) for r in rows})==len(e.actions)==3*s+1
    used=set();separators=[]
    around=lambda i:set((i-x)%m for x in range(3))
    for i in range(m):
        a=e.actions.index((i,0));b=e.actions.index(((i+1)%m,1))
        actual={F for F in range(1<<s) if rows[a][F]!=rows[b][F]}
        theoretic={F for F in range(1<<s) if F>>i&1 and ((F&G)==1<<i or (not F>>q&1 and F&~sum(1<<x for x in around(i))==0))}
        assert actual==theoretic and not(actual&used)
        used.update(actual);separators.append(len(actual))
    a=e.actions.index((0,0));c=e.actions.index((q,1))
    assert [F for F in range(1<<s) if rows[a][F]!=rows[c][F]]==[1<<q] and (1<<q) not in used
    fixed=[1<<i for i in range(s)];assert len({tuple(row[f] for f in fixed) for row in rows})==3*s+1
    def left_obs(packet):
        pos=2*e.h+q*e.b;v=int.from_bytes(packet[pos:pos+e.b],'little')
        return v//4,v&1
    for idx,(act,r) in enumerate(zip(e.actions,rows)):
        end,p=left_obs(r[1<<q])
        if not end:pred=(q,0) if p else None
        elif end<=s:pred=(end-1,-1)
        else:
            i=end-s-1
            if i==0 and p:pred=(q,1)
            else:
                pivot=e.pivots[1];yes=r[1<<i][e.h+pivot//8]>>(pivot%8)&1
                pred=(i,0) if yes else ((i+1)%m,1)
        assert pred==act
    return dict(s=s,word=e.word,n=len(e.word),f=s,d=2,classes=len(e.classes),
                native_packets=len(rows)*(1<<s),raw_cells=len(rows)*(1<<s)*e.N,named_entries=len(rows)*(1<<s)*4*s,
                marker_pair_number_of_separating_subsets=separators,special_pair_separating_masks=[1<<q])


if __name__=='__main__':
    print(json.dumps(dict(five=short_witness(5),six=short_witness(6),family=[parameter(s) for s in range(6,10)]),indent=2,sort_keys=True))
