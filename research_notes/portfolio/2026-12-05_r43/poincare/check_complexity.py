"""Check two reductions as common integer affine systems, and the pair-support boundary."""
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path
import argparse
import json


def primes_after(n,count):
    primes=[]
    x=max(n+1,5)
    while len(primes)<count:
        if all(x%i for i in range(2,isqrt(x)+1)):
            primes.append(x)
        x+=1
    return primes


def crt(values,primes):
    x=0
    modulus=1
    for value,p in zip(values,primes):
        x+=modulus*((value-x)*pow(modulus,-1,p)%p)
        modulus*=p
    return x


def check_sat(clauses,n):
    primes=primes_after(3,len(clauses))
    e=crt([sum(l<0 for l in c) for c in clauses],primes)
    a=[]
    for i in range(1,n+1):
        # delta is the change in true-literal count after setting variable i.
        delta=[c.count(i)-c.count(-i) for c in clauses]
        a.append(crt([-v*pow(2,-1,p) for v,p in zip(delta,primes)],primes))
    assignments=witnesses=0
    for bits in product((0,1),repeat=n):
        assignments+=1
        slope=e-2*sum(x*t for x,t in zip(bits,a))
        truth=all(any(bool(bits[abs(l)-1])==(l>0) for l in c) for c in clauses)
        sols=[[q for q in range(p) if (1+slope*q)%p==0] for p in primes]
        assert truth==all(sols)
        if truth:
            q=crt([xs[0] for xs in sols],primes)
            assert (3+slope*q-2)%prod(primes)==0
            witnesses+=1
    return assignments,witnesses


def cover_signatures(n,sets):
    primes=primes_after(len(sets),n)
    weights=[crt([pow(2,-1,p) if i in A else 0 for i,p in enumerate(primes)],primes) for A in sets]
    return primes,weights


def check_cover(n,sets):
    primes,weights=cover_signatures(n,sets)
    P=prod(primes)
    tested=passed=0
    for bits in product((0,1),repeat=len(sets)):
        counts=[sum(1 for chosen,A in zip(bits,sets) if chosen and i in A) for i in range(n)]
        expected=all(c==1 for c in counts)
        delta=3-2*sum(w for selected,w in zip(bits,weights) if selected)-2
        assert (delta%P==0)==expected
        tested+=1
        passed+=expected
    return tested,passed


def perfect_matching(vertices,edges):
    if not vertices:
        return True
    u=min(vertices)
    return any(perfect_matching(vertices-{u,v},edges) for v in vertices-{u} if tuple(sorted((u,v))) in edges)


def run():
    clauses=tuple(tuple(s*(i+1) for i,s in enumerate(signs)) for signs in product((-1,1),repeat=3))
    sat_formulas=sat_inputs=sat_roots=sat_unsolved=0
    for count in range(9):
        for selected in combinations(clauses,count):
            tested,passed=check_sat(selected,3)
            sat_formulas+=1;sat_inputs+=tested;sat_roots+=passed;sat_unsolved+=not passed
    for selected in [((1,1,1),(-1,-1,-1)),((1,-1,1),(-1,2,2)),((-1,-1,2),(2,-1,-2),(1,-2,1))]:
        tested,passed=check_sat(selected,2)
        sat_formulas+=1;sat_inputs+=tested;sat_roots+=passed;sat_unsolved+=not passed
    family_options=tuple(combinations(range(6),3))
    systems=roots=accepted=0
    for size in range(4):
        for family in combinations(family_options,size):
            t,z=check_cover(6,family)
            systems+=1;roots+=t;accepted+=z
    # Full exact-cover instances with four selected triplets and a mixing alternative.
    for family in [((0,1,2),(3,4,5),(6,7,8),(9,10,11)),((0,1,2),(0,3,4),(2,3,5),(1,4,5))]:
        t,z=check_cover(max(max(A) for A in family)+1,family)
        systems+=1;roots+=t;accepted+=z
    edges=tuple(combinations(range(4),2)); graphs=0
    for size in range(7):
        for family in combinations(edges,size):
            t,z=check_cover(4,family)
            assert bool(z)==perfect_matching(set(range(4)),set(family))
            graphs+=1
    return dict(three_cnf_formulas=sat_formulas,three_cnf_assignment_checks=sat_inputs,
                three_cnf_surviving_root_labels=sat_roots,three_cnf_unsatisfiable_formulas=sat_unsolved,
                triple_cover_systems=systems,triple_cover_root_checks=roots,triple_cover_surviving_labels=accepted,
                pair_support_graphs=graphs)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    args=p.parse_args();result=run()
    path=Path(__file__).with_name('complexity-verification.json')
    if args.write:path.write_text(json.dumps(result,indent=2)+'\n')
    else:assert result==json.loads(path.read_bytes())
    print(json.dumps(result))
