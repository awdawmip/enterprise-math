"""Independent coordinate/key and answer audit, using only the four archived CSVs."""
import csv
from collections import Counter
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
N = (77, 91, 119, 217)
T = (15, 225, 75, 45)
D = (15, 45, 75, 225)
C = tuple(1 + isqrt(n - 1) for n in N)
RULES = ((15,15), (45,45,225,225,225,225), (15,75,75), (45,45,45,45))
SQUARES = {a*a % 225 for a in range(225)}


def read(name):
    with (ROOT / name).open() as stream:
        return list(csv.DictReader(stream))


def absolute_count(n, lo, hi):
    return sum((x*x - n) % 225 in SQUARES for x in range(lo, hi))


def audit():
    inputs = read('counts.csv')
    keyed = {k: [] for k in ('full-P','fold-P','flat','group','paired','mixed')}
    collisions = {}
    for j, row in enumerate(inputs):
        a = (43*j*j + 19*j + 7) % 225
        length = 1 + (71*j + 11) % 225
        assert tuple(map(int,(row['j'],row['start'],row['length']))) == (j,a,length)
        for name, windows in keyed.items():
            seen = []
            for i,n in enumerate(N):
                assert absolute_count(n, a+C[i], a+C[i]+length) == int(row['N'+str(n)])
                ds = (T[i],) if name.endswith('-P') else RULES[i]
                if name != 'flat':
                    ds = set(ds)
                shift = C[i] if name in ('fold-P','paired') or (name=='mixed' and i>=2) else 0
                for end in (a+shift,a+length+shift):
                    seen.extend((end,d) for d in ds)
            windows.append(seen)
            if name=='paired':
                repeats = {key for key,k in Counter(seen).items() if k>1}
                if repeats:
                    collisions[j] = repeats
    assert len(inputs)==257 and collisions == {133:{(201,45)},190:{(53,15)}}
    assert absolute_count(217,17,29)==2 and absolute_count(217,22,34)==1
    detail = read('keysets.csv')
    sets = {name:set().union(*map(set,ws)) for name,ws in keyed.items()}
    assert len(detail)==774
    for name, keys in sets.items():
        assert {(int(x['endpoint']),int(x['modulus'])) for x in detail if x[name]=='1'}==keys
    for r in read('keys.csv'):
        name = r['method']
        if name not in keyed:
            name = name.split('-')[0]+'-P'
        ws = keyed[name]
        keys = sets[name]
        values = [sum(map(len,ws)),sum(len(set(w)) for w in ws),len(keys)]
        values.extend(sum(b==d for y,b in keys) for d in D)
        assert values == [int(r[k]) for k in ('calls','within_window','distinct','d15','d45','d75','d225')]
    costs=read('costs.csv')
    assert len(costs)==120
    for col,setup in [('pareto_cold','cold_setup'),('pareto_warm','warm_setup')]:
        points=[tuple(int(row[k]) for k in ('query_resident_bits',setup,'query_stream')) for row in costs]
        for row,p in zip(costs,points):
            dominated=any(q!=p and max(a-b for a,b in zip(q,p))<=0 for q in points)
            assert (row[col]=='1') == (not dominated)
    print('Independent audit: 1028 counts, 774 exact keys, two within-window paired collisions, 120 Pareto labels per temperature.')


if __name__=='__main__':
    audit()
