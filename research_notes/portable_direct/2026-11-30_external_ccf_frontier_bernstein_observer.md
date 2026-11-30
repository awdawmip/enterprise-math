# Static network reliability: bounded Bernstein residual observer (2026-11-30)

Status: INDEPENDENT_RESEARCH_SUPPLEMENT; NOT_TASK_PUBLICATION; NOT_CLAIM; NOT_REVIEWED. This is a possible extension of existing task RS-EXT-BRC-CCF-TEMPORAL-RELIABILITY-20261116, not a separate mother question. Keep its frozen scientific input 34deb84cc62b1b73f372ca06fa20a08210de10f8 unchanged. Current control read 123bd4fd86ae4e58a6c7fb404da80a3cb5f168d1. No native X6/physical interpretation, source-label query, dynamic intervention, or general speedup is established.

## Deduplication and sources

Native inventory request newfield-20261130-inventory-v1 SUCCEEDED: snapshot INV-0790154f7a877def52cc7cdf329a6510, 550 rows in six pages, 347 NEEDS_DISPATCH, 145 COMPLETE, 38 BLOCKED, 20 DORMANT. Exact task request newfield-20261130-ccf-existing-task-v1 SUCCEEDED at 2026-11-30T00:53:24.509345Z: TP2-F145FE8B6EBC84C67164, ACTIVE, READY, NEEDS_DISPATCH, claimable=true, owner taskbook/unassigned, claim_id=null, lease_until=null, execution_authorized=false. Source and events unchanged at completion. Event SHA256 6ada23d68be393fd1081bf691be36863861f4e7975248a10025cc94307fe764a. Related temporal contagion task RS-EXT-BRC-TEMPORAL-CONTAGION-PROVENANCE-20261123 already exists. No new task is warranted; retain this distinct bounded mathematical supplement for the existing CCF research line.

Literature and baselines (public abstracts/metadata, no claim of full-paper replication):
- Kawahara et al., Frontier-Based Search for Enumerating All Constrained Subgraphs with Compressed Representation, 2017, https://doi.org/10.1587/transfun.E100.A.1773 (ZDD frontier enumeration).
- Brown, Kolokolnikov, Kooij, 2024, https://doi.org/10.1002/net.22215 (network reliability approximations and complexity).
- Navarro et al., 2008, https://doi.org/10.1002/nav.20285; Marichal et al., https://arxiv.org/abs/1010.0162 (exchangeability/system signatures).
- Tanguy, https://arxiv.org/abs/cs/0612143 (exact ladder transfer methods).
- Existing CCF task literature: https://doi.org/10.1002/qre.70203; Storm and PRISM are relevant, not executed here.
- Reused project semantics: frozen definitions/ENTERPRISE_BRC_WEIGHTED_GLOBAL_SUBSTRATE_20260902.json, positive typed mass and restricted future observer; existing publication research_task_records/RS-EXT-BRC-CCF-TEMPORAL-RELIABILITY-20261116/TP2-F145FE8B6EBC84C67164.json. This does not establish novelty of Bernstein bases, moment sufficiency, graph frontier DP, or signatures.

## Exact finite observer and rank

A finite global latent scenario z=1,...,K has distinct rational probabilities 0<p_z<1 and nonnegative unnormalized mass w_z in a fixed graph connectivity frontier. Conditional on z, each of the h remaining edge indicators is independent Bernoulli(p_z). Define per-word residual B[h,k]=sum_z w_z p_z^k (1-p_z)^(h-k), 0<=k<=h. For success the child B'[h-1,k]=B[h,k+1]; for failure B'[h-1,k]=B[h,k]. Merging identical graph-frontier classes uses componentwise addition. Proof: multiply each w_z by the corresponding branch probability and expand; each particular suffix word with k successes has mass B[h,k]. Its observation can be obtained by selecting the appropriate coordinate. Total mass is sum_k binom(h,k) B[h,k]. Shorter words are obtained by summing over completions; conditional queries divide only by nonzero evidence mass. Graph events are sums over the suffix words satisfying the fixed connectivity property. Thus this positive carrier is exact for the declared label-blind finite future word language.

