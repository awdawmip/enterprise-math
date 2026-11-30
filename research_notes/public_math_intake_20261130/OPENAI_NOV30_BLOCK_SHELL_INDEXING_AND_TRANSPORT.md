# 2026-11-30 public mathematics intake — constructive block-shell indexing near the cyclic transport cut bound

Status: AUTHOR_CHECKED_AUXILIARY_LEMMA / UNREVIEWED / NOT_ADMITTED. Continuation of Nov24–29 informed public-math intake, not an independent review. No role-bound Task execution, CLAIM, Result, Review, or Activity association asserted.

## Sources and control
- Current GitHub canonical reads: GK main 9878868e28c07b4224ec1c9635f24a85e1da14e1 (bootstrap/manual, Research Entry/project role/informed principles, math/output contracts, ACTIVE worldview and journal protocol; P000 projection canonical blob matches 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc). EM main 737a186195725cb0a0a896121f13cafd6504ca9e (AGENTS, continuation normative context, autonomous operations, research method, control authority, Driver contract, P000/Heartbeat/residual/joint contracts). No protected premises changed. Prior task scientific refs including ETH openai/math@7ef5c0cc5ca4b0e072b7a050fca09ab24bc6fa3a unchanged; newer public material is a separate auxiliary candidate.
- OpenAI/math main 3344da59991ed94f9ba711217b29c1d760badfa6; exact comparison against Nov29 pin identical, ahead=behind=total_commits=0, files=[]; combined statuses=[]. Nov30 official indexes https://openai.com/research/index/ and https://openai.com/research/index/publication/ latest visible Nov24 protein design; targeted recent search and official math announcement https://openai.com/index/sharing-ai-progress-in-mathematics/ found no new proof or revision. No new Lean files or withdrawals. No independent Lean/Comparator/dependency/axiom execution; previous formal scope unchanged.
- Consumed Nov29 exact note c1d8919efa844b7cef88ace8042704cd803da134:research_notes/public_math_intake_20261129/OPENAI_NOV29_CYCLIC_TRANSPORT_ASYMPTOTIC_OPTIMUM.md (blob c03a79730624fa75cdbbc46e81a30afb7eb570e1) and GK journal 7c108e119f1a987162d3793a76b9da8d6e807768. Prior native task read math-intake-20261129-0930-integration-task-read-r1 re-read SUCCEEDED/error=null; initial reconcile call NOT_RECONCILABLE, original receipt then read successfully, no replay. New exact read math-intake-20261130-0930-integration-task-read-r1 SUCCEEDED/error=null, observed 2026-11-30T01:32:58.140775Z; receipt Source 560c8944c2c706c84be3dc242b5620c34ece9e0a (distinct from earlier GitHub normative snapshot, not live write authority). Task RS-BRC-FUTURE-FAITHFUL-INTEGRATION-20261028 / TP2-8FD66B1B48BE87DA1AC1 HANDOFF_READY / NEEDS_DISPATCH / claim=null / owner=taskbook/unassigned in receipt. Read exact checkpoint e410b88c9c20e35e2fb629d89188bb2f30b037f4, blob ce630adcfcdca288194fed4e257e17681132e8d2; preserve completed first-free full-color reachability and 50069 checked tuples; real typed triadic macro, future same and cost remain open. No inherited private session credential or other owner action. Existing publication covers constrained future-faithful counting and resource costs; targeted GitHub searches for digit shell rank unrank, cyclic transport rank unrank and Behrend block returned zero indexed hits (limited search, not novelty guarantee). No duplicate Task; authorized Driver/owner can consume the incremental artifact. No role-specific write attempted without own binding.

## 1. New result: efficient indexing without enumerating the full shell
Use exactly the Nov29 auxiliary signed-X6 six-cycle, alternating three terminals, unit edge lengths, one branch, arbitrary field, no external selector, full diagonal on 2^m labels. W is integer bond capacity times edge length. The previous 3m lower bound and 3m+O(sqrt(m)) existence upper bound are retained. That existence construction alone need not give efficient label indexing: one shell with q~sqrt(m) has a potentially superpolynomial histogram.

