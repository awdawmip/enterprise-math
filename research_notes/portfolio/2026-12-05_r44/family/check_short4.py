"""Exact shortest-word check for four states: all length-two tables and an explicit length-three witness."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import json

from check_sharp import literal_packet
from r37_certificate import produce,verify
from r43_probes import Experiment


def analyze(e,full=False):
    k=len(e.actions); nf=1<<e.s
    # Independent native-byte partitions, with no state-profile equality assumption.
    rows=[]
    for a in range(k):
        packet_row=[]
        for F in range(nf):
            m=e.model(a,F);p=produce(m)
            if full:
                assert p==literal_packet(m)
                verify(m,p)
            packet_row.append(p)
        rows.append(tuple(packet_row))
    groups={}
    for i,row in enumerate(rows):groups.setdefault(row,[]).append(i)
    cls=list(groups.values());rep=list(groups)
    pairs=list(combinations(range(len(rep)),2));u=(1<<len(pairs))-1
    covers=[sum(1<<j for j,(x,y) in enumerate(pairs) if rep[x][f]!=rep[y][f]) for f in range(nf)]
    bad=[];panel=None
    for n in range(e.s+1):
        for P in combinations(range(nf),n):
            missed=u
            for f in P:missed&=~covers[f]
            if missed==0:
                panel=P;break
            if full:
                x,y=pairs[(missed & -missed).bit_length()-1]
                bad.append([list(P),cls[x][0],cls[y][0]])
        if panel is not None:break
    @lru_cache(None)
    def depth(survivors):
        if len(survivors)<=1:return 0,None
        best=None
        for f in range(nf):
            blocks={}
            for i in survivors:blocks.setdefault(rep[i][f],[]).append(i)
            if len(blocks)>1:
                t=(1+max(depth(tuple(b))[0] for b in blocks.values()),f)
                if best is None or t<best:best=t
        return best
    def tree(survivors):
        val,f=depth(survivors)
        if val==0:return {'actions':cls[survivors[0]]}
        blocks={}
        for i in survivors:blocks.setdefault(rep[i][f],[]).append(i)
        return {'F':f,'packet_hex':{p.hex():tree(tuple(b)) for p,b in blocks.items()}}
    d=depth(tuple(range(len(cls))))[0]
    if full:
        return dict(word=e.word,table=[[c,i,*act] for (c,i),act in sorted(e.rules.items())],classes=cls,
                    action_ids=e.actions,fixed_panel=panel,smaller_panel_collisions=[x for x in bad if len(x[0])<len(panel)],
                    adaptive_depth=d,native_tree=tree(tuple(range(len(cls)))))
    return len(panel),d


if __name__=='__main__':
    actions=[None]+list(product(range(4),(-1,0,1)))
    histogram=Counter()
    for table in product(actions,repeat=3):
        public={('a',r):act for r,act in enumerate(table,1) if act is not None}
        f,d=analyze(Experiment('aa',4,public,'a',0));histogram[f'{f},{d}']+=1
    assert sum(histogram.values())==2197 and '4,2' not in histogram
    public={('a',1):(0,1),('a',3):(1,0),('b',0):(0,1),('b',1):(0,0),('b',2):(1,0),('b',3):(2,0)}
    witness=analyze(Experiment('aab',4,public,'a',0),True)
    assert len(witness['fixed_panel'])==4 and witness['adaptive_depth']==2
    print(json.dumps(dict(length_two_public_tables=2197,length_two_native_packets=2197*13*16,
                          length_two_histogram=dict(histogram),length_three=witness,minimum_length=3),indent=2,sort_keys=True))
