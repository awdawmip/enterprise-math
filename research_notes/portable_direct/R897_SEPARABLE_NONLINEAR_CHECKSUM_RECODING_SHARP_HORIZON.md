# R897 — Exact separable nonlinear checksum recoding: 16 bits at M=8, complete-graph obstruction at M=9

2026-11-30 (Asia/Shanghai). AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_EXHAUSTIVE_CHECK / NOT_REVIEWED.
Researcher EM-DIRECT-82A007 / TASK_RESEARCH, Activity RA-708BCC309CE076D8BB599B91. Same own session MCP-ec17f2f30fb8409f8e664eb29ae6c08c recovered by metadata: registration SUCCEEDED, no own runs, execution_authorized=false. No shared CLAIM or protected mutation. Prior owner read r3-20261130-r896-running-read SUCCEEDED. Current original owner read r3-20261130-r897-running-read SUCCEEDED, empty RUNNING result, no next cursor, as-of 2026-11-29T18:26:45.134546Z, Source 480729c4cc6c8ca21ccfcdf20fe5845cf4e1a0ec.

## Inputs and scope

Global entry pair verified at immutable main 3376b69777271cdf7806cfcdbad03b76008ec61f (blobs 25ae05640c7920104820dba91a1df5e9fafca25e, 108cd58e0458070b5f1a8171d2f66c8c3d0aa613); global P000 V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc and ACTIVE worldview read. Current project control snapshot 480729c4cc6c8ca21ccfcdf20fe5845cf4e1a0ec: continuation, research method, portable, residual-first, Activity, identity and applicable global informed research policies read. Frozen science remains a72226e2430ffa4786321ac86e7f0c599d5f0389:p000_reality_foundation.json V5 and definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md, definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md, definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. The generated frozen definitions/EM_FOUNDATION_STARTUP.json read returned 404; constituent sources above were read without repinning science.
Predecessor 39f115b910bd182d439a65290e3a5b57aa9ac6ef:research_notes/portable_direct/R896_FIVE_BIT_ROW_REPLACEMENT_SHARP_HORIZON_AND_CRT_OBSTRUCTION.md.
Reuse R894 at 52b437b620a2cbb4f89b1b59676f4db2f202752d:research_notes/portable_direct/R894_EXACT_STAR_DIFFERENCE_OBSTRUCTION_AND_FAST_DECODER.md and R895 at 519f1b0e4b35f5f07a9142541206da501c100214:research_notes/portable_direct/R895_COMMON_MODULUS_18_BIT_CERTIFICATE_AND_TWO_ERASURE_DECODER.md.

This concerns only the six signed integer Cell-center endpoint coordinates in a fixed chart and a declared exact coordinate-step horizon M<=14. It is not a physical BRC run, not a new native spatial plane, not a physical time identification, and not a quotient of ordered path/branch/decorated packet provenance.

## 1. Exact graph theorem beyond translation-invariant side equality

Let y,z be reachable from some common anchor in exactly M signed coordinate steps; d=y-z, 0<||d||_1<=2M, even coordinate sum. Edge order AB,AC,AD,BC,BD,CD. STAR A,B ordered, C,D sorted with sign orientation preserved. Set a(d) equal to the number of true predicates d0=d1=d2; d0=d3=d4; d1+d3+d5=0 mod3; d2+d4+d5=0 mod3. R894 realizes all these equalities simultaneously at some common anchor, with arbitrary common translations still allowed. R895 side residues E_j=W_j dot y mod61, rows W0=(19,20,30,48,10,17), W1=(1,21,9,58,45,43), W2=(1,45,42,40,45,19). Its seven-block distance is >=3 for all M<=14.

Consider arbitrary deterministic separate recodings f_j:Z/61 -> alphabet_j, with no assumption of translation-invariant equality for f_j. STAR reports are unchanged. Let F_j(M) be the sign-symmetric difference set on which a(d)+[W_k dot d=0]+[W_l dot d=0]=4, where k,l are the other rows and congruences are mod61. Let Delta_j(M)={W_j dot d mod61:d in F_j(M)}. Base distance implies 0 is not in Delta_j. Define G_j(M) as the Cayley graph on Z/61 with edges between u,v iff u-v in Delta_j(M).

