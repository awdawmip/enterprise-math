# R912 — Exact three-group position/length capacity for independent balanced interval palettes

2026-11-30. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.

## Scope and provenance

Continue the durable frontier R910@fdad63698494b08365eeca55a0145d8604c02562, R909@6c00c956103f66d0b058252905bc3a9c5140773b, R907@f585190abc79ff30fab8427bff634c794f2ac7f7, R904@737a186195725cb0a0a896121f13cafd6504ca9e, R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02. Frozen scientific input a72226e2430ffa4786321ac86e7f0c599d5f0389: P000 V5 and signed X6 torsor, centered slice, joint observer. Global canonical entry pair read and verified at immutable 96e8bec105bd342e234ee9aa535838d13cb7b34a, ACTIVE worldview and current research policy, project continuation and docs/PORTABLE_RESEARCH_PROTOCOL.md read. No rebase of science.

Researcher EM-DIRECT-82A007 / TASK_RESEARCH, RA-708BCC309CE076D8BB599B91; own recovery r3-20261130-r912-own-recovery confirms original registration SUCCEEDED, no own runs, execution_authorized=false. Original R911 owner query now SUCCEEDED, no RUNNING tasks as of 2026-11-30T08:27:32.290180Z. Fresh r3-20261130-r912-running-read last observed RUNNING/NATIVE_RUNNER. Independent portable mathematical work, no shared Task/CLAIM/Result mutation.

R911 was reported in the conversation but its original proof/code was not saved; search for R911 commits gave none, and current RA ended at R910. Do not promote R911's more general arbitrary-length interval claim or assume its reported computational ledger independently verified. Historical reported frontier: upper capacities for k=6..15 were 3,3,4,5,5,7,9,11,13,15; claimed three or more palettes excluded, claimed unique six-color triple {12,14,20}; raw R911 evidence remains unrecovered. R912 independently establishes a sharper result for the specifically balanced family below.

## 1. Theorem (balanced interval palettes)

Use R904's fixed 26 groups and section, Q with 12,670 oriented translation patterns (i,j,a,b), all 650 zero-displacement intergroup edges. The small observer must be a proper 32-coloring of Q to complete the 5+6+6 bit code. A split balanced interval palette has a common nonzero phase direction and multiplier within each part J, a disjoint k-color palette, and for every group j in J a separate cyclic partition of F_61 into exactly k nonempty intervals, each of length q=floor(61/k) or q+1. Thus exactly r=61-k*q of the colors in each group are long. All permutations of colors, choices of long colors and starts are allowed independently per group. Distinct palettes may use equal or different directions. Nonzero phase choices are lambda=m*(u+t*v), t=0..60, or m*v for t=61; m=1..30 exhausts multipliers up to sign by reflecting every interval. R906's zero-displacement edges require coincident projective directions for groups using the same entire palette. R907 gives k>=6; the zero-displacement clique gives |J|<=k.

For every (t,m,k), let D_ij be the exact set of forbidden signed phase differences after projection and multiplication. A loop in D_ii forbids group i. Otherwise let A_i be the smallest positive forbidden difference (61 if empty); every monochromatic interval has length <=A_i. The differences in D_ii are symmetric. Let B_ij be the largest circular gap between consecutive forbidden residues in D_ij, taking 122 if empty. Two nonempty intervals of lengths a,b with same color require a+b<=B_ij, since their signed difference interval of length a+b-1 avoids D_ij. Since r>0 in the stated range, a group pair needs B_ij>=2q+1; equality forbids the two groups from sharing a long color, and if 2r>k it precludes the pair. Let H be the graph of these tight pairs. Every color is long on an independent set of H[J], so r*|J|<=k*alpha(H[J]); every clique of H[J] has size <=floor(k/r).

New exact position test for a triple i<j<l: for length flags a,b in {0,1}, define
    E_ij(a,b) = F_61 minus (D_ij + [-(q+b-1),q+a-1]).
