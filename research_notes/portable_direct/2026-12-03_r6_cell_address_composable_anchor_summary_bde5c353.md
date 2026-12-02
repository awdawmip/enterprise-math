# Composable exact anchor-fiber summary for registered three-region addresses

2026-12-03 / EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322 / informed independent PORTABLE author proof and finite exact representation check / NOT_REVIEWED / NOT_ADMITTED.

Mother OBJ-CELL-NONNEGATIVE-COORDINATE-MIGRATION-20260916. One nominal slot: reserve 62560d6e8d531038d20b720b702f7612487f5a56, start 31aa34daca11a02ce2f987f420bbe30a49778c5b, immutable full ledger readbacks both matched. Own recovery r6-bde5c353-recovery-read: original session_start succeeded, no runs or uploads or unresolved writes. Owner query r6-bde5c353-owner-read SUCCEEDED after start; fixed inventory INV-40fc0acfcb5f06456bf0c5a8f754d711 as of 2026-12-02T21:48:47.414404Z, 552 tasks, LEASED filter empty. No formal task, claim, result or review changed. Current budget map source and scientific pins kept separate.

## Exact inputs and scope

Consume the prior whole-trace exact cover, one-bit relative-sequence fiber and primitive alphabet proof, da322adb7a2bf4892441a1000c69bef77b9eac65:research_notes/portable_direct/CELL_ADDRESS_ONHOUR_WHOLE_TRACE_FIBER_AND_PRIMITIVE_ALPHABET_20261202_f71b86b2.md (blob 3808118e860cbe2d12438f7442a6a169cd72fdd7), and prior displacement fiber bbf15f08231e7eb7012dcba08b014f0bac779870:research_artifacts/COORD_RESEARCH_BRIDGE_AUDIT_20260916/2026-12-02_r6_address_delta_fiber.md (blob a0cda73fd078b08765a981333a1841895b4ca434). Their mathematical results are reused, not declared independently admitted. Frozen source read at d2984d1a0c5c8221ee103084dd3da68dd039dfaa:
- coordinate_address_contract.json (186895a2545b9c5f31de6dc0944aef157f4b35d1)
- COORDINATE_ADDRESS_CONVENTION.zh-CN.md (86d24a2d0f7f13da3455fe30c4e03a219031f408)
- EnterpriseMath/CellAddress/ThreeRegionSlice.lean (7c1d49677c9714ced0d69286b43c7ec2d7fcc059), existing decode/step inverses and transport, not a fresh Lean build.
- src/enterprise_math/cell_address.py (fc77f374ed8b7948dac2d5a0bfcad87ee828e97b)
- src/enterprise_math/_cell_slice_codec.py (2aa70d8f8509dc31d73f6891b97f9fdf7377df2a).

Current P000 and ACTIVE worldview retained. This is the registered restricted two-generator address representation, not a native plane or full X6 codec. Only the three prefix fields participate and the other three are zero by this particular codec. Mathematical integers below are symbolic wire-representation operations and checks, not native BRC dynamics or physical reference calculations.

## 1. Exact block summary (new theorem)

Let W=(delta_1,...,delta_H) be any finite word of signed wire differences in Z^3, H>=0. Write S_0=0, S_i=sum_{k<=i} delta_k, s=S_H, m_j=min_{0<=i<=H} S_ij. Let [3]={1,2,3}. Legal addresses u have precisely one zero and two strictly positive entries. The frozen decoder is D(u)=T u+o_r with T(x,y,z)=(x-z,y-z), o_1=(1,0), o_2=(1,1), o_3=(0,0), r the zero field. Primitive means each consecutive decoded displacement is one of (+/-1,0),(0,+/-1) in this codec; inherited step_encode ensures equivalence with its registered operation table.

