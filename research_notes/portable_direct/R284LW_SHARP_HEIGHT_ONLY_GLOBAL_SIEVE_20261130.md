# R284LW - Sharp global height-only sieve bound by transposed labeled collisions

2026-11-30. Author proof and exact author computation; NOT_REVIEWED. Auxiliary integer arithmetic, not native spatial attribution. Existing own TASK_RESEARCH activity RA-B82240E8488EF5A1DA5186C4, EM-DIRECT-0C386E; own metadata recovery r1-20261130-0556-recover confirms original registration r1-20261124-0256-r284gd-session-v1 SUCCEEDED, no RUN and no current execution authorization. Owner query r1-20261130-0556-owner-leased-v1 last observed RUNNING, native runner after EVENT_ISSUE_GUARD_CHANGED; no terminal owner claim inferred. Independent continuation without shared Task/CLAIM/Result/Review mutation. Global canonical entry blobs verified together at 153da1a9615cf77e597d415e3b8c0d1a07d77933; P000 V4 projection canonical blob match, V5, ACTIVE worldview, joint relation and residual preservation, portable and method rules read. Current project rule snapshot c688afb812bfe3ad680e5c9026ada197a339714c. Frozen science unchanged: LV 98f84c10da9f732e54d2d9711c8a6120cdc055dd:research_notes/portable_direct/R284LV_LARGE_SIEVE_GLOBAL_DENSITY_AND_PRIME_BANDS_20261130.md; LU 48c7eac711716e9b80eba2990ffe77907d7bd16b:research_notes/portable_direct/R284LU_LOGARITHMIC_PRIME_SUPPLY_AND_COFACTOR_COVER_20261130.md; LQ db23f65d86c80696a86289ae77b12cb566d69949:research_notes/portable_direct/R284LQ_CRT_PAIR_DENSITY_AND_HEIGHT_ONLY_LIMIT_20261129.md; LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md; LG 1d921fd873a2330ec382f4b2cf61ec9dde7e1377:research_notes/portable_direct/R284LG_UNBOUNDED_GAP_DOUBLE_FIBER_SIGN_20261129.md. Read these at exact pins; inherit LD/LG without independent review or repinning. No extension or rerun of the mother d<=5000 certificate.

## 1. Transpose the CRT incidence: labeled overlap of two budgets

I=[l,u]=[ceil((d+2)/3),floor(d/2)] intersect Z, M=|I|=d/6+O(1), Q=[A,B]=[ceil(4d^2/5),floor(4d^2/3)] intersect Z, Y=2d+2, N=B+u. For d sufficiently large (and M>0), M<Y and N<(Y+1)^2. The exact road is n=q+r. For any nonzero integer carriers J_r with log|J_r|<=Cd (fixed C>0), use the LD necessary condition: any integer root passes every label (r,p) with r in I, p>Y prime, p|q+r, by satisfying p|J_r. Let E be the finite set of bad labels (r,p) which activate somewhere in Q; weights w=log p. W=sum_E w <= sum_r log|J_r|<=CdM. Let E(q) be activated bad labels, B(q)=sum_E(q) w, and T(q) the total eligible label mass. Each n has at most one rough prime and each prime activates at most one fiber in a given q. All labels retain r,p,n=q+r; this is an incidence projection for the declared sieve, not a claim of native spatial attribution or general redundancy.