For intervals starting at s_i,s_j, this set contains precisely the allowed s_j-s_i. A length flag vector (a,b,c) is realizable for one color in the three groups exactly if there are x in E_ij(a,b), y in E_il(a,c) with y-x in E_jl(b,c). This is a finite cyclic-bitset test, including arbitrary relative starts. The allowed masks are downward closed by shortening at the same start.

Relax the partition requirement: allow each color to select its own independently realizable triple flag pattern, without requiring the intervals of different colors to tile their groups. Every actual coloring induces k such patterns with each coordinate long exactly r times. The relaxation itself has an exact elementary criterion. If 111 is realizable, it is feasible. Otherwise all three singleton flags must be realizable. Let e count the realizable two-long flags 011,101,110. The largest number of two-long flags one can use subject to r appearances in each coordinate is S=0 (e=0), r (e=1 or 2), or floor(3r/2) (e=3). For e=2 the edges share a vertex; for e=3 the sum bound follows from total incidences and is attained by balanced pair multiplicities (r even: r/2 each; r odd: (r+1)/2,(r-1)/2,(r-1)/2). Complete remaining appearances with singleton flags and pad with 000, which is realizable by downward closure. Thus the relaxation is feasible iff 3r-S<=k when 111 is absent. This proves the triple test without a solver or floating point.

All conditions are necessary and hereditary on group subsets. Enumerate subsets of the pair-compatible graph, rejecting any violating a tight-pair independence/clique condition or triple position test. For each parameter setting use complete increasing-index include/exclude search with incumbent cardinality pruning and stop only at the universal upper bound min(k,26). This yields global certified upper capacities U(k) (not actual colorings):

| k |6|7|8|9|10|11|12|13|14|15|16|17|18|19|20|21|22|23|24|25|26|27|28|29|30|31|32|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|U|3|3|3|4|4|5|5|6|7|7|9|10|12|13|13|18|18|22|22|24|24|26|26|26|26|26|26|

Compare first weaker length-only/tight-pair run: U(6..32)=[3,3,4,5,5,6,7,10,13,13,16,17,18,19,20,21,22,23,24,25,26,26,26,26,26,26,26]. In particular U(16) drops from 16 to 9, U(20) from 20 to 13. All 1860 settings inspected (settings may skip an already saturated universal upper bound).

Enumerate all sorted integer allocations with each k>=6, total <=32 (not merely full-budget allocations: padding could change balanced lengths), and require sum U(k)>=26. For two palettes only four allocations survive: (6,25),(6,26),(7,25),(9,23), with capacity sums 27,27,27,26 respectively. For three, four and five palettes, maxima are 19,16,15 groups respectively; hence all such allocations are impossible. For a single palette this test does not decide 32-colorability. Six or more palettes exceed the budget.

For k=6 separately enumerate *every* pair-compatible triple for each setting, independent of global incumbent. Three candidates occur. Only (t,m,i,j,l)=(61,12,12,14,20) passes the triple position test. The reflection m=49 of 12 matches R909's constructive six-color witness. Consequently the balanced six-color triple is unique as a group set; the positive six-color coloring itself remains R909's exact witness. No claim of uniqueness of color permutation/start.

## 2. Calculation evidence

Exact JS regeneration of R902's G3/G4 mask rule and R904 section/groups: 26,751,368 oriented nonzero even L1 differences through 28; eligible G3/G4 17,628/52; contributing witnesses 13,342/664; 12,670 distinct patterns including R904's 650 certified G2 zero-displacement patterns; reversal checked. No new G2 enumeration. First length-only search: 78,088 nodes. Full triple search: 1,860 phase settings, 2,661,383 subset search nodes, 2,054,687 distinct cached triple checks, 4,146,968 single-color flag position checks. No cutoff; exact integer and BigInt arithmetic. Three six-color pair-compatible triples, one surviving. These counts are algorithm diagnostics, not proof of global 32-color impossibility.

## 3. Reproduction

