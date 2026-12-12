"""R4 support estimates and regression checks. No online inputs."""
from itertools import product
from math import gcd
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("run without -O")
sys.path.insert(0,str(Path(__file__).resolve().parent))

import counts
import geometry


def losses(low,top):
    gaps = {tuple(t[:3]): t[3:] for t in low["deficits"]}
    for mask,row in enumerate(top["mass"]):
        ps = [i for i in range(3) if mask>>i & 1]
        g = max(sum(v[i] for i in ps) for v in gaps.values())
        assert g == (0,2,3,4,4,5,6,7)[mask]
        assert row[0] == (1,3,5,15,7,21,35,105)[mask]
    for i in (1,2):
        g = 0
        for x in gaps:
            ys = [y for y in gaps if y[1:]==x[1:]]
            for j in range(1,1<<len(ys)):
                priv = [y for k,y in enumerate(ys) if j>>k&1]
                g = max(g,min(gaps[y][i] for y in priv)-len(ys)+len(priv))
        assert g == i+1
    assert all(t[0] == 1 for x,t in gaps.items() if x[0]==1)
    assert all(t[1]<=3 and t[2]<=4 and t[1]+t[2]<=6
               for x,t in gaps.items() if x[0]==1)


def schemes(pins):
    def row(M):
        Q = {5040:2520,3465:6930,6930:6930,13860:6930,27720:13860,
             6160:9240,18480:9240,1008:504,720:360}[M]
        base = next(s for p,y,s,_ in pins if y==6064 and p==Q)
        return Q,base
    checked = 0
    for a,b,c,d,e in product(range(7),range(5),range(3),range(3),range(3)):
        n = 2**a * 3**b * 5**c * 7**d * 11**e
        hits = [(M,r) for M,p,r in counts.TYPES if n%M==0 and (not p or (n//M)%p)]
        assert len(hits)<=1
        if not hits:
            continue
        M,r = hits[0]
        Q,base = row(M)
        h = n//gcd(n,2)
        assert 1+base+counts.weight(h//gcd(h,Q)) == counts.weight(n)-r
        checked += 1
    return checked


def main():
    low = geometry.lows()
    covers = geometry.tables()
    top = counts.top(geometry.R)
    losses(low,top)
    rows = [counts.bounds(b) for b in (15,30,50,100,300,1000,3000,5000)]
    for row in rows[:3]:
        assert counts.brute(row[0]) == row
    return dict(low=low,covers=covers,stock=geometry.stock(),top=top,
                schemes=schemes(covers["pins"]),bounds=rows)


if __name__ == "__main__":
    print(json.dumps(main(),separators=(",",":"),sort_keys=True,indent=2))
