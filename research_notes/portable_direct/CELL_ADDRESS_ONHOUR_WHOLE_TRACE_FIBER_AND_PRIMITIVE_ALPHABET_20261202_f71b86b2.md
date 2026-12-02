# Whole-trace address residual and primitive direction alphabet
2026-12-02. Mother OBJ-CELL-NONNEGATIVE-COORDINATE-MIGRATION-20260916. Author EM-ENTERPRISE-9C9163, own session MCP-de3e5bafb24f43f4a5e6285e7601676a, own recovery #7140 (SUCCEEDED, no own pending mutations, runs, unopened claims or uploads; metadata only). Independent PORTABLE, AUTHOR_PROOF / NOT_REVIEWED / NOT_ADMITTED. No formal Task/CLAIM/Result or new codec registration. Reserve a973bfdc38376482360004309dcdef1f6d6d2fff; start 0d26491a374f17648e999103d9d118d59a02f682; both full ledger readbacks matched; platform run f71b86b2-840c-8328-87bf-e06cf246d0ee, worker 6adb18415ee4819092680958855e79c9. One nominal slot. Lower restricted X6 foundation account deferred unchanged. Stable lane chatgpt-research-onhour-enterprise-math-20260923.

## Sources and scope
Consume EM-DIRECT-780BBE's existing displacement fiber proof, bbf15f08231e7eb7012dcba08b014f0bac779870:research_artifacts/COORD_RESEARCH_BRIDGE_AUDIT_20260916/2026-12-02_r6_address_delta_fiber.md (blob a0cda73fd078b08765a981333a1841895b4ca434).
Frozen definitions actually read at d2984d1a0c5c8221ee103084dd3da68dd039dfaa:
- coordinate_address_contract.json (186895a2545b9c5f31de6dc0944aef157f4b35d1);
- COORDINATE_ADDRESS_CONVENTION.zh-CN.md (86d24a2d0f7f13da3455fe30c4e03a219031f408);
- EnterpriseMath/CellAddress/ThreeRegionSlice.lean (7c1d49677c9714ced0d69286b43c7ec2d7fcc059), definitions digits, decode, step, nativeStep, existing decode_step and trace/word/BRC transport proof. Existing proofs consumed, not fresh Lean build.
The predecessor's historical taskbook locator research_tasks/RS-COORD-RESEARCH-BRIDGE-AUDIT-20260916.md at that pin returned 404; this independent result uses only the verified public-in-project codec and prior informed note, not missing taskbook semantics or protected task rights.
P000 remains fixed: restricted two-generator coordinate representation, not native 2D plane or full X6. Last three zero fields are only those declared by this registered codec. Ordinary integer equations below concern representation and symbolic verification, not native BRC experiment or physical reference calculation.

## 1. Entire time series: exact cover theorem
Legal prefix u=(u1,u2,u3) in N^3 has precisely one zero; all other entries positive. Regions A,B,C are indexed by the zero field. Decoder D(u)=T u+o_r, T(x,y,z)=(x-z,y-z), offsets o_A=(1,0), o_B=(1,1), o_C=(0,0). Their six nonzero ordered differences are pairwise distinct.

Given arbitrary finite wire differences delta_1,...,delta_H in Z^3 (H>=0), set S_0=0, S_i=sum_{j<=i} delta_j. A legal address trace with these differences is necessarily u+S_i. For each coordinate j let m_j=min_i S_ij and M_j={i:S_ij=m_j}. Each M_j is nonempty. Legal u requires u_j>=-m_j; its zero-time set is exactly M_j if u_j=-m_j and empty otherwise. Hence define J={j:u_j=-m_j}. A legal trace exists iff the sets (M_j)_{j in J} form an exact partition of {0,...,H}. For each such J all starts are exactly u_j=-m_j for j in J and u_j=-m_j+b_j with arbitrary integer b_j>=1 for j outside J. This is both necessary and sufficient since the partition condition enforces exactly one zero at every time and all other coordinates strictly positive. The region r_i is the unique j in J with i in M_j.
Consequently the entire decoded increment sequence is
d_i=T delta_i+o_(r_i)-o_(r_(i-1)).
For each exact cover compute these increments, deduplicate full sequences; the result is precisely the fiber, no independent per-edge choices. A constructive test examines at most seven nonempty J, each by scanning H+1 times. Minima and cover checks need O(H) ordinary integer operations (coordinate count fixed), not a claim of bit-complexity independent of integer lengths or a native execution cost.

