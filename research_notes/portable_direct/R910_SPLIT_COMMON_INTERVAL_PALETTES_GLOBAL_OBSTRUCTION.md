# R910 - Split common-interval palettes: global 32-color obstruction and exact phase-domain certificates

2026-11-30. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.

## Scope and provenance

Continue R909@6c00c956103f66d0b058252905bc3a9c5140773b (six-color independent interval construction for groups 12,14,20), R907@f585190abc79ff30fab8427bff634c794f2ac7f7, R906@f467801237598a674d7b83818fc3d5b4be3b525c, R904@737a186195725cb0a0a896121f13cafd6504ca9e, R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02. Frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389: Source P000 V5, signed X6 torsor, centered slice, joint observer contract; generated foundation startup at that pin returned 404, constituent sources read. Global entry pair matched immutable main@de7dac4399649a8169cfd9e029bdbdf5b5097865; global P000 V4 projection matched canonical blob, ACTIVE worldview read. Current normative/portable protocols read. Own session recovery r3-20261130-r910-own-recovery returned original registration SUCCEEDED and no own runs, execution_authorized=false. Researcher EM-DIRECT-82A007 / TASK_RESEARCH, RA-708BCC309CE076D8BB599B91. Owner query r3-20261130-r910-running-read SUCCEEDED, empty RUNNING filter as of 2026-11-30T07:26:37.624298Z (Source 969acf227e3bd521e4bd885cd2c42327550ce914, complete event pages revalidated). Independent portable research, no Task/claim/Result mutation. R908 raw evidence still not recovered or promoted.

This is an exact auxiliary endpoint-observation graph, not a native Port/BRC dynamics or path provenance experiment. The horizon is M<=14 in the frozen R895 endpoint model. Keep the primary four STAR outputs and R904 fixed section and 26 fold groups; the open 5+6+6 code requires a 32-coloring of Q.

## 1. Theorem: no split common-interval palette solution

Let Q have vertices (j,h), j in {0,...,25}, h in F_61^2, with R904 oriented translation patterns P=(i,j,a,b). Partition the 26 groups into nonempty parts J_q, with pairwise disjoint color palettes C_q. For each part allow an independently selected nonzero common linear phase multiplier/form lambda_q, arbitrary group offsets s_j, and a common arbitrary function f_q:F_61->C_q whose color classes are cyclic intervals, with arbitrary interval lengths and color labels. More generally it suffices that one color contains a cyclic interval of length at least ceil(61/|C_q|). For each group in J_q put c(j,h)=f_q(lambda_q(h)-s_j).

No such coloring of Q uses at most 32 total colors. This includes any number of split palettes, even repeated projective directions. For a shared palette, allowing group-specific affine phase forms does not enlarge this family: the zero-displacement edge between each two groups forces their forms equal (R906). We do not require a common shape BETWEEN parts. This result does NOT exclude independently selected interval partitions f_j within one palette; R909 is a verified example with different long-color positions. It does not exclude arbitrary periodic or nonperiodic Q colorings or redesigned sections.

Proof. Write lambda_q(h)=m*(u+t*v) for t=0,...,60, or m*v for t=61, with m nonzero. Let k=|C_q| and r=ceil(61/k)-1. A monochromatic interval of length at least r+1 contains pairs realizing every signed difference in [-r,r]. For a pattern (i,j,a,b) within a palette the starting phase ranges over F_61 and the phase difference is m*(a+t*b)+s_i-s_j, or m*b+s_i-s_j. Therefore a necessary condition for correctness is

    m D_ij - (s_j-s_i) disjoint from [-r,r] modulo 61,

where D_ij denotes the projected displacements. In particular every admissible group has m D_ii avoiding [-r,r]. Set

    A_ij = F_61 \ (m D_ij + [-r,r]).

For i!=j the offsets must satisfy s_j-s_i in A_ij. All pair constraints are necessary, regardless of remaining color classes. They are also sufficient for a common partition with all color intervals of length <=r+1, such as floor(k*y/61). Reversal symmetry gives A_ji=-A_ij. Multipliers m=1,...,30 exhaust the nonzero multipliers up to sign (negate all offsets for -m). There are 62*30=1860 settings per radius.

