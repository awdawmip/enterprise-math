# R887 — K4 partial STAR fibers, hybrid absolute anchor and coherent-frame distance

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Independent informed portable coordinate-graph continuation, not a formal Task, Result, native dynamics or typed BRC execution. Own recovered EM-DIRECT-82A007 / TASK_RESEARCH / RA-708BCC309CE076D8BB599B91, session MCP-ec17f2f30fb8409f8e664eb29ae6c08c, runs=[], execution_authorized=false. R886 owner query SUCCEEDED, RUNNING=[] as of 2026-11-29T07:29:29.860192Z. Current owner query r3-20261129-r887-running-read SUCCEEDED, RUNNING=[], next_cursor=null as of 2026-11-29T08:18:47.975981Z, Source 1940004fed9c9d953ae0b0416fb3884c66dc8b29. No shared Task ownership changed.

Sources: global canonical entries checked at 93bebd818d4123cdf00f4292662a6ceb18a7fc34, global P000 V4, ACTIVE worldview, task/informed research, math, output, journal and Activity protocols; current EM continuation, portable, research method and Activity protocols. Frozen pin a72226e2430ffa4786321ac86e7f0c599d5f0389 unchanged: p000_reality_foundation.json V5; definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md; definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md; definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Generated definitions/EM_FOUNDATION_STARTUP.json returned 404; constituent sources available. R886 immutable 6ae653ed8e139fae4b15bbcef93898a88927b4e8:research_notes/portable_direct/R886_SUBGROUP_ORBIT_RIGIDITY_AND_K4_REGISTRATION.md; R882 f26f3ec6851a4e0faebc985bd63195b4cb870f27:research_notes/portable_direct/R882_TEMPORAL_OBSERVER_OPTIMAL_SCHEDULE_AND_DEPTH.md. R886 threshold formula reused at its actual scope. R883 exact signed-step reachability reused via pinned torsor and predecessor. Section 7 of the pinned centered slice supplies exact carrier axial coordinate (x_i-x_k,x_j-x_k), equivalent to can3; only four STAR carriers are frozen. Here a coherent vertex-induced permutation acts on all reports in one observation batch. Independent local frames, signed rotation and physical/time dynamics are not assumed.

## 1. Two STARs: exact fiber and worst-case capacity

Index six axes by edges AB,AC,AD,BC,BD,CD of K4; S_v is the triple incident to vertex v. Choose S_A,S_B. They share AB, cover five edges V, and omit CD. Relative readouts can3 on both stars determine exactly r_i=y_i-y_AB for i in V, with r_AB=0, because the shared axis aligns their offsets. Thus y_i=r_i+h on V and y_CD=x_CD+q, with x the known complete anchor and h,q integers. This section uses a known fixed frame (or one fixed candidate frame). Define a_i=x_i-r_i and L(h)=sum_{i in V}|h-a_i|.

Reuse B_M(x)={y:||y-x||_1<=M, sum(y-x)=M mod 2}, the exact endpoints of M signed unit coordinate steps. For each h with L(h)<=M, q ranges from -(M-L(h)) to M-L(h) in steps of two. Indeed the parity of the visible signed displacement equals L(h) modulo 2. Consequently the exact fiber size is

F_M(r)=sum_{h in Z} (M+1-L(h))_+.

This is also a direct enumeration algorithm over a convex interval of h and an arithmetic progression of q; each pair gives one distinct endpoint. A path-multiplicity observer instead evaluates the pinned N_M(y-x) separately at each endpoint, retaining ordered-path provenance.

For phi(t)=(M+1-t)_+, convex on R, Jensen gives phi(sum_i |h-a_i|) <= (1/5) sum_i phi(5|h-a_i|). Summing h over Z (finite nonzero support), each shifted term has the same sum. Equality holds when all a_i coincide, e.g. the observed visible differences are those of x itself. Hence the exact maximum over observations for EVERY fixed anchor is

F_max(M)=M+1+2 sum_{j=1}^{floor(M/5)}(M+1-5j)
        =(2k+1)(M+1)-5k(k+1), k=floor(M/5).

An optimal fixed-length auxiliary endpoint index needs ceil(log2 F_max(M)) bits; an ordered index in the fiber attains it. No claim that this index retains path identity. For M=1,2,3,4 the maximum is 2,3,4,5; two STARs alone cannot be uniformly injective for any M>=1.

## 2. Hybrid two STARs + one absolute coordinate

Add the exact CD absolute readout in the SAME coherent observation frame. If two reported vectors v,w agree on both relative STARs and CD, then v-w=h*1_V, zero on CD. Since both originate from M-step endpoints by coordinate permutations, their sums have the same parity and differ by at most 2M. Thus 5h is even, h is even, and 5|h|<=2M. For M<=4 this forces h=0: the hybrid report determines the entire vector in its observation frame, even when that frame is not known.