## 2. Uniform sharp one-bit theorem for entire relative trace
The number of DISTINCT decoded increment sequences is at most two, independently of H.
Proof: a triple exact cover implies every M_j is disjoint from the others and nonempty, hence no proper cover exists. Otherwise covers are singleton or pair. All singleton covers induce constant region sequences and identical zero offset differences, irrespective of their labels. If a singleton exists, its M_j is the full universe; at most one pair cover (of the other two) can coexist. If there are no singleton covers, there are at most two pair covers: three complementary pairs would imply two equal nonempty sets that are complements of one another, impossible. Thus at most two distinct sequences. Different nonconstant region sequences cannot have identical offset-difference traces: any nonzero difference identifies the ordered pair of regions uniquely; all earlier/later zero steps hold the same region until the next nonzero step, giving the entire region word. Nonconstant and constant sequences also differ. This proves exact decoding and the bound. An empty fiber signals inconsistency.
Sharpness for each H>=1: start either C(1,2,0) or A(0,1,1), and alternate delta=(1,-1,0) and -delta; addresses alternate respectively C(2,1,0) and B(1,0,1) and back. Decoded increments alternate (1,-1),(-1,1) or (1,0),(-1,0). Both realize the same complete observed wire series. Thus one binary residual indexing the two lexicographically ordered distinct decoded sequences is necessary and sufficient in the worst case, ZERO bits in singleton fibers. This is for the ENTIRE relative displacement series, not independent bit per edge, not absolute start or full endpoints. Region histories with constant offset need not be distinguishable; weights depending on absolute position and other BRC branch/provenance information still require their own retained data.

## 3. Primitive label uniqueness with zero extra bits
Further restrict each step to the four registered labels e1p,e1m,e2p,e2m in the fixed two-generator representation. Convert the existing Lean step table (constructor arguments are active displayed counts minus one) into wire increment alphabets. The exact complete sets, grouped by label, are:
e1p: (0,-1,-1), (1,-1,-1), (1,-1,0), (1,0,0).
e1m: (-1,0,0), (-1,1,0), (-1,1,1), (0,1,1).
e2p: (-1,0,-1), (-1,1,-1), (0,1,-1), (0,1,0).
e2m: (0,-1,0), (0,-1,1), (1,-1,1), (1,0,1).
Derivation: for e1p, A boundary b=1 gives AB increment (1,-1,0), A with b>=2,c=1 gives AC (1,-1,-1), interior A gives (0,-1,-1), B/C increments (1,0,0). The inverse label e1m has negatives, by existing step_reverse. For e2p, B with c=1 gives BC (0,1,-1), B with c>=2,a=1 gives BA (-1,1,-1), interior B gives (-1,0,-1); A/C increment (0,1,0). The inverse e2m has negatives. Every row occurs for legal starts. All 16 are distinct; hence every legal wire increment of a registered primitive trace determines its actual primitive label uniquely. For any length, the ordered primitive word is recovered with zero additional direction bits. Actual realization is decided by the exact cover theorem plus checking decoded increments against this label alphabet (or simply checking one of the at most two decoded sequences is the unit word). Local alphabet membership is necessary, not sufficient: repeating (1,-1,0) twice cannot be realized primitively, since first must cross A->B and the next would have to cross A->B again. This distinguishes global compatibility from local recognizability.
No assertion is made that labels alone recover the full BRC trace/weights or full X6 native path; existing full-endpoint transport results are unchanged.