A feasible subset has a smallest group i. Normalize s_i=0 by common translation. Each other group j must lie in an initial phase domain A_ij. For any two others j,l, retaining both requires some x in A_ij and y in A_il with y-x in A_jl. Build the graph of these pair supports on groups larger than i. The size of every feasible subset with this root is bounded above by one plus the maximum clique size in this graph. Exact enumeration gives the following global U1 bounds (not claims of actual colorability):

| r | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 |
|---|---|---|---|---|---|---|---|---|
| U1 | 23 | 13 | 7 | 5 | 4 | 3 | 3 | 2 |

We further exactly branch on phase domains for r=2 (threshold 21 groups) and r=3 (threshold 13 groups). At any state with selected groups and their assigned offsets, the domain for an unselected group is the intersection of all required translates of A. Construct a pair-support graph using those actual domains. A remaining feasible subset must be a clique, so a complete clique threshold search safely prunes. Pick a group with minimum nonempty domain; branch over every offset in the domain (intersect the other domains) and additionally branch omitting that group. Every subset of the desired cardinality follows one such branch. Empty domain means that group cannot be added. Normalization by its smallest group covers every solution. All 1860 settings at each radius were exhausted; no threshold witness and no cutoff occurred. Thus U(2)<=20 and U(3)<=12. The other U1 bounds are retained.

By R907, every nonempty palette has k>=6, and by the zero-displacement clique it covers <=k groups. For two or more palettes with budget 32, k is in 6..26. Consequently:

| k | 6 | 7-8 | 9-10 | 11-12 | 13-15 | 16-20 | 21-26 |
|---|---|---|---|---|---|---|---|
| maximum groups (upper bound) | 2 | 3 | 4 | 5 | 7 | 12 | 20 |

Padding an allocation to 32 does not decrease these monotone bounds. Enumerate sorted integer allocations k_q>=6 summing to 32. One palette is excluded by R906's arbitrary common noninjective partition theorem (61 phases and <=32 colors). Six or more palettes already exceed the budget. The maxima for the remaining allocations are:

| palettes | allocations | upper bound on covered groups | maximizing allocation(s) |
|---|---|---|---|
| 2 | 11 | 25 | (11,21) |
| 3 | 24 | 19 | (7,9,16) |
| 4 | 15 | 14 | (6,6,7,13), (7,7,7,11), (7,7,9,9) |
| 5 | 2 | 12 | (6,6,6,7,7) |

Each is <26. This proves the stated obstruction. Unlike R906 (one global shared function), this closes the split-palette family of common interval partitions. The finite capacities are upper bounds, not necessarily attained. QED.

## 2. Actual calculation ledger

Regenerated Q from immutable R902/R904 inputs using the exact signed integer difference rule: 26,751,368 oriented nonzero even-L1 differences up to 28, G3/G4 eligible counts 17,628/52; contributing witnesses 13,342/664; reused the certified 650 distinct-group zero-displacement G2 patterns; total 12,670 distinct oriented patterns, reversal checked on first traversal. No new G2 enumeration or native execution. Multiple JavaScript runs on identical parameters performed the following checks.

- Two translated phase slices of a full single-direction quotient are each K26. The size of a maximum clique in their union is 52 minus a maximum matching in the cross nonedge bipartite graph, by Konig's theorem. For each of the 59 loop-free directions and 60 nonzero phase shifts, the matching was perfect (maximum clique size 26). This inexpensive pair-slice bound does not obstruct 32 colors; it motivates the stronger group-offset capacity.
- Unconditioned pair compatibility (possible offset difference, no triple consistency) maximum clique upper bounds for radii 2,3,4,5,6,7,8,10 were respectively 25,17,10,6,5,4,3,3 (321842 branch calls for all 13 radii including 1,12,15,20,30). Rooted pair-support bounds above used 13,390 roots, 654,210 pair support tests and 58,958 clique branch calls, with only valid incumbent upper-bound pruning.
- Exact threshold search r=2: 1860 settings, 2057 root searches, 3200 domain nodes, 29823 clique nodes, 514520 support tests, 0 solutions, 0 unresolved. r=3: 1860 settings, 3923 roots, 3944 domain nodes, 20653 clique nodes, 350316 support tests, 0 solutions, 0 unresolved. A safety cutoff at 100000 domain nodes per setting was present but never reached; the search did not use timeouts as a proof.
- Allocation enumeration after both tightenings gives the table above, 52 sorted full-budget allocations with 2..5 parts.

