"""Check the quadratic lower certificate and all 1024 possible first probes independently."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations,product
import json
from r37_certificate import Segment,produce

S=10
RULE_IDS=(0,18,29,9,8,3,12,15,21,6,29,19,22,23,25,13,0,26,12,10)
PAIRS=((0,2),(5,18),(8,29),(9,11),(8,14),(3,17),(12,20),(15,23),(21,26),(6,29))
ACTIONS=[None]+list(product(range(S),(-1,0,1)))
RULES={key:ACTIONS[i] for key,i in zip(product('ab',range(S)),RULE_IDS) if i}


@lru_cache(None)
def packet(action,mask):
    rules=dict(RULES)
    if action:rules['a',0]=ACTIONS[action]
    F=frozenset(i for i in range(S) if mask>>i&1)
    return produce(Segment('aab',S,rules,F))


def compact():
    masks=[0]+[1<<i for i in range(S)]+[(1<<i)|(1<<j) for i,j in combinations(range(S),2)]
    ids=sorted({a for pair in PAIRS for a in pair})
    raw={(a,f):packet(a,f) for a in ids for f in masks}
    def separates(i,f):
        a,b=PAIRS[i]
        return raw[a,f]!=raw[b,f]
    for i in range(S):
        assert not separates(i,0)
        assert [k for k in range(S) if separates(i,1<<k)]==[i]
    double_counts=Counter()
    for i,j in combinations(range(S),2):
        f=(1<<i)|(1<<j)
        count=int(separates(i,f))+int(separates(j,f))
        assert count<=1
        double_counts[count]+=1
    return dict(action_ids=ids,masks=len(masks),native_packets=len(raw),double_masks_by_pairs_separated=double_counts)


def roots():
    @lru_cache(None)
    def separates_block(block):
        return next((f for f in range(1<<S) if len({packet(a,f) for a in block})==len(block)),None)
    good=[];large=0;failed=0
    for f in range(1<<S):
        groups=defaultdict(list)
        for a in range(len(ACTIONS)):groups[packet(a,f)].append(a)
        if any(len(g)>4 for g in groups.values()):
            large+=1;continue
        undecided=sorted(tuple(g) for g in groups.values() if len(g)>1)
        answers=[separates_block(g) for g in undecided]
        if any(g is None for g in answers):
            failed+=1
        else:
            good.append(dict(mask=f,pairs_and_followups=list(zip(undecided,answers))))
    assert [o['mask'] for o in good]==[4,36]
    return dict(usable=good,too_large=large,small_but_unresolvable=failed)


if __name__=='__main__':
    print(json.dumps(dict(compact=compact(),root_census=roots()),indent=2,sort_keys=True))
