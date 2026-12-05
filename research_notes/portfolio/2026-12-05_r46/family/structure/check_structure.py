"""Independent native checks for source-symbol basins and deterministic sparse probes."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
import json, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from r37_certificate import produce, verify
from r43_probes import Experiment, Design


def representatives(e):
    return [c[0] for c in e.classes]


def source_basin(e,r):
    seen = set()
    while r != e.q and r not in seen:
        seen.add(r)
        action = e.rules.get((e.symbol,r))
        if action is None:
            return None
        if action[1] != 0:
            return r
        r = action[0]
    return None


def source_check(e, native):
    groups = defaultdict(list)
    for r in range(e.s):
        groups[source_basin(e,r)].append(e.actions.index((r,0)))
    groups[None].append(0)
    for ids in groups.values():
        for f in range(1<<e.s):
            ys = [e.signature(a,f) for a in ids]
            assert len(set(ys)) <= 2
            if native:
                rows = []
                for a,sig in zip(ids,ys):
                    model = e.model(a,f)
                    packet = produce(model)
                    verify(model,packet)
                    assert e.read(packet) == sig
                    rows.append(packet)
                assert len(set(rows)) == len(set(ys))
    return sum(map(len,groups.values())) * (1<<e.s) if native else 0


def positive_parts(e,a):
    result = []
    for end,hit,strict in e.profiles[a]:
        result.append((strict if strict is not None else hit) & ~(1<<e.q))
    return result


def demands(e, initial):
    reps = representatives(e)
    result = set()
    for i,a in enumerate(reps):
        for b in reps[:i]:
            if any(e.signature(a,f) != e.signature(b,f) for f in initial):
                continue
            options = []
            for x,y in zip(positive_parts(e,a),positive_parts(e,b)):
                for present,absent in ((x,y),(y,x)):
                    diff = present & ~absent
                    if diff:
                        w = (diff & -diff).bit_length()-1
                        options.append((absent.bit_count(),w,absent))
            assert options
            _, witness, blockers = min(options)
            result.add((witness,blockers))
    return sorted(result)


def choose_probe(pairs,s,q,bound):
    # For a partial assignment we sum exact conditional probabilities of all
    # still satisfiable witnessing events; the better branch never loses mean.
    p = Fraction(1,bound+1)
    def score(yes,no):
        total = 0
        for witness,blockers in pairs:
            w = 1<<witness
            if no&w or yes&blockers:
                continue
            total += (1 if yes&w else p) * (1-p)**((blockers&~no).bit_count())
        return total
    yes,no = 0,1<<q
    for i in range(s):
        if i != q:
            bit = 1<<i
            if score(yes|bit,no) >= score(yes,no|bit):
                yes |= bit
            else:
                no |= bit
    return yes


def panel(e,bound,cutoff):
    tests = [(1<<e.s)-1,1<<e.q]
    remain = demands(e,tests)
    while remain and len(tests)-2 < cutoff:
        probe = choose_probe(remain,e.s,e.q,bound)
        new = [(w,b) for w,b in remain if not (probe>>w&1 and not probe&b)]
        assert len(new)<len(remain)
        tests.append(probe)
        remain = new
    tests.extend(sorted({1<<w for w,blockers in remain}))
    assert len({tuple(e.signature(a,p) for p in tests) for a in representatives(e)}) == len(e.classes)
    return tests


def main():
    rng=random.Random(4606)
    records=defaultdict(int)
    for word in ('aa','aab','aba','baa','aabbb','abbab'):
        for s in range(2,8):
            for trial in range(12):
                q=rng.randrange(s)
                strict=trial%3==0
                direction=(-1,1)[trial%2]
                table={}
                for c,r in product(sorted(set(word)),range(s)):
                    if rng.randrange(8) and (c,r)!=('a',q):
                        table[c,r] = rng.randrange(s), direction if strict else rng.choice((-1,0,0,1))
                e=Experiment(word,s,table,'a',q)
                native=trial in (0,1) and s<=5
                records['native_packets']+=source_check(e,native)
                records['public_models']+=1
                if strict:
                    assert all(m.bit_count()<=len(word) for a in range(len(e.actions)) for m in positive_parts(e,a))
                    tests=panel(e,len(word),trial%5)
                    records['strict_panels']+=1
                    records['strict_panel_total_probes']+=len(tests)
                if s<=3 and trial<5:
                    d=Design(e)
                    depth=d.adaptive()[0]
                    kinds=len({e.class_of[e.actions.index((r,0))] for r in range(s)})
                    moving=sum((rule[1]!=0) for (c,r),rule in table.items() if c=='a')
                    assert kinds+1 <= 2**depth*(1+moving) or depth==0
                    records['exact_adaptive_trees']+=1
    assert 15*51*229**39 < 10*256**39
    assert 15*229**39 < 256**39
    records['strict_length_three_excludes_from_s']=51
    return records

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
