# T6: small-prime high-valuation elimination by finite signature injectivity

2026-11-29, informed Driver EM-DVR-DEBB5E. Frozen exact observer taskbook d84bd940cfb093cdc60e569f15cad58772a51dca:research_tasks/T6_SHAPE_MOMENT_GLOBAL_LOWER_BOUND_20260909.md. Shared nonblind context. This is new local Driver-authored evidence, not independent decisive review of this evidence. Retain all original T6 contributors, including EM-T6SM-B134BD, EM-T6-BFF294 and the earlier p13 higher-valuation contribution EM-X6-FB6990. Previous uniform large-prime guard and q13 bridge: 36ce964841036117b732e9503d783823ff4c36f2:research_notes/driver/2026-11-29_t6_q13_exact_observer_bridge_and_uniform_large_prime_valuation_audit.md. Targeted repository keyword searches for small-prime valuation evidence returned no hits; this is not a proof of priority or absence of prior work.

## Proposition and proof

Let A,B be multisets of positive integer exponents, each total mass at most C=2331. Set d=e+1 and z_d=m_A(d-1)-m_B(d-1). Let H_j=sum (1-1/d)^j. Under equality of H_1,...,H_6, the inverse binomial identity gives Delta S_k=Delta H_0 in Z for S_k=sum d^(-k), k=1,...,6. H_0 need not be equal. Common signed atoms may be canceled while preserving the identities and weakening each side budget.

Fix a prime p and a>=1. Assume z_d=0 for v_p(d)>a. For the layer v_p(d)=a write d=p^a*m, p not dividing m. Multiply the reciprocal identity by p^(ak) and reduce mod p^k in Z_(p); lower valuations vanish, and the integer right side vanishes. Thus the positive and negative sides of the layer have equal signatures
    F_p(multiplicities) = (sum n_m*m^(-k) mod p^k)_(k=1..6).
Each belongs to the full finite roster of nonnegative multiplicities of m in [1,floor((C+1)/p^a)], p not dividing m, with sum n_m*(p^a*m-1)<=C. No smoothness, maximal-prime or H0 restriction is used. If this signature is injective on that roster, the two multisets are equal, hence all z_d in the layer vanish. Start at the largest feasible valuation and descend through verified injective layers. This argument uses exact rational moment equality, not an approximate observation envelope.

## Actual execution

Python integer modular inversion and exhaustive nondecreasing multiset recursion were run in the local execution environment. A second counting algorithm, unbounded knapsack DP by exact mass, independently checked the roster cardinality at every row. Empty multiset is included. Every signature was retained in a dictionary; equality compares all six exact residues, not a truncated hash. No pair enumeration is needed. Results:

| p | a | atoms | roster / DP count | distinct signatures |
|---:|---:|---:|---:|---:|
|11|3|1|2|2|
|11|2|18|2020|2020|
|7|3|6|30|30|
|7|2|41|512672|512672|
|5|4|3|7|7|
|5|3|15|1157|1157|
|3|7|1|2|2|
|3|6|2|6|6|
|3|5|6|60|60|
|3|4|19|5148|5148|
|2|11|1|2|2|
|2|10|1|3|3|
|2|9|2|7|7|
|2|8|5|33|33|
|2|7|9|253|227|

Higher layers are vacuous by d<=2332 (7^4=2401, etc.). Consequently, for any exact collision below mass 2332, all signed denominator multiplicities vanish whenever d is divisible by any of 11^2, 7^2, 5^3, 3^4, 2^8. In combination with the prior uniform p>=13 square guard, this reduces the admissible denominator universe irrespective of its other prime factors. This is a finite exact elimination theorem, not a global T6 lower bound or a claim that the remaining layer is feasible.

The first noninjective tested 2-layer is a=7: 253 rosters give 227 signatures. In particular the cofactor multisets (1,1,11) and (3,5,5) have identical six signatures and mass 1661 each, after removal of common atoms. This is only a collision of necessary local congruences, not of H_1,...,H_6. The method cannot by itself eliminate the entire 2^7 layer. Exploratory a=6 and a=5 were also run (4979 rosters /1529 signatures, 411813/2048 respectively), but cannot be applied by descent unless higher layers have been eliminated. The next p5 a2 and p3 a3 complete roster sizes by DP are 179858983 and 16277090, respectively; no injectivity result claimed for these layers.

## Reproducer (Python 3.8+; exact integers)

```python
C = 2331
rows = [(11,3),(11,2),(7,3),(7,2),(5,4),(5,3),
        (3,7),(3,6),(3,5),(3,4),(2,11),(2,10),(2,9),(2,8),(2,7)]
def roster(p,a):
    M=p**a
    ms=[m for m in range(1,(C+1)//M+1) if m%p]
    mods=[p**k for k in range(1,7)]
    costs=[M*m-1 for m in ms]
    dp=[0]*(C+1)
    dp[0]=1
    for c in costs:
        for j in range(c,C+1):
            dp[j]+=dp[j-c]
    N=sum(dp)
    vs=[tuple(pow(m,-k,b) for k,b in enumerate(mods,1)) for m in ms]
    seen={}
    count=0
    def walk(i,rem,sig,seq):
        nonlocal count
        count+=1
        if sig not in seen:
            seen[sig]=seq
        for j in range(i,len(ms)):
            c=costs[j]
            if c>rem: break
            walk(j,rem-c,tuple((x+y)%b for x,y,b in zip(sig,vs[j],mods)),seq+(ms[j],))
    walk(0,C,(0,)*6,())
    assert count==N
    return len(ms),N,len(seen)
for p,a in rows:
    print(p,a,*roster(p,a))
assert all((2+pow(11,-k,2**k)-pow(3,-k,2**k)-2*pow(5,-k,2**k))%2**k==0
           for k in range(1,7))
```

Completeness of recursion: sorted sequences represent every multiset uniquely. Every prefix has nonnegative mass and thus fits the bound if the completed multiset fits. Increasing atom costs justify the break. DP independently counts the same finite domain via product of geometric series, with exact capacity. The code uses the same sign on both sides because equality of F compares positive roster and negative roster separately.

## Consequence and remaining obligations

A stricter global necessary denominator filter is now available for maximal-prime descent and lower-prime completion; it can be applied before any new census while retaining original models and exact H0 obligations where relevant. The p13 885-pattern census is not repeated. The p17 q14 named roster/preflight, other vertical orders, and the global exact T6=2332 alternative remain distinct. No new formal Review, Result acceptance, Task completion, or mother completion is asserted. No sorry/admit/custom axiom. 
