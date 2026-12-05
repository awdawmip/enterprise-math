"""Regenerate native bytes, validate all first-probe failures, and count the exceptional a-state group."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
import json
from r37_certificate import Segment,produce
from check import TABLES
from forest import public_summary


def audit(s,codes):
    actions=[None]+list(product(range(s),(-1,0,1)))
    rules={key:actions[v] for key,v in zip(product('ab',range(s)),codes) if v}
    _,_,advance=public_summary(s,rules)
    special=[r for r in range(s) if r and advance[r] in (0,None)]
    assert len(special)<=1
    rows=[]
    for act in actions:
        table=dict(rules)
        if act is not None:table['a',0]=act
        rows.append([produce(Segment('aab',s,table,frozenset(r for r in range(s) if mask>>r&1)))
                     for mask in range(1<<s)])
    @lru_cache(None)
    def follow(group):
        return next((m for m in range(1<<s) if len({rows[a][m] for a in group})==len(group)),None)
    large=bad=0;good=[]
    for mask in range(1<<s):
        blocks=defaultdict(list)
        for i,row in enumerate(rows):blocks[row[mask]].append(i)
        if any(len(g)>4 for g in blocks.values()):large+=1;continue
        pending=[tuple(g) for g in blocks.values() if len(g)>1]
        next_masks=[follow(g) for g in pending]
        if None in next_masks:bad+=1;continue
        assert not(mask&1) and blocks[rows[0][mask]]==[0,2]
        assert len(pending)>=s-1
        good.append(dict(root=mask,pending_sizes=sorted(map(len,pending)),second_masks=next_masks))
    assert large+bad+len(good)==1<<s and good
    return dict(states=s,special_non_q_states=special,too_large=large,
                no_separating_second=bad,legal_roots=good)


if __name__=='__main__':
    print(json.dumps([audit(s,c) for s,c in sorted(TABLES.items())],indent=2,sort_keys=True))
