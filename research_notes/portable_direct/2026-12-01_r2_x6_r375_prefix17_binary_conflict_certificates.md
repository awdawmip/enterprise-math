# X6 R375 — prefix [0,17] closure and capacity-independent unary/binary conflicts

2026-12-01. Independent informed TASK_RESEARCH, author proof and exact calculation, NOT_REVIEWED. Static auxiliary observer only; P000 and native typing unchanged. BRC considered and retained full joint labels, germ identity and fixed recurrence; no native BRC run or native dynamics attribution. Current global entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613 match immutable b1cbf7e3a7a022848472772b90c1cc1867569a9e. Global P000 V4 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source V5 bcc2590d3168a28f72e8b9f0f9b1f76faadcd488, ACTIVE human/machine worldview, foundation startup, joint observer/residual fidelity/Heartbeat companions, current role, math policy, continuation, method and portable research consulted. Authenticated gateway identity-only check succeeded, no research authority granted. Original request r2-20261201-0614-x6-read SUCCEEDED at 2026-11-30T22:15:18.581408Z, Source 4e7601ec8903c1c11b7fe5ca9e3889b3171b8492, NO_CANONICAL_PUBLICATION_DIRECTORY, owner projection not evaluated. No shared state mutation or new identity. Lane researcher/Activity unconfirmed. Parent R374 immutable blob matches main (3ea4263c2efb4c0f00d6665ec7e6625c4506d53f). Bounded R375 search found unrelated older K3 activity only, not proof of global absence.

## Frozen science and exact prefix closure
a = 134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md (74919f1ff542f7d56ecb2f55025909937bd2506f).
b = f9ef48c530bd2655a0df5a63affd0fdec2167977:research_notes/portable_direct/2026-11-30_r2_x6_r362_prefix02_exact_event_sweep.md (defe86f57fbb7bd577f8c929ee70bd03547b005c).
c = dcc3f4fdeffa7b876d5870ddf494b37a902990fe:research_notes/portable_direct/2026-11-30_r2_x6_r365_prefix05_cross_pencil_endpoint_certificates.md (06d85e3cbc2d264cab8beed928498968b5db5b06).
d = 9b1aed88a5ee8ba8c3b11b90bc9984d9b9b2513b:research_notes/portable_direct/2026-11-30_r2_x6_r368_prefix08_chamber_local_selective_refinement.md (d66377939827670c70fb4375e90ac7f745b035e8).
r = c9dac53c14acc1ea1bd59b642d9326d3d701a673:research_notes/portable_direct/2026-12-01_r2_x6_r373_prefix15_relative_core_learning.md.
R370 = 6d0839a520a485047db8db442508ffe289067b38:research_notes/portable_direct/2026-12-01_r2_x6_r370_prefix10_12_signed_conflict_resolution.md.
R374 = ecea7c5272af54d4d5d2ebb4787d40d4a95e3d00:research_notes/portable_direct/2026-12-01_r2_x6_r374_prefix16_capacity_clause_elimination.md.
First four exact blobs matched. Same 51 endpoints, 49 edges, 98 directed germs, 47 labels, 1028 rays and 2225 linear partitions. No repin.

All C(33,2)=528 sets [0,17,k,l], 18<=k<l<=50. 3 collinear, 525 admissible pencils all closed by initial R368 forced residual cover. 24238 chambers = 23469 direct capacity + 769 recursive + 0 gaps; 23813 distinct masks; 392213 successor checks, 1392 misses, 604 certificate hits (552 cross-pencil), 101183 containment comparisons, 160 additions. No local/full fallback. Cumulative 13551 admissible closures = 13026+525; separately inherited geometry 22323; remaining 214026 of 227577 admissible. Mother 1<=K6<=2 unchanged. Reproduction: take the first JS fence of d, replace "let k=9;k<51;k++" by "let k=18;k<51;k++" and "sets.push([0,8,k,l])" by "sets.push([0,17,k,l])"; execute with frozen a,b,c as before.

## 2. Short-pattern conflict theorem
Let G be the full fixed germ set, F=F5 the inherited downward-closed necessary residual feasibility, U,V disjoint fixed sides, H=G minus (U union V). For a subset J of H, a failed F(U union J) entails the clause forbidding all of J positive, and failed F(V union J) entails the clause forbidding all of J negative. This follows by inclusion in each complete side. In particular |J|<=2 gives a 2-CNF relaxation of the full abstract problem. If the certified 2-CNF alone is inconsistent, all 2^|H| completions are excluded with no capacity hypothesis on the assignments and no geometric parameter events. Proof: any viable completion satisfies each clause by monotonicity. Equivalently, a clause (a or b) yields implications not a -> b, not b -> a; a directed path from x to not x and vice versa suffices to refute. This uses ordinary Boolean implication, not a new general 2-SAT theorem.

