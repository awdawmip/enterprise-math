# R886 — Sharp subgroup orbit rigidity and K4 registration

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Independent informed portable coordinate-graph research, not a formal Task or native physical/BRC execution. Own recovery: EM-DIRECT-82A007, TASK_RESEARCH, RA-708BCC309CE076D8BB599B91, session MCP-ec17f2f30fb8409f8e664eb29ae6c08c, runs=[], execution_authorized=false. Previous owner request r3-20261129-r885-running-read SUCCEEDED with RUNNING tasks=[] as of 2026-11-29T06:19:52.532630Z; current r3-20261129-r886-running-read WAITING_RESOURCE/SOURCE_LOCK_BUSY at last check. No shared Task ownership changed.

Sources: global canonical entries verified same blobs at d62fa361466add724c4db1bf9f749bfc81ccc4cc, global P000 V4, ACTIVE worldview, task/informed research, math, journal and Activity protocols; current EM continuation/portable/AGENTS/research method/identity/Activity rules. Scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389 unchanged: p000_reality_foundation.json V5; definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md; definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md; definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json; definitions/P000_SIX_AXIS_PAIRWISE_ORTHOGONALITY_20260905.md and definitions/P000_DISCRETE_DIRECTION_TRIADIC_BALANCE_20260905.md. Frozen generated EM_FOUNDATION_STARTUP and HEARTBEAT_WORLD_NATIVE_X6_TIME locators returned 404; no repin. Predecessor R885 ec5139a1206729021e5eca5d7904cb8b1ffe65d1:research_notes/portable_direct/R885_UNKNOWN_S6_REGISTRATION_AND_SHARP_LOCAL_RIGIDITY.md, R882 f26f3ec6851a4e0faebc985bd63195b4cb870f27:research_notes/portable_direct/R882_TEMPORAL_OBSERVER_OPTIMAL_SCHEDULE_AND_DEPTH.md (K4 edge/STAR indexing). P000 labels AB, AC, AD, BC, BD, CD and FCC rotational atlas; the result is for the explicitly defined coherent vertex-induced edge permutations, not a claim that every physical carrier produces the complete observation or that orientations have no signs.

## 1. Sharp pairwise orbit collision threshold

Let G be any subgroup of coordinate permutations of n axes (n=6 for X6). Let x in Z^n be the complete starting coordinate in a fixed signed chart. Reuse R883/R885: B_M(x)={y:||y-x||_1<=M, sum(y-x)=M mod 2}, precisely the endpoints of M signed unit steps. An absolute observation reports the G-orbit of y, not the acting group element. Let g be any nonidentity permutation. Define a=gx, L_g=||a-x||_1/2, J_g={i:a_i!=x_i}. L_g is an integer because sums of a,x agree. Set e_g=1 iff J_g is empty OR J_g consists of exactly the two indices of one 2-cycle of g; otherwise e_g=0. Define T_g=L_g+e_g.

Theorem: there exist two DISTINCT endpoints y,g^{-1}y in B_M(x) iff M>=T_g. Consequently absolute orbit observation is uniformly injective on B_M(x) iff M<T_G(x)=min_{g in G, g!=1} T_g. For the trivial group set T_G=infinity.

Proof: simultaneous reachability of y,g^{-1}y is equivalent to the two distances from y to x,a being <=M and their parity being M; parity of the two distances agrees since sum x=sum a. Triangle inequality excludes M<L_g. At M=L_g, both distances must equal L_g and equality in the coordinatewise triangle inequality forces each y_i to lie between x_i and a_i. Conversely any such midpoint works if not fixed by g, because parity is then exactly L_g. For L_g=0 the only midpoint is x and it is fixed. When J consists of one 2-cycle, write its starts as p<q (after ordering the two indices); the two-distance equalities force the two midpoint coordinates to agree, while other coordinates remain x, fixed on their cycles. Thus all midpoints fixed.