For any integer q>=2 set M=2^(q-1), B=2^q, D=2^(q^2), b=q^2. Use the same maximum shell R with lexicographic tie rule (smallest maximizing radius). Define H_i(r) as number of i digits in [0,M-1] with sum of squares r, H_0(0)=1 and zero outside range, H_(i+1)(r)=sum_{a=0}^{M-1} H_i(r-a^2). Let C=H_q(R), h=floor(log2 C), K=b+h. Restrict to first 2^h shell labels under lexicographic order from most significant digit. Then one block of K arbitrary bits (x in [0,D), j in [0,2^h)) maps to s=unrank(j), and arc indices (x, x+s, x+2s) mod D. All three adjacent edge pairs locally recover (x,j). At the first pair recover s=(y-x) mod D; at the second recover s=(z-y) mod D and x=(y-s) mod D; at the third recover s=((z-x) mod D)/2, requiring the residue even. The previous no-carry shell proof ensures s<D/2, and all consistent external labels have unique internal assignment. For invalid pairs reject if s not in selected shell (digit range, sum of squares, rank bound). This is an explicit local entry oracle for the 0/1 tensors; no table of all external labels or all bond tuples is needed.

Rank/unrank proof: given remaining radius r and i remaining digits AFTER the candidate most significant digit a, the exact cardinality of its lexicographic block is H_i(r-a^2). These disjoint consecutive blocks exhaust the valid completions by the recurrence. Rank adds all earlier block counts, then recurses with chosen digit; unrank subtracts counts until the unique block containing j is found, then recurses. Induction on remaining digit count proves mutual inverses on the shell, including zero-count blocks and endpoint ranks. Membership and rank<2^h enforce the selected binary subset. The same previous congruence argument for each block gives unique global extension, all fields, no cancellation.

Complexity in a bit-cost indexed-memory model (or a conservative extra polylog factor for sequential table scanning): table has at most O(q^2 M^2) entries, each count <= M^q and occupies O(q^2) bits. Build by exact additions in O(q^4 M^3) bit arithmetic, storage O(q^4 M^2) bits. Per block rank or unrank scans at most qM alternatives, using O(q^3 M) bit arithmetic, plus packing/modular addition on b-bit indices (absorbed). Indexed addresses cost O(q+log q) bits; implementation may use extra polylog factors for memory operations. No unit-cost arbitrary-precision arithmetic assumption is needed.

## 2. Tensor product of blocks preserves asymptotic transport optimality with polylogarithmic setup
Take n=floor(m/K) independent blocks and r=m-nK remaining bits. On every arc bundle all block indices; put the r-bit remaining common label along a fixed four-edge spanning tree of the SAME six-cycle. There is one branch, no extra spatial axis, no branch selector and no omitted path. Local product constraints implement the exact diagonal on the Cartesian label product, so all internal assignments on support remain unique. All three terminal cuts still give 3m lower bound. Explicit cost:
  W(q,m) = 6 q^2 n + 4r.
The previous shell cardinality bound C>=M^(q-2)/q gives K>=2(q-1)^2 (K integer). Hence 6q^2-3K<=12q-6 and
  3m <= W(q,m) <= 3m + (12q-6)n + r = 3m + O(m/q+q^2).
Here r<K<=2q^2; n<=m/[2(q-1)^2]. Can choose the tree instead if cheaper. Choose q=max(6,floor(log2(log2 m))) for m>=2 (m=1 uses tree). As m tends to infinity, q grows, M=O(log m), and setup/storage are polylogarithmic in m. All block encoding, decoding or one local tensor entry evaluation costs O(m polylog m) bit operations, with O(m+polylog m) storage including input/output and table. For sufficiently large m, W=3m+O(m/log log m), so the constructive efficient family still has limit W/(4m)=3/4. The asymptotic transport slack is larger than the previous existence bound, but the new feature is explicit efficient rank/unrank and compact local representation. This is a tradeoff, not a stronger finite transport upper bound. q may also be tuned to memory/time budget. For fixed q=6, exact K=55, each block costs 216 versus 220 in a tree; m=550 gives 2160 versus 2200 (before local operations).

