"""All ordered edit pairs at the R38 finite boundary plus long fixed-seed traces."""
import itertools
import json
from collections import Counter
from random import Random

from sequential import Editor, Topology, marked, width
from r37_certificate import Segment, produce


def literal(m, position, q, b):
    out,seen = set(),set()
    while (position,q,b) not in seen:
        seen.add((position,q,b))
        if q in m.accepting:
            out.add(('A',b))
        move = m.rules.get((m.word[position],q))
        if move is None:
            return out,'halt'
        q,d = move
        position += d
        b = 1
        if not 0 <= position < len(m.word):
            out.add(('X',int(position >= len(m.word)),q,1))
            return out,'exit'
    return out,'cycle'


def oracle(m):
    hits, rows = [],[]
    s,n = m.states,len(m.word)
    for pos,q in itertools.product(range(n),range(s)):
        targets,_ = literal(m,pos,q,0)
        hits.append(bool({('A',0),('A',1)} & targets))
    for side,q,b in itertools.product((0,1),range(s),(0,1)):
        if n:
            outputs,kind = literal(m,side*(n-1),q,b)
        else:
            outputs,kind = {('X',1-side,q,b)},'empty'
        rows.append((('I',side,q,b),outputs,kind))
    return hits,rows


def layout(top,edit):
    s,N = top.s,top.N
    I,P = sum(map(len,top.ranges)),sum(map(len,top.first))
    assert I<=N and P<=2*s and all(len(bucket)<=len(top.word) for bucket in top.ranges)
    w = width(max(N,2*s))
    fixed = w*(2*N+s+4+2*I+P) if N else 0
    dynamic = (s+7)//8 + len(edit.packet)
    if N:
        dynamic += (2*edit.cap-1)*width(s+1) + (edit.cap-1)*width(2*s)
    assert fixed == len(top.wire()) and dynamic == len(edit.dynamic_wire())
    return dict(N=N,intervals=I,first_rows=P,fixed_bytes=fixed,mutable_bytes=dynamic,
                export_bytes=len(edit.packet))


def fresh_check(edit, model, reference, stats):
    packet = edit.export()
    assert packet == produce(model)   # actual independent fresh R37 rebuild for each edit
    read = edit.verify_export(packet) # R37 verifier rereads the frozen transition table
    edit.audit_counts()
    assert edit.accepting() == model.accepting
    hits,rows = reference
    for v,want in enumerate(hits):
        assert marked(packet,8*edit.mask_size+v) == want
    for key,want,kind in rows:
        assert read.outputs(key) == want
        stats[kind] += 1
        if kind == 'cycle' and not ({('A',0),('A',1)} & want):
            stats['nonaccepting_cycle_entries'] += 1
    stats['exports_verified'] += 1
    stats['internal_H'] += len(hits)
    stats['named_entries'] += len(rows)
    stats['acceptance_bits'] += 2*len(rows)


def exhaustive():
    stats = Counter()
    for s in (1,2):
        actions = [None]+list(itertools.product(range(s),(-1,0,1)))
        keys = list(itertools.product('ab',range(s)))
        for table in itertools.product(actions,repeat=2*s):
            rules = {k:t for k,t in zip(keys,table) if t is not None}
            stats['tables'] += 1
            for word in ('','a','ab','aba'):
                top = Topology(word,s,rules)
                models = [top.model(q for q in range(s) if f>>q&1) for f in range(1<<s)]
                initial = [produce(m) for m in models]
                truth = [oracle(m) for m in models]
                for f,base in enumerate(initial):
                    for first,second in itertools.product(range(s),repeat=2):
                        edit = Editor(top,models[f].accepting,base)
                        now = f
                        for q in (first,second):
                            work = edit.toggle(q)
                            after = now^(1<<q)
                            assert work.cells == sum(x!=y for x,y in zip(truth[now][0],truth[after][0]))
                            fresh_check(edit,models[after],truth[after],stats)
                            now = after
                        if first == second:
                            assert edit.export() == base
                            stats['reversal_pairs'] += 1
                        stats['ordered_pairs'] += 1
    assert (stats['tables'],stats['ordered_pairs'],stats['exports_verified']) == (2417,153792,307584)
    return dict(stats)