Let G be the vertex-induced S4 edge action, or any subgroup of it, and T_G(x) the sharp absolute orbit collision threshold from R886 (infinity for trivial G). Observation of a vector uses one unknown coherent g in G; compare different endpoints and possibly different g. For M<=4, equal hybrid reports imply equal transformed full vectors, hence an absolute orbit collision. Conversely a full orbit collision supplies identical hybrid reports. For every M>=5 an ambiguity exists even with identity frame: take y=x+1_V and z=x-1_V (each distance 5), or for even M take both plus e_CD (each distance 6); pad with canceling pairs. The two hybrid reports coincide. Therefore the exact uniform injectivity criterion is

M < min(T_G(x),5).

In the known chart, this extends the depth-only universal sampling interval from 2 to 4 steps, while still using only three observation events (two STARs and one absolute coordinate). It does not assume the absolute channel already exists in the physical carrier. For fixed frame and supplied missing-axis value, the allowed h lie in an integer interval intersected with one parity class: L(h)<=M-|q|, h constrained by 5h parity. The number is at most floor(M/5)+1, because for two h their sum difference is 5|h-h'|<=2M and h-h' is even. This bound also limits the number of distinct h in a coherent unknown-frame fiber if h is defined relative to the same reported r and exact omitted coordinate (not the number of labeled endpoints).

## 3. Three STARs and the sharp coherent-frame code distance

Any three distinct STARs cover all six axes and intersect pairwise. Equal three STAR readouts imply their three local constant differences agree on shared axes, hence the full difference is a single common depth. Thus three STARs recover exactly the full relative vector in the observation frame; with G unknown their uniform labeled-endpoint recovery criterion is precisely M<min(T_G(x),3) by R886. With only two distinct STARs, the unobserved edge permits collision (e.g. x+Me_CD and x+(M-2)e_CD, M>=1). These conclusions hold for each fixed choice of the two/three star slots in a common frame.

Let w_A,...,w_D be nonnegative integer multiplicities of the four STAR readings, with repetitions in a common unknown frame. For M>=1 define inter-endpoint Hamming distance as the minimum weighted mismatch count between reports of two DISTINCT endpoints, allowing different coherent g,g' in G. If M>=min(T_G(x),3), full relative orbit collisions give distance zero. Otherwise, agreement on any three distinct stars would yield a relative orbit collision and contradict injectivity. At least two star slots must differ. The bound is attained by the same-frame endpoints x+Me_ij and x+(M-2)e_ij, where ij is the edge between the two least-weighted star vertices; these differ at exactly those two stars. Therefore

d_G(M,x;w)=w_(1)+w_(2) if 1<=M<min(T_G(x),3), and 0 otherwise.

(M=0 has only one endpoint, hence no inter-endpoint pair.) This distance is between sets of reports for distinct endpoints, so ambiguity in g itself does not count as an endpoint error. The usual Hamming errors/erasures argument gives exact worst-case labeled-endpoint correction iff 2t+s<d_G, for integer t,s budgets and adversarial report corruption, known erasure positions. For sufficiency use triangle inequality on retained reports; for necessity erase up to s differing slots, split the remaining differences between two candidate codewords with <=t changes each. No assumption of independent stochastic errors. In the rigid regime the optimal STAR-only schedule from R882 carries over unchanged. Outside the regime, repeating STARs cannot repair the structural orbit/depth collision. This result is different from R882's known-registration static cut theorem: it explicitly quantifies over potentially different unknown coherent frames of each candidate.

## 4. Exact computation (actual execution)

Python 3 exact integer verification, no random or floating arithmetic. Recursively generated all endpoints for exact signed-step lengths 0..8; compared every two-STAR fiber count with the derived sum, and checked maximum attainment by the zero relative readout. Independently grouped actual reports of reachable labeled endpoints over all 24 coherent K4 frames for 64 binary anchors and four specified anchors, M=0..4, checking both three-STAR and hybrid collision thresholds. Also checked hybrid collision at M=5,6 for the four specified anchors. Independently computed mismatch masks from all pairs of one- and two-step endpoints and checked all 4^4 weight tuples (known frame; the unknown-frame lower bound is analytic). Output:

```text
fibers [(0, 1, 1, 1), (1, 12, 11, 2), (2, 73, 61, 3), (3, 304, 211, 4), (4, 985, 551, 5), (5, 2668, 1201, 8), (6, 6321, 2311, 11), (7, 13504, 4061, 14), (8, 26577, 6661, 17)] endpoints 50445 fiber_checks 15069
coherent_registration_checks 688 anchors 68
weight_checks 256 mismatch_masks [(0, 1), (0, 1, 2), (0, 1, 2, 3), (0, 1, 3), (0, 2), (0, 2, 3), (0, 3), (1, 2), (1, 2, 3), (1, 3), (2, 3)]
```

