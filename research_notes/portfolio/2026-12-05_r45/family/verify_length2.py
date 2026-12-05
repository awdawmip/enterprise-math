"""Independent orbit count and replay of the compact witnesses using R43 cut profiles."""
import json
from collections import Counter
from itertools import permutations,product
from pathlib import Path
from r43_probes import Experiment,Design


def cycle_type(p):
    seen={0};lengths=[]
    for i in range(1,5):
        if i in seen:continue
        j=i;l=0
        while j not in seen:
            seen.add(j);l+=1;j=p[j]
        lengths.append(l)
    return tuple(sorted(lengths))


def burnside():
    types=Counter(cycle_type((0,)+p) for p in permutations(range(1,5)))
    fixed={}
    for lengths in types:
        totals=[]
        for sign in (1,-1):
            total=1
            for ell in lengths:
                targets=1+sum(k for k in lengths if not ell%k)
                dirs=3 if sign**ell==1 else 1
                total*=1+targets*dirs
            totals.append(total)
        fixed[str(lengths)]=[types[lengths],*totals]
    weighted=sum(n*(pres+rev) for n,pres,rev in fixed.values())
    assert weighted%48==0
    return weighted//48,fixed


def main():
    data=json.loads(Path(__file__).with_name('length2.json').read_text())
    n,burn=burnside();assert n==len(data['records'])==1682
    actions=[None]+list(product(range(5),(-1,0,1)))
    seen=set();exceptions=[]
    for code,mult,kind,c in data['records']:
        assert code not in seen
        table=[(code>>(4*i))&15 for i in range(4)]
        rules={('a',i+1):actions[d] for i,d in enumerate(table) if d}
        orbit=set()
        for ren in permutations(range(1,5)):
            names=(0,)+ren
            for sign in (1,-1):
                mapped=0
                for (_,r),(v,step) in rules.items():
                    action=(names[v],step*sign)
                    mapped+=actions.index(action)*16**(names[r]-1)
                orbit.add(mapped)
        assert len(orbit)==mult and min(orbit)==code and not(seen&orbit)
        seen.update(orbit)
        e=Experiment('aa',5,rules,'a',0)
        if kind=='P':
            assert len(c)<=4
            patterns={tuple(e.signature(a,c0) for c0 in c) for a in range(16)}
            assert len(patterns)==len(e.classes)
        else:
            assert kind=='T' and len(c)==32
            for f,anchor in enumerate(c):
                row=e.signature(anchor,f)
                group=[ids[0] for ids in e.classes if e.signature(ids[0],f)==row]
                for follow in range(32):
                    assert len({e.signature(a,follow) for a in group})<len(group)
            solver=Design(e);f=len(solver.fixed());d=solver.adaptive()[0]
            assert (f,d)==(5,3)
            exceptions.append(dict(code=code,multiplicity=mult,f=f,d=d))
    assert len(seen)==16**4
    return dict(covered=len(seen),orbits=n,class_multiplicity_ordinary_reflected_fixed=burn,exceptions=exceptions)


if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