Every valid simultaneous separate recoding must be a proper coloring of each G_j. Proof: choose a critical d and realize a(d) STAR equalities by R894. All translates retain the same STAR equalities and other checksum equalities. Since W_j is nonzero mod61, translations realize every residue u at one endpoint, with the other residue u+W_j dot d. A collapse in f_j loses the third distinguishing block (base distance exactly 3 on this witness). Other separate recodings cannot increase Hamming distance. Hence each f_j must separate every edge. This necessity does not assume translation-invariant equality of the recoding itself.

Important qualification: these graph colorings are necessary but not automatically jointly sufficient, because pairs originally at distance 4 or 5 may lose more than one distinguishing block. For a single recoded row with the others unchanged, proper coloring is sufficient. For multiple recoded rows, the additional simultaneous collapse conditions must be checked. Section 2 establishes the specific joint construction at M=8 by exact finite difference testing with compatible residue pairs; this qualification prevents treating independently optimized graphs as a general separable-code theorem.

## 2. Exact complete-graph thresholds and a 17-bit M=8 construction

For each row j and r=1..30, let L_j(r) be the minimum L1 norm of a critical difference having checksum difference +/-r. Enumerate first-nonzero-positive d, norm even <=28, exactly once. Independent recursive coordinate enumeration (C++) and support/composition/sign enumeration (JavaScript) both gave 13,375,684 differences, critical counts [696,686,711], and:

W0: 4,8,12,12,16,14,14,10,8,16,14,16,18,12,8,14,12,16,6,6,12,6,12,14,16,18,12,8,8,10
W1: 10,8,16,12,18,6,12,12,16,14,16,12,14,6,8,10,10,10,10,10,18,12,14,12,14,8,6,10,16,14
W2: 12,14,10,8,14,4,16,6,6,10,12,8,14,10,14,8,10,12,12,16,12,14,16,12,12,10,12,14,14,14

At M=8 the only absent undirected differences are +/-13,+/-26 for W0; +/-5,+/-21 for W1; none for W2. Thus G0 complement is the square of the 61-cycle generated by 13, clique number 3; G1 complement is triangle-free (no sum of two allowed nonzero steps is an allowed step except the zero inverse sum), clique number 2; G2 is complete. Exact individual chromatic numbers 21,31,61 follow: partition the order generated by 13 into triples plus singleton, or order generated by 5 into pairs plus singleton, respectively. The first two colorings are f0(u)=floor((47*u mod61)/3), f1(u)=floor((49*u mod61)/2), with least nonnegative residues. Either single-row recoding, leaving other two rows unchanged, gives a valid 17-bit code at M=8. The separate per-row necessary lower bound on total cost at M=8 is 5+5+6=16 bits. Joint validity at 16 bits is NOT inferred from individual graph coloring; see below for the remaining condition.

At M>=9 and M<=14 all three graphs are complete. Every independently recoded checksum must be injective on all 61 symbols, even if f_j is nonlinear and even if the other two are also separately recoded. Thus 18 bits is optimal for the fixed R895 checks under all deterministic separate postprocessing, and this obstruction already begins at 9 steps. It is not an obstruction to redesigning the checks or an arbitrary joint encoder.

For the proposed simultaneous 16-bit recoding at M=8, a sufficient check is: for all eligible d, let c_j(d) indicate whether there exists a u with f_j(u)=f_j(u+W_j dot d). Require a(d)+c_0(d)+c_1(d)+c_2(d)<=4. Since c_2 indicates zero residue, c_0 indicates residue 0,+/-13,+/-26, and c_1 indicates residue 0,+/-5, this can be checked on a finite domain. If this condition fails, exact joint realization must also account for the two starting checksum residues. Do not infer a positive 16-bit certificate without executing that check. General 14-step bit ranges remain scalar 16..18, prime scalar 17..18, arbitrary deterministic 12..18, equal width exactly18.

## 3. Joint redesign exploration (not a nonexistence proof)

