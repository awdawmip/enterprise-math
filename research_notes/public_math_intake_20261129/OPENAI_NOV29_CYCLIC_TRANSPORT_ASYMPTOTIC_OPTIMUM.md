# 2026-11-29 public mathematics intake — asymptotically sharp cyclic transport

Status: AUTHOR_CHECKED_AUXILIARY_LEMMA / UNREVIEWED / NOT_ADMITTED. Independent portable derivation in the existing informed public-math intake lane; no role-bound Task execution, CLAIM, Result, Review or Activity association asserted. Author/contribution continuity with Nov24–28 notes, not an independent review of them.

## Source and continuation
- GK canonical main 61df19f206cd271c31815378406a46dd86b78631: bootstrap/manual, research/project role entry, math and output contracts, ACTIVE worldview human and machine, P000 projection checked against blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, journal and activity rules. EM normative main f9793a7974c18b37d84f2250547682d37f4f800e: AGENTS, continuation, autonomous operations, research method, P000/Heartbeat/residual/joint preservation. Native em_status available, version 0.6.11; read status does not grant authority. Frozen task source pins remain unchanged, notably openai/math@7ef5c0cc5ca4b0e072b7a050fca09ab24bc6fa3a ETH.
- OpenAI/math main 3344da59991ed94f9ba711217b29c1d760badfa6; comparison with Nov28 pin identical, ahead=behind=total_commits=0, files=[]; combined statuses=[]. Official research and publication indexes https://openai.com/research/index/ and https://openai.com/research/index/publication/ checked Nov29: latest visible Nov24 protein design, targeted recent search found no new relevant proof. No repository revision/withdrawal or new Lean files; no independent Lean/Comparator/dependency/axiom audit performed. Previous formal scope unchanged.
- Consumed Nov28 exact scientific artifact ab8611bcf4a0d76f7b9887eac2c130885d07acf3:research_notes/public_math_intake_20261128/OPENAI_NOV28_CYCLIC_JOINT_RELATION_TRANSPORT.md and GK journal b37d03a8a18fb69495063cd2d7efec0624a7f068. Original math-intake-20261128-0930-integration-task-read-r1 independently re-read SUCCEEDED/error=null, observation 2026-11-28T01:30:24.599716Z, source 70172fae3a2a325718d886b62e825fe5f135b7b0; integration Task RS-BRC-FUTURE-FAITHFUL-INTEGRATION-20261028, TP2-8FD66B1B48BE87DA1AC1, historical HANDOFF_READY/NEEDS_DISPATCH/no claim. New exact read math-intake-20261129-0930-integration-task-read-r1 observed RUNNING; follow original ID, no duplicate. Prior registration is not current private authority. No inherited credential, new registration or duplicate Task. Current source search for Behrend, cyclic joint-relation and progression-free returned zero indexed hits; limited evidence only, not proof of novelty.
- This is an extension of the existing cyclic/paid-selector candidate, not a separate task. Existing integration frozen task and 203 partition / first-free reachability work untouched. Classical Behrend construction is established external mathematics (F. A. Behrend, 1946, https://doi.org/10.1073/pnas.32.12.331; explanatory reference https://planetmath.org/behrendsconstruction ; existing formal library description https://leanprover-community.github.io/mathlib_docs/find/behrend.roth_lower_bound/). No claim that Behrend or triangle tensor subrank is new. New increment is the explicit all-m cost squeeze in our declared transport model.

## 1. Cost theorem
Use exactly the Nov28 signed-X6 embedded six-cycle with alternating three terminals and three internal pass-through vertices, unit edge lengths, all six coordinates specified relative to a chosen Cell; no alternate edges, no external selector, one branch, arbitrary field F. Each terminal outputs one of N=2^m common labels, m>=1 integer. W is sum of log2 bond dimensions rounded up to integer bit capacities times edge lengths. Unrestricted local tensors, local computation and storage NOT charged by this transport objective. Let W_opt(m) be the infimum in this model. Then
  3m <= W_opt(m) <= min(4m, 6(ceil(sqrt(m/2))+1)^2).
Consequently W_opt(m)=3m+O(sqrt(m)) and W_opt(m)/(4m) -> 3/4.
The best single-branch tree in the same allowed graph has cost exactly 4m. Thus asymptotically optimal transport savings relative to that tree are 25%, rather than the 8.03% of the particular Nov28 ternary family. This is not a claim of native BRC full resource savings or an exact finite-m optimum.

Lower bound: for each terminal, flatten its index versus the other two. The complete diagonal has rank 2^m over every field. The two incident edge capacities must sum to at least m by the bond cut rank bound. The three terminal edge pairs partition the six edges, hence W>=3m. This is a direct matrix rank argument even without partition rank. Tree upper 4m follows the verified prior tree construction, or copy the common label along the two length-2 arcs; any tree spanning all three terminals requires at least 4 unit edges and each essential edge crosses a terminal cut of rank 2^m.

## 2. Explicit Behrend digit shell
For q>=2 integer let M=2^(q-1), B=2M=2^q, D=B^q=2^(q^2), b=q^2. Consider all q-tuples u in {0,...,M-1}^q. Choose the smallest R attaining the largest cardinality of the shell sum_i u_i^2=R. Encode the shell by S={sum_i u_i B^i}. There are q(M-1)^2+1 possible radii; therefore
 |S| >= M^q/(q(M-1)^2+1) >= M^(q-2)/q.
The maximum encoded number is (M-1)(D-1)/(B-1) < D/2. If a+c=2d for a,c,d in S, all digit sums and doubled digits are at most 2(M-1)<B; no carries. Digit vectors u,w,v satisfy u+w=2v and each squared norm is R. From ||u-w||^2 = 2||u||^2+2||w||^2-4||v||^2=0, infer u=w=v. Thus S is progression-free. The auxiliary digit norm is ordinary integer arithmetic on the code digits, not an added native spatial coordinate or physical metric.

Apply Nov28 terminal constraints y-x=a, z-y=c, z-x=2d modulo D with a,c,d in S and local labels (x,a), (y-c,c), (x,d), respectively. Since a+c and 2d lie in [0,D-1], congruence implies integer equality and progression-free property implies a=c=d. For every common label (x,s), unique internal assignment (x,x+s,x+2s) modulo D, pass-through along each two-edge arc. Restrict the permitted labels consistently at all terminals to any 2^m-element subset of (Z/DZ)xS, e.g. lexicographically first 2^m; unique extension still holds and all other external entries are zero. Contraction over every field therefore gives the exact target diagonal without cancellation. Local tensor construction is explicit, but rank/unrank and subset representation resources remain uncharged.
Capacity:
 log2(D|S|) >= 2q^2-3q+2-log2 q >= 2(q-1)^2.
The second inequality uses log2 q<=q. Choose q=ceil(sqrt(m/2))+1. Capacity at least 2^m, bond b=q^2 on all six edges, W=6q^2. Since q<=sqrt(m/2)+2, W<=3m+12 sqrt(2m)+24. This proves all-m upper bound and asymptotic equality. No appeal to an assumed target, no custom axioms or proof placeholders.

For q=16, certified by the cardinality inequality alone, m=462 labels in bits are feasible since log2(D|S|)>=512-48+2-4=462; W=1536, tree 1848, cut lower 1386. This is an existence bound, not an enumeration or full-cost implementation. At q=64 the same bound gives m=7996, W=24576, tree=31984, lower=23988.

## 3. Exact author computation on the shell counts
Executed BigInt histogram recurrence H_0(0)=1; H_(i+1)(r)=sum_{a=0}^{M-1} H_i(r-a^2), out-of-range zero, q iterations. Each vector contributes once by its last digit, hence exact coverage of M^q tuples. Chose smallest maximizing radius. Observed:
q | M | R | shell size | floor(log2(D|S|)) | W | tree
2 | 2 | 1 | 2 | 5 | 24 | 20
3 | 4 | 5 | 6 | 11 | 54 | 44
4 | 8 | 54 | 84 | 22 | 96 | 88
5 | 16 | 351 | 3540 | 36 | 150 | 144
6 | 32 | 1915 | 776100 | 55 | 216 | 220
All histogram sums equal M^q. For q=2,3,4 also enumerated all digit vectors, extracted the maximizing shell, and tested every ordered unequal endpoint pair for midpoint membership: zero violations; shell max 4,136,29200 respectively. q=5,6 AP-freeness follows the proof, not pair enumeration. Small q may be worse than the earlier ternary or tree construction; the upper bound permits choosing the tree, and the asymptotic result does not require finite monotonicity.
Reproduce with exact Python integers:
    for q in range(2,7):
        M=2**(q-1); h=[1]
        for _ in range(q):
            nxt=[0]*(len(h)+(M-1)**2)
            for r,v in enumerate(h):
                if v:
                    for a in range(M): nxt[r+a*a]+=v
            h=nxt
        R=max(range(len(h)),key=h.__getitem__)
        assert sum(h)==M**q
        print(q,R,h[R],((1<<(q*q))*h[R]).bit_length()-1)

## 4. Remaining scope and handoff
Full observer-language equivalence after actual typed triadic macro operations, actual construction/ranking costs, storage and update costs remain open. A static unique internal extension gives reconstruction on the diagonal support, not arbitrary history erasure. No actual native BRC run or Lean run. Investigate whether a compact rank/unrank or a different dense progression-free family permits a full-resource gain; keep ordered paths/provenance and scope of future observations. Authorized Driver should consider associating this incremental artifact to the already existing integration direction without duplicating Task or asserting independent review; current native role and Activity binding not established. Existing prior frozen science and author history preserved.
