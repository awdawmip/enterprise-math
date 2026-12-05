"""Native R37 byte certificates and a separate literal six-channel observer."""
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json
from r37_certificate import Segment, produce, verify, entry_width
from r43_probes import Experiment

TABLES={
    11:[0,18,12,9,8,3,14,15,30,27,21, 10,19,22,23,25,4,20,28,32,31,12],
    10:[0,18,12,9,8,3,14,15,21,27, 10,8,22,23,25,4,29,28,12,0],
}


def trajectory(m,pos,state,prior):
    seen=set()
    events=set()
    while (pos,state,prior) not in seen:
        seen.add((pos,state,prior))
        if state in m.accepting:
            events.add(('A',prior))
        step=m.rules.get((m.word[pos],state))
        if step is None:break
        state,d=step
        pos+=d;prior=1
        if pos<0 or pos>=len(m.word):
            events.add(('X',int(pos>=0),state,1))
            break
    return events


def literal(m):
    s,n=m.states,len(m.word)
    stride=(s*n+7)//8
    packet=bytearray(2*stride)
    for pos,r in product(range(n),range(s)):
        v=pos*s+r;events=trajectory(m,pos,r,0);bit=1<<(v%8)
        if any(x[0]=='X' for x in events):packet[v//8]|=bit
        if events & {('A',0),('A',1)}:packet[stride+v//8]|=bit
    entries={}
    for side,r,prior in product(range(2),range(s),range(2)):
        events=trajectory(m,side*(n-1),r,prior)
        entries[('I',side,r,prior)]=events
        if not prior:
            exit_id=next((1+v[1]*s+v[2] for v in events if v[0]=='X'),0)
            packed=4*exit_id+2*int(('A',0) in events)+int(('A',1) in events)
            packet.extend(packed.to_bytes(entry_width(s),'little'))
    return bytes(packet),entries


def disjoint_requirements(rows,s):
    by_state=[[] for _ in range(s)]
    for a,b in combinations(range(len(rows)),2):
        separated=sum(1<<f for f,(u,v) in enumerate(zip(rows[a],rows[b])) if u!=v)
        singles=[r for r in range(s) if separated>>(1<<r)&1]
        if len(singles)==1:
            by_state[singles[0]].append((a,b,separated))
    def choose(r,used):
        if r==s:return []
        for a,b,masks in by_state[r]:
            if masks&used:continue
            rest=choose(r+1,used|masks)
            if rest is not None:return [(a,b,masks)]+rest
        return None
    choices=choose(0,0)
    assert choices is not None
    return [dict(pair=[a,b],separating_masks=[f for f in range(1<<s) if masks>>f&1])
            for a,b,masks in choices]


def decision_tree(rows,s):
    for f in range(1<<s):
        groups=defaultdict(list)
        for a,row in enumerate(rows):groups[row[f]].append(a)
        branches=[]
        for p,actions in sorted(groups.items()):
            record=dict(packet=p.hex(),actions=actions)
            if len(actions)>1:
                follow=next((g for g in range(1<<s) if len({rows[a][g] for a in actions})==len(actions)),None)
                if follow is None:break
                record.update(second_F=follow,second_actions={rows[a][follow].hex():a for a in actions})
            branches.append(record)
        else:return dict(first_F=f,branches=branches)
    raise ValueError('no adaptive depth-two solution')


def certify(s,codes):
    actions=[None]+list(product(range(s),(-1,0,1)))
    assert len(codes)==2*s and codes[0]==0
    rules={key:actions[v] for key,v in zip(product('ab',range(s)),codes) if v}
    x=Experiment('aab',s,rules,'a',0)
    rows=[]; digest=sha256()
    for a in range(3*s+1):
        row=[]
        for f in range(1<<s):
            model=x.model(a,f)
            packet=produce(model)
            separate,events=literal(model)
            assert packet==separate
            checked=verify(model,packet)
            for key,answer in events.items():assert checked.outputs(key)==answer
            assert x.read(packet)==x.signature(a,f)
            digest.update(packet);row.append(packet)
        rows.append(row)
    panels=[1<<i for i in range(s)]
    assert len({tuple(row[f] for f in panels) for row in rows})==3*s+1
    assert all(len(c)==1 for c in x.classes)
    req=disjoint_requirements(rows,s)
    tree=decision_tree(rows,s)
    residual=Counter(tuple(part[0] for part in x.profiles[i]) for i,act in enumerate(x.actions)
                     if act is not None and act[1]>=0)
    public_exits={(c,r0) for (c,_),(r0,step) in rules.items()
                  if (c,step) in {('a',-1),('b',1)}}
    assert public_exits=={('b',3)}
    assert all(not (a and b) for a,b in residual)
    from collections import defaultdict
    endpoints=defaultdict(list)
    for i,act in enumerate(x.actions):
        if act is None or act[1]<0:continue
        m=x.model(i,0)
        def true_end(pos):
            return next((v[1:] for v in trajectory(m,pos,0,0) if v[0]=='X'),None)
        left,right=true_end(0),true_end(1)
        assert not (left and right)
        endpoints[str((left,right))].append(i)
    assert max(residual.values())<=16 and len(residual)<=(1+len(public_exits))**2
    probes=len(rows)*(1<<s)
    return dict(states=s,word=x.word,hidden=['a',0],action_id='none=0 or 3*r+d+2',
                table_a=codes[:s],table_b=codes[s:],source_states=list(range(s)),distinct=len(x.classes),
                true_endpoints_by_actions=dict(endpoints),panel=panels,disjoint_requirement_by_state=req,adaptive=tree,
                residual_exit_class_sizes=[[list(k),v] for k,v in sorted(residual.items())],
                public_outward_named_targets=len(public_exits),
                packets=probes,packet_bytes=len(rows[0][0]),raw_cells=probes*x.N,entry_rows_with_prior=probes*4*s,
                digest_in_action_then_F_order=digest.hexdigest())


if __name__=='__main__':
    print(json.dumps([certify(s,v) for s,v in sorted(TABLES.items())],indent=2,sort_keys=True))
