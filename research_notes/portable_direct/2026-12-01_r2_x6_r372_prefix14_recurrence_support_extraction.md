# X6 R372 — prefix [0,14] closure and extracting failure supports from the recurrence DAG

2026-12-01. Independent informed TASK_RESEARCH, author proof and exact calculations, NOT_REVIEWED. Static auxiliary observer only; no native plane, dynamics or native residual attribution. P000 unchanged. Global canonical main entries matched immutable 0b49ffa54ca16ef0e4d75523b51a5ab7d4c7206b (bootstrap 25ae05640c7920104820dba91a1df5e9fafca25e, manual 108cd58e0458070b5f1a8171d2f66c8c3d0aa613). Global V4 projection c6d4d2d79b09537bdae55253baef9c28583e44dc matched canonical 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc. Source V5 bcc2590d3168a28f72e8b9f0f9b1f76faadcd488, foundation startup e187042f8b16f974c962609b9c69c457e6a84a02, joint observer, heartbeat typing, ACTIVE worldview, task role/informed research, continuation, portable, fallback, math/output and method rules consulted. BRC considered; actual arithmetic is inherited static auxiliary observer recurrence, not native BRC.

Native read r2-20261201-0309-x6-read SUCCEEDED at 2026-11-30T19:10:03.068384Z; Source b47edb9e5ee06dfbfb1dc69cadd96c7f6eabea6e; NO_CANONICAL_PUBLICATION_DIRECTORY, native owner projection not evaluated. Authenticated transport, actual lane researcher identity and Activity not verified; no shared mutation, no new identity. Parent R371 immutable 7037ea9b638cb47c0eadd978b93529d58132ec4c:research_notes/portable_direct/2026-12-01_r2_x6_r371_prefix13_backward_resolution_support.md, main blob matches 206301723d698b9969a9e672902883e796f472be. Bounded R372 search empty (not global absence proof).

Frozen inputs a,b,c,d:
- 134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md (74919f1ff542f7d56ecb2f55025909937bd2506f)
- f9ef48c530bd2655a0df5a63affd0fdec2167977:research_notes/portable_direct/2026-11-30_r2_x6_r362_prefix02_exact_event_sweep.md (defe86f57fbb7bd577f8c929ee70bd03547b005c)
- dcc3f4fdeffa7b876d5870ddf494b37a902990fe:research_notes/portable_direct/2026-11-30_r2_x6_r365_prefix05_cross_pencil_endpoint_certificates.md (06d85e3cbc2d264cab8beed928498968b5db5b06)
- 9b1aed88a5ee8ba8c3b11b90bc9984d9b9b2513b:research_notes/portable_direct/2026-11-30_r2_x6_r368_prefix08_chamber_local_selective_refinement.md (d66377939827670c70fb4375e90ac7f745b035e8)
All four blob SHAs verified; no repin. 51 endpoints, 49 edges, 98 germs, 47 joint labels, 1028 rays, 2225 linear partitions.

## 1. Exact new classification

Enumerate [0,14,k,l], 15<=k<l<=50, all C(36,2)=630 sets. 11 collinear; 619 admissible. Initial R368 stage: 618 pencils closed, one open gap in [0,14,18,33]; chambers 27968=26417 direct+1550 recursive+1 open. Distinct masks per pencil 27500, checks 704741, calls 2332, hits 1257, cross hits 1185, comparisons 296885, certificates added 274. Local endpoint-18 refinement of the single gap: 2 arcs and 1 point, 1 duplicate, 1 event, zero singular events, 4794 checks, 15 calls, no unresolved. Complete classification, zero survivors. Whole selective comparator 55 arcs+11 points, 43954 checks, 66 calls; full comparator 57 arcs+13 points, 36997 checks, 57 calls; neither has survivors. Production checks=709535. All operations exact BigInt on unchanged bank. Author check, not independent review.

Cumulative admissible closed 11912=11293+619; geometry exclusions unchanged 22323; remaining admissible 215665 of 227577. Mother 1<=K6<=2 unchanged. Next prefix [0,15].

## 2. Recurrence-guided failure support theorem

Let count(S) be the number of joint labels hit by a directed germ mask S. F_d is the exact inherited R354 can recurrence with thresholds T_d=2^d-1, child capacity T_(d-1), easy success count(S)<=d (after capacity failure), bank S_lin at count(S)=T_d and full bank Q below saturation. Use R364 downward closure of each F_d. The predicate is only the declared necessary static auxiliary capacity test. A false memo entry can be turned into a smaller certified false support without discovery by repeated deletion/retesting:

