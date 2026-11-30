# EC49 — Conditional reference-anchor localization and recursive terminal separators

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External directed-cut legal rooted Hall observer; no native physical attribution. Predecessor (read actual bytes): 73a9d688d3bd7c92f5bdb958b43d3072fb790680:research_notes/portable_direct/EC49_REFERENCE_BLOCK_LOCAL_TORSO_FOREST_VERIFIER.md, blob 5e47cba84389f27904e7bf46aef6d1463af107fb. Inherited scientific input seed 20261128, 350 models, 1002 positions and capacity trajectories unchanged; no replay or repin. BRC16943 archive not recovered; historical physical bound 25<=M14<=27, next structure 2046 unchanged. Direct submodular derivation here is external, not a native BRC execution.

Normative reads: account main b9994353c9b4d7fa0d48146d221f9153e9679bfb, both entries matched exact immutable blobs, P000 V4 canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, ACTIVE worldview read on main; project main 6d40708e369861963b033620f7057e78406e8a96, P000 V5 and joint/residual/Heartbeat companions, portable/continuation and research method. Native status authenticated, but own lane capability not confirmed; no shared CLAIM or substitute identity. Topic request r4-20261130-0527Z-ec49as-topic SUCCEEDED, immutable publication directory absent at 6d40708e369861963b033620f7057e78406e8a96, 2026-11-30T05:27:54.337554Z. Owner request r4-20261130-0527Z-leased last observed RUNNING, NATIVE_RUNNER, original ID preserved; later receipt read rejected with BACKEND_IDENTITY_CHECK_UNAVAILABLE, operation_sent=false, so current owner inventory not confirmed. No shared mutation. Activity association and canonical integration pending.

## 1. Exact conditional anchor lemma

Let P be free terminals; h the nonnegative integer projected minimum cut of the reference H, with h(empty)=0; K=Phi-Phi(empty) the normalized projected minimum cut of rational candidate C. Both are submodular (union/intersection of minimizing extensions yields the standard inequality). Full fidelity: K(U)=h(U) for h(U)<=r and K(U)>r otherwise. Reuse the precision-independent lower cut-flow verifier from the predecessor for K>=h on low states and K>r on high states.

Consider a cell of terminal sets with all bits outside an active set fixed (arbitrary zero or one), and split the active variables into disjoint blocks P_i on which the restricted reference function is additively separable: h(U)=c+sum_i h_i(U intersect P_i). The summands need not have a common zero; c is constant. Choose a minimizing anchor A in this cell by independently minimizing h_i; m=h(A). If m>r the cell has no upper obligations. Otherwise the following certificate is necessary for full fidelity and sufficient for the upper inequality on the cell:
(a) K(A)=m;
(b) K(V)<=h(V) whenever V differs from A only in one block and h(V)<=r.

Proof. First take X in the cell with X superset A and h(X)<=r. Put X_i=A union (X intersect P_i). Each X_i has h(X_i)<=h(X), because all local increments above the anchor are nonnegative. The intersection of X_i with a union of other X_j is A. Submodularity yields K(X)<=sum_i K(X_i)-(ell-1)K(A) <= sum_i h(X_i)-(ell-1)m=h(X). For X subset A, use X_i=(A minus P_i) union (X intersect P_i); intersections combine and pairwise unions with previously combined sets are A. The same bound follows. Empty block family is just the anchor. For arbitrary U in the cell with h(U)<=r, U cap A and U cup A remain in the cell. Submodularity of h and minimality of m imply both have reference value <=h(U) (their sum is <=h(U)+m and each >=m). Hence K(U)<=K(U cap A)+K(U cup A)-K(A)<=h(U cap A)+h(U cup A)-m<=h(U). Necessity of (a),(b) follows from full fidelity. With the global lower test already passed, (a) is also necessary for upper fidelity alone. No claim of equivalence of the isolated upper threshold maximum is made. QED.