Rank: for distinct p_z, the matrix of degree-h Bernstein basis polynomials evaluated at p_z has rank min(K,h+1) over Q (change of basis from monomials and Vandermonde evaluation). Any linear mass carrier from which all length-h word masses can be recovered has dimension at least that rank. Otherwise its kernel contains a rational vector outside the word-evaluation kernel; a small rational perturbation of a strictly positive mass vector supplies indistinguishable inputs with different word masses. This is a lower bound for linear mass carriers on unrestricted nonnegative masses, not arbitrary nonlinear encodings, a fixed single query, normalized simplex dimension, bit complexity, or total memory. Use scenario vectors when K is small. Larger horizons, source queries and interventions changing probabilities are outside the quotient scope. For unequal future edge types a multivariate residual may be needed; no size bound beyond the obvious product construction is proved.

Histogram counterexample: p=(1/4,3/4). w=(1/4,3/4) and w'=(3/4,1/4) share CWM and unlabeled exact weight histogram, but the next success masses are respectively 5/8 and 3/8. Thus current histogram alone does not preserve the future typed kernel.

## Executed exact microbenchmark

Width-two ladders L=3,5,8,10; m=3L-2; s=0,t=2L-1. K=32 equal scenarios, p_z=z/33. Fixed edge order: rung, two horizontal edges to next column. Compile connectivity frontier retaining terminals and vertices of future edges. Three integer DPs share that graph DAG: scenario-vector baseline (branch multiplication by z or 33-z, depth-d denominator K*33^d), Bernstein residual (root b[k]=sum_z z^k(33-z)^(m-k), denominator K*33^m, branch by slice and addition), and standard count-by-number-of-successes coefficient DP, terminal dot product with b. All exact integer numerators agreed. Exhaustive independent graph connectivity enumeration for m=7,13 also agreed (same b root, not an independent researcher or independent probability implementation).

L,m, DAG states, max width, root product terms, B additions, scenario multiplications, scenario additions, coefficient additions, peak B/scenario/coefficient cells after update excluding root, max B/scenario bits after update:
3,7,26,5,256,65,1664,800,160,24/160/35,40/36
5,13,56,5,448,302,3584,1760,523,50/160/65,71/66
8,22,101,5,736,995,6464,3200,1405,95/160/110,116/111
10,28,131,5,928,1682,8384,4160,2218,125/160/140,146/142

Exact reliability numerators/denominators (not necessarily reduced):
L3 547951409808/1363790175264
L5 557570805954099491664/1761291327790352118816
L8 20561837371930019162629058744841392/81744144987037015796110288158447648
L10 23808616518679695675668530884809892153844592/105569944904050226118023471947995134155386912

Costs: root products count terms, not exponentiations or summation operations. Counts omit compilation, slices/copies, terminal dot products, memory allocator and verification costs. Cell peaks are not simultaneous live memory, and B bit lengths are larger. Coefficient DP is a strong existing alternative for fixed events; no total-time or generic algorithmic advantage established. No Storm/PRISM/BDD execution. A potentially useful test is repeated online prefix-evidence queries vs compiled coefficient DP, scenario DP and an actual mature decision-diagram baseline, accounting for all preprocessing, bit costs, peak memory, updates, extraction, verification. Retain source labels when the query requires them. Acceptance: exact output agreement, stated linear observer guarantee, complete cost ledger on fixed workloads; retire as ordinary known method reuse if no incremental value. This is a suggested supplementary experiment for the existing task, not an assigned continuation.

## Reproduction (Python 3 standard library; executed)

