"""Standard-library replay. The reference graph works from symbols and rules, independent of the verifier."""
import itertools
from collections import deque
from certificate import Segment, entry_width, produce, verify


def graph(segment):
    s, n = segment.states, len(segment.word)
    edges = {('A', f): [] for f in (0, 1)}
    for side, q, b in itertools.product(range(2), range(s), range(2)):
        edges['X', side, q, b] = []
        entry = ('I', side, q, b)
        if n:
            edges[entry] = [('C', (n-1 if side else 0), q, b)]
        else:
            edges[entry] = [('X', 1-side, q, b)]
    for i, symbol in enumerate(segment.word):
        for q, b in itertools.product(range(s), range(2)):
            here = ('C', i, q, b)
            possible = [('A', b)] if q in segment.accepting else []
            rule = segment.rules.get((symbol, q))
            if rule is not None:
                r, direction = rule
                j = i + direction
                if 0 <= j < n:
                    possible.append(('C', j, r, 1))
                else:
                    possible.append(('X', int(j >= n), r, 1))
            edges[here] = possible
    return edges


def direct(edges, start):
    work, seen = deque([start]), {start}
    while work:
        for dst in edges[work.popleft()]:
            if dst not in seen:
                seen.add(dst)
                work.append(dst)
    return {point for point in seen if point[0] in ('X', 'A')}


def verify_crossing_ceiling(segment, entry, out, path):
    # R36 bounds concern actual position changes, so entry, observation and outside wires do not count.
    _, side, initial, flag = entry
    positions = [v[1] for v in path if v[0] == 'C']
    for cut in range(1,len(segment.word)):
        crossings = sum((x < cut) != (y < cut) for x,y in zip(positions,positions[1:]))
        if out[0] == 'X':
            limit = 2*segment.states - (2 if side == out[1] else 1)
        elif out == ('A',0) or (flag == 1 and initial in segment.accepting):
            limit = 0
        else:
            same = int(positions[-1] >= cut) == side
            n = segment.states - len(segment.accepting)
            limit = 2*n if same else 2*n + (1 if initial in segment.accepting else -1)
        assert crossings <= limit


def check(segment, inspect_all_cuts=False):
    edges = graph(segment)
    proof = produce(segment)
    checked = verify(segment, proof)
    entries = [v for v in edges if v[0] == 'I']
    sinks = [v for v in edges if v[0] in ('A', 'X')]
    for v in entries:
        expected = direct(edges, v)
        assert expected == checked.outputs(v)
        if inspect_all_cuts:
            closed = {u for u in edges if checked.in_closed_cut(v, u)}
            assert v in closed and all(dst in closed for u in closed for dst in edges[u])
            assert set(sinks) & closed == expected
            for out in sinks:
                path = checked.witness(v, out)
                if out not in expected:
                    assert path is None
                else:
                    assert path[0] == v and path[-1] == out
                    assert all(dst in edges[src] for src,dst in zip(path,path[1:]))
                    verify_crossing_ceiling(segment, v, out, path)
    return len(entries), len(entries)*len(sinks)


def sweep(states, n):
    assert n >= 4
    word = 'IL' + 'U'*(n-3) + 'R'
    usable = states if states % 2 else states-1
    rules = {('I',q):(0,1) for q in range(states)}
    for q in range(usable):
        if q % 2:
            rules['U',q] = (q,-1)
            rules['L',q] = (q+1,1)
        else:
            rules['L',q] = (q,1)
            rules['U',q] = (q,1)
            rules['R',q] = (q,1) if q==usable-1 else (q+1,-1)
    return Segment(word,states,rules,frozenset())


def rejects(segment, proof):
    try:
        verify(segment,proof)
    except ValueError:
        return
    raise AssertionError('accepted a corrupt certificate')


def main():
    automata = packets = rows = queries = cuts = corrupt = 0
    for s in (1, 2):
        actions = [None, *itertools.product(range(s),(-1,0,1))]
        for seq, moves in enumerate(itertools.product(actions, repeat=2*s)):
            rules = {key:value for key,value in zip(itertools.product('ab',range(s)),moves) if value is not None}
            for mask in range(2**s):
                accepting = frozenset(j for j in range(s) if mask & (1<<j))
                automata += 1
                for word in ('', 'a', 'ab', 'aba'):
                    segment=Segment(word,s,rules,accepting)
                    audit = (s == 1 or seq % 113 == 0)
                    a,b=check(segment,audit)
                    packets += 1; rows += a; queries += b
                    if audit:
                        cuts += a
    # Every bit in these canonical packets is meaningful or required zero padding.
    models = [Segment('',1,{},frozenset({0})), Segment('a',1,{},frozenset({0})),
              Segment('a',1,{('a',0):(0,0)},frozenset()),
              Segment('ab',1,{('a',0):(0,1),('b',0):(0,-1)},frozenset({0})),
              Segment('a',2,{('a',0):(1,0),('a',1):(0,0)},frozenset({0})), sweep(6,7)]
    for seg in models:
        check(seg,True); raw=produce(seg)
        rejects(seg,raw+b'\x00');corrupt+=1
        if raw:
            rejects(seg,raw[:-1]);corrupt+=1
        for i in range(8*len(raw)):
            changed=bytearray(raw);changed[i//8]^=1<<(i%8)
            rejects(seg,bytes(changed));corrupt+=1
    sw=Segment('ab',1,{('a',0):(0,1),('b',0):(0,-1)},frozenset())
    for offset in (0,1):
        bad=bytearray(produce(sw));bad[offset]=3  # counterfeit both nodes simultaneously on a directed cycle
        rejects(sw,bytes(bad));corrupt+=1
    cases=[]
    for s,n in ((9,16),(17,32),(31,64),(64,65),(128,4)):
        seg=sweep(s,n); proof=produce(seg); checked=verify(seg,proof)
        assert len(proof) == 2*((s*n+7)//8)+2*s*entry_width(s)
        encoded_vertices=2*n*s + 8*s + 2
        id_bytes=max(1,((encoded_vertices-1).bit_length()+7)//8)
        lower_bytes=0
        for q,b in itertools.product(range(s),range(2)):
            row=('I',0,q,b); target,=checked.outputs(row)
            assert target[0]=='X' and target[1]==1
            path=checked.witness(row,target)
            assert len(path) == (s if s % 2 else s-1)*(n-2)+4
            lower_bytes+=len(path)*id_bytes
        cases.append((s,n,len(proof),lower_bytes))
    print(f'{automata} transition-table/accepting-set pairs; {packets} segments; {rows} input rows; {queries} named entry-output truth values')
    print(f'{cuts} complete cuts expanded and checked in exhaustive run; {corrupt} corrupted proofs rejected')
    print('s n shared_bytes explicit_left_exit_path_bytes_only')
    for case in cases: print(*case)


if __name__ == '__main__':
    main()