This argument only uses submodularity and the exact anchor. It cannot generally replace A by the all-zero active assignment: for h from a star p->q_i of unit arcs, in cell p=1 the all-zero active assignment costs n, while the anchor with all q_i=1 costs zero. At r=1, all-zero is outside the observation radius for n>1. Both downward and upward anchored modifications are accounted for.

## 2. Terminal-separator relative boundary theorem

Let S be a set of free reference terminals, |S|=s0. Delete S and fixed source/sink from the undirected support H. The remaining connected components induce disjoint terminal blocks P_i; terminal-free components contribute constants once S is pinned. Condition on each of the 2^s0 assignments. Raw H cut costs become independent component sums plus fixed-edge constants; conditional minimization gives the exact additive reference form above. The minimizing anchor is obtained by one constrained reference mincut with all non-S free terminals left free (read off its terminal state). Nonnegative raw costs and integer capacities remain valid.

Let B_j be free-terminal boundaries of candidate auxiliary components (candidate auxiliaries disjoint from H), and b_cond=max |B_j cap P_i| over these reference blocks. Let w be joint treewidth. For each feasible cell and each i restrict every free terminal outside P_i to the anchor. Compute each candidate component table by <=2^b_cond exact conditional rational mincuts, fixing all other boundary terminals to their specified anchor bits. Direct candidate arcs are factors of scope <=2. The global normalization is the exact Phi(empty), not an arbitrary per-cell reset. Constant factors can be accumulated exactly. Replace candidate auxiliary vertices in a supplied joint tree decomposition by B_j cap P_i, dropping fixed-terminal occurrences or treating their bits as prescribed. H vertices and their raw cut factors are retained. Connected occurrence subtrees for candidate auxiliary components meet each neighbor's occurrence subtree, so the transformed width is at most (w+1)max(1,b_cond)-1. All factor scopes fit. A DP storing bag bits, raw integer reference cut budget d<=r, and max exact rational candidate cost implements (b). A feasible raw H extension at cost <=j exists iff h(U)<=j; prefix maxima for j=0,...,r test the upper inequality at the actual reference value. Nonnegative raw costs justify pruning, even if normalized candidate terms are signed. Polynomial bit length follows from input denominator product and polynomially many summed terms. Check (a) by exact candidate mincut, then global lower via predecessor. Thus full verification is FPT(r,w,s0,b_cond), with upper cost bounded by 2^s0[2^b_cond+2^{O((w+1)max(1,b_cond))}(r+1)^2] poly(L,N), where L is input binary length and N supplied decomposition size. Computing S itself is not asserted FPT; S supplied or enumerated separately. No denominator or global interface parameter.

Strict parameter-class extension: reference star with terminal center p and n leaves q_i, candidate auxiliary star center z touching all n leaves (may include reference-copy arcs); joint support after deleting fixed endpoints contains K_{2,n}, width two, cycle rank n-1 for pure two stars. Previous b_* can be n, beta unbounded. S={p}, b_cond=1. For example candidate C=H plus arcs z->q_i of positive rational capacity only; z=0 removes their cost, so exact valid examples with arbitrarily high precision are included. This is a structural class extension; no lower bound on earlier algorithms on these particular instances.

## 3. Recursive terminal-separator upper verifier independent of candidate width and numerical radius

A supplied recursive reference terminal-separator decomposition partitions each active block by fixing at most a terminals, with resulting reference blocks at most half the parent terminal count, until singletons (or constant-sized leaves). All separators consist of free terminals; conditioning on the already fixed outside terminals makes each child separable. At each node, enumerate separator bits, compute a minimizing anchor by one H mincut with the outside and separator bits fixed, skip m>r, check exact K(A)=m, and recursively check each child with all other terminals fixed to that anchor. At a leaf enumerate its terminal bits and test K<=h whenever h<=r (each evaluation is an exact constrained mincut). Induction by the anchor lemma proves upper fidelity in the original cell; every test is necessary under full fidelity. With the global lower test, this is an exact full verifier. The outside bits in each recursive child depend on its ancestor assignments, not just the separator bits; these distinct contexts are counted, not identified without proof.

