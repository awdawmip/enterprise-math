"""R41 exhaustive joint edits, their inverses, literal six-channel walks and the aab regression."""
from collections import Counter
from itertools import product
from random import Random
import json
from joint import Kernel,bit,width
from r37_certificate import Segment,produce,verify


def literal(m,pos,q,b,overrides=None):
    targets,seen = set(),set()
    while (pos,q,b) not in seen:
        seen.add((pos,q,b))
        if q in m.accepting:
            targets.add(('A',b))
        action = m.rules.get((m.word[pos],q))
        if overrides and (pos,q) in overrides:
            action = overrides[pos,q]
        if action is None:
            return 0,targets,'undefined'
        q,d = action
        pos += d
        b = 1
        if not 0<=pos<len(m.word):
            side = int(pos>=len(m.word))
            targets.add(('X',side,q,1))
            return 1+side*m.states+q,targets,'exit'
    return 0,targets,'cycle'


def cut(m,k,v):
    seen,hit = set(),False
    while v not in seen:
        if v in k.pivots:
            return k.first_token+k.pivots.index(v),hit
        seen.add(v)
        pos,q = divmod(v,k.s)
        hit |= q in m.accepting
        action = m.rules.get((m.word[pos],q))
        if action is None:
            return 0,hit
        r,d = action
        land = pos+d
        if not 0<=land<len(m.word):
            return 1+int(land>=len(m.word))*k.s+r,hit
        v = land*k.s+r
    return k.cycle,hit


def footprint(k):
    d = sum(map(len,k.clean))+sum(map(len,k.dirty))
    e,p = sum(map(len,k.exit_rows)),sum(map(len,k.positive_rows))
    w = width(max(k.N,2*k.s+3))
    size = k.h+w*(k.N+10+d+e+p)
    assert len(k.wire())==size and d<=k.N and e<=2*k.s and p<=2*k.s
    return size


def changed(k,action):
    rules = dict(k.base.rules)
    key = k.symbol,k.q
    if action is None:
        rules.pop(key,None)
    else:
        rules[key]=action
    return Segment(k.base.word,k.s,rules,k.base.accepting)


def shared(k,plan):
    return plan.segments[0][0]==k.first_token+1 and plan.segments[1][0]==k.first_token


def inspect(k,action,stats):
    new = k.plan(action)
    m = changed(k,action)
    diff = new.patch_from(k.initial)
    packet = diff.export(k.old)
    assert packet==produce(m)  # full independent rebuild for this individual edit
    audited = verify(m,packet)
    reverse = k.initial.patch_from(new)
    assert reverse.masks==diff.masks and reverse.rows==diff.rows
    assert reverse.export(packet)==k.old
    assert len(diff.wire())==2*width(max(k.N,2*k.s+3))+(1+width(2*k.h-1))*len(diff.masks)+(k.b+width(2*k.s-1))*len(diff.rows)
    for v in range(k.N):
        end,hit = new.raw(v)
        e,targets,_ = literal(m,*divmod(v,k.s),0)
        assert end==e==audited.exits[v] and hit==bool(audited.hits[v])==bool({('A',0),('A',1)} & targets)
        assert bit(packet,v)==bool(end) and bit(packet,8*k.h+v)==hit
    for side,r,b in product((0,1),range(k.s),(0,1)):
        _,ans,kind = literal(m,side*(len(m.word)-1),r,b)
        assert audited.outputs(('I',side,r,b))==ans
        stats['entrances_'+kind] += 1
    if shared(k,new):
        stats['shared_cycle_with_hit' if new.hits[0] else 'shared_cycle_without_hit'] += 1
        if not shared(k,k.initial):
            stats['shared_cycle_created'] += 1
    if shared(k,k.initial) and not shared(k,new):
        stats['shared_cycle_destroyed'] += 1
    for old,e in zip(k.initial.ends,new.ends):
        if old and e and old!=e:
            stats['pivot_nonzero_renamings'] += 1
    for tag,h in new.segments:
        if tag==k.cycle:
            stats['segments_to_pivot_free_cycle'] += 1
            if h:
                stats['segments_to_pivot_free_cycle_with_hit'] += 1
    stats['forward_exports'] += 1
    stats['reversed_exports'] += 1
    stats['raw_vertices'] += k.N
    stats['named_entrances'] += 4*k.s
    stats['acceptance_bits'] += 8*k.s


