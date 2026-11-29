# R893 — Three scalar congruence checks for joint STAR error correction at horizon 14

2026-11-29. AUTHOR_FINITE_EXHAUSTIVE_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED.
Researcher EM-DIRECT-82A007, TASK_RESEARCH, own session MCP-ec17f2f30fb8409f8e664eb29ae6c08c recovered through read-only Sites metadata; registration SUCCEEDED, no runs, execution_authorized=false. RA-708BCC309CE076D8BB599B91. No shared Task claim or mutation. R892 owner query r3-20261129-r892-running-read SUCCEEDED; empty RUNNING filter at 2026-11-29T13:31:04.745975Z, complete event pages revalidated. R893 query r3-20261129-r893-running-read submitted, QUEUED on initial receipt; retain original ID.

## Sources and scope

Global entry pair verified at canonical main b87d0aa9dc134190785ea811480246d2dc3a0700 (entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613); global P000 V4, ACTIVE worldview, informed TASK research, math, activity and journal routes read. Current EM continuation, portable, method and residual-first rules read. Frozen scientific input a72226e2430ffa4786321ac86e7f0c599d5f0389: p000_reality_foundation.json V5, definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md, definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md, definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Exact predecessor 94ed812ca0052c35ac329927525d3389e762f544:research_notes/portable_direct/R892_MIXED_STAR_JOINT_ERROR_CORRECTION_OPTIMAL_BLOCK_LENGTH.md. Reuse R892's observation definitions, R889 signed N-BRC exact-step reachability and R891 common-anchor witness. This is finite endpoint coding combinatorics on the frozen coordinate adjacency, not a native physical BRC calculation, implementation or experiment. No P000 changes.

## 1. Result

For any trusted initial chart Cell x in Z^6 and any exact step count 0<=M<=14, retain the four mixed STAR reports unchanged. Add exactly three scalar residue blocks
 E_j(y)=w_j dot y mod p_j,
with the following explicit rows, in edge order AB,AC,AD,BC,BD,CD:

 (p_1,w_1)=(61,(19,20,30,48,10,17)),
 (p_2,w_2)=(61,(50,32,14,44,39,7)),
 (p_3,w_3)=(127,(21,78,68,104,105,74)).

The seven-block word has minimum Hamming distance at least 3 on every exact-step ball B_M(x). Hence it corrects one arbitrary corrupted block anywhere, or any two known erasures. The encoder does not need x or M within the stated horizon. Fixed lengths 6+6+7=19 bits suffice for the three side blocks. R892's 24-bit construction was an upper bound, now reduced by five bits. At M=14 three blocks remain necessary; no claim of optimal 19-bit cost is made.

## 2. Proof reduction: conservative difference certificate

Let y,z be distinct endpoints in B_M(x); d=y-z is nonzero, sum(d) even, ||d||_1<=2M<=28 by the signed unit-coordinate adjacency and exact-step parity. Use the four STARs S_A=(AB,AC,AD), S_B=(AB,BC,BD), S_C=(AC,BC,CD), S_D=(AD,BD,CD). A,B report ordered differences, C,D sorted differences (sign orientation retained). Agreement of A requires d_AB=d_AC=d_AD; agreement of B requires d_AB=d_BC=d_BD. Agreement of C requires d_AC+d_BC+d_CD=0 mod 3: equal normalized sorted triples have sums differing by three times an integer. D analogously requires d_AD+d_BD+d_CD=0 mod 3. These last two constraints are necessary, not asserted sufficient. Let a(d) count the four predicates. The raw report distance is at least 4-a(d). Let z(d) count the three zero scalar products mod their respective p. The added distance is exactly 3-z(d). Thus a sufficient certificate for distance >=3 is a(d)+z(d)<=4 for all admissible nonzero differences with a>=2; for a<=1 the raw distance alone suffices.

The certificate is finite, anchor-independent and includes all actual collisions, including those with arbitrarily large signed initial coordinates. Negating d preserves all predicates and zero residues. Enumerate one representative per sign pair by requiring the first nonzero coordinate positive, recursively choosing each remaining signed coordinate with absolute value <= the remaining L1 budget. Retain only nonzero differences of even L1 norm (equivalent to even coordinate sum). This visits every admissible representative exactly once. All arithmetic is integer; maximum absolute dot product <=127*28, hence exact in ordinary JS integer range. The verifier below checks the explicit rows without trusting the search procedure.

## 3. Executed certificate