No claim of a faster arbitrary tensor contraction, full resource savings, native triadic macro realization or arbitrary-history quotient. The result gives efficient local membership and encoding/decoding on the declared diagonal support; if a future operation acts only on the full common label, it can be conjugated by this encoding, but native operations on history/path/residuals require their own faithful map and cost evidence. Path order, topology and provenance remain declared metadata. All digit geometry is auxiliary integer arithmetic, no modification of P000.

## 3. Executed exact finite checks (Python integer arithmetic)
q | M | R | C | K | cycle W/block | tree W/block | checked rank/unrank indices | table entries
4 | 8 | 54 | 84 | 22 | 96 | 88 | 84 (all) | 495
5 | 16 | 351 | 3540 | 36 | 150 | 144 | 3540 (all) | 3381
6 | 32 | 1915 | 776100 | 55 | 216 | 220 | 4097 (evenly spaced including endpoints) | 20188
For each q tested up to 129 evenly spaced selected binary shell ranks with x in (0,1,D/2,D-1,(D-s) mod D), including modular wrap. All three local decoders returned exact (x,j). All checks PASS. These are finite tests, not independent review or exhaustive q6; all-parameter correctness is the argument above. Reproduction:
```python
for q in (4,5,6):
    M=1<<(q-1); B=2*M; D=1<<(q*q)
    H=[[1]]
    for i in range(1,q+1):
        prev=H[-1]; h=[0]*(i*(M-1)**2+1)
        for r,v in enumerate(prev):
            if v:
                for a in range(M): h[r+a*a]+=v
        H.append(h)
    R=max(range(len(H[-1])),key=H[-1].__getitem__); C=H[-1][R]; h=C.bit_length()-1; K=q*q+h
    def count(i,r):return H[i][r] if 0<=r<len(H[i]) else 0
    def unrank(j):
        assert 0<=j<C
        r=R; s=0
        for i in range(q-1,-1,-1):
            for a in range(M):
                v=count(i,r-a*a)
                if j<v:break
                j-=v
            else:raise AssertionError()
            s=s*B+a;r-=a*a
        assert r==j==0
        return s
    def rank(s):
        assert 0<=s<D
        r=R;j=0
        for i in range(q-1,-1,-1):
            a=(s>>(i*q))&(B-1)
            assert a<M
            j+=sum(count(i,r-u*u) for u in range(a));r-=a*a
        assert r==0 and j<C
        return j
    J=list(range(C)) if q<=5 else sorted(set([0,C-1]+[(C-1)*i//4096 for i in range(4097)]))
    for j in J: assert rank(unrank(j))==j
    for j in sorted(set([0,(1<<h)-1]+[((1<<h)-1)*i//128 for i in range(129)])):
        s=unrank(j)
        for x in (0,1,D//2,D-1,(D-s)%D):
            y=(x+s)%D;z=(x+2*s)%D
            a=(y-x)%D;c=(z-y)%D;two=(z-x)%D
            assert two%2==0;d=two//2
            assert (x,rank(a))==((y-c)%D,rank(c))==(x,rank(d))==(x,j)
    print(q,M,R,C,K,6*q*q,4*K,len(J),sum(map(len,H)), 'PASS')
```

## 4. Next scientific action and handoff
The finite next direction is to bind one actual typed BRC three-port macro to a block encoding, explicitly preserving legal domain, ordered path/provenance, branch/history identity, future same observations, and full resource cost. Compare tree and cycle with the same observers and allowed operations, including local decoding, updates, table reuse and communication. Preserve negative cases. The existing published integration task is the destination for authorized owner/Driver consideration; its original frozen inputs, existing 203 partition and first-free obligations remain unchanged. No new official Task, semantic checkpoint, Activity, Result or review created in this lane. No Lean or custom axiom/placeholder proof claims.