For a nonempty J subset [3], define the anchor class
A_m(J)={u: u_j=-m_j for j in J; u_j>=1-m_j otherwise}.
Define F(W) as the family of J for which ALL u in A_m(J) yield a legal full address trace u+S_i. Define P(W) similarly with the additional primitive condition. An empty mask is never feasible. These are well-defined uniformly on each class, not just for representative anchors. Indeed a legal trace requires u_j>=-m_j; its j-th field is zero exactly when j is tight (belongs to J) and S_ij=m_j. Thus legality depends only on J, and the offset sequence o_{r_i} also depends only on J. Every decoded displacement is T delta_i+o_{r_i}-o_{r_{i-1}}. All free slacks cancel in this expression. Consequently the exact sets of legal starting anchors for general and primitive traces, respectively, are the disjoint unions of A_m(J) for J in F and P. This recovers absolute-anchor CONSTRAINTS, not the actual unknown anchor. It includes H=0 with m=s=0 and F=P={{1},{2},{3}}.

The new summary is M(W)=(s,m,F,P). Each family is a bitset of seven nonempty subsets. This is six signed integers and fourteen logical bits (or just seven if only one of the two families is wanted); no claim of constant bits for unbounded integer inputs.

## 2. Exact associative concatenation

For arbitrary blocks A,B, write their summaries as (s_A,m_A,F_A,P_A) and (s_B,m_B,F_B,P_B). Define
s=s_A+s_B,
m_j=min(m_Aj,s_Aj+m_Bj),
L={j:m_Aj=m_j},
R={j:s_Aj+m_Bj=m_j}.
For either family X=F or X=P, the exact concatenated family is
X(AB)={J nonempty: (J intersect L) in X_A AND (J intersect R) in X_B}.
Empty intersections are rejected.

Proof. For u in A_m(J), consider the left block starting at u. Its tight coordinates relative to its own minimum m_A are exactly J intersect L: if u_j=-m_j and m_Aj=m_j then equality; in all other cases u_j+m_Aj>=1. For the right block the start is u+s_A; the same argument using s_A+m_B gives tight mask J intersect R. Both local anchors automatically satisfy the corresponding nonnegative bounds. Legality of the full trace is equivalent to legality of both blocks, including their common boundary. Primitive legality is likewise the conjunction of the two local properties; every edge is in one of the blocks. Hence the two family identities hold with necessity and sufficiency. This proof allows tied minima: both L and R contain the tied coordinate. It also allows empty blocks and infeasible blocks, the latter remaining infeasible in every concatenation. Since this operation computes the actual summary of AB, it is associative on the image of finite words; the summary of the empty word is its identity there. No associativity on arbitrary malformed tuples is claimed.

Each one-step leaf can be constructed by examining seven masks using representative free slacks=1 and two points; then the rule above uses fixed-dimensional integer addition/min/comparison and seven bit tests per family. Streaming uses O(H) such operations and O(1) integer registers; ordered block aggregation can use a balanced tree of depth O(log(H+1)). If each component magnitude <=B with B>=1, s,m have magnitude <=HB, so summary size O(log(HB+1)) bits for fixed dimension and elementary addition/comparison cost O(log(HB+1)). Streaming bit-operation upper bound O(H log(HB+1)), excluding reading encodings and output enumeration; this is not native BRC speed or measured runtime.

For any specified anchor u, test u_j>=-m_j and extract J={j:u_j=-m_j}; then family membership decides the full block. For endpoint-only relative displacement without supplied anchor, let I_0={j:m_j=0}, I_H={j:m_j=s_j}. For each feasible J, r_0 and r_H are unique elements of J intersect I_0 and J intersect I_H; the exact endpoint fiber is the deduplicated set of T s+o_{r_H}-o_{r_0}. For primitive endpoints use P instead of F. This follows by evaluating the same zero-field condition at the endpoints. The summary can therefore be composed and used to answer future anchor compatibility and endpoint queries without rereading the internal block words.

## 3. Memory lower bound and sharp observer boundary