Pool-guided search: enumerate capacity-feasible assignments as discovery pool (R374 capacity equivalence); test all singleton patterns then all pair patterns, ascending germ bit order and positive-side before negative-side, skipping a pattern if no remaining pool assignment contains it on that side. If F fails, remove all matching assignments. All removed assignments fail a necessary condition, by monotonicity. If pool empties, capacity plus learned clauses refutes; to establish a stronger capacity-independent refutation, check the learned clauses against the full cube or find an implication cycle. Skipping is sound for the discovery pool but does not enumerate every possible short failure on the full cube. No assertion that width 2 always suffices or that a surviving relaxed assignment passes full F. Full cost includes F, pool construction and clause selection. For h unknown germs, at most 2h+2*C(h,2) F tests in this discovery pass, with underlying recurrence cost additional. The proof preserves the full fixed label and observation bank.

## 3. Actual two independent-from-each-other input gaps (both historical, not independent review)
R373 Z=[0,15,18,23], U=1ce3a38c0aea8082c0adcc02a, V=231c5c72f0043a392b0033fd4, h=16. Initial capacity pool 7392. Only 14 singleton tests, 6 failed singleton clauses, zero pair tests, zero residual pool. Discovery 29901 successor checks/175 misses; all six fresh replay 15295 checks. More strongly: the two failed residuals
C+=1ce3a38c0aea8086c0adcc02a and C-=231c5c72f0043a3d2b0033fd4
are exactly U union {g}, V union {g}, for g=23->22 (bit 0x4000000000). Both failed again on fresh memo, 5311 checks, 26 misses. Thus two F failures alone exclude ALL 65536 abstract completions, without capacity clauses. R374's 37-core proof was correct but not needed for this chamber. This is a scoped author replay improvement (128086 -> 5311 successor checks, not total runtime).

R370 Z=[0,11,18,27] gap1, U=c20b30c0aea8093c0afdc03a, V=33df4cf2f004182c3b0003fc4, h=16. Initial capacity pool 44192. Discovery 32 singleton tests, removing 18400; 103 pair tests removing 25792; 37 learned clauses (one singleton and 36 pairs); remaining zero. 387677 checks/1021 misses; all 37 fresh replay 347228 checks. Exact check against full cube (65536) also zero uncovered. Reverse deletion on full cube retained six binary clauses (zero-based indices 2,7,22,24,30,36). Every one freshly replayed together from empty cache: 70478 successor checks, 188 misses. Let x_i be the positive sign at zero-based germ bit i. Exact certificates:
|side tested|unknown mask hex|germ indices|full failed mask|
|---|---|---|---|
|V|41000000|24,30|33df4cf2f004182c3f1003fc4|
|U|2000001000000|24,49|c20b30c0aeaa093c0bfdc03a|
|U|40040000000|30,42|c20b30c0aea80d3c4afdc03a|
|U|100040000000|30,44|c20b30c0aea8193c4afdc03a|
|V|2000040000000|30,49|33df4cf2f004382c3f0003fc4|
|V|140000000000|42,44|33df4cf2f004196c3b0003fc4|

Human refutation: x30=0 forces x24=1 (first clause), x49=0 (second), then x30=1 (fifth), contradiction. x30=1 forces x42=x44=0 (third/fourth), contradicting sixth. In edge notation x24=18->19, x30=18->22, x49=27->29, x42=18->26, x44=18->27. This proves capacity-independent closure using only five unknown germ coordinates and six failed residual checks; other unknown germs stay in the original carrier. No initial singleton premise needed, no geometric realization hypothesis, no split search needed for replay. The discovery cost exceeds the earlier R370 one-split search, but this smaller certificate exposes the exact common binary implication structure.