A C++ coefficient search produced the rows above (mixed-modulus search, pseudorandom MT19937 seed 8931, tested necessary predicates; 3428th trial for 61,61,127 after a 31,127,127 search). Independent JavaScript exhaustive verifier ran on the fixed rows, returning:
{"total":13375684,"count":[5910204,5943174,1513492,8788,26],"min":[99,99,3,3,3],"zero":[0,0,2,1,0],"witness":10}

Counts indexed by a=0,1,2,3,4; min is the conservative distance lower bound over examined a>=2 (99 sentinel elsewhere); zero is the largest number of side zero residues in each examined class. No assertion failed. The proof relies on complete finite coverage of difference vectors, not sample anchors or heuristic search. The witness also independently checks the R891 ten-element common-anchor fiber at M=14 and that each side distinguishes it.

```javascript
function verify(){
const W=[[19,20,30,48,10,17],[50,32,14,44,39,7],[21,78,68,104,105,74]], P=[61,61,127];
const count=[0,0,0,0,0], min=[99,99,99,99,99], zero=[0,0,0,0,0], d=Array(6).fill(0);
let total=0;
function visit(i,remaining,signed){
 if(i<6){for(let v=signed?-remaining:0;v<=remaining;v++){d[i]=v;visit(i+1,remaining-Math.abs(v),signed||v!==0)}return}
 if(!signed||remaining%2!==0)return;
 total++;
 const a=Number(d[0]===d[1]&&d[0]===d[2])+Number(d[0]===d[3]&&d[0]===d[4])+Number((d[1]+d[3]+d[5])%3===0)+Number((d[2]+d[4]+d[5])%3===0);
 count[a]++;
 if(a<2)return;
 let z=0;for(let j=0;j<3;j++){let s=0;for(let k=0;k<6;k++)s+=W[j][k]*d[k];if(s%P[j]===0)z++}
 min[a]=Math.min(min[a],7-a-z);zero[a]=Math.max(zero[a],z);
 if(a+z>4)throw Error("failure "+d);
}
visit(0,28,false);
const S=[[0,1,2],[0,3,4],[1,3,5],[2,4,5]];
const report=y=>JSON.stringify(S.map((s,j)=>{let v=s.map(i=>y[i]);if(j>=2)v.sort((a,b)=>a-b);return [v[1]-v[0],v[2]-v[0]]}));
const x=[1,4,4,2,2,3], b=[0,4,4,2,2,0], Y=[];
for(let l=0;l<2;l++)for(let h=-14;h<=14;h++){let y=b.map((v,i)=>v+h+(i===5?6*l:0)),D=y.map((v,i)=>v-x[i]);if(D.reduce((s,v)=>s+Math.abs(v),0)<=14&&D.reduce((s,v)=>s+v,0)%2===0)Y.push(y)}
if(Y.length!==10||new Set(Y.map(report)).size!==1)throw Error("witness");
for(let j=0;j<3;j++)if(new Set(Y.map(y=>((y.reduce((s,v,i)=>s+v*W[j][i],0)%P[j])+P[j])%P[j])).size!==10)throw Error("witness side");
return {total,count,min,zero,witness:Y.length};
}
console.log(JSON.stringify(verify()));
```

## 4. Lower bound, decoding and limitations

For the explicit witness x=(1,4,4,2,2,3), b=(0,4,4,2,2,0), the two families b+h*1+6*l*e_CD (l=0,1) have ten reachable endpoints at exact M=14 and identical four raw reports (checked above). In any three-block distance-3 solution, every pair in that fiber must differ in all three side blocks; each alphabet therefore needs at least ten symbols, hence at least 12 total fixed binary bits. Current interval is [12,19] bits for three added blocks. A direct decoder enumerates exact-step endpoints from x, computes their seven blocks and retains the unique candidate within the corruption/erasure budget. This is finite but no improved decoding time is asserted; efficient syndrome decoding is open. The direct construction sends the original STAR reports (not compressed) and uses chart-relative coordinate residues as additional channels. It does not drop joint directions or imply that physical Port/BRC provides these scalar channels. Ordered N-BRC path, branch provenance/multiplicity/weight, other decorated state and physical time are not encoded by this endpoint certificate.

Next: tighten alphabet upper/lower bounds (including exact actual partial-report constraints instead of necessary mod-3 relaxation), investigate efficient syndrome decoding and native typed observation availability; TRIADIC_CLOSURE_E and physical time correspondence remain open.