Any exact summary sufficient to decide primitive-trace legality for every supplied anchor needs at least ceil(log2(H+1)) bits in the worst case for fixed H. For k=0,...,H take W_k consisting of k copies of (-1,0,0) followed by H-k copies of (1,0,0). For anchors u=(a,b,0), a,b>=1, this trace is legal and primitive iff a>=k+1. If a<=k an intermediate point has two zeros, hence is illegal; if a>k it stays in C and all decoded edges are primitive. The H+1 anchor predicates are pairwise distinct (choose a=k+1 to distinguish k from any larger k), so a summary with fewer possible states cannot answer all queries. Thus the logarithmic memory order for unit wire increments is optimal for this observer (not a sharp constant). With arbitrary steps bounded by B, a fixed-length general trace of H negative-or-zero first-coordinate steps can realize every minimum from 0 to -HB; the same anchor test gives at least ceil(log2(HB+1)) bits for exact general legality. The O(log(HB+1)) upper order is therefore optimal for fixed dimension and this observer.

The summary must NOT replace ordered edges, word or branch history. Concrete counterexample:
W1=((1,0,0),(-1,0,0),(0,1,0),(0,-1,0));
W2=((0,1,0),(0,-1,0),(1,0,0),(-1,0,0)).
Both have s=m=(0,0,0), F=P={{3}} and are legal primitive loops at u=(1,1,0). Proof of family equality: time 0 has all coordinates at minimum, so feasible J must be singleton; coordinates 1 and 2 each have a positive prefix, whereas coordinate 3 is always zero. Their ordered primitive labels and visited cells differ. A word-order-sensitive observer (e.g. first label) distinguishes them. Thus even an exact anchor and endpoint cache cannot replace the full ordered BRC carrier or preserve arbitrary position-/history-dependent weights. The predecessor's one-bit theorem applies when the full wire sequence is retained; the present quotient is narrower and does not reconstruct it.

## 4. Actual static consumer check

The frozen public Python wrapper FinalCellAddress is not a Sequence and checks codec, version, frame, and decoding; cell_squared_distance and cell_step_distance explicitly decode BOTH complete endpoint addresses; step_cell calls the exact local table in _cell_slice_codec.py. The latter checks legality at both ends and does not silently treat raw wire deltas as native displacements. These named functions do not implement a trace/cache summary; no bug was found in their inspected scope. The new theorem specifies a possible typed cache for legality and endpoint fibers only, not an implemented migration. Do not remove existing endpoint-based distance API or assert all callers are correct. No full caller audit or fresh Lean/runtime build was performed.

## 5. Executed finite verification

