#!/usr/bin/env python3
"""Exhaustive mod-4 preimage residue audit in Z[x]/(x^8+1).
Uses exact arithmetic on all 128 unit residue classes modulo 2. No factorization.
"""
import json
from collections import Counter,defaultdict,deque
from pathlib import Path

def mul(a,b,m):
    c=[0]*8
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[(i+j)%8]+=(1 if i+j<8 else -1)*x*y
    return tuple(x%m for x in c)

units=[tuple((a>>j)&1 for j in range(8)) for a in range(256) if a.bit_count()%2]
sq4={u:mul(u,u,4) for u in units}
images=defaultdict(set)
pair_counts=Counter()
for u in units:
    for v in units:
        z=mul(u,v,2)
        pair_counts[z]+=1
        images[z].add(tuple((a+b)%4 for a,b in zip(sq4[u],sq4[v])))
assert len(images)==128
assert set(pair_counts.values())=={128}
counts=Counter(len(s) for s in images.values())
affine_sizes=Counter()
closure_failure=[]
for z, cs in images.items():
    first=min(cs)
    diffs={tuple((a-b)%4 for a,b in zip(c,first)) for c in cs}
    closed=all(tuple((a+b)%4 for a,b in zip(c,d)) in diffs for c in diffs for d in diffs)
    affine_sizes[(len(cs),closed)]+=1
    if not closed and len(closure_failure)<3:closure_failure.append({"z":z,"C4":sorted(cs)})
mod2_counts=Counter(len({tuple(a%2 for a in c) for c in cs}) for cs in images.values())
assert mod2_counts==Counter({2:128})
classified=[]
hull_counts=Counter()
derivative_counts=Counter()
non_affine=[]
for z, cs in sorted(images.items()):
    # Necessary for the existing eight sheets modulo the global sign S1 -> -S1.
    assert {tuple(-x % 4 for x in c) for c in cs} == cs
    deriv=sum(z[1::2])%2
    assert len(cs)==(12 if deriv==0 else 32)
    first=min(cs)
    diffs={tuple((a-b)%4 for a,b in zip(c,first)) for c in cs}
    span={(0,)*8}
    frontier=deque(span)
    while frontier:
        a=frontier.popleft()
        for d in diffs:
            c=tuple((x+y)%4 for x,y in zip(a,d))
            if c not in span:
                span.add(c)
                frontier.append(c)
    assert len(span)==(32 if deriv==0 else 64)
    assert len(span)>len(cs)
    hull_counts[(len(cs),len(span))]+=1
    derivative_counts[(deriv,len(cs))]+=1
    classified.append({'z_mod2':list(z),'z_derivative_at_1_mod2':deriv,
        'C4':sorted(cs),'affine_hull_cardinality':len(span)})
    if not any(w['C4_size']==len(cs) for w in non_affine):
        found=False
        for a in sorted(diffs):
            for b in sorted(diffs):
                c=tuple((x+y)%4 for x,y in zip(a,b))
                if c not in diffs:
                    non_affine.append({'C4_size':len(cs),'z':z,'base':first,
                        'a':a,'b':b,'a_plus_b_not_in_differences':c})
                    found=True
                    break
            if found:break
odd_constant=(1,0,0,0,0,0,0,0)
result={
"ring":"Z[x]/(x^8+1)",
"scope":"all 128 unit classes z modulo 2; exact necessary S1=u^2+v^2 mod4 for u*v=z and odd norm",
"unit_classes":len(units),
"unit_pairs":len(units)**2,
"pairs_per_z":128,
"z_classes":len(images),
"all_C4_sets_closed_under_global_sign":True,
"C4_cardinality_histogram":dict(sorted(counts.items())),
"C2_cardinality_histogram":dict(sorted(mod2_counts.items())),
"affine_Z4_coset_histogram":[{"size":k[0],"affine":k[1],"count":v} for k,v in sorted(affine_sizes.items())],
"z_one_C4":sorted(images[odd_constant]),
"affine_failures":closure_failure,
"classification_by_z_derivative":[{'derivative_mod2':k[0],'C4_size':k[1],'z_count':v} for k,v in sorted(derivative_counts.items())],
"affine_hull_histogram":[{'C4_size':k[0],'hull_size':k[1],'z_count':v} for k,v in sorted(hull_counts.items())],
"non_affine_witnesses":non_affine,
"all_residue_sets":classified,
"evidence_kind":"exhaustive exact finite computation; lift-independence and coverage proved separately",
"comparison_source_pin":"2937bc216e6ade1645d9581d783b8b1e51587604"
}
p=Path(__file__).with_name("mod4_frobenius_result.json")
p.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k not in ("all_residue_sets","affine_failures")},indent=2))