Conversely let J nonempty and suppose all integer midpoints are fixed. Write b_i=|a_i-x_i|>0 and s_i=sgn(a_i-x_i) on J, and y_i=x_i+s_i t_i, 0<=t_i<=b_i integer, sum t_i=L_g. For any distinct i,j in J one can choose a feasible allocation with t_i<b_i and t_j>0: reserve 1 at j, reduce the capacity at i by 1, then distribute L_g-1 among residual capacities totaling 2L_g-2 (valid for L_g>=1). Transferring one unit j to i gives a second midpoint. Their difference s_i e_i-s_j e_j must be g-fixed. Since neither index is a fixed point of g, this requires the two indices to form a 2-cycle (and their signs to be opposite). If |J|>2 this is impossible for all pairs. |J| cannot be 1 since sum a=sum x. Hence only the single active 2-cycle case can have all midpoints fixed.

For M>L_g choose a midpoint y0. If y0 is not fixed and M-L_g even, use y0 and pad paths by canceling pairs. If M-L_g odd, perturb y0 by one signed unit on an axis moved by g: at least one sign preserves non-fixedness, because the difference of the two choices is twice a nonfixed basis vector. Both distances <=L_g+1 and both parities flip. If y0 is fixed, perturb on a moved axis by one unit for odd gap or two units for even positive gap. The resulting y is not fixed, both distances <=M and parity correct. This also handles x fixed by g. Thus T_g is sharp for every M, not just a lower bound. For the group, any collision corresponds to one nonidentity g and conversely. QED.

An exact O(|G| n) arithmetic-operation test computes T_G from explicit group permutations, including input integer bit lengths. No enumeration of reachable coordinate balls is required. This is not a claim of polynomial time in n for groups given only by generators. For S_n (n>=2) the previous closest-pair threshold g_min+1 is recovered: a transposition realizes it; for other permutations L>=g_min when coordinates distinct, and >=2g_min when at least three active indices (cycle travel on a line, at least two distinct gaps, or two disjoint transpositions). When ties exist, a stabilizing transposition gives threshold 1. Alternatively invoke R885 for the exact S6 equality.

## 2. Relative readout and common depth (n=6)

Let the coherent observation be the G-orbit of can6(y)=y-min(y)*1. If two endpoints share it, y'=g y+h*1 for some integer h. Then |sum(y'-y)|=6|h|<=2M. In particular M<=2 forces h=0, so exactly the same orbit collision theorem applies. For M>=3 ambiguity exists for every x and every G including the identity: for odd M>=3 take y=x+(1,1,1,0,0,0), y'=y-1; distances are 3,3. For even M>=4 take y=x+(2,1,1,0,0,0), y'=y-1; distances 4,4. Pad canceling pairs to exact M. Thus relative orbit observer is uniformly injective iff M<min(T_G,3). A fixed input readout may still be unique beyond the uniform threshold.

Exact readout fiber: for each DISTINCT q in the orbit of the supplied min-zero relative readout r, compute H_q={h integer: sum |q_i+h-x_i|<=M, sum r_i-sum x_i=M mod2}. Each is an integer interval (possibly empty) by convexity; sort x_i-q_i and solve piecewise linear inequalities. Enumerate each q once, retaining its source permutations and stabilizers separately. All pairs (q,h) give different labeled endpoints; all such endpoints are recovered. Even if the union of intervals has gaps, its diameter <=floor(M/3), using the sum difference bound above. For each candidate y, keep R883 N_M(y-x) as its distinct ordered-path multiplicity if that observer is needed; do not multiply endpoint count by the group stabilizer, or erase ordered branches. This is a complete finite-fiber certificate for the declared endpoint observer only.

## 3. K4 edge action: strictly stronger than S6

Use axis order (AB,AC,AD,BC,BD,CD). Every permutation of the four K4 vertices induces a permutation of the six edges. This is a faithful 24-element subgroup; evaluate only 23 nonidentity actions. The above criterion handles all stabilizer cases, including repeated axis coordinates, and retains joint edge incidence rather than replacing it with a fully unordered multiset.

Examples verified by direct exact threshold computation and independent endpoint enumeration:
- x=(0,0,4,8,12,16): T_G=5 despite a repeated coordinate (S6 threshold 1).
- x=(0,0,0,8,12,16): T_G=5 despite three equal coordinates.
- x=(0,1,2,3,4,5): T_G=2.
- x=(0,1,4,9,16,25): T_G=10.