## 4. Negative/positive transfer diagnostic
R374 selected 37 full cores projected unchanged onto the seven earlier R370 gaps; compare capacity pool before/after (these are out-of-training for R374 but historical, not a new independent test set):
22 gap0 20128->20128, 25 gap0 85852->85852, 25 gap1 65260->65260, 27 gap0 42068->42068, 27 gap1 44192->44192, 40 gap0 16588->11682 (32 compatible cores), 41 gap0 17488->17488. No complete gap closure by transferred library; only one gap partially covered (4906 exclusions). On R373 training gap 7392->0 as expected. Six R370 gaps had zero compatible old cores. This argues for projected short-pattern probing with current fixed residuals, not globalizing chamber-specific cores. The two new compact proofs are local to their exact fixed signed masks and not a cross-pencil universal theorem.

## 5. Reproduction
Use pinned a and r. Parse R373 trace from its JSON fence beginning [{"before". Take R374 indices [47,61,67,71,73,85,87,88,98,100,101,103,113,114,115,117,118,119,123,124,125,129,130,131,132,144,146,147,150,151,152,154,155,156,157,158,159] to obtain old cores. The seven U,V pairs are exactly R370 section 3. Use them in listed order and R373 last. For discovery set doPairs=true only for R370 gap1 of 27 and R373. The following JS body is appended to a's first JS fence truncated before " const col="; run new Function("input",base+body)({rows,old}), where rows=[name,Uhex,Vhex,doPairs] and old=core hex strings. All underlying mask arithmetic is exact BigInt.

```js
const full=(1n<<98n)-1n,pc=x=>{let n=0;for(;x;x&=x-1n)n++;return n},hex=x=>x.toString(16);
const results=[];
for(const [name,uh,vh,doPairs] of secondStart.rows){
 memo=Array.from({length:6},()=>new Map());
 let U=BigInt("0x"+uh),V=BigInt("0x"+vh),H=full^(U|V);assert(!(U&V),"disjoint");
 let bits=germs.filter(g=>g[2]&H).map(g=>g[2]),pool=[];
 for(let x=H;;x=(x-1n)&H){if(count(U|x)<=31&&count(V|(H^x))<=31)pool.push(x);if(!x)break}
 let initial=pool.length,oldC=secondStart.old.map(x=>BigInt("0x"+x));
 const hit=(x,c)=>((U|x)&c)===c||((V|(H^x))&c)===c;
 let transferred=pool.filter(x=>!oldC.some(c=>hit(x,c))).length,transferClauses=oldC.filter(c=>!(c&U)||!(c&V)).length;
 let learned=[],tests=[0,0,0],removed=[0,0,0],start=checks,startCalls=calls;
 if(doPairs)for(let width=1;width<=2;width++){
  let patterns=width===1?bits:bits.flatMap((b,i)=>bits.slice(i+1).map(c=>b|c));
  for(let m of patterns)for(let side=0;side<2;side++){
   let C=(side?V:U)|m;
   if(!pool.some(x=>hit(x,C)))continue;
   tests[width]++;
   if(!can(C,5)){let n=pool.length;pool=pool.filter(x=>!hit(x,C));removed[width]+=n-pool.length;learned.push({side,m:hex(m),C:hex(C)})}
  }
 }
 let searchChecks=checks-start,searchCalls=calls-startCalls,remain=pool.length;
 memo=Array.from({length:6},()=>new Map());start=checks;
 for(let c of learned)assert(!can(BigInt("0x"+c.C),5),"fresh replay");
 results.push({name,h:bits.length,initial,transferred,transferClauses,tests,removed,remain,searchChecks,searchCalls,replayChecks:checks-start,learned:learned.map(({side,m})=>[side,m]),witness:pool.length?hex(pool[0]):null});
}
return results;}return run(P,E,N,0,input,0);
```

Full-cube reduction: use raw learned [side,mask] pairs and enumerate all H submasks, counting matching clauses with the same hit predicate. Assert no uncovered; reverse scan clauses and delete iff every assignment it covers currently has multiplicity >=2; decrement counts on accepted deletion. This yields the six listed R370 indices. R373 direct conflicting unit pair needs no enumeration. Fresh compact replay: reset memo to six empty Maps per case and for each listed compact clause call can((side?V:U)|BigInt("0x"+mask),5), assert false; record checks/calls differences. The two compact cases were actually executed separately after extraction.

Next prefix [0,18]. Scientific priority: test implication-guided short-pattern search on previously untrained gaps (not just historical R370/R373); try finding contradictory strongly connected components online to stop without full pool enumeration. Try exact compatibility-indexed transfer of shorter full-germ supports; no universal width-2 claim. Remaining R366 exception, six single-mixed strict linear cases, <=3 zero classes and interior nonlinear observer classes retain their prior open status. Activity association and independent mathematical review pending.
