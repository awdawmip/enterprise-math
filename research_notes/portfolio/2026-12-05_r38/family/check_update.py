"""Exhaustive literal-oracle check of R38's specified finite universe. No dependencies."""
import itertools
import json
from collections import Counter
from r37_certificate import Segment, entry_width, produce, verify
from update import Index, width


def literal(m, side, q, b):
    if not m.word:
        return {('X', 1-side, q, b)}, 'empty'
    i = side*(len(m.word)-1)
    outputs, seen = set(), set()
    while (i,q,b) not in seen:
        seen.add((i,q,b))
        if q in m.accepting:
            outputs.add(('A', b))
        step = m.rules.get((m.word[i],q))
        if step is None:
            return outputs, 'undefined'
        q,d = step
        i += d
        b = 1
        if i < 0 or i >= len(m.word):
            outputs.add(('X', int(i>=len(m.word)), q, 1))
            return outputs, 'exit'
    return outputs, 'cycle'


def raw_hit(m, i, q):
    seen = set()
    while 0 <= i < len(m.word) and (i,q) not in seen:
        if q in m.accepting:
            return True
        seen.add((i,q))
        rule = m.rules.get((m.word[i],q))
        if rule is None:
            break
        q,d = rule
        i += d
    return False


def decode_entry(m, packet, side, q, b):
    if not m.word:
        return {('X', 1-side, q, b)}
    start = 2*((m.states*len(m.word)+7)//8) + (side*m.states+q)*entry_width(m.states)
    code = int.from_bytes(packet[start:start+entry_width(m.states)],'little')
    out = set()
    if code & 2:
        out.add(('A', b))
    if code & 1:
        out.add(('A', 1))
    if code//4:
        t,r = divmod(code//4-1,m.states)
        out.add(('X', t, r, 1))
    return out


def metrics(index):
    U,I,D,P = (len(index.order), sum(map(len,index.add)), sum(map(len,index.remove)), sum(map(len,index.first)))
    N,s = index.s*index.n, index.s
    assert I <= U and U+D <= N and P <= 2*s
    size = width(max(N,2*s))*(N+2*s+7+U+2*I+D+P) if N else 0
    assert len(index.encoded_index()) == size
    return (U,I,D,P,size)


def test_tables():
    stats = Counter()
    for s in (1,2):
        keys = list(itertools.product('ab',range(s)))
        actions = [None]+list(itertools.product(range(s),(-1,0,1)))
        for table in itertools.product(actions,repeat=len(keys)):
            rules = {k:val for k,val in zip(keys,table) if val is not None}
            stats['tables'] += 1
            for word in ('','a','ab','aba'):
                n,N = len(word),s*len(word)
                count = (N+7)//8
                fixtures = []
                for f in range(1<<s):
                    seg = Segment(word,s,rules,frozenset(q for q in range(s) if f>>q & 1))
                    base = produce(seg)
                    idx = Index(seg,base)
                    metrics(idx)
                    hits = [raw_hit(seg,*divmod(v,s)) for v in range(N)]
                    oracle = {(side,q,b):literal(seg,side,q,b) for side,q,b in itertools.product((0,1),range(s),(0,1))}
                    fixtures.append((seg,base,idx,hits,oracle))
                    stats['verified_bases'] += 1
                for f,(_,base,idx,prior_hits,__) in enumerate(fixtures):
                    for q in range(s):
                        seg,candidate,_,hits,oracle = fixtures[f^(1<<q)]
                        token = idx.token(q)
                        change = idx.check_sparse(idx.sparse_wire(token))
                        new = change.materialize()
                        assert new == candidate and new[:count] == base[:count]
                        assert change.changed_cells == sum(x!=y for x,y in zip(prior_hits,hits))
                        assert sum(x.bit_count() for x in change.masks.values()) == change.changed_cells + change.changed_positive_rows + 2*bool(word)
                        assert all(bool(new[count+v//8] >> (v%8) & 1) == hits[v] for v in range(N))
                        for (side,r,b),(ans,kind) in oracle.items():
                            assert decode_entry(seg,new,side,r,b) == ans
                            stats['entries'] += 1
                            stats[kind] += 1
                            stats['acceptance_bits'] += 2
                            if kind == 'cycle' and ('A',0) not in ans and ('A',1) not in ans:
                                stats['nonaccepting_cycle_entries'] += 1
                        stats['single_state_edits'] += 1
                        stats['raw_hit_bits'] += N
    assert stats['tables'] == 16+2401 and stats['single_state_edits'] == 76960
    return dict(stats)


def table_example(F,q):
    s,n = 32,64
    seg = Segment('a'*n,s,{('a',j):(0,0) for j in range(s)},frozenset(F))
    old = produce(seg)
    idx = Index(seg,old)
    t = idx.token(q)
    patch = idx.sparse_wire(t)
    change = idx.check_sparse(patch)
    new = Segment(seg.word,s,seg.rules,seg.accepting ^ {q})
    verify(new,change.materialize())
    assert change.materialize() == produce(new)
    U,I,D,P,index_size = metrics(idx)
    return dict(F=sorted(F),q=q,N=n*s,U=U,I=I,D=D,P=P,index_bytes=index_size,
                certificate_bytes=len(old),token_bytes=len(t),sparse_bytes=len(patch),
                H_flips=change.changed_cells,positive_row_flips=change.changed_positive_rows,
                touched_bytes=len(change.masks))


def malformed():
    seg = Segment('aba',3,{('a',0):(1,1),('b',1):(2,-1)},frozenset())
    base = produce(seg)
    idx = Index(seg,base)
    t = idx.token(1)
    p = idx.sparse_wire(t)
    rec = 1+idx.address_width
    assert len(p)>=len(t)+2*rec
    cases = [p[:-1],p[:-rec],p+bytes(rec),t+p[len(t):len(t)+rec]+p[len(t):-rec],
             p[:-1]+bytes([p[-1]^4]),bytes([3])+p[1:]]
    for data in cases:
        try:
            idx.check_sparse(data)
        except ValueError:
            continue
        raise AssertionError('accepted malformed patch')
    try:
        Index(seg,bytes([base[0]^1])+base[1:])
    except ValueError:
        return len(cases)+1
    raise AssertionError('accepted forged base')


if __name__=='__main__':
    print(json.dumps(dict(specified=test_tables(), malformed_rejected=malformed(),
        examples=[table_example(F,q) for F,q in (((),0),((0,),0),((0,),1),((0,1),1))]),
        indent=2,sort_keys=True))