For singleton leaves and depth d<=ceil(log2 |P|)+1, there are O(|P|) structural nodes (nonempty separators can be charged to distinct terminals; leaf blocks disjoint), each having at most 2^{a d} assignment contexts. Each context uses polynomially many bit-exact mincut operations and compares to r in binary. Upper work O(|P| 2^{a(d+1)} poly(L)); independent of candidate treewidth, denominator, numerical value of r. In particular if reference H has no auxiliaries apart from fixed source/sink and its free-terminal support is a tree/forest, choose terminal centroids (a=1), d logarithmic, hence polynomial upper verifier even when r is binary and candidate auxiliary boundaries are unbounded. For all-terminal H of treewidth t, a<=t+1 by weighted bag centroid, giving XP in t for upper verification, not FPT in t. For fixed t, combining with lower FPT(r,w) gives full FPT(r,w) on that subclass. More generally the same bound holds for supplied balanced terminal-separator decompositions with bounded leaves and constant a, including auxiliaries in components; construction of such separators is a separate cost. The reference mincut oracle needs no enumeration of auxiliary assignments. If a separator contains an H auxiliary, conditional raw minimum may exceed h at the anchor, so K(A)=m need not be necessary; this is the exact unresolved obstruction to extending to arbitrary bounded reference treewidth with hidden nodes. No arbitrary-auxiliary FPT theorem claimed.

## 4. Exact supplementary experiment

The following deterministic JS was actually executed. 128 seven-port reference trees; four candidate modes (exact copy with irrelevant auxiliary arcs, positive perturbation, unrelated rational stars, changed direct edge with fractional path); two candidate auxiliary vertices; nonzero candidate baseline; 43 huge denominator models. Enumerate all terminal and auxiliary assignments in integer-scaled arithmetic, independent of the localized test. Test both single separator and recursive centroid localization against full fidelity after the lower half, at r=0,1,2,3. This checks the lemma and recursive decision, not runtime of general maxflow/DP. Anchor minimization in this small experiment uses full precomputed reference values; production theorem uses mincuts. No frozen prior experiment repeated.

