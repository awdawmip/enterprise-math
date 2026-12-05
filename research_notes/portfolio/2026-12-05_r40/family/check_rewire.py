"""All R40 eligible rewires plus independent literal raw/entry orbits."""
import itertools
import json
from collections import Counter
from random import Random

from rewire import Index, bit, width
from r37_certificate import Segment, produce, verify


def literal(model,i,q,b):
    """Scan before moving. Every real move, including a stationary move, sets the flag."""
    seen,found = set(),set()
    while (i,q,b) not in seen:
        seen.add((i,q,b))
        if q in model.accepting:
            found.add(('A',b))
        action = model.rules.get((model.word[i],q))
        if action is None:
            return 0,found,'undefined'
        q,d = action
        i += d
        b = 1
        if not 0<=i<len(model.word):
            side = int(i>=len(model.word))
            found.add(('X',side,q,1))
            return 1+side*model.states+q,found,'exit'
    return 0,found,'cycle'


def prefix(model,start,pivot,positive=False):
    """Return reachability and whether the strict pre-pivot prefix is acceptance-free."""
    i,q = divmod(start,model.states)
    seen = set()
    clean = True
    while 0<=i<len(model.word):
        if i*model.states+q==pivot and (not positive or seen):
            return True,clean
        if (i,q) in seen:
            break
        seen.add((i,q))
        clean &= q not in model.accepting
        action = model.rules.get((model.word[i],q))
        if action is None:
            break
        q,d = action
        i += d
    return False,False


def footprint(idx):
    if not idx.N:
        assert idx.wire()==b''
        return 0
    measured = len(idx.wire())
    expected = (idx.n+7)//8+width(idx.N+2*idx.s)*(10*idx.N+2+2*idx.s+len(idx.C.row_ids))
    assert measured == expected
    return measured


def verify_edit(idx,pos,q,replacement,counts):
    plan = idx.prepare(pos,q,replacement)
    patch = plan.patch()
    packet = patch.export()
    # Construct the changed table independently of prepare()/Plan.model().
    rules = dict(idx.base.rules)
    key = idx.base.word[pos],q
    if replacement is None:
        del rules[key]
    else:
        rules[key] = replacement
    m = Segment(idx.base.word,idx.s,rules,idx.base.accepting)
    assert dict(plan.model().rules)==rules
    assert packet==produce(m)
    new = verify(m,packet)
    assert all(v for v in patch.masks.values()) and all(v for v in patch.rows.values())
    sparse_bytes = 2*width(idx.N+2*idx.s)+(width(2*idx.h-1)+1)*len(patch.masks)+(width(2*idx.s-1)+idx.b)*len(patch.rows)
    assert len(patch.sparse_wire())==sparse_bytes
    for v in range(idx.N):
        e,h = plan.outputs_at(v)
        before = prefix(idx.base,v,plan.u)
        after = prefix(m,v,plan.u)
        assert before==after==(idx.B.contains(plan.u,v),idx.C.contains(plan.u,v))
        expected,targets,_ = literal(m,*divmod(v,idx.s),0)
        hit = ('A',0) in targets or ('A',1) in targets
        assert new.exits[v]==e==expected and bool(new.hits[v])==h==hit
        assert bit(packet,v)==bool(e) and bit(packet,8*idx.h+v)==h
    for side,r,b in itertools.product((0,1),range(idx.s),(0,1)):
        _,targets,outcome = literal(m,side*(idx.n-1),r,b)
        assert new.outputs(('I',side,r,b))==targets
        counts['entrances_'+outcome] += 1
        if outcome=='cycle' and not ({('A',0),('A',1)} & targets):
            counts['entrances_cycle_without_hit'] += 1
    old_cycle = idx.B.contains(plan.u,idx.steps[plan.u])
    assert old_cycle==prefix(idx.base,plan.u,plan.u,positive=True)[0]
    assert plan.cycle==prefix(m,plan.u,plan.u,positive=True)[0]
    if plan.cycle and not old_cycle:
        counts['pivot_cycle_created'] += 1
    if old_cycle and not plan.cycle:
        counts['pivot_cycle_destroyed'] += 1
    if old_cycle and plan.cycle:
        counts['pivot_in_cycle_both'] += 1
    if plan.endpoint and idx.exits[plan.u] and plan.endpoint != idx.exits[plan.u]:
        counts['nonzero_exit_renamed'] += 1
    if plan.hit==idx.hit(plan.u) and plan.positive!=idx.hit(idx.steps[plan.u]):
        counts['pivot_positive_changed_same_H'] += 1
    counts['exports'] += 1
    counts['raw_vertices'] += idx.N
    counts['named_entrances'] += 4*idx.s
    counts['acceptance_bits'] += 8*idx.s


