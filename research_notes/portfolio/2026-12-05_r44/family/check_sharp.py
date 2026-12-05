"""Native full-packet certificates for the sharp two-probe construction, s>=3."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb
import json

from r37_certificate import Segment, entry_width, produce, verify
from r43_probes import Design, Experiment


def family(s):
    if type(s) is not int or s<3:
        raise ValueError('the binary construction takes s>=3')
    m=s-1; q=m
    rules={(letter,i):((i+1)%m,1) for letter,i in product('ab',range(m))}
    rules['b',q]=(q,1)
    return Experiment('aa'+'b'*(m-1),s,rules,'a',q)


def walk(model,pos,state,flag):
    seen=set();found=set()
    while (pos,state,flag) not in seen:
        seen.add((pos,state,flag))
        if state in model.accepting:
            found.add(('A',flag))
        action=model.rules.get((model.word[pos],state))
        if action is None:break
        state,step=action;pos+=step;flag=1
        if not 0<=pos<len(model.word):
            found.add(('X',int(pos>=len(model.word)),state,1));break
    return found


def literal_packet(model):
    s=model.states;n=len(model.word);N=n*s;h=(N+7)//8
    buf=bytearray(2*h);width=entry_width(s)
    for v in range(N):
        ans=walk(model,*divmod(v,s),0)
        if any(target[0]=='X' for target in ans):buf[v//8]|=1<<(v%8)
        if ('A',0) in ans or ('A',1) in ans:buf[h+v//8]|=1<<(v%8)
    for side,r in product((0,1),range(s)):
        ans=walk(model,side*(n-1),r,0)
        end=next((1+z[1]*s+z[2] for z in ans if z[0]=='X'),0)
        code=4*end+2*int(('A',0) in ans)+int(('A',1) in ans)
        buf.extend(code.to_bytes(width,'little'))
    return bytes(buf)


def exits(s,r,side):
    return 1+side*s+r


def expected(e,action):
    """Return both pivots' full (named exit, zero-step colours, positive colours)."""
    m=e.s-1; q=m;Q=(1<<e.s)-1;markers=(1<<m)-1
    if action is None:
        return ((0,1<<q,0),)*2
    r,d=action
    if d==-1:
        if r==q:
            return ((exits(e.s,r,0),1<<q,0),(exits(e.s,r,0),1<<q,1<<q))
        return ((exits(e.s,r,0),1<<q,0),(exits(e.s,(r+1)%m,1),Q,markers))
    if r==q:
        end=exits(e.s,q,1) if d==1 else 0
        return ((end,1<<q,1<<q),)*2
    missing=r if d==0 else (r-1)%m
    strict=markers if d==0 else (markers^(1<<missing))
    return ((exits(e.s,(missing+1)%m,1),Q,markers),(exits(e.s,missing,1),strict|(1<<q),strict))


def model_for(e,action,F):
    rules=dict(e.rules)
    if action is not None:rules['a',e.q]=action
    return Segment(e.word,e.s,rules,frozenset(i for i in range(e.s) if F>>i&1))


def root_key(e,packet):
    off=2*e.h+e.q*e.b
    row=int.from_bytes(packet[off:off+e.b],'little')
    return row//4,row&1


