# R909 — Exact six-color three-group cyclic-interval construction

2026-11-30. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.

## Scope and provenance

Continuation of R907@f585190abc79ff30fab8427bff634c794f2ac7f7, R904@737a186195725cb0a0a896121f13cafd6504ca9e and R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02. The prior R908 conversation report identified direction 61 and groups (12,14,20) as its remaining six-color triple; R908 was reported not published and its raw earlier search evidence was not recovered here. We do NOT promote its global exclusion counts to verified Source evidence. Instead we solve this exact triple positively, directly from immutable R902/R904 inputs. No formal task claim or Result. Own session recovery r3-20261130-r909-own-recovery returned original registration SUCCEEDED, no own runs, execution_authorized=false. Researcher EM-DIRECT-82A007 / TASK_RESEARCH, RA-708BCC309CE076D8BB599B91. Prior owner read r3-20261130-r908-running-read SUCCEEDED: empty RUNNING list at 2026-11-30T05:26:56.055291Z. New read r3-20261130-r909-running-read submitted; no shared owner mutation. Frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389, P000 V5, signed X6 torsor, centered slice, joint observer read; generated foundation startup 404. Global immutable entry pair main@472f37f8e8d9443048aa82534f5cda260e6832e5 matched both main blob reads, global P000 V4 and ACTIVE worldview read. Auxiliary finite graph of endpoint observations only; not native Port/BRC dynamics, path provenance, physical time or TRIADIC_CLOSURE_E.

## Theorem

For the R904 fixed quotient Q and direction lambda_61(u,v)=v, the induced periodic graph on J=(12,14,20) times F_61 has chromatic number exactly 6. This gives an explicit six-symbol palette for these three groups; no claim that the other 23 groups have a compatible 26-color allocation.

Write x=v in F_61 and index the three groups by i=0,1,2 in the stated order. Let y_i=(49*x-s_i) mod 61, with s=(0,26,51). Here 49 is the inverse of 5 modulo 61. For i=0,1 take interval boundaries (0,11,21,31,41,51,61); for i=2 take (0,10,21,31,41,51,61). Define f_i(x)=k if y_i belongs to the half-open interval [b_i[k],b_i[k+1]). Thus each group has one color of size 11 and five of size 10, with the long color moved from 0 to 1 in group 20.

The exact directed displacement sets D_ij for the projected graph are:
```json
[[[6,12,18,24,28,33,37,43,49,55],[0,10,14,17,32,55],[0,3,5,15,20,23,24,25,44]],[[0,6,29,44,47,51],[6,7,12,18,24,28,33,37,43,49,54,55],[0,9,26]],[[0,17,36,37,38,41,46,56,58],[0,35,52],[2,6,12,18,24,28,33,37,43,49,55,59]]]
```
An edge joins (i,x) to (j,x+d) for d in D_ij; sets are reverse-symmetric. This includes the zero-offset aggregate constraint for distinct groups.

Upper bound: the finite verifier below checks every directed edge, exactly 4270, with zero equal-color endpoints. Coverage follows because the pattern graph is invariant under simultaneous phase translation and its complete displacement sets are D. Equivalently, after scaling by 49, an equal-color pair in color k requires a difference in (s_j+b_j[k]-s_i-b_i[k])+[-(b_i[k+1]-b_i[k]-1), b_j[k+1]-b_j[k]-1] modulo 61; all these sets avoid 49 D_ij for distinct groups. Within a group nonzero differences of same-color points have scaled cyclic magnitude at most 10, while every scaled self-forbidden displacement has cyclic magnitude at least 11.

Lower bound: already group 12 contains edges at differences 6,12,18,24 and their negatives. For every x, the five vertices x,x+6,...,x+24 form a clique. A proper five-coloring must use every color once on every such clique. Comparing this clique to the one starting at x+6 forces c(x)=c(x+30). Since gcd(30,61)=1, this makes c constant, contradicting the edge of difference 6. Thus at least six colors are necessary, independently of any maximum-independent-set computation. QED.

## Actual computation and reproducibility

A fresh JavaScript integer enumeration of R902's difference rule covered 26,751,368 oriented nonzero even-L1 differences through norm 28, with G3/G4 eligible counts 17,628 and 52. Regenerated the R904 quotient from these two masks and R904's certified 650 zero-displacement G2 patterns. The G3/G4 contribution counts were 13,342 and 664, total distinct patterns 12,670, all reverse symmetric. This recovers D exactly by projecting dv for the selected groups. For full reproduction, use the R902 mask generator and R904 section/groups and pattern generator at the immutable refs above (R904 specifies masks.bin and r904_quotient.json). The JS run used only G3/G4 masks and the already certified aggregate edges, not a new G2 search. A separate Python search found the explicit parameters step=5, s=(0,26,51), long colors (0,0,1) by testing cyclic interval partitions of lengths 10/11. The fixed witness was then checked in JavaScript, so search heuristics are irrelevant to validity. Color sizes: [[11,10,10,10,10,10],[11,10,10,10,10,10],[10,11,10,10,10,10]].

Reproduction in Python (no dependencies besides standard library; if the prior quotient JSON is available it also checks D against actual projected source patterns):
```python
import json, os
p=61
J=[12,14,20]
D=[[[6,12,18,24,28,33,37,43,49,55],[0,10,14,17,32,55],[0,3,5,15,20,23,24,25,44]],[[0,6,29,44,47,51],[6,7,12,18,24,28,33,37,43,49,54,55],[0,9,26]],[[0,17,36,37,38,41,46,56,58],[0,35,52],[2,6,12,18,24,28,33,37,43,49,55,59]]]
if os.path.exists('r904_quotient.json'):
    P=json.load(open('r904_quotient.json'))['patterns']
    assert len(P)==12670
    for i in range(3):
        for j in range(3):
            assert sorted({b%p for a0,b0,a,b in P if a0==J[i] and b0==J[j]})==D[i][j]
s=[0,26,51]
B=[[0,11,21,31,41,51,61],[0,11,21,31,41,51,61],[0,10,21,31,41,51,61]]
def f(i,x):
    y=(49*x-s[i])%p
    return next(k for k in range(6) if B[i][k]<=y<B[i][k+1])
count=0
for i in range(3):
    for j in range(3):
        assert set(D[j][i])=={(-d)%p for d in D[i][j]}
        for d in D[i][j]:
            for x in range(p):
                assert f(i,x)!=f(j,(x+d)%p)
                count+=1
assert count==4270
assert all(d in D[0][0] for d in [6,12,18,24])
print('verified',count,'directed edges; exact chromatic number 6')
```

## General constructive tool and next problem

Cyclic interval palette certificate: for each group choose a nonzero common phase multiplier, group-specific offsets, positive interval lengths summing to p and (if desired) independent cyclic color permutations. For each pair of groups and same color, subtract the two intervals in the common phase coordinate. Avoidance of the projected forbidden difference set is necessary and sufficient. The interval difference is a contiguous cyclic interval of length min(p,a+b-1), reducing all phase vertices to finitely many interval tests. The six-color example proves the group-dependent fold route is nonempty; R906's shared arbitrary function no-go does not rule out these separate folds. Next: explore disjoint-palette construction for the remaining 23 groups within 26 symbols, using interval certificates and R907 compatibility prefilters; preserve R908 as an unverified earlier report until its complete raw evidence is recovered. The fixed-W full-code optimum remains 17..18 bits. No independent reviewer or native computation was run.