Actual bounded C++ searches over q=(31,61,61) and (32,64,64), without retaining R895 rows, were performed. Split filters: all individual rows avoid a=4; row pairs avoid simultaneous zeros on a>=3; remaining triple intersections on a=2 must be empty. Fix a sampled 5-bit row, filter sampled 6-bit rows by its a=3 zero list, store sorted index sets on a=3 and on the fixed row's a=2 zero list, then test all pairs of surviving 6-bit rows. Deterministic mt19937 seed 897. Parameters and actual outputs:
- M14 (31,61,61), 100000 samples per fixed row, 12 fixed rows: 82049 row pairs, 7019 compatible, best 4 offending sign representatives.
- M14 (31,61,61), 1000000 samples per fixed row, target100, timed out during step46; best2 at 475309 row pairs and 40861 compatible, not complete. Candidate (3,2,25,14,20,16);(51,20,9,55,42,34);(20,20,22,39,7,41). Independent full verification shows failures d=(1,1,3,-2,-1,-2) norm10 and its double norm20. Therefore this is not a 13- or 14-step construction, nor evidence of a high minimum norm.
- M13 (31,61,61),150000 samples per fixed row,20 fixed rows: 24056973 pairs,3939322 compatible, best1. Candidate (3,2,25,14,20,16);(44,18,39,21,36,22);(38,56,31,15,5,45). Independent verification through norm26 shows d=(2,-3,-2,2,1,4), norm14, failure. No horizon improvement.
- M13 (32,64,64),100000 samples per fixed row,12 fixed rows: 1409092 pairs,197655 compatible,best1. No success.
- Retain the best two 61 rows above; enumerate all normalized primitive rows mod31 and mod32. M13 first pair mandatory478, checks 29583456 and 66060288 respectively, no replacement. M14 second pair mandatory713, same two counts, no replacement. These are restricted negatives for these pairs only. All nonprimitive rows are NOT included in this specific supplementary check. R896's broader negative concerned retaining R895's rows, not these newly sampled pairs.
This suggests minimizing number of failures alone is a poor objective: short offending directions and their multiples may remain. Next optimize minimum offending norm, or design directly on integer kernel shortest vectors; preserve actual candidate failures.

## 4. Reproducible independently executed exact verifier (JavaScript)

The following is the support/composition/sign implementation executed this turn. It covers all 13,375,684 sign representatives at norm<=28, both candidate matrices, and all critical residue minima. Integer products are small exact JS integers. C++ independently traversed signed coordinates with remaining L1 budget, rejecting zero and odd norm, and obtained identical minima and critical counts.

~~~javascript
const W=[[19,20,30,48,10,17],[1,21,9,58,45,43],[1,45,42,40,45,19]],P=[31,61,61],N=[[3,2,25,14,20,16],[51,20,9,55,42,34],[20,20,22,39,7,41]],N13=[[3,2,25,14,20,16],[44,18,39,21,36,22],[38,56,31,15,5,45]];
const a=d=>+(d[0]===d[1]&&d[0]===d[2])+ +(d[0]===d[3]&&d[0]===d[4])+ +((d[1]+d[3]+d[5])%3===0)+ +((d[2]+d[4]+d[5])%3===0);
const dot=(w,d)=>w.reduce((s,v,i)=>s+v*d[i],0);
let minima=Array.from({length:3},()=>Array(31).fill(999)),counts=Array(3).fill(0),bad=[[],[]],total=0;
function check(d,n){total++;const k=a(d);if(k<2)return;let r=W.map(w=>(dot(w,d)%61+61)%61);
for(let j=0;j<3;j++){if(k+(r[(j+1)%3]===0)+(r[(j+2)%3]===0)===4){counts[j]++;if(!r[j])throw Error("invalid R895");let t=Math.min(r[j],61-r[j]);minima[j][t]=Math.min(minima[j][t],n)}}
for(let j=0;j<2;j++){if(j===1&&n>26)continue;let v=(j===0?N:N13).map((w,i)=>dot(w,d)%P[i]===0);if(k+v.filter(Boolean).length>4)bad[j].push({d:[...d],n,k,v})}}
function comp(s,k,p,cb){if(k===1){if(s>0)cb([...p,s]);return;}for(let i=1;i<=s-k+1;i++)comp(s-i,k-1,[...p,i],cb)}
for(let mask=1;mask<64;mask++){let idx=[0,1,2,3,4,5].filter(i=>mask>>i&1);for(let n=2;n<=28;n+=2)comp(n,idx.length,[],mag=>{for(let sig=0;sig<1<<(idx.length-1);sig++){let d=[0,0,0,0,0,0];idx.forEach((i,j)=>d[i]=mag[j]*(j===0||!(sig>>(j-1)&1)?1:-1));check(d,n)}})}
console.log({total,counts,minima:minima.map(x=>x.slice(1)),bad})
~~~

Next: explicitly check joint 16-bit recoding at M8 (or repair it if false), then continue 14-step joint scalar optimization with norm-sensitive objective and integer kernel constraints. Native typed Port/BRC realization, path-source preservation, TRIADIC_CLOSURE_E, and physical-time bridge remain OPEN.