```javascript
function experiment(){
let seed=20261130; const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
const out={models:0,hugeDenom:0,terminalStates:0,auxAssignments:0,radiusCases:0,lowerPass:0,fullPass:0,separatorCells:0,lowAnchorChecks:0,localChecks:0,recursiveNodes:0,recursiveCells:0,recursiveAnchorChecks:0,recursiveLeafChecks:0,mismatches:0};
const n=7,P=127,s=7,t=8,z=9,y=10,blocks=[6,24,96],edges=[[0,1],[1,2],[0,3],[3,4],[0,5],[5,6]];
const subs=m=>{let a=[];for(let u=m;;u=(u-1)&m){a.push(u);if(!u)return a}};
const cut=(E,U)=>E.reduce((a,[i,j,c])=>a+((U>>i&1)&&!(U>>j&1)?c:0n),0n);
function components(m){let a=[];while(m){let c=m&-m;while(true){let d=c;for(let [i,j] of edges){if(c>>i&1)d|=(1<<j)&m;if(c>>j&1)d|=(1<<i)&m}if(d===c)break;c=d}a.push(c);m^=c}return a}
for(let trial=0;trial<128;trial++){
const D=trial%3===0?10n**35n+19n:trial%3===1?101n:2n;
if(D>10n**30n)out.hugeDenom++;
let H=[];for(let [i,j] of edges){H.push([i,j,BigInt(1+rnd(3))]);H.push([j,i,BigInt(rnd(3))])}for(let p=0;p<n;p++)H.push([p,t,BigInt(rnd(2))]);
let C=H.map(([i,j,c])=>[i,j,c*D]);
const mode=trial%4;
if(mode===1){for(let p=0;p<n;p++){C.push([p,z,BigInt(1+rnd(4))]);C.push([z,p,BigInt(1+rnd(4))])}}
if(mode===2){C=[];for(let p=0;p<n;p++){C.push([p,z,BigInt(rnd(8))*D+1n]);C.push([z,p,BigInt(rnd(8))*D+1n]);C.push([s,p,BigInt(rnd(3))*D]);C.push([p,t,BigInt(rnd(3))*D])}}
if(mode===3){C[0][2]=0n;C.push([0,z,D-1n],[z,1,D-1n])}
if(mode===0){for(let p=0;p<n;p++)C.push([z,p,D-1n])}
C.push([s,t,BigInt(rnd(4))*D+1n],[y,t,1n]);
const h=[],phi=[];for(let U=0;U<=P;U++){h[U]=cut(H,U|(1<<s));let best=null;for(let a=0;a<4;a++){const v=cut(C,U|(1<<s)|((a&1)<<z)|((a>>1)<<y));if(best===null||v<best)best=v;out.auxAssignments++}phi[U]=best;out.terminalStates++}
const K=phi.map(v=>v-phi[0]);out.models++;
function anchor(active,outside){let A=outside,m=h[A];for(const v of subs(active)){const U=outside|v;if(h[U]<m){m=h[U];A=U}}return [A,m]}
function direct(r){let ok=true;for(let p=0;p<2;p++){out.separatorCells++;const [A,m]=anchor(126,p);if(m>r)continue;out.lowAnchorChecks++;if(K[A]!==m*D)ok=false;for(let B of blocks)for(let v of subs(B)){const U=(A&~B)|v;if(h[U]<=r){out.localChecks++;if(K[U]>h[U]*D)ok=false}}}return ok}
function recursive(active,outside,r){out.recursiveNodes++;const [A,m]=anchor(active,outside);if(m>r)return true;out.recursiveAnchorChecks++;let ok=K[A]===m*D;
if((active&(active-1))===0){for(let v of subs(active)){let U=outside|v;if(h[U]<=r){out.recursiveLeafChecks++;if(K[U]>h[U]*D)ok=false}}return ok}
let best=-1,largest=Infinity;for(let i=0;i<n;i++)if(active>>i&1){const cs=components(active^(1<<i));const l=Math.max(0,...cs.map(c=>subs(c).length));if(l<largest){largest=l;best=i}}
const b=1<<best,rest=active^b;
for(let v of [0,b]){out.recursiveCells++;const [a,m0]=anchor(rest,outside|v);if(m0>r)continue;out.recursiveAnchorChecks++;if(K[a]!==m0*D)ok=false;for(let c of components(rest)){const child=recursive(c,a&~c,r);if(!child)ok=false}}
return ok}
for(let r0=0;r0<4;r0++){const r=BigInt(r0);out.radiusCases++;let lower=true,full=true;for(let U=0;U<=P;U++){if(h[U]<=r?K[U]<h[U]*D:K[U]<=r*D)lower=false;if(h[U]<=r?K[U]!==h[U]*D:K[U]<=r*D)full=false}if(lower)out.lowerPass++;if(full)out.fullPass++;let d=direct(r),q=recursive(P,0,r);if((lower&&d)!==full||(lower&&q)!==full){out.mismatches++;throw Error("mismatch "+trial+" "+r0)}}
}
return out
}
console.log(experiment());
```

Actual output:
```json
{"models":128,"hugeDenom":43,"terminalStates":16384,"auxAssignments":65536,"radiusCases":512,"lowerPass":371,"fullPass":248,"separatorCells":1024,"lowAnchorChecks":632,"localChecks":4215,"recursiveNodes":5224,"recursiveCells":4816,"recursiveAnchorChecks":8672,"recursiveLeafChecks":4215,"mismatches":0}
```

## 5. Next

Find an exact way to handle reference auxiliary separators without imposing false anchor equality: characterize the gap m-h(A) under conditional hidden assignments and determine whether choosing certified optimal hidden assignments or a slack-aware refinement can preserve localization. Separately seek FPT rather than XP dependence on terminal separator width by reusing compatible anchored contexts without losing joint states. General rational full FPT(r,w) remains open. No native physical increment.