## 4. Executed finite integer verification
JS Number exact within these small bounds. 129^2 starts in decoded [-64,64]^2, four registered unit moves = 66,564 pairs; derived all 16 alphabets, no collision. Enumerated every H-step wire series with delta_j in {-1,0,1}^3 for H=1,2,3,4; for each of seven masks construct representative start with b_j=1 for unused coordinates, check exact legal rows and decode; record fiber cardinality and primitive-filtered fiber. Number of distinct sequences with 0/1/2 decoded possibilities respectively:
H=1: 2 / 13 / 12, primitive-realizable 16;
H=2: 290 / 367 / 72, primitive-realizable 96;
H=3: 14198 / 5089 / 396, primitive-realizable 496;
H=4: 470636 / 58507 / 2298, primitive-realizable 2362.
Total 551880 sequences, no fiber over 2, no primitive fiber over 1. Maximum number of legal region covers 3 in each length (distinct relative increments may merge). This is verification of finite cases; the universal results are proved above. Reproduction code below (the formula for encode follows the existing Lean region cases):
```js
const O=[[1,0],[1,1],[0,0]];
const D=u=>{const r=u.indexOf(0);return [u[0]-u[2]+O[r][0],u[1]-u[2]+O[r][1]]};
const E=([m,n])=>m<=0&&m<=n?[0,n-m+1,1-m]:n<=0&&n+1<=m?[m-n,0,1-n]:[m,n,0];
const dirs=[[1,0],[-1,0],[0,1],[0,-1]];
const alph=dirs.map(()=>new Set());let checked=0;
for(let m=-64;m<=64;m++)for(let n=-64;n<=64;n++){let u=E([m,n]);for(let d=0;d<4;d++){let v=E([m+dirs[d][0],n+dirs[d][1]]);let del=v.map((v,j)=>v-u[j]);alph[d].add(del.join(","));checked++}}
const all=new Map();for(let d=0;d<4;d++)for(const x of alph[d]){if(all.has(x))throw Error("direction collision");all.set(x,d)}
const steps=[];for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)for(let k=-1;k<=1;k++)steps.push([i,j,k]);
function verify(seq){const S=[[0,0,0]];for(const d of seq)S.push(S.at(-1).map((v,j)=>v+d[j]));const minima=[0,1,2].map(j=>Math.min(...S.map(s=>s[j])));
 const valid=new Set(),labels=new Set();let covers=0;
 for(let mask=1;mask<8;mask++){
 let u=minima.map((m,j)=>-m+((mask>>j)&1?0:1));let rows=S.map(s=>s.map((v,j)=>v+u[j]));if(rows.some(v=>v.filter(x=>x===0).length!==1||v.some(x=>x<0)))continue;
 covers++;let ds=rows.map(D);let rel=ds.slice(1).map((v,k)=>[v[0]-ds[k][0],v[1]-ds[k][1]]);valid.add(JSON.stringify(rel));
 if(rel.every(v=>dirs.some(d=>d[0]===v[0]&&d[1]===v[1])))labels.add(JSON.stringify(rel));
 }
 if(valid.size>2||labels.size>1)throw Error(JSON.stringify({seq,covers,valid:[...valid],labels:[...labels]}));
 return [valid.size,labels.size,covers]
}
let result=[];for(let len=1;len<=4;len++){let hist=[0,0,0],primitive=0,maxCovers=0;function rec(seq){if(seq.length===len){let [v,p,c]=verify(seq);hist[v]++;primitive+=p;maxCovers=Math.max(maxCovers,c);return}for(const d of steps)rec([...seq,d])}rec([]);result.push({len,hist,primitive,maxCovers})}
console.log({checked,alphabet:alph.map(s=>[...s].sort()),alphabetSize:all.size,result})
```

## 5. Continuation package
Mother OPEN. Completed: independent exact cover characterization, sharp entire-relative-trace binary residual, primitive alphabet injectivity and finite verification. Do not redo predecessor single-edge fibers or inherited Lean inverses/transport; do not rerun this proof merely because Activity or taskbook locator needs repair. Unfinished: actual calling-code/cache audit: distinguish full wire time series, endpoint-only difference, primitive-labeled versus nonprimitive, and absolute-position-dependent weights. Next precise action when allocated: inspect one source-pinned actual trace/cache consumer; determine if it stores complete increment history and preserves absolute anchor/provenance where observers require it. If source locator absent, recover its actual canonical publication, not invented path. No full X6 codec registered; no native benchmark or independent mathematical review executed. Research activity association separately required; prior X6-K6 onhour 10999c0e association remains pending if not yet recovered. No new protected mutation, original recovery #7140. This file is a scoped independent scientific frontier, not formal Task completion.