Exploratory positive subcomponents (not required for the theorem): a deterministic greedy phase search over 62 directions, multipliers 1..30 and k=7..17 tried 305232 roots/trials. For common balanced partition f(y)=floor(k*y/61), it found the following explicit legal components. Offsets (j,s) are in the stated phase coordinates. Each was verified against every relevant original Q pattern and all 61 starting phases. Pattern checks can count duplicate projected edges; no violation.

| k | t | m | (j,s) | pattern-phase checks |
|---|---|---|---|---|
|7|43|14| (10,0),(13,42),(18,15) |6344|
|8|12|20| (3,0),(10,39),(11,28) |7564|
|9|10|28| (12,0),(21,29),(13,9),(19,19) |12444|
|10|10|28| (12,0),(21,30),(13,10),(19,20) |12444|
|11|12|30| (3,0),(18,43),(13,50),(10,33) |11590|
|12|12|30| (3,0),(18,41),(13,50),(10,33) |11590|
|13|18|7| (10,0),(25,7),(13,28),(18,46),(0,54) |19032|
|14|18|7| (0,0),(13,35),(18,53),(10,8),(25,14) |19032|
|15|18|7| (10,0),(25,7),(13,28),(18,45),(0,54) |19032|
|16|18|7| (23,0),(10,22),(14,56),(25,7),(8,48),(12,12) |31476|
|17|48|15| (0,0),(20,38),(13,53),(3,18),(16,57),(19,31) |30744|

These are existence witnesses only, not maximum group counts. The obstruction makes continuing this common-partition heuristic for a full code unnecessary.

## 3. Reproduction

Generate r904_quotient.json by the fixed R902 mask listing and R904 quotient generator at the immutable refs above. The actual JS generation reused R904's 650 certified aggregate patterns and enumerated all G3/G4 masks. The following compact Node.js program is the executed rooted support and phase-domain algorithm with the input loader consolidated; it checks the stated bounds and allocation counts. It uses exact BigInt for cyclic bitsets and exact 26-bit group masks. No external solver. The first bound can be obtained by maximizing over the rooted clique graph; the second by complete phase-domain branching. The program below omits only diagnostic matching/greedy search loops and retains all load-bearing checks.