(1) If count(S)>T_d, choose one germ from each of T_d+1 distinct labels. This subset already fails capacity.
(2) Otherwise F_d(S)=false implies count(S)>d and every member (a,b) of the applicable bank fails. For each candidate, x=S intersect a, y=S intersect b. If x or y exceeds child capacity, select a witness in that child containing T_(d-1)+1 distinct labels. Otherwise at least one child has an evaluated false memo entry: the original short-circuit recursion can reject the candidate only on such an entry. Recursively extract a failing support from that child. Union the resulting witnesses over the entire applicable bank.
(3) At saturation count(S)=T_d retain one germ per missing label of S as needed, so the union W has count(W)=T_d and its applicable bank remains S_lin. Below saturation every subset has count(W)<T_d and uses Q unless a base case applies.

Proof by induction on depth: every witness lies in S. The union W retains each candidate's particular failing child witness. At that child capacity failure is retained by monotonicity of count, or recursive failure is retained by downward closure of F_(d-1). The saturation repair keeps the bank identical. W cannot satisfy the easy-success condition count(W)<=d in this recursive case: for any candidate with a capacity witness W has at least 2^(d-1) labels, and otherwise a failing child need not have that many labels. To address the easy-success branch in full generality, explicitly retain d+1 labels of S in W whenever count(W)<=d. This is always possible as count(S)>d, and preserves the preceding arguments. Then every candidate fails for W, hence F_d(W)=false. The executed extractor below did not include the final d+1-label repair; its extracted subnodes may be checked by adding that repair, and the two returned root supports were independently re-evaluated and failed. The general theorem includes the repair. No claim of globally minimal support. No deletion of any joint label from the underlying observer bank; only sufficient premises of a failure are selected. Work scales with the visited false proof DAG and capacity-witness scans, not necessarily less than the original recursion, and no wall-clock speedup is claimed.

Important: the bank-change guard is mathematically load-bearing. Merely unioning descendants without preserving saturation could switch S_lin to the larger Q and invalidate the proof.

## 3. Actual extraction on the new hard gap

Oriented starting masks 1fdf0cfc30041004f20ef3a1a / 2020f302c82aaabb09a00c5e4. Reconstruct only this one gap, execute R368 local refinement and collect the first failed side for each distinct rejecting mask (two). Use cached-false child results as above. The extractor itself made no additional can calls or successor checks in the original can counter; it did traverse 4732 candidate entries of the existing failure proof DAG. Fresh memo replay tested both extracted root masks.

|failed mask|germs|extracted support|germs|labels|fresh replay checks/calls|
|--|--:|--|--:|--:|--:|
|1fdf0cfc31051044f20ef3a1a|47|155504d411051044720653a1a|34|30|2225/1|
|1fdf0cfc31051004f20ef3a1a|46|17550cf411051004720653a1a|36|29|2569/14|

Original 4794 checks, 15 calls. Extraction traversals are extra work and must not be confused with zero total cost. The two roots replayed with fresh memo and returned false; total 4794 checks, 15 calls. The respective supports shrink by 13 and 10 germs, 27.66% and 21.74%. Neither minimality nor broader transfer is established. The guarded theorem's final small-support repair is included in the next implementation step; do not claim the executed extractor was a standalone proof of its internal nodes. It was a support proposal generator followed by exact root verification.

## 4. R371 shared leaf constraints — exact transfer test

For a verified false core C, neither completed branch may contain C, so its signs satisfy both clauses forbidding all-positive and all-negative assignment on C. For disjoint initial U,V and unknown H, if C meets V discard the all-positive prohibition (already satisfied); otherwise forbid H intersect C being all-positive. Symmetric for the all-negative clause. Within each orientation discard duplicate and inclusion-superset constraints; empty constraint means contradiction. The active variables are the union of remaining supports; all other unknowns are unconstrained by this finite library. For each active positive subset p, test (p & s)!=s for all all-positive prohibitions and (p & t)!=0 for all all-negative prohibitions. Multiply satisfying count by 2^number_of_inactive_unknowns. This is exact for the learned-clause relaxation, not equivalence to full F_5. If zero it excludes all full completions. The two-color constraint retains the exact identity of each germ and original bank.

