"""Certify integer solvability and the least complete finite modulus on the frozen signed affine census."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations
import json
from math import gcd
from pathlib import Path


def diagonal(rows, n):
    a = [list(row) for row in rows]
    pairs = []
    for i in range(min(n, len(a))):
        nonzero = [(abs(a[u][v]),u,v) for u in range(i,len(a)) for v in range(i,n) if a[u][v]]
        if not nonzero:
            break
        _, u, v = min(nonzero)
        a[i],a[u] = a[u],a[i]
        for row in a:
            row[i],row[v] = row[v],row[i]
        while True:
            # Euclidean swaps leave a smaller nonzero pivot whenever division has a remainder.
            for u in range(i+1,len(a)):
                if a[u][i]:
                    q = a[u][i] // a[i][i]
                    a[u] = [x-q*y for x,y in zip(a[u],a[i])]
                    if a[u][i]:
                        a[i],a[u] = a[u],a[i]
                        break
            else:
                for v in range(i+1,n):
                    if a[i][v]:
                        q = a[i][v] // a[i][i]
                        for row in a:
                            row[v] -= q*row[i]
                        if a[i][v]:
                            for row in a:
                                row[i],row[v] = row[v],row[i]
                            break
                else:
                    break
        pairs.append((abs(a[i][i]), a[i][-1]))
    zero = gcd(*(row[-1] for row in a[len(pairs):]))
    signature = tuple(sorted(set((d,gcd(d,c)) for d,c in pairs if c%d)))
    return zero, signature


def passes(profile, m):
    z, pairs = profile
    if m == 0:
        return z == 0 and not pairs
    return z % m == 0 and all(c % gcd(d,m) == 0 for d,c in pairs)


@lru_cache(maxsize=16000)
def det(rows):
    if not rows:
        return 1
    if len(rows)==1:
        return rows[0][0]
    return sum((-1)**j*x*det(tuple(row[:j]+row[j+1:] for row in rows[1:]))
               for j,x in enumerate(rows[0]) if x)


def divisors(rows,n):
    """GCDs of minors. Independent of our row and column reduction, including rational consistency."""
    result=[1]
    for size in range(1,1+min(len(rows),n)):
        g=0
        for rr in combinations(rows,size):
            for cols in combinations(range(n),size):
                g=gcd(g,det(tuple(tuple(r[c] for c in cols) for r in rr)))
                if g==1:
                    break
            if g==1:
                break
        if g==0:
            break
        result.append(g)
    return tuple(result)


def lattice_pass(ds, aug, m):
    if m == 0:
        return len(ds)==len(aug) and ds[-1]==aug[-1]
    # Common factor m^(number of rows - rank of augmented system) cancels.
    r=len(aug)-1
    return gcd(*(v*m**(r-j) for j,v in enumerate(ds)))==gcd(*(v*m**(r-j) for j,v in enumerate(aug)))


def main(inputs):
    data=json.loads(inputs.read_bytes())
    signatures=[]
    independent={}
    for n,rows in data['systems']:
        p=diagonal(rows,n)
        ds=divisors(rows,n)
        aug=divisors(rows,n+1)
        independent.setdefault(p,set()).add((ds,aug))
        signatures.append(p)
    profiles=list(independent)
    ix={p:i for i,p in enumerate(profiles)}
    ids=[ix[p] for p in signatures]
    branches=Counter()
    for row,k in data['branches']:
        # Keep multiplicity of distinct labeled roots with the same integer/modular behavior.
        roots=tuple(sorted(Counter(ids[r] for r in row[1:]).items()))
        branches[ids[row[0]],roots]+=k

    def tally(s):
        base=roots=survive=0
        for (b,rr),qty in branches.items():
            if s[b]:
                base+=qty
            n=sum(mult for r,mult in rr if s[r])
            roots+=qty*n
            if n:
                survive+=qty
        return dict(base_branches=base,labeled_roots=roots,root_surviving_branches=survive)

    integer=[passes(p,0) for p in profiles]
    baseline=[all(passes(p,m) for m in (2,3,5)) for p in profiles]
    allroots={r for _,rr in branches for r,_ in rr}
    allbase={b for b,_ in branches}
    earlier={}
    for m in range(2,100001):
        s=[passes(p,m) for p in profiles]
        wrong={i for i in allroots if s[i]!=integer[i]}
        if not wrong:
            break
        earlier[m] = min(wrong)
    else:
        raise ValueError('least complete modulus exceeds search limit')

    for p,certs in independent.items():
        for ds,aug in certs:
            for test in [0,*range(2,m+1)]:
                assert passes(p,test)==lattice_pass(ds,aug,test),(p,ds,aug,test)
    base_only = next((k for k in range(2,m+1) if all(passes(profiles[i],k)==integer[i] for i in allbase)),None)
    assert sum(branches.values())==122112
    root_total=sum(q*sum(t for _,t in rr) for (_,rr),q in branches.items())
    assert root_total==1096704
    assert tally(baseline)==dict(base_branches=40752,labeled_roots=157392,root_surviving_branches=29376)
    report=dict(branches=sum(branches.values()),labeled_root_tests=root_total,
                systems=len(signatures),profiles=len(profiles),independent_minor_forms=sum(map(len,independent.values())),
                joint_2_3_5=tally(baseline),integral=tally(integer),least_modulus_for_all_roots=m,
                least_modulus_for_all_bases_at_most_root_bound=base_only,
                root_and_branch_counts_by_modulus={k:tally([passes(p,k) for p in profiles]) for k in {2,3,4,5,6,8,9,12,14,30,m}})
    # These four rooted geometries force 4,3,5,7 to divide any good modulus.
    # Conversely every multiple of a verified complete modulus is complete.
    forced=[(4,2),(3,1),(5,1),(7,1)]
    witnesses=[]
    for d,c in forced:
        profile=(0,((d,c),))
        target=ix[profile]
        rid=next(r for row,_ in data['branches'] for r in row[1:] if ids[r]==target)
        witnesses.append(dict(system=data['systems'][rid],geometry=data['examples'][str(rid)],
                              diagonal_obstruction=[d,c],root_count=sum(q*dict(rr).get(target,0) for (_,rr),q in branches.items())))
    assert m==420 and base_only==6
    assert tally(integer)==dict(base_branches=40752,labeled_roots=156744,root_surviving_branches=29376)
    assert len(earlier)==m-2
    report['necessary_factors_with_witnesses']=witnesses
    report['least_modulus_for_branch_existence']=next(k for k in range(2,m+1) if
        tally([passes(p,k) for p in profiles])['root_surviving_branches']==tally(integer)['root_surviving_branches'])
    bad=Counter()
    for (_,rr),qty in branches.items():
        for index,num in rr:
            if baseline[index] and not integer[index]:
                bad[str(profiles[index])] += num*qty
    report['mod30_false_positive_profile_counts']=dict(bad)
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('census',type=Path)
    print(json.dumps(main(parser.parse_args().census),indent=2,sort_keys=True))