Each fiber tuple is (M, reachable endpoint count, readout count, maximum fiber). All assertions passed.

```python
from itertools import combinations, permutations, product
from collections import Counter
from math import comb
E=list(combinations(range(4),2))
S=[tuple(i for i,e in enumerate(E) if v in e) for v in range(4)]
G=[tuple(E.index(tuple(sorted((p[i],p[j])))) for i,j in E) for p in permutations(range(4))]
I=tuple(range(6))
def can(z):
    m=min(z); return tuple(v-m for v in z)
def star(z,i): return can(tuple(z[j] for j in S[i]))
def perm(z,g): return tuple(z[i] for i in g)
def ball_layers(N):
    b={(0,)*6}; yield b
    for _ in range(N):
        c=set()
        for z in b:
            for i in range(6):
                for s in (-1,1): c.add(z[:i]+(z[i]+s,)+z[i+1:])
        b=c; yield b
B=list(ball_layers(8))
def threshold(x):
    vals=[]
    for g in G:
        if g==I: continue
        J=[i for i in range(6) if x[i]!=x[g[i]]]
        L=sum(abs(x[i]-x[g[i]]) for i in J)//2
        vals.append(L+int(not J or (len(J)==2 and g[J[0]]==J[1] and g[J[1]]==J[0])))
    return min(vals)
def collision(x,M,kind):
    seen={}
    for d in B[M]:
        z=tuple(a+b for a,b in zip(x,d))
        for g in G:
            v=perm(z,g)
            if kind=='three': k=tuple(star(v,i) for i in (0,1,2))
            else: k=(star(v,0),star(v,1),v[E.index((2,3))])
            if k in seen and seen[k]!=z: return True
            seen[k]=z
    return False
sizes=[]; total=0
for M,b in enumerate(B):
    c=Counter((star(z,0),star(z,1)) for z in b)
    bound=M+1+2*sum(M+1-5*j for j in range(1,M//5+1))
    assert max(c.values())==bound
    assert c[((0,0,0),(0,0,0))]==bound
    i0=S[0].index(0); i1=S[1].index(0)
    for (u,v),n in c.items():
        r={i:a-u[i0] for i,a in zip(S[0],u)}
        r.update({i:a-v[i1] for i,a in zip(S[1],v)})
        count=sum(max(0,M+1-sum(abs(a+h) for a in r.values())) for h in range(-M,M+1))
        assert n==count
    sizes.append((M,len(b),len(c),bound)); total+=len(b)
print('fibers',sizes,'endpoints',total,'fiber_checks',sum(s[2] for s in sizes),flush=True)
anchors=list(product(range(2),repeat=6))+[(0,0,4,8,12,16),(0,0,0,8,12,16),(0,1,2,3,4,5),(0,1,4,9,16,25)]
checks=0
for x in anchors:
    T=threshold(x)
    for M in range(5):
        assert collision(x,M,'three')==(M>=min(T,3)),(x,M,'three')
        assert collision(x,M,'hybrid')==(M>=min(T,5)),(x,M,'hybrid')
        checks+=2
for x in anchors[-4:]:
    for M in (5,6):
        assert collision(x,M,'hybrid'); checks+=1
print('coherent_registration_checks',checks,'anchors',len(anchors),flush=True)
masks=set()
for M in (1,2):
    for a,b in combinations(B[M],2):
        masks.add(tuple(i for i in range(4) if star(a,i)!=star(b,i)))
assert all(len(k)>=2 for k in masks)
for w in product(range(4),repeat=4):
    assert min(sum(w[i] for i in k) for k in masks)==sum(sorted(w)[:2])
print('weight_checks',4**4,'mismatch_masks',sorted(masks),flush=True)
```

## 5. Continuation and preservation scope

The exact certificate covers terminal spatial coordinates under the declared pure coordinate graph and coherent readout batch, for the stated sampling horizon. It does not authorize erasing STAR identity, local rotations, path ordering, intermediate observations, or typed BRC provenance. The next discriminating question is whether the actual FCC carrier atlas transports a common vertex-induced frame between STAR events, or instead permits independent local axis permutations/signs. Derive sharp ambiguity and repair for independent local frame actions, and inspect the exact carrier transport contract; the absolute CD channel is a proposed measurement, not an executed native carrier. TRIADIC_CLOSURE_E incidence and physical time remain open. No formal task or review requested/created.
