"""Audit shared pre-key index, finite graph cases, R41 pairs, keywise costs and full exports."""
from collections import Counter
from itertools import combinations,product
import json
from r37_certificate import Segment,produce,verify
from r41_joint import Kernel,bit,width
from shared import Atlas,Directory,Global,owner


def literal(m,pos,q,b,overrides=None):
    seen,out=set(),set()
    while (pos,q,b) not in seen:
        seen.add((pos,q,b))
        if q in m.accepting:
            out.add(('A',b))
        act=m.rules.get((m.word[pos],q))
        if overrides and (pos,q) in overrides:
            act=overrides[pos,q]
        if act is None:
            return 0,out,'stop'
        q,d=act;pos+=d;b=1
        if not 0<=pos<len(m.word):
            side=int(pos>=len(m.word));out.add(('X',side,q,1))
            return 1+side*m.states+q,out,'exit'
    return 0,out,'cycle'


def direct_cut(m,g,q,v):
    seen=set();hit=False
    while v not in seen:
        if v in q.pivots:
            return g.first+q.pivots.index(v),hit
        seen.add(v)
        i,r=divmod(v,g.s);hit |= r in m.accepting
        action=m.rules.get((m.word[i],r))
        if action is None:
            return 0,hit
        r,d=action;i+=d
        if not 0<=i<g.n:
            return 1+int(i>=g.n)*g.s+r,hit
        v=i*g.s+r
    return g.cycle,hit


def size(g):
    w=width(max(g.N,2*g.s+3));d=g.directory
    chars=16+3*w+(len(d.mids)+len(d.lows))*(16+w)+2*len(d.pairs)*w
    atlas=w*(13*g.N+2+len(g.all.row_ids)+len(g.clean.row_ids))
    stored=chars+(g.s+7)//8+len(d.pairs)*g.s*width(3*g.s)+atlas
    assert len(d.wire(w))==chars and len(g.wire())==stored
    return stored


def check_graphs():
    stats=Counter()
    for n in range(2,6):
        for edges in product(range(-1,n),repeat=n):
            t=Atlas(edges,range(n),1,True)
            stats['graphs']+=1
            for u,v in combinations(range(n),2):
                z=t.split(u,v)
                assert all(len(p)<=2 for p in z)
                listed=[set(t.cells(p)) for p in z]
                assert all(set(t.rows(p))==w for p,w in zip(z,listed))
                for start in range(n):
                    x=start;seen=set()
                    while x>=0 and x not in seen and x not in (u,v):
                        seen.add(x);x=edges[x]
                    j=0 if x==u else 1 if x==v else None
                    assert owner(t.tin[start],z)==j
                    assert tuple(start in w for w in listed)==(j==0,j==1)
                stats['target_pairs']+=1
                stats['start_answers']+=n
                stats['same_cycle_pairs']+=int(t.basin(u)==t.basin(v))
                stats['two_piece_pairs']+=int(any(len(p)==2 for p in z))
    return dict(stats)


def check_action(m,g,q,ref,act,stats):
    now=q.plan(act);old=q.initial
    refnow=ref.plan(act)
    assert (now.segments,now.ends,now.hits,now.positive)==(refnow.segments,refnow.ends,refnow.hits,refnow.positive)
    patch=now.patch_from(old);new_bytes=patch.export(g.old)
    refpatch=refnow.patch_from(ref.initial)
    assert (patch.masks,patch.rows)==(refpatch.masks,refpatch.rows)
    assert old.patch_from(now).export(new_bytes)==g.old
    rules=dict(m.rules); key=(ref.symbol,q.q)
    if act is None:
        rules.pop(key)
    else:
        rules[key]=act
    new=Segment(m.word,m.states,rules,m.accepting)
    assert new_bytes==produce(new)
    read=verify(new,new_bytes)
    for v in range(g.N):
        end,hit=now.raw(v)
        e,outputs,_=literal(new,*divmod(v,g.s),0)
        assert e==end==read.exits[v] and hit==bool(read.hits[v])==bool(outputs & {('A',0),('A',1)})
    for side,r,b in product(range(2),range(g.s),range(2)):
        _,ans,kind=literal(new,side*(g.n-1),r,b)
        assert read.outputs(('I',side,r,b))==ans
        stats['entries_'+kind]+=1
    stats['rebuilds_and_reversals']+=1
    stats['raw_answers']+=g.N;stats['named_entrances']+=4*g.s
    return now.packet_signature(),new_bytes