def random_traces():
    rng = Random(390129)
    totals = Counter()
    for s,n in ((1,13),(3,0),(3,12),(7,17),(10,65),(17,32)):
        for _ in range(4):
            word = ''.join(rng.choice('ab') for _ in range(n))
            rules = {(a,q):(rng.randrange(s),rng.choice((-1,0,1)))
                     for a,q in itertools.product('ab',range(s)) if rng.randrange(5)}
            F = {q for q in range(s) if rng.randrange(2)}
            top = Topology(word,s,rules)
            old = produce(top.model(F))
            edit = Editor(top,F,old)
            layout(top,edit)
            for __ in range(32):
                q = rng.randrange(s)
                F.symmetric_difference_update({q})
                edit.toggle(q)
                m = top.model(F)
                fresh_check(edit,m,oracle(m),totals)
    return dict(totals)


def examples():
    s,n = 2,256
    rules = {('a',q):(0,0) for q in range(s)}
    top = Topology('a'*n,s,rules)
    results = []
    for F,q in (({0},1),(set(),0),({0,1},0)):
        edit = Editor(top,F,produce(top.model(F)))
        sizes = layout(top,edit)
        work = edit.toggle(q)
        assert edit.export() == produce(top.model(F ^ {q}))
        results.append(dict(model='two-node roots',old_F=sorted(F),toggle=q,**sizes,**vars(work)))
    # Every raw orbit reaches the single common terminal (n-1,0).
    rules = {('a',0):(0,1),('b',1):(0,0),('a',1):(0,0)}
    top = Topology('a'*(n-1)+'b',s,rules)
    edit = Editor(top,{0},produce(top.model({0})))
    sizes = layout(top,edit)
    work = edit.toggle(1)
    assert edit.export() == produce(top.model({0,1}))
    results.append(dict(model='rightward backbone',old_F=[0],toggle=1,**sizes,**vars(work)))
    # One N-vertex SCC: q=0 or 1 is supported at every cell, and F already hits the orbit.
    rules = {('L',0):(0,1),('M',0):(0,1),('R',0):(1,0),
             ('R',1):(1,-1),('M',1):(1,-1),('L',1):(0,0)}
    top = Topology('L'+'M'*(n-2)+'R',s,rules)
    edit = Editor(top,{0},produce(top.model({0})))
    sizes = layout(top,edit)
    work = edit.toggle(1)
    assert edit.export() == produce(top.model({0,1}))
    results.append(dict(model='single cycle',old_F=[0],toggle=1,**sizes,**vars(work)))
    return results


def hidden_word():
    rules = {('a',0):(1,0)}
    examples = same_ends = bits = 0
    for n in range(1,10):
        old_forms, new_forms, fixed_end_rows = set(),set(),set()
        for letters in itertools.product('ab',repeat=n):
            word = ''.join(letters)
            top = Topology(word,2,rules)
            base = produce(top.model(set()))
            old_forms.add(base)
            edit = Editor(top,set(),base)
            edit.toggle(1)
            data = edit.export()
            assert data == produce(top.model({1}))
            new_forms.add(data)
            recovered = ''.join('a' if marked(data,8*edit.mask_size+2*i) else 'b' for i in range(n))
            assert recovered == word
            if n>=2 and word[0] == word[-1] == 'b':
                _,rows = oracle(top.model({1}))
                fixed_end_rows.add(tuple(frozenset(ans) for _,ans,_ in rows))
                same_ends += 1
            bits += n
            examples += 1
        assert len(old_forms)==1 and len(new_forms)==2**n
        if n>=2:
            assert len(fixed_end_rows)==1
    return dict(words=examples,recovered_bits=bits,fixed_endpoint_words=same_ends)


if __name__=='__main__':
    print(json.dumps(dict(ordered=exhaustive(),longer=random_traces(),examples=examples(),hidden_word=hidden_word()),
                     sort_keys=True,indent=2))
