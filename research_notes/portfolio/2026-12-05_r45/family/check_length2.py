"""All 5-state unary scanned tables on aa, quotienting state relabeling and word reversal."""
from collections import Counter
from itertools import combinations,permutations,product
import json
from r37_certificate import Segment,produce

S=5
ACTIONS=[None]+list(product(range(S),(-1,0,1)))
PAIRS=list(combinations(range(len(ACTIONS)),2))


def transform(table,p,sign):
    t=[0]*4
    for r,k in enumerate(table,1):
        action=ACTIONS[k]
        if action is None:v=0
        else:
            dest,d=action
            v=2+3*p[dest]+sign*d
        t[p[r]-1]=v
    return tuple(t)


def pack_table(t):
    return sum(v<<(4*i) for i,v in enumerate(t))


def solve(table):
    public={('a',i):ACTIONS[k] for i,k in enumerate(table,1) if k}
    masks=[frozenset(i for i in range(5) if f>>i&1) for f in range(32)]
    rows=[]
    for action in ACTIONS:
        rules=dict(public)
        if action is not None:rules['a',0]=action
        rows.append([produce(Segment('aa',5,rules,F)) for F in masks])
    covers=[sum(1<<i for i,(a,b) in enumerate(PAIRS) if rows[a][f]!=rows[b][f]) for f in range(32)]
    universe=0
    for c in covers:universe|=c
    active=[]
    for f,c in enumerate(covers):
        if any(c!=other and c&~other==0 for other in covers):continue
        if all(c!=covers[j] for j in active):active.append(f)
    # Dominated and duplicate masks can be replaced by retained probes in any fixed panel.
    for k in range(min(4,len(active))+1):
        for panel in combinations(active,k):
            remain=universe
            for f in panel:remain &= ~covers[f]
            if not remain:return 'panel',list(panel)
    # Nontrivial residual block for each possible first accepting set. Each second probe
    # leaves at least one fully distinguishable pair colliding inside that concrete block.
    certificate=[]
    for first in range(32):
        blocks={}
        for i,(a,b) in enumerate(PAIRS):
            if universe>>i&1 and rows[a][first]==rows[b][first]:
                p=rows[a][first]
                anchor,bits=blocks.get(p,(a,0));blocks[p]=(anchor,bits|1<<i)
        witness=next((anchor for anchor,bits in blocks.values() if all(bits&~c for c in covers)),None)
        assert witness is not None,('unary saturation',table,first)
        certificate.append(witness)
    return 'blocked_tree',certificate


def main():
    ps=[(0,)+p for p in permutations(range(1,5))]
    visited=bytearray(16**4);records=[];counts=Counter()
    for code in range(16**4):
        if visited[code]:continue
        t=tuple(code>>(4*i)&15 for i in range(4))
        orbit={pack_table(transform(t,p,d)) for p in ps for d in (-1,1)}
        assert min(orbit)==code and not any(visited[j] for j in orbit)
        for j in orbit:visited[j]=1
        kind,cert=solve(t)
        counts[kind+'_orbits']+=1;counts[kind+'_labelled_tables']+=len(orbit)
        records.append([code,len(orbit),'P' if kind=='panel' else 'T',cert])
    assert all(visited) and len(records)==counts['panel_orbits']+counts['blocked_tree_orbits']
    return dict(s=5,word='aa',tables=sum(visited),orbits=len(records),
                native_packets=len(records)*len(ACTIONS)*(1<<S),statistics=dict(counts),
                record_format='[base16 packed public table, orbit size, P panel masks or T per-first-F anchor IDs, certificate]',records=records)

if __name__=='__main__':
    import sys
    obj=main();sys.stdout.write(json.dumps(obj,separators=(',',':'))+'\n')
