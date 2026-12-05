"""Enumerate actual full-packet root partitions and all legal second queries."""
from collections import Counter,defaultdict
from itertools import product,combinations
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from r37_certificate import produce,verify
from r43_probes import Experiment

# Two all-distinguishable sharp five-state models realizing all four endpoint
# bins, and the retained nine-state sharp example. IDs equal 3*r+2+d.
TABLES={
    'five_right':[0,11,3,9,11, 12,12,0,12,8],
    'five_left':[0,11,7,9,5, 4,8,13,7,11],
    'nine_right':[0,18,20,9,8,3,12,15,21, 10,12,22,23,25,4,20,26,12],
}


def tables(e):
    rows=[]
    for a in range(len(e.actions)):
        row=[]
        for f in range(1<<e.s):
            m=e.model(a,f)
            raw=produce(m)
            verify(m,raw)
            assert e.read(raw)==e.signature(a,f)
            row.append(raw)
        rows.append(row)
    return rows


def direct_chain(e,z):
    seen=set(); r=z
    while r not in seen and r!=e.q:
        seen.add(r)
        rule=e.rules.get(('a',r))
        if rule is None:break
        r,d=rule
        if d:return seen if d==-1 else None
    return None


def scan(e,rows,exact_fixed=False):
    s=e.s; q=e.q
    assert len(set(map(tuple,rows)))==3*s+1
    edge={(d,r) for (c,t),(r,d) in e.rules.items() if (c=='a' and d==-1) or (c=='b' and d==1)}
    assert len(edge)==1
    (direction,z),=edge
    active=[a for a,k in enumerate(e.actions) if k is None or k[1]>=0 or (direction==-1 and k==(z,-1))]
    endpoints=Counter(tuple(bool(x[0]) for x in e.profiles[a]) for a in active)
    chain=(direct_chain(e,z) if direction<0 else None)
    if direction<0 and chain is None:
        assert (False,True) not in endpoints
    allmasks=(1<<(1<<s))-1
    splits={(a,b):sum(1<<f for f in range(1<<s) if rows[a][f]!=rows[b][f])
            for a,b in combinations(range(len(rows)),2)}
    def resolvers(block):
        result=allmasks
        for a,b in combinations(block,2):result &= splits[a,b]
        return result
    singleton_panel=[1<<i for i in range(s)]
    assert len({tuple(row[f] for f in singleton_panel) for row in rows})==len(rows)
    if exact_fixed:
        for k in range(s):
            for panel in combinations(range(1<<s),k):
                assert len({tuple(row[f] for f in panel) for row in rows})<len(rows)
    halt=e.actions.index(None); stay=e.actions.index((q,0))
    stats=Counter(); selected=None
    nontrivial_hist=Counter()
    for f in range(1<<s):
        blocks=defaultdict(list)
        for a,row in enumerate(rows):blocks[row[f]].append(a)
        pending={tuple(b):resolvers(b) for b in blocks.values() if len(b)>1}
        if not all(pending.values()):continue
        b=len(pending)
        assert all(set(g)<=set(active) for g in pending)
        beta=2 if f>>q&1 else 4
        assert b<=sum(min(beta,m//2) for m in endpoints.values())<=4*beta
        assert all(len(block)<=4 for block in pending)
        panel=[f]
        if not (f>>q&1):
            block=tuple(blocks[rows[halt][f]])
            assert set(block)=={halt,stay}
            assert all((g>>q)&1 for g in range(1<<s) if pending[block]>>g&1)
            if chain is not None:
                if not any(f>>r&1 for r in chain):
                    neg=e.actions.index((z,-1));stay_z=e.actions.index((z,0))
                    other=tuple(blocks[rows[neg][f]])
                    assert set(other)=={neg,stay_z} and len(chain)==1
                    g=(1<<q)|(1<<z)
                    assert pending[block]>>g&1 and pending[other]>>g&1
                    panel.append(g)
                    stats['left_shared_probe_roots']+=1
                else:
                    assert b<=12
        while any(not any(mask>>g&1 for g in panel) for mask in pending.values()):
            uncovered=next(mask for mask in pending.values() if not any(mask>>g&1 for g in panel))
            panel.append((uncovered&-uncovered).bit_length()-1)
        assert len({tuple(row[g] for g in panel) for row in rows})==len(rows)
        assert len(panel)<=1+b and len(panel)<=(16 if direction==-1 else 17)
        if f>>q&1:assert len(panel)<=9
        if selected is None or len(panel)<len(selected):selected=panel
        stats['legal_roots']+=1
        stats['legal_q_roots']+=int(bool(f>>q&1))
        nontrivial_hist[b]+=1
    return dict(states=s,exit=[direction,z],endpoint_counts={str(k):v for k,v in sorted(endpoints.items())},
                native_packets=len(rows)*(1<<s),verified_panel=selected,root_counts=stats,
                pending_blocks=nontrivial_hist,exact_fixed=(s if exact_fixed else None),
                cut_chain=(sorted(chain) if chain else None))


def main():
    out={}
    for name,codes in TABLES.items():
        s=len(codes)//2
        actions=[None]+list(product(range(s),(-1,0,1)))
        rules={k:actions[r] for k,r in zip(product('ab',range(s)),codes) if r}
        e=Experiment('aab',s,rules,'a',0)
        result=scan(e,tables(e),s==5)
        assert result['root_counts']['legal_roots']>0
        if s==5:assert len(result['endpoint_counts'])==4
        result['public_table']=codes
        out[name]=result
    return out

if __name__=='__main__':print(json.dumps(main(),sort_keys=True,indent=2))