def exhaustive():
    counts = Counter()
    for s in (1,2):
        actions = [None]+list(itertools.product(range(s),(-1,0,1)))
        keys = list(itertools.product('ab',range(s)))
        for table in itertools.product(actions,repeat=2*s):
            counts['tables'] += 1
            rules = {key:act for key,act in zip(keys,table) if act is not None}
            for word in ('a','ab','aba'):
                for fr in range(1<<s):
                    F = frozenset(q for q in range(s) if fr>>q & 1)
                    m = Segment(word,s,rules,F)
                    idx = Index(m,produce(m))
                    footprint(idx)
                    counts['baseline_indices'] += 1
                    for pos,c in enumerate(word):
                        if word.count(c)!=1:
                            continue
                        for q in range(s):
                            for action in actions:
                                if action!=rules.get((c,q)):
                                    verify_edit(idx,pos,q,action,counts)
    assert counts['tables']==2417 and counts['exports']==461376
    return dict(counts)


def random_edits():
    rng = Random(40129)
    counts = Counter()
    for s,n in ((3,1),(3,8),(8,13),(33,8)):
        for _ in range(12):
            pos = rng.randrange(n)
            vec = [rng.choice('ab') for _ in range(n)]
            vec[pos] = 'c'
            word = ''.join(vec)
            actions = [None]+list(itertools.product(range(s),(-1,0,1)))
            rules = {(c,q):rng.choice(actions[1:]) for c,q in itertools.product('abc',range(s)) if rng.randrange(6)}
            F = frozenset(q for q in range(s) if rng.randrange(3)==0)
            m = Segment(word,s,rules,F)
            idx = Index(m,produce(m))
            footprint(idx)
            for _ in range(10):
                q = rng.randrange(s)
                act = rng.choice([a for a in actions if a!=rules.get(('c',q))])
                verify_edit(idx,pos,q,act,counts)
    return dict(counts)


def examples():
    combined = []
    for title,F,word,rules,pos,q,action in [
        ('global exit destruction',set(),'a'*127+'b',{('a',0):(0,1),('b',0):(0,1)},127,0,(0,0)),
        ('exit renamed without internal changes',set(),'a'*127+'b',{('a',0):(0,1),('b',0):(0,1)},127,0,(1,1)),
        ('accepting pivot gains only positive observation',{0},'a',{},0,0,(0,0)),
        ('internal pivot without observers',set(),'aba',{},1,0,(0,0)),
        ('cycle return sees accepting interior',{1},'ab',{('a',1):(0,1)},1,0,(1,-1)),
    ]:
        m = Segment(word,2,rules,frozenset(F))
        idx = Index(m,produce(m))
        z=idx.prepare(pos,q,action)
        p=z.patch()
        assert p.export()==produce(z.model())
        combined.append(dict(example=title,N=idx.N,B=idx.B.hi[z.u]-idx.B.lo[z.u],C=idx.C.hi[z.u]-idx.C.lo[z.u],
                             pivot_in_new_cycle=z.cycle,old_exit=idx.exits[z.u],new_exit=z.endpoint,
                             old_H=idx.hit(z.u),new_H=z.hit,index_bytes=footprint(idx),output_bytes=len(idx.old),
                             mask_byte_writes=len(p.masks),row_writes=len(p.rows),sparse_bytes=len(p.sparse_wire())))
    return combined


if __name__=='__main__':
    print(json.dumps(dict(full=exhaustive(),larger=random_edits(),examples=examples()),sort_keys=True,indent=2))