```python
from math import comb

def ladder(L):
    edges=[]
    for c in range(L):
        edges.append((2*c,2*c+1))
        if c+1<L: edges += [(2*c,2*c+2),(2*c+1,2*c+3)]
    return edges

def compile_dag(L):
    edges=ladder(L); m=len(edges); s,t=0,2*L-1
    def project(blocks,keep): return tuple(sorted(tuple(sorted(set(b)&keep)) for b in blocks if set(b)&keep))
    initial=tuple((v,) for v in range(2*L)); levels=[]; states={initial}
    for i,(u,v) in enumerate(edges):
        keep={s,t}|{x for e in edges[i+1:] for x in e}; trans={}; nxt=set()
        for k in sorted(states):
            a,b=next(B for B in k if u in B),next(B for B in k if v in B)
            merged=k if a==b else tuple(B for B in k if B not in (a,b))+(tuple(sorted(a+b)),)
            f,g=project(k,keep),project(merged,keep);trans[k]=(f,g);nxt.update((f,g))
        levels.append(trans);states=nxt
    return initial,levels,lambda k:any(s in B and t in B for B in k)

def run(L,K=32):
    initial,levels,success=compile_dag(L);m=len(levels);q=K+1;a=list(range(1,q))
    b=[sum(x**k*(q-x)**(m-k) for x in a) for k in range(m+1)]
    root_products=K*(m+1); B={initial:b};S={initial:[1]*K};C={initial:[1]}
    sc_mul=sc_add=b_add=c_add=0;peak_b=peak_s=peak_c=0;maxb=maxs=0
    for i,level in enumerate(levels):
        h=m-i; B2={};S2={};C2={}
        for k,(fail,ok) in level.items():
            for yes,j in enumerate((fail,ok)):
                bv=B[k][yes:yes+h];sv=[w*(x if yes else q-x) for w,x in zip(S[k],a)];sc_mul+=K
                cv=([0]+C[k]) if yes else (C[k]+[0])
                for D,vec,tag in [(B2,bv,'b'),(S2,sv,'s'),(C2,cv,'c')]:
                    if j not in D:D[j]=vec
                    else:
                        D[j]=[x+y for x,y in zip(D[j],vec)]
                        if tag=='b':b_add+=len(vec)
                        elif tag=='s':sc_add+=len(vec)
                        else:c_add+=len(vec)
        B,S,C=B2,S2,C2
        peak_b=max(peak_b,sum(map(len,B.values())));peak_s=max(peak_s,sum(map(len,S.values())));peak_c=max(peak_c,sum(map(len,C.values())))
        maxb=max(maxb,max(x.bit_length() for v in B.values() for x in v));maxs=max(maxs,max(x.bit_length() for v in S.values() for x in v))
    rb=sum(v[0] for k,v in B.items() if success(k));rs=sum(sum(v) for k,v in S.items() if success(k));rc=sum(sum(x*y for x,y in zip(v,b)) for k,v in C.items() if success(k)); assert rb==rs==rc
    if m<=13:
        from itertools import product
        brute=0;edges=ladder(L)
        for bits in product((0,1),repeat=m):
            adj=[[] for _ in range(2*L)]
            for bit,(u,v) in zip(bits,edges):
                if bit:adj[u].append(v);adj[v].append(u)
            reach={0};todo=[0]
            while todo:
                for v in adj[todo.pop()]:
                    if v not in reach:reach.add(v);todo.append(v)
            if 2*L-1 in reach:brute+=b[sum(bits)]
        assert brute==rb
    return dict(L=L,m=m,K=K,states=sum(map(len,levels)),max_width=max(map(len,levels)),root_products=root_products,b_add=b_add,sc_mul=sc_mul,sc_add=sc_add,c_add=c_add,peak_b=peak_b,peak_s=peak_s,peak_c=peak_c,maxb=maxb,maxs=maxs,num=rb,den=K*q**m)
if __name__=='__main__':
    for L in (3,5,8,10):print(run(L))
```