The following exact-small-integer JavaScript checker was executed twice with identical result. It enumerates all words of lengths 0..3 over {-1,0,1}^3, compares direct scan with every split using left and right block accumulation, checks a second representative free slack in each of seven anchor classes, and verifies the order-loss witness. Ordinary Number is exact on these small integral values; this is a symbolic address-codec test, not a native BRC numerical experiment.
Result: {"words":20440,"splits":80974,"anch":143080,"hist":[{"n":0,"legalCount":1,"primitiveCount":1},{"n":1,"legalCount":25,"primitiveCount":16},{"n":2,"legalCount":439,"primitiveCount":96},{"n":3,"legalCount":5485,"primitiveCount":496}],"identity":{"s":[0,0,0],"m":[0,0,0],"F":22,"P":22},"witness":{"s":[0,0,0],"m":[0,0,0],"F":16,"P":16}}.
```js
const O=[[1,0],[1,1],[0,0]], zero=[0,0,0], add=(a,b)=>a.map((x,j)=>x+b[j]), sub=(a,b)=>a.map((x,j)=>x-b[j]), eq=(a,b)=>a.every((x,i)=>x===b[i]), has=(J,j)=>(J>>j)&1, bit=J=>1<<J;
const legal=u=>u.every(x=>x>=0)&&u.filter(x=>x===0).length===1;
const D=u=>{let o=O[u.indexOf(0)];return [u[0]-u[2]+o[0],u[1]-u[2]+o[1]]};
const unit=d=>Math.abs(d[0])+Math.abs(d[1])===1;
function direct(w){let S=[zero];for(let d of w)S.push(add(S.at(-1),d));let s=S.at(-1),m=zero.map((_,j)=>Math.min(...S.map(x=>x[j]))),F=0,P=0;for(let J=1;J<8;J++){let u=m.map((x,j)=>-x+(has(J,j)?0:1)),v=S.map(x=>add(u,x));if(!v.every(legal))continue;F|=bit(J);if(v.slice(1).every((x,i)=>unit(sub(D(x),D(v[i])))))P|=bit(J)}return {s,m,F,P}}
function compose(A,B){let s=add(A.s,B.s),m=A.m.map((x,j)=>Math.min(x,A.s[j]+B.m[j])),L=0,R=0,F=0,P=0;for(let j=0;j<3;j++){if(A.m[j]===m[j])L|=1<<j;if(A.s[j]+B.m[j]===m[j])R|=1<<j}for(let J=1;J<8;J++){let a=bit(J&L),b=bit(J&R);if((A.F&a)&&(B.F&b))F|=bit(J);if((A.P&a)&&(B.P&b))P|=bit(J)}return {s,m,F,P}}
const same=(a,b)=>eq(a.s,b.s)&&eq(a.m,b.m)&&a.F===b.F&&a.P===b.P;
const steps=[];for(let x=-1;x<=1;x++)for(let y=-1;y<=1;y++)for(let z=-1;z<=1;z++)steps.push([x,y,z]);
const leaves=steps.map(d=>direct([d])),identity=direct([]);let words=0,splits=0,anch=0,hist=[];
for(let n=0;n<=3;n++){let legalCount=0,primitiveCount=0;function rec(ids){if(ids.length<n){for(let i=0;i<27;i++)rec([...ids,i]);return}let w=ids.map(i=>steps[i]),d=direct(w);words++;legalCount+=!!d.F;primitiveCount+=!!d.P;let left=[identity],right=Array(n+1);right[n]=identity;for(let i=0;i<n;i++)left.push(compose(left.at(-1),leaves[ids[i]]));for(let i=n-1;i>=0;i--)right[i]=compose(leaves[ids[i]],right[i+1]);for(let i=0;i<=n;i++){if(!same(d,compose(left[i],right[i])))throw Error("split "+ids+" "+i);splits++}for(let J=1;J<8;J++){let u=d.m.map((x,j)=>-x+(has(J,j)?0:2+j)),v=[u];for(let z of w)v.push(add(v.at(-1),z));let f=v.every(legal),p=f&&v.slice(1).every((x,i)=>unit(sub(D(x),D(v[i]))));if(f!==!!(d.F&bit(J))||p!==!!(d.P&bit(J)))throw Error("anchor "+ids+" "+J);anch++}}rec([]);hist.push({n,legalCount,primitiveCount})}
let w1=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0]],w2=[[0,1,0],[0,-1,0],[1,0,0],[-1,0,0]];
if(!same(direct(w1),direct(w2)))throw Error("witness");
return {words,splits,anch,hist,identity,witness:direct(w1)};
```

## 6. Continuation

Completed: exact composable anchor compatibility/primitive and endpoint-fiber summary; optimal asymptotic storage order for the specified anchor observer; explicit counterexample to path-order sufficiency; static check of the named public codec consumers. The proof is author-derived, not an independent review of the author's earlier work. Keep the predecessor's full-wire one-bit result and ordered primitive label recovery without redoing them. Remaining: locate one actual downstream cache/trace consumer with a frozen path, identify whether its contract is only anchor/endpoint compatibility or also ordered/weighted branch observers, and use this theorem to prove the allowed replacement or construct an actual counterexample. Full X6 codec, universal migration, native BRC execution and independent review remain open. Do not promote this quotient to a new codec or native scientific truth. Mother OPEN.