def finite():
    stats=Counter()
    for s in (1,2):
        acts=[None]+list(product(range(s),(-1,0,1)))
        keys=list(product('ab',range(s)))
        for tab in product(acts,repeat=len(keys)):
            rules={key:a for key,a in zip(keys,tab) if a is not None};stats['tables']+=1
            for word in ('aa','aab','aba','baa','abba'):
                for f in range(1<<s):
                    F=frozenset(r for r in range(s) if f>>r&1)
                    m=Segment(word,s,rules,F)
                    g=Global(m,produce(m)) # exactly once, before asking about any key
                    size(g);stats['global_constructions']+=1
                    for sym in sorted(set(word)):
                        if word.count(sym)!=2:
                            continue
                        for r in range(s):
                            q=g.select(sym,r)
                            ref=Kernel(m,g.old,sym,r) # R41 comparison, independent of the shared preprocessing
                            assert q.pivots==ref.pivots
                            stats['postselected_keys']+=1
                            stats['same_original_cycle_keys']+=int(g.all.basin(q.pivots[0])==g.all.basin(q.pivots[1]))
                            for v in range(g.N):
                                t,b=q.cut(v)
                                assert (t,b)==direct_cut(m,g,q,v)==(ref.tag[v],bit(ref.prefix,v))
                                if v in q.pivots:
                                    assert t==g.first+q.pivots.index(v) and not b
                                    stats['starting_on_selected_pivot']+=1
                                if t<g.first:
                                    stats['no_selected_pivot']+=1
                            packets={q.initial.packet_signature():g.old}
                            frequencies=Counter([q.initial.packet_signature()])
                            for a in acts:
                                if a!=rules.get((sym,r)):
                                    sig,packet=check_action(m,g,q,ref,a,stats)
                                    assert packets.setdefault(sig,packet)==packet
                                    frequencies[sig]+=1
                            assert len(set(packets.values()))==len(packets)
                            stats['action_pairs_with_equal_packets']+=sum(k*(k-1)//2 for k in frequencies.values())
    assert stats['tables']==2417 and stats['rebuilds_and_reversals']==692064
    return dict(stats)


def regression():
    out=[]
    for F in (frozenset(),frozenset({1})):
        m=Segment('aab',2,{('a',1):(0,-1),('b',0):(1,-1)},F)
        g=Global(m,produce(m));q=g.select('a',0);p=q.plan((0,1))
        assert p.segments==((g.first+1,False),(g.first,bool(F))) and p.positive==p.hits==(bool(F),bool(F))
        assert p.ends==(0,0)
        for mask in range(4):
            overrides={(i,0):(0,1) for i in range(2) if mask>>i&1}
            _,obs,kind=literal(m,0,0,0,overrides)
            assert kind==('cycle' if mask==3 else 'stop') and obs==({('A',1)} if F and mask==3 else set())
        new=Segment(m.word,m.states,dict(m.rules)|{('a',0):(0,1)},F)
        assert p.patch_from(q.initial).export(g.old)==produce(new)
        out.append(dict(F=sorted(F),tags=p.segments,hits=p.hits,strict=p.positive))
    return out


def examples():
    results=[]
    cases=[('single eligible key','a'+'b'*126+'a',1),('many eligible keys',''.join(chr(0x200+i) for i in range(32))*2,4)]
    for title,word,s in cases:
        alphabet=set(word);rules={(c,q):(q,1) for c in alphabet for q in range(s)}
        m=Segment(word,s,rules,frozenset({0}));g=Global(m,produce(m));ref_bytes=keys=0
        for c in sorted(alphabet):
            if word.count(c)!=2:continue
            for q in range(s):
                k=Kernel(m,g.old,c,q);ref_bytes+=len(k.wire());keys+=1
                p=g.select(c,q);new=p.plan(None);ref=k.plan(None)
                assert new.patch_from(p.initial).export(g.old)==ref.patch_from(k.initial).export(g.old)
        results.append(dict(case=title,n=g.n,s=s,eligible_keys=keys,global_index_bytes=size(g),sum_R41_index_bytes=ref_bytes,old_packet_bytes=len(g.old)))
    # Three-digit directory with gaps, ineligible 0/1/3 occurrences, duplicates in each branch.
    chars=['a','\u03a9','\U0001f600','\U0010ffff',chr(0x4000),chr(0x4080)]
    word=''.join(chars)+'z'+'y'*3+''.join(chars[::-1]);d=Directory(word)
    for c in chars:
        _,(a,b)=d.lookup(c);assert [a,b]==[i for i,x in enumerate(word) if x==c]
    for bad in ('z','y','x',''):
        try:d.lookup(bad)
        except ValueError:continue
        raise AssertionError('accepted bad key')
    return results


def inverse_examples():
    results=[]
    for name,word,states,actions in [('separated by singleton','aa',2,((0,0),(1,0))),
                                     ('invisible interior loop','baab',1,(None,(0,0)))]:
        same=[]
        for mask in range(1<<states):
            F=frozenset(q for q in range(states) if mask>>q&1)
            m=Segment(word,states,{},F);g=Global(m,produce(m));k=g.select('a',0)
            x,y=map(k.plan,actions)
            equal=(x.packet_signature()==y.packet_signature())
            assert equal==(x.patch_from(k.initial).export(g.old)==y.patch_from(k.initial).export(g.old))
            same.append(equal)
        results.append(dict(case=name,packet_equal_for_masks_in_order=same))
    assert results[0]['packet_equal_for_masks_in_order'][0] and not results[0]['packet_equal_for_masks_in_order'][2]
    assert all(results[1]['packet_equal_for_masks_in_order'])
    return results


if __name__=='__main__':
    print(json.dumps(dict(finite=finite(),arbitrary_graphs=check_graphs(),regression=regression(),sizes=examples(),inverse=inverse_examples()),indent=2,sort_keys=True))