Generate r904_quotient.json using the immutable R902/R904 listings, or their equivalent exact G3/G4 enumeration plus the already certified 650 zero patterns as used this turn. R904's stored section and groups, W and true masks unchanged. The following Node.js listing is the executed search core with input generator factored out. It is sufficient to reproduce the load-bearing capacity result from the exact quotient. Set useTriple=false for first weaker run. No external solver.

```javascript
const pat=JSON.parse(require('fs').readFileSync('r904_quotient.json','utf8')).patterns;
const p=61,n=26,mod=x=>(x%p+p)%p,F=(1n<<61n)-1n,bit=Array.from({length:61},(_,i)=>1n<<BigInt(i));
const check=(x,msg)=>{if(!x)throw Error(msg)};
const pack=(i,j,a,b)=>((i*n+j)*61+a)*61+b;
const P=new Set(pat.map(x=>pack(...x)));
check(P.size===12670&&pat.length===12670,'pattern count');
check(pat.every(([i,j,a,b])=>P.has(pack(j,i,mod(-a),mod(-b)))),'reverse');
check(pat.filter(([i,j,a,b])=>!a&&!b).length===650,'zero patterns');
const pop=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return ((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24};
const bits=x=>{let a=[];while(x){let b=x&-x;x^=b;a.push(31-Math.clz32(b))}return a};
const rot=(b,s)=>s?((b<<BigInt(s))|(b>>BigInt(61-s)))&F:b;
const vals=b=>{let a=[];for(let i=0;i<61;i++)if(b&bit[i])a.push(i);return a};
let caps=Array(33).fill(0),witness=Array(33).fill(null),nodes=0,settings=0,triples=0,tests=0,sixTriples=[],sixCandidates=0;
const useTriple=true;
for(let t=0;t<=61;t++){
 const base=Array.from({length:n*n},()=>new Set());for(let [i,j,a,b] of pat)base[i*n+j].add(t===61?b:mod(a+t*b));
 for(let m=1;m<=30;m++){
  settings++;let A=new Int16Array(n),B=new Int16Array(n*n),D=Array(n*n).fill(0n);
  for(let i=0;i<n;i++)for(let j=i;j<n;j++){let a=[...base[i*n+j]].map(x=>mod(m*x)).sort((a,b)=>a-b);if(i===j){A[i]=a.includes(0)?0:Math.min(...a,61);continue}let gap=a.length?Math.max(...a.map((x,z)=>(a[(z+1)%a.length]-x+61)%61||61)):122;B[i*n+j]=B[j*n+i]=gap;for(let x of a)D[i*n+j]|=bit[x]}
  for(let k=6;k<=32;k++){
   if(caps[k]===Math.min(k,n)&&(!useTriple||k!==6))continue;
   let q=Math.floor(61/k),r=61-k*q,good=0,adj=new Int32Array(n),bad=new Int32Array(n);
   for(let i=0;i<n;i++)if(A[i]>=q+(r>0))good|=1<<i;
   if(pop(good)<=caps[k]&&(!useTriple||k!==6))continue;
   for(let i of bits(good))for(let j of bits(good))if(j>i){let b=B[i*n+j];if(b<2*q+1||(b===2*q+1&&2*r>k))continue;adj[i]|=1<<j;adj[j]|=1<<i;if(b===2*q+1){bad[i]|=1<<j;bad[j]|=1<<i}}
   let cache=new Map(),pair=new Map();
   function allowed(i,j,a,b){let key=((i*n+j)*2+a)*2+b;if(pair.has(key))return pair.get(key);let z=0n;for(let s=-(q+b-1);s<=q+a-1;s++)z|=rot(D[i*n+j],mod(s));let h=F^z;pair.set(key,h);return h}
   function triple(i,j,l){let key=(i*n+j)*n+l;if(cache.has(key))return cache.get(key);triples++;
     function feasible(mask){tests++;let a=mask&1,b=(mask>>1)&1,c=(mask>>2)&1;let x=allowed(i,j,a,b),y=allowed(i,l,a,c),z=allowed(j,l,b,c);if(!x||!y||!z)return false;return vals(x).some(s=>Boolean(y&rot(z,s)))}
     let ok=false;
     if(feasible(7))ok=true;
     else if(feasible(1)&&feasible(2)&&feasible(4)){
       let e=+feasible(3)+ +feasible(5)+ +feasible(6);let savings=e===3?Math.floor(3*r/2):e?r:0;
       ok=3*r-savings<=k;
     }
     cache.set(key,ok);return ok
   }
   if(useTriple&&k===6){for(let i of bits(good))for(let j of bits(adj[i]))if(j>i)for(let l of bits(adj[i]&adj[j]))if(l>j){sixCandidates++;if(triple(i,j,l))sixTriples.push([t,m,i,j,l])}}
   function alpha(J,need){if(need<=0)return true;if(pop(J)<need)return false;while(pop(J)>=need){let b=J&-J;J^=b;let i=31-Math.clz32(b);if(alpha(J&~bad[i],need-1))return true}return false}
   function search(P,J,s){nodes++;if(s>caps[k]){caps[k]=s;witness[k]=[t,m,bits(J)]}if(s===Math.min(k,n))return;
     while(s+pop(P)>caps[k]&&caps[k]<Math.min(k,n)){let b=P&-P;P^=b;let i=31-Math.clz32(b);let K=J|b,z=s+1;
      if(!alpha(K,Math.ceil(z*r/k)))continue;
      let need=Math.floor(k/r);function tight(C,h){if(h===0)return true;while(pop(C)>=h){let a=C&-C;C^=a;let j=31-Math.clz32(a);if(tight(C&bad[j],h-1))return true}return false}
      if(need<=z-1&&tight(J&bad[i],need))continue;
      if(useTriple){let prev=bits(J),ok=true;for(let a=0;a<prev.length&&ok;a++)for(let b=a+1;b<prev.length;b++)if(!triple(prev[a],prev[b],i)){ok=false;break}if(!ok)continue}
      search(P&adj[i],K,z)
     }
   }
   search(good,0,0)
  }
 }
}
let alloc=[];function parts(rem,min,a){if(rem===0){if(a.length>1)alloc.push([a,a.reduce((s,k)=>s+caps[k],0)]);return}for(let k=min;k<=rem;k++)parts(rem-k,k,[...a,k])}
let byCount={};for(let budget=12;budget<=32;budget++)parts(budget,6,[]);
for(let a of alloc){let k=a[0].length;byCount[k]=Math.max(byCount[k]||0,a[1])}
let duals=alloc.filter(a=>a[0].length===2&&a[1]>=26);
if(useTriple){
 check(JSON.stringify(caps.slice(6))===JSON.stringify([3,3,3,4,4,5,5,6,7,7,9,10,12,13,13,18,18,22,22,24,24,26,26,26,26,26,26]),'capacities');
 check(sixCandidates===3&&JSON.stringify(sixTriples)===JSON.stringify([[61,12,12,14,20]]),'six triple');
 check(JSON.stringify(duals)===JSON.stringify([[[6,25],27],[[6,26],27],[[7,25],27],[[9,23],26]]),'dual allocations');
 check(byCount[3]===19&&byCount[4]===16&&byCount[5]===15,'multi allocations');
}
console.log({settings,nodes,triples,tests,caps:caps.slice(6),sixCandidates,sixTriples,byCount,duals,witness:witness.slice(6)});
```

## 4. Next

For each of the four surviving two-palette allocations, match exact complementary group subsets rather than merely adding separate maximum capacities; first use R909's unique six-color triple and test the fixed remaining 23 groups in a 25/26-color balanced palette. Then add exact four-group position/length masks or search actual independently tiled color classes. One-palette balanced 32-coloring, arbitrary unequal interval partitions, noninterval colorings, nonperiodic colorings and changed R904 sections remain open. Fixed-R895 full code cost remains 17..18 bits. Native typed Port/BRC, path provenance, TRIADIC_CLOSURE_E and physical time remain open; this is an exact auxiliary endpoint graph, not a native dynamics experiment. No formal Result or independent review.