def decode(e,first,second=None):
    """Return the hidden action, or the needed second accepting-set mask."""
    end,p=root_key(e,first);m=e.q; s=e.s
    if end==0:
        return 'action',(m,0) if p else None
    side,r=divmod(end-1,s)
    if side==0:return 'action',(r,-1)
    if r==m:return 'action',(m,1)
    i=(r-1)%m
    if second is None:return 'probe',1<<i
    v=e.pivots[1]
    yes=bool(second[e.h+v//8]&(1<<(v%8)))
    return 'action',(i,0) if yes else (r,1)


def failed_panel(e,panel):
    """A constructive collision for every panel with fewer than s probes."""
    present=set(panel)
    for i in range(e.q):
        if 1<<i not in present:
            return e.actions.index((i,0)),e.actions.index(((i+1)%e.q,1))
    return e.actions.index(None),e.actions.index((e.q,0))


def check(s):
    e=family(s);m=e.q;nf=1<<s;Q=nf-1
    assert e.witness[0] is not None and e.witness[1] is None and e.physical==[e.q,None]
    rows=[];actual_stats=Counter()
    for idx,action in enumerate(e.actions):
        raw=expected(e,action)
        prof=((raw[0][0],raw[0][1],raw[0][2]),(int(bool(raw[1][0])),raw[1][1],None))
        assert e.profiles[idx]==prof
        action_rows=[]
        for F in range(nf):
            model=model_for(e,action,F);native=produce(model)
            assert native==literal_packet(model)
            verified=verify(model,native)
            for side,r,b in product((0,1),range(s),(0,1)):
                assert verified.outputs(('I',side,r,b))==walk(model,side*(len(e.word)-1),r,b)
            for j,v in enumerate(e.pivots):
                assert verified.exits[v]==raw[j][0] and bool(verified.hits[v])==bool(raw[j][1]&F)
                dest=verified.steps[v]
                assert (dest>=0 and bool(verified.hits[dest]))==bool(raw[j][2]&F)
            assert e.read(native)==e.signature(idx,F)
            action_rows.append(native);actual_stats['packets']+=1
        rows.append(tuple(action_rows))
    assert len(set(rows))==len(e.actions)==3*s+1
    for i in range(m):
        a,b=e.actions.index((i,0)),e.actions.index(((i+1)%m,1))
        assert [F for F in range(nf) if rows[a][F]!=rows[b][F]]==[1<<i]
    a,b=e.actions.index(None),e.actions.index((m,0))
    assert [F for F in range(nf) if rows[a][F]!=rows[b][F]]==[F for F in range(nf) if F>>m&1]
    first_F=1<<m;branches=defaultdict(list)
    for i,(action,row) in enumerate(zip(e.actions,rows)):
        branches[row[first_F]].append(i)
        typ,answer=decode(e,row[first_F]);depth=1
        if typ=='probe':
            typ,answer=decode(e,row[first_F],row[answer]);depth=2
        assert (typ,answer)==('action',action)
        actual_stats['actions_at_depth_'+str(depth)]+=1
    assert len(branches)==2*s+2
    fixed=[1<<i for i in range(s)]
    assert len({tuple(row[F] for F in fixed) for row in rows})==3*s+1
    subset_checks=0
    if s<=5:
        for n in range(s):
            for panel in combinations(range(nf),n):
                i,j=failed_panel(e,panel)
                assert i!=j and all(rows[i][F]==rows[j][F] for F in panel)
                subset_checks+=1
        assert subset_checks==sum(comb(nf,k) for k in range(s))
        solver=Design(e)
        assert len(solver.fixed())==s and solver.adaptive()[0]==2
    report=dict(s=s,word=e.word,states=s,packet_bytes=len(rows[0][0]),named_entries=actual_stats['packets']*4*s,
                native_packets=actual_stats['packets'],raw_cells=actual_stats['packets']*e.N,
                action_classes=len(set(rows)),root_classes=len(branches),actions_finished_after_one=actual_stats['actions_at_depth_1'],
                actions_finished_after_two=actual_stats['actions_at_depth_2'],literal_smaller_panels=subset_checks,
                f=s,d=2)
    if s==4:
        report['public_table']=[[c,r,*act] for (c,r),act in sorted(e.rules.items())]
        report['hidden_actions']=e.actions;report['fixed_panel_masks']=fixed;report['root_probe_mask']=first_F
        report['root_branches']=[]
        for packet,ids in sorted(branches.items()):
            typ,resp=decode(e,packet)
            item=dict(packet_hex=packet.hex(),candidate_ids=ids,left_named_exit_and_positive=root_key(e,packet))
            if typ=='probe':
                item['second_F']=resp
                item['second_packets_and_action_ids']=[[rows[i][resp].hex(),i] for i in ids]
            report['root_branches'].append(item)
        report['necessary_pair_by_singleton']=[[1<<i,e.actions.index((i,0)),e.actions.index(((i+1)%m,1))] for i in range(m)]
        report['necessary_q_probe_pair']=[e.actions.index(None),e.actions.index((m,0))]
    return report


if __name__=='__main__':
    print(json.dumps([check(s) for s in range(4,9)],sort_keys=True,indent=2))