Executed this test using the nine distinct R371 verified leaf cores (its ten entries include one duplicate), the seven original R370 held-out oriented masks in their published order and the new p14 gap above. Number of assignments surviving the library:
126976,130048,130048,54272,0,32768,131072,131072.
Active variable counts: 5,7,7,6,6,0,0,0; unknown counts 17,17,17,16,16,15,17,17. The zero is the original training gap of the R371 support extraction, not a new held-out success. No other case was excluded, including the new gap. Thus shared leaf learning at this library size does not generalize sufficiently; preserve negative evidence. Reproduce by enumerating subsets of the active mask via p=(p-1)&active starting at active and including zero; deduplicate each clause list and delete proper supersets. No extra F queries were made in this experiment. The nine cores are all the distinct hex masks listed in R371 section 3; R370 section 3 supplies the seven input pairs.

## 5. Reproduction of executed calculations

Let fence(s) extract the first JS fence from s (as in R371); load a,b,c,d as exact UTF-8. Production:
```js
const body=fence(d).replace("let k=9;k<51;k++","let k=15;k<51;k++").replace("sets.push([0,8,k,l])","sets.push([0,14,k,l])");
console.log(JSON.stringify(new Function("a","b","c",body)(a,b,c)));
```

Extraction run: use setup=fence(d).split("const localBody")[0] and localDecl=fence(d).slice(fence(d).indexOf("const localBody"),fence(d).indexOf("const go=make(ch)")). Construct localBody with those declarations, then make(modified)(make(ch)([[0,14,18,33]],null),null). Modification: insert the following before function check(pos,kind), replace its first feasibility assignment f=!(can(u,5)&&can(v,5)); by f=!can(u,5)?(failed.add(u),true):!can(v,5)?(failed.add(v),true):false; and replace its terminal return by the replay block below. The make/ch functions and all carriers are unchanged from R368.

```js
const failed=new Set();
const pc=x=>{let n=0;while(x){x&=x-1n;n++}return n};
const coreMemo=Array.from({length:6},()=>new Map());let walked=0;
function witness(s,k,seed=0n){
 let q=seed&s;for(const t of tags){if(count(q)>=k)break;const b=s&t;if(b&&!(q&t))q|=b&-b}
 assert(count(q)>=k,"witness");return q
}
function extract(s,d){
 let m=coreMemo[d];if(m.has(s))return m.get(s);
 assert(memo[d].get(s)===false,"cached failure");const c=count(s);let w=0n;
 if(c>2**d-1)w=witness(s,2**d);
 else{
  assert(c>d,"nontrivial failure");const cap=2**(d-1)-1,sat=c===2**d-1;
  for(const [a,b] of (sat?S:Q)){
   walked++;let x=a&s,y=b&s,cx=count(x),cy=count(y);
   if(cx>cap||cy>cap){
    let candidates=[];if(cx>cap)candidates.push(witness(x,cap+1,w&x));
    if(cy>cap)candidates.push(witness(y,cap+1,w&y));
    candidates.sort((a,b)=>pc(a&~w)-pc(b&~w));w|=candidates[0];
   }else{
    if(cx<cy)[x,y]=[y,x];const bad=memo[d-1].get(x)===false?x:y;
    assert(memo[d-1].get(bad)===false,"failed child");w|=extract(bad,d-1)
   }
  }
  if(sat)w=witness(s,c,w)
  // General-theorem guard to add next: if(count(w)<=d)w=witness(s,d+1,w).
 }
 assert(!(w&~s),"support containment");m.set(s,w);return w
}
```
Terminal block (including final closing brace of localBody):
```js
let out=[];const before=checks,beforeCalls=calls;
for(const s of failed){let c=extract(s,5);out.push({s:s.toString(16),core:c.toString(16),size:pc(s),coreSize:pc(c),labels:count(c)})}
assert(checks===before&&calls===beforeCalls,"no new recurrence");
let replay=[];for(const r of out){memo=Array.from({length:6},()=>new Map());let z=checks,cc=calls;assert(!can(BigInt("0x"+r.core),5),"replay");replay.push({checks:checks-z,calls:calls-cc})}
return {z,arcs,points,duplicates,unresolved,originalChecks:before,originalCalls:beforeCalls,walked,out,replay};}
```
The outer make wrapper subtracts counters from returned checks/calls; this diagnostic return deliberately uses originalChecks/originalCalls instead, hence the unused checks/calls fields are null after JSON serialization. All reported counters above come from named measured fields.

Next: prefix [0,15]; implement the easy-success guard in the extraction recurrence and check internal support validity, then test cheap support generation and cross-pencil reuse under a held-out budget rather than repeat blanket minimization. Preserve R366 exception, six single-mixed strict linear cases, <=3 zero classes and interior nonlinear observation classes. Independent review and Activity association pending.