For two distinct budgets q,q', a shared BAD LABEL has the SAME r and p, so p divides q-q'. No prime can occur twice in their intersection. In particular,

    product_{(r,p) in E(q) intersect E(q')} p divides |q-q'|.          (1)

Consequently their overlap weight is at most log|q-q'| <= b=log(max(2,B-A)). For the full budget band B-A<(Y+1)^2, so they share at most one label; for |q-q'|<=Y no label can be shared. LQ bounded pair-label intersections by counting budgets; here we instead bound pair-budget intersections by counting labels, which will close the generic height-only gap. Both observations use the same labeled CRT incidence and no independence hypothesis.

## 2. Finite weighted capacity theorem

Let H be any subset of Q such that B(q)>=t>0 for all q in H; s=|H|. For e in E write m_e=#{q in H:e in E(q)} and U=sum_e w_e m_e. Then U>=st and

    sum_e w_e m_e^2
    = U + 2 sum_{q<q' in H} sum_{e in E(q) intersect E(q')} w_e
    <= U + s(s-1)b.

Cauchy-Schwarz gives U^2 <= W (U+s(s-1)b). The function x^2/(x+s(s-1)b) is increasing for x>0 (differentiate or cross-multiply). Thus, if s>0,

    W >= s t^2/(t+(s-1)b).
    If t^2>W b and t>b, then
    s <= W(t-b)/(t^2-W b).                                         (2)

If W<t there are no such budgets (directly B(q)<=W), including W=0. For arbitrary H the more precise version retains sum log|q-q'| rather than its upper bound, as in (1). This applies to all rough-sieve survivors by taking t=min_Q T(q), or to epsilon-heavy budgets B(q)>=epsilon T(q) for any fixed 0<epsilon<=1. It also applies to any restricted prime set with a known positive lower supply t (e.g. LU high primes). The corresponding integer-only count version uses A_bad=|E|, k a lower bound for #E(q), and pair overlap <=1:

    if k^2>A_bad and k>=1, s <= floor(A_bad*(k-1)/(k^2-A_bad)),

provided k>1, with k=1 and A_bad=0 handled directly. Its proof is the same incidence identity with unit weights. If a selected set of labels gives A_bad<k the direct zero test is stronger. No floating-point arithmetic is needed to use this count certificate. When |q-q'|<=Y for every pair, overlap is exactly zero and the sharper bound s<=W/t holds.

## 3. Asymptotically sharp global height-only result

LD supplies uniformly T(q)=M log d+O(d), also obtainable at leading order from LU's binomial prime-supply argument with H=Y. LG supplies eventual nonzero for the actual J, with its original ineffective threshold and pinned dependencies. For fixed epsilon>0 take t=epsilon(M log d-O(d)), b=2 log d+O(1), W<=CdM. Then W b/t^2=O_{C,epsilon}(1/log d), b/t=O(1/d). Equation (2) yields

    # {q in Q: B(q)>=epsilon T(q)}
        <= (C/epsilon + o(1)) d/log d.                              (3)

In particular all actual full-sieve survivors satisfy s<=(C+o(1))d/log d, improving LV's O_C(d log d) by two logarithmic powers. This is a global bound for arbitrary subcollections, not only linear windows. Inserting a known smaller actual W in (2) may be much stronger. With LU threshold H=c d log d, 0<c<1/6, the same argument and LU supply t=(1/6-c+o(1))d log d gives the analogous constant C/(1-6c) for full high-prime survivors. None of these bounds eliminates a singleton under generic height assumptions.

The leading constant C is optimal in the generic model of arbitrary nonzero carriers with uniform individual bound Cd and any prescribed signs, not necessarily the actual LD carrier. Fix 0<eta<C. Take s=floor((C-eta)d/log d) consecutive budgets q=A,...,A+s-1. For each r let K_r be the product of all distinct p>Y dividing at least one of these q+r, times the prescribed sign. Since s<Y, no rough prime divides s!, and each such p divides the product of the s consecutive numbers. Hence

    |K_r| divides binom(A+r+s-1,s),
    log|K_r| <= s log(e N/s) = (C-eta+o(1))d < Cd

for large d, using binom(n,s)<=(en/s)^s. These K_r make every one of the s budgets survive. They preserve exact road/label incidence and the height and sign assumptions, and are not asserted to obey the actual carrier recurrence. Letting eta decrease to zero proves that the supremum of the generic full-window survivor count has asymptotic (C+o(1))d/log d. This strengthens LQ's generic lower bound and matches (3) for epsilon=1, including the leading constant. No stronger asymptotic order or smaller universal leading constant is available from these assumptions alone. We can stop trying to improve the generic density route; the real LD structure is necessary for a better conclusion.

## 4. Executed finite exact surrogate check

This is a new check of the sharpness construction, NOT a test of real J. Set C=log 2, use the largest integer s in [0,M] satisfying binom(A+u+s-1,s)<=2^d. Exact binomial comparisons certify the constructed carriers fit 2^d. For d<=4096 explicitly factor each consecutive n in the union of the roads, construct every row carrier, and verify all incidences, including disjoint label sets for distinct budgets. Results (normalized s log(d)/d is rounded display only):

    d       s      binomial bit length     normalized s
    256     20     253                     0.43321699
    1024    68     1018                    0.46029305
    4096    238    4095                    0.48330770
    16384   844    16368                   0.49989179
    65536   3041   65528                   0.51461440

Explicit construction results for the first three d, columns d, fibers, incidences, min per budget, max carrier bit length, distinct labels:
    256     43   457    21   201    457
    1024    171  7413   105  731    7413
    4096    683  98516  399  2847   98516
Total 106386 exact label incidences, 897 carriers, 326 constructed budgets across those three d. For the two larger d only the binomial comparison was executed. Positive signs used in the computation; the proof allows any prescribed signs since divisibility and height ignore sign.

Reproduction (executed Python):
~~~python
from math import comb, log, isqrt
from collections import Counter
for d in (256,1024,4096,16384,65536):
    A=(4*d*d+4)//5; u=d//2; l=(d+4)//3; Y=2*d+2
    a,b=0,u-l+2
    while b-a>1:
        s=(a+b)//2
        if comb(A+u+s-1,s)<=1<<d:a=s
        else:b=s
    assert comb(A+u+a-1,a)<=1<<d<comb(A+u+a,a+1)
    print(d,a,comb(A+u+a-1,a).bit_length(),round(a*log(d)/d,8))
    if d<=4096:
        N=A+u+a-1; P=bytearray(b'\x01')*(isqrt(N)+1);P[:2]=b'\0\0'
        for i in range(2,isqrt(len(P)-1)+1):
            if P[i]:P[i*i::i]=b'\0'*(((len(P)-1-i*i)//i)+1)
        ps=[i for i in range(2,len(P)) if P[i]]
        def rough(n):
            for p in ps:
                if p*p>n:break
                while n%p==0:n//=p
            return n if n>Y else 0
        roughs={n:rough(n) for n in range(A+l,N+1)}
        from math import prod
        ks={r:prod({roughs[q+r] for q in range(A,A+a)}-{0}) for r in range(l,u+1)}
        assert all(0<k<=1<<d for k in ks.values())
        rows=[{(r,roughs[q+r]) for r in range(l,u+1) if roughs[q+r]} for q in range(A,A+a)]
        assert all(ks[r]%p==0 for row in rows for r,p in row)
        c=Counter(x for row in rows for x in row)
        assert all(v==1 for v in c.values())
        print(' synthetic',len(ks),sum(map(len,rows)),min(map(len,rows)),max(k.bit_length() for k in ks.values()),len(c))
~~~

## 5. Next

Do not repeat the generic density proof or the finite mother certification. Study actual row carriers: use the pinned LJ recurrence and LV finite residue bands to bound the active bad label union or exhibit one forced good label at the true root-adjacent q. The exact finite capacity inequality (2) can be used with actual W, not the worst-case CdM. A particularly useful next step is a structural estimate W=o(d log d) for the active bad labels, or a local witness that bypasses global W. Such an estimate is not established here. The sharp generic obstruction shows why actual carrier-specific relations are essential. No formal Result, independent review, or canonical promotion is claimed.