def test_domain():
    requested,extra = Counter(),Counter()
    for s in (1,2):
        acts = [None]+list(product(range(s),(-1,0,1)))
        keys = list(product('ab',range(s)))
        for table in product(acts,repeat=len(keys)):
            rules = {key:a for key,a in zip(keys,table) if a is not None}
            requested['tables'] += 1
            for word in ('aa','aab','aba','baa','abba'):
                for f in range(1<<s):
                    F = frozenset(q for q in range(s) if f>>q&1)
                    m = Segment(word,s,rules,F)
                    old = produce(m)
                    for sym in ('ab' if word=='abba' else 'a'):
                        stats = requested if sym=='a' else extra
                        for q in range(s):
                            k = Kernel(m,old,sym,q)
                            footprint(k)
                            for v in range(k.N):
                                assert (k.tag[v],bit(k.prefix,v))==cut(m,k,v)
                            stats['cut_indices'] += 1
                            for a in acts:
                                if a!=rules.get((sym,q)):
                                    inspect(k,a,stats)
    assert requested['tables']==2417 and requested['forward_exports']==576720
    return dict(requested),dict(extra)


def regression():
    out = []
    rules = {('a',1):(0,-1),('b',0):(1,-1)}
    for F in (frozenset(),frozenset({1})):
        m=Segment('aab',2,rules,F)
        k=Kernel(m,produce(m),'a',0)
        z=k.plan((0,1))
        assert z.segments==((k.first_token+1,False),(k.first_token,bool(F)))
        assert z.ends==(0,0) and z.hits==(bool(F),bool(F)) and z.positive==z.hits
        observations=[]
        for mask in range(4):
            overrides={(i,0):(0,1) for i in range(2) if mask>>i&1}
            end,obs,kind=literal(m,0,0,0,overrides)
            assert not end and obs==({('A',1)} if F and mask==3 else set())
            assert kind==('cycle' if mask==3 else 'undefined')
            observations.append([kind,sorted(obs)])
        packet=z.patch_from(k.initial).export(k.old)
        assert packet==produce(changed(k,(0,1))) and k.initial.patch_from(z).export(packet)==k.old
        out.append(dict(F=sorted(F),segments=z.segments,ends=z.ends,hits=z.hits,positive=z.positive,
                        left_entry_after_none_left_right_both=observations))
    return out


def stress():
    rng=Random(41129)
    stats=Counter()
    for s,n in ((3,18),(11,29),(33,8)):
        for _ in range(10):
            word=[rng.choice('bc') for _ in range(n)]
            for i in rng.sample(range(n),2):
                word[i]='a'
            acts=[None]+list(product(range(s),(-1,0,1)))
            rules={key:rng.choice(acts[1:]) for key in product('abc',range(s)) if rng.randrange(5)}
            m=Segment(''.join(word),s,rules,frozenset(q for q in range(s) if not rng.randrange(3)))
            q=rng.randrange(s)
            k=Kernel(m,produce(m),'a',q)
            prev,packet=k.initial,k.old
            for _ in range(16):
                a=rng.choice([a for a in acts if a!=prev.action])
                now=k.plan(a)
                packet=now.patch_from(prev).export(packet)
                changed_model=changed(k,a)
                assert packet==produce(changed_model)
                verify(changed_model,packet)
                prev=now
                stats['sequential_exports']+=1
            assert k.initial.patch_from(prev).export(packet)==k.old
            stats['traces']+=1
    return dict(stats)


def costs():
    rules={('a',0):(0,1),('b',0):(0,1),('b',1):(0,1)}
    m=Segment('a'+'b'*126+'a',2,rules,frozenset())
    k=Kernel(m,produce(m),'a',0)
    out=[]
    for a in ((1,1),(0,0)):
        z=k.plan(a)
        d=z.patch_from(k.initial)
        assert d.export(k.old)==produce(changed(k,a))
        out.append(dict(action=a,index_bytes=footprint(k),static_bytes=len(k.old),old_ends=k.initial.ends,new_ends=z.ends,
                        mask_byte_writes=len(d.masks),row_writes=len(d.rows),sparse_bytes=len(d.wire())))
    return out


if __name__=='__main__':
    main,extra=test_domain()
    print(json.dumps(dict(specified=main,extra_abba_b=extra,regression=regression(),long_sequences=stress(),costs=costs()),sort_keys=True,indent=2))