In the first two cases full absolute endpoint orbits are uniquely decodable for M=0..4; full relative endpoint orbits uniquely decodable for M=0..2. Note that this does NOT imply unique rotation labels, since stabilizers of a particular endpoint can be nontrivial. The general subgroup threshold makes the collision question a finite group evaluation, not a brute-force path or assignment search.

## 4. Actual independent exact integer verification

Executed the standalone Python 3 script below locally. It enumerates all 3^6 anchors in {0,1,2}^6 plus four explicit examples, and signed-step endpoints for M=0..3, grouping by actual complete absolute and relative K4 orbits. Separately checks each nonidentity S6 permutation for five anchors and M=0..4 by explicit membership of permuted endpoints. No random samples or floating arithmetic. Output:
```text
{'anchors': 733, 'endpoint_checks': 285870, 'uniform_checks': 5864, 'individual_permutation_checks': 17975}
examples [((0, 0, 4, 8, 12, 16), 5), ((0, 0, 0, 8, 12, 16), 5), ((0, 1, 2, 3, 4, 5), 2), ((0, 1, 4, 9, 16, 25), 10)]
failures 0
```

```python
from itertools import permutations, product, combinations
from collections import Counter
from math import gcd
E=list(combinations(range(4),2))
G=[tuple(E.index(tuple(sorted((p[i],p[j])))) for i,j in E) for p in permutations(range(4))]
I=tuple(range(6))
def perm(x,g): return tuple(x[i] for i in g)
def l1(x,y): return sum(abs(a-b) for a,b in zip(x,y))
def threshold(x,g):
    a=perm(x,g); L=l1(x,a)//2
    active=[i for i in range(6) if x[i]!=a[i]]
    bad=(not active or (len(active)==2 and g[active[0]]==active[1] and g[active[1]]==active[0]))
    return L+int(bad)
def orbit(x,G): return min(perm(x,g) for g in G)
B=[{(0,)*6}]
for m in range(1,5):
    B.append({tuple(v+(s if i==j else 0) for i,v in enumerate(z)) for z in B[-1] for j in range(6) for s in (-1,1)})
anchors=list(product(range(3),repeat=6))+[(0,0,4,8,12,16),(0,0,0,8,12,16),(0,1,2,3,4,5),(0,1,4,9,16,25)]
checks=Counter(); examples=[]
for x in anchors:
    T=min(threshold(x,g) for g in G if g!=I)
    checks['anchors']+=1
    for m in range(4):
        ys={tuple(a+b for a,b in zip(x,z)) for z in B[m]}
        full={orbit(y,G) for y in ys}
        rel={tuple(a-min(y) for a in orbit(y,G)) for y in ys}
        assert (len(full)==len(ys))==(m<T),(x,m,T,'full')
        assert (len(rel)==len(ys))==(m<min(T,3)),(x,m,T,'relative')
        checks['endpoint_checks']+=len(ys);checks['uniform_checks']+=2
    if x in anchors[-4:]: examples.append((x,T))
# Independently check individual permutation thresholds for all 720 permutations and selected anchors, M=0..4.
for x in [(0,)*6,(0,0,1,1,2,2),(0,1,2,3,4,5),(0,0,4,8,12,16),(-2,1,-1,2,0,1)]:
    for m in range(5):
        ys={tuple(a+b for a,b in zip(x,z)) for z in B[m]}
        for g in permutations(range(6)):
            if g==I: continue
            actual=any((p:=perm(y,g))!=y and p in ys for y in ys)
            assert actual==(m>=threshold(x,g)),(x,g,m,threshold(x,g))
            checks['individual_permutation_checks']+=1
print(dict(checks));print('examples',examples);print('failures',0)
```

## 5. Next frontier

Resolve whether partial coherent K4 STAR readouts with time-linked rotation transitions suffice for the full orbit observation assumed here; retain actual signed chart and carrier identities, and compute the additional incidence observation needed to distinguish residual fibers. Distinguish endpoint from rotation label and path history. No physical trajectory, typed BRC runtime, actual Port registration or TRIADIC_CLOSURE_E validation was run. No independent review or external novelty claim.