```javascript
const P=JSON.parse(require('fs').readFileSync('r904_quotient.json','utf8')).patterns;
const p=61,n=26,mod=x=>(x%p+p)%p;
const FULL=(1n<<61n)-1n,bit=Array.from({length:p},(_,i)=>1n<<BigInt(i));
const rot=(b,s)=>s?((b<<BigInt(s))|(b>>BigInt(61-s)))&FULL:b;
const pop=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return ((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24};
const vals=b=>{let v=[];for(let s=0;s<p;s++)if(b&bit[s])v.push(s);return v};
const assert=(x,msg)=>{if(!x)throw Error(msg)};
assert(P.length===12670,'input count');
let key=new Set(P.map(x=>x.join(',')));
assert(key.size===P.length && P.every(([i,j,a,b])=>key.has([j,i,mod(-a),mod(-b)].join(','))),'reversal');
assert(P.filter(([i,j,a,b])=>a===0&&b===0).length===650,'zero patterns');
let R=[2,3,4,5,6,7,8,10],U=Object.fromEntries(R.map(r=>[r,0]));
let stats={roots:0,nodes:0,supports:0},threshold={2:21,3:13};
let exact=Object.fromEntries([2,3].map(r=>[r,{settings:0,roots:0,nodes:0,cliques:0,supports:0,solutions:0}]));
function graph(gs,C,A,count){
 let adj=new Int32Array(n),cand=0;
 for(let i of gs)cand|=1<<i;
 for(let i of gs){
  let x=vals(C[i]);
  for(let j of gs)if(j>i&&A[i*n+j]){
   count.supports++;
   if(x.some(s=>C[j]&rot(A[i*n+j],s))){adj[i]|=1<<j;adj[j]|=1<<i}
  }
 }
 return [adj,cand];
}
for(let t=0;t<=p;t++){
 let D=Array.from({length:n*n},()=>new Set());
 for(let [i,j,a,b] of P)D[i*n+j].add(t===p?b:mod(a+t*b));
 for(let m=1;m<=30;m++){
  let DD=D.map(s=>{let b=0n;for(let x of s)b|=bit[mod(m*x)];return b});
  for(let r of R){
   let small=0n;
   for(let h=-r;h<=r;h++)small|=bit[mod(h)];
   let good=Array.from({length:n},(_,i)=>i).filter(i=>!(DD[i*n+i]&small));
   let A=Array(n*n).fill(0n);
   for(let i of good)for(let j of good)if(i!==j){
    let b=0n;for(let h=-r;h<=r;h++)b|=rot(DD[i*n+j],mod(h));
    A[i*n+j]=FULL^b;
   }
   function root(i){let C=Array(n).fill(0n);for(let j of good)if(j>i)C[j]=A[i*n+j];return C}
   // The rooted support bound, using a global incumbent.
   for(let i of good){
    let C=root(i),gs=good.filter(j=>C[j]);
    if(gs.length+1<=U[r])continue;
    stats.roots++;
    let [adj,cand]=graph(gs,C,A,stats);
    function maximize(P,s){
     stats.nodes++;
     if(s+pop(P)<=U[r])return;
     if(!P){U[r]=s;return}
     while(P){
      if(s+pop(P)<=U[r])return;
      let b=P&-P;P^=b;let i=31-Math.clz32(b);
      maximize(P&adj[i],s+1);
     }
    }
    maximize(cand,1);
   }
   if(!(r in threshold))continue;
   let out=exact[r],goal=threshold[r];out.settings++;
   if(good.length<goal)continue;
   function search(C,s){
    out.nodes++;
    let need=goal-s;if(need<=0)return true;
    let gs=good.filter(i=>C[i]);
    if(gs.length<need)return false;
    if(need===1)return true;
    let [adj,cand]=graph(gs,C,A,out);
    function has(P,n){
     out.cliques++;
     if(!n)return true;
     while(pop(P)>=n){
      let b=P&-P;P^=b;let i=31-Math.clz32(b);
      if(has(P&adj[i],n-1))return true;
     }
     return false;
    }
    if(!has(cand,need))return false;
    let i=gs.reduce((i,j)=>vals(C[j]).length<vals(C[i]).length?j:i);
    for(let z of vals(C[i])){
     let B=C.slice();B[i]=0n;
     for(let j of gs)if(i!==j)B[j]&=rot(A[i*n+j],z);
     if(search(B,s+1))return true;
    }
    let B=C.slice();B[i]=0n;return search(B,s);
   }
   for(let i of good){
    let C=root(i);
    if(C.filter(Boolean).length+1<goal)continue;
    out.roots++;
    if(search(C,1)){out.solutions++;break}
   }
  }
 }
}
assert(JSON.stringify(R.map(r=>U[r]))===JSON.stringify([23,13,7,5,4,3,3,2]),'root bound');
for(let r of [2,3])assert(exact[r].settings===1860 && exact[r].solutions===0,'exact threshold');
U[2]=20;U[3]=12;
let caps=k=>Math.min(k,U[Math.ceil(61/k)-1]);
let alloc=[];
function rec(k,rem,a){
 if(!rem){if(a.length>1)alloc.push([a,a.reduce((s,x)=>s+caps(x),0)]);return}
 for(let j=k;j<=rem;j++)rec(j,rem-j,[...a,j]);
}
rec(6,32,[]);
let maxima=[2,3,4,5].map(n=>{
 let b=alloc.filter(x=>x[0].length===n);
 return [b.length,Math.max(...b.map(x=>x[1]))]
});
assert(JSON.stringify(maxima)===JSON.stringify([[11,25],[24,19],[15,14],[2,12]]),'allocations');
console.log({U,stats,exact,maxima});

```

The consolidated program's order of support tests may differ from the two separate executed searches; the capacities and threshold conclusions are invariant. For a positive row in section 2, evaluate f_j(x)=floor(k*((m*x-s_j) mod 61)/61) for all original patterns whose two groups are in that row, projecting a+t*b (or b for t=61). Assert different colors at x and x+projected displacement for x=0,...,60. This is the exact witness verifier used.

## 4. Next scientific step

Do not repeat common-shape cyclic interval searches, even with distinct palettes. Prioritize genuinely group-dependent long-interval positions, independent color orderings, more general noninterval color classes, or a redesigned R904 section. R909's six-color triple is exactly of the independent-shape type excluded from the theorem's hypotheses. The strongest full fixed-W code bound remains 17..18 bits; the new obstruction concerns a specific architecture, not the global chromatic optimum. The native typed Port/BRC observer, path provenance, TRIADIC_CLOSURE_E and physical time remain open. No formal Result or independent review.
