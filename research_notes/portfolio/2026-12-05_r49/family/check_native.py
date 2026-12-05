"""Native fixed costs and endpoint types for the sharp obstruction's 13-state control table."""
from collections import Counter,defaultdict
from itertools import product
import json
from r37_certificate import produce,verify
from r43_probes import Experiment

S=13
A=[0,9,6,15,12,21,18,27,24,2,3,33,38]
B=[37,3,0,7,4,13,10,19,16,37,34,2,29]
P=[1,3,5,7];T=[2,4,6,8];U=[0,9,10,11,12]


def run():
    acts=[None]+list(product(range(S),(-1,0,1)))
    rules={k:acts[v] for k,v in zip(product('ab',range(S)),A+B) if v}
    e=Experiment('aab',S,rules,'a',0)
    pairs=[];bins=Counter()
    for p,t in zip(P,T):
        pairs.append((acts.index((t,0)),acts.index((p,1))))
        pairs.append((acts.index((p,0)),acts.index((t,1))))
    pairs.append((0,acts.index((0,0))))
    assert len(e.classes)==40
    for i,act in enumerate(acts):
        if act is None or act[1]>=0:bins[tuple(j[0] for j in e.profiles[i])]+=1
    assert bins=={(0,0):11,(0,14):8,(14,0):8}
    # Each of the eight singleton forest probes omits q. Supplement the first four
    # by one otherwise absent state apiece. This preserves all internal escape contrasts.
    fixed=[1]+[(1<<r)|((1<<(r+8)) if r<=4 else 0) for r in range(1,9)]
    masks=set(fixed)|{0}|{1<<r for r in range(S)}
    masks.update((1<<i)|(1<<j) for i in range(S) for j in range(i))
    feasible=[0]*len(pairs);root_classes=Counter()
    raw_verified=0;panel_patterns=[[] for _ in acts]
    for f in range(1<<S):
        def value(i):
            a,b=e.profiles[i]
            return (a[0],b[0],bool(a[2]&f),bool(b[1]&f))
        obs=[value(i) for i in range(len(acts))]
        differing=[i for i,(a,b) in enumerate(pairs) if obs[a]!=obs[b]]
        assert len(differing)<=1
        for i in differing:feasible[i]+=1
        if not any(i<8 for i in differing):
            root_classes[len({obs[i] for i in range(len(acts)) if obs[i][:2]==(14,0)})]+=1
        if f in masks:
            raw=[]
            for i in range(len(acts)):
                m=e.model(i,f);packet=produce(m);verify(m,packet)
                assert e.read(packet)==e.signature(i,f)
                raw.append(packet);raw_verified+=1
                if f in fixed:panel_patterns[i].append(packet)
            # Equality partitions, including every free exit and every physical prior.
            assert len(set(zip(obs,raw)))==len(set(obs))==len(set(raw))
    assert all(feasible) and max(root_classes)<=3 and len(set(map(tuple,panel_patterns)))==40
    return dict(states=S,table_a=A,table_b=B,classes=40,active_counts=[11,8,8],
                fixed_optimum=9,upper_panel=fixed,lower_pairs=pairs,separating_masks_per_pair=feasible,
                masks_checked=1<<S,native_masks=len(masks),native_packets=raw_verified,
                D0_answer_counts_when_eight_pairs_tied=dict(root_classes))


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
