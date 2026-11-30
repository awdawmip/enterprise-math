# EC49 — Zero-extreme bond decomposition and hidden cactus upper verifier

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External finite cut observer, not native physical BRC. Predecessor: b3c4c11e1edd63aa87f92446842257a11f7dda49:research_notes/portable_direct/EC49_PARTIAL_MINIMUM_TABLE_FIDELITY_AND_CELL_COVER_BARRIER.md (verified blob 47728a3f50d889c4dae8b90e720b3fc381ca3708). Frozen seed 20261128, 350 models, 1002 positions and trajectories unchanged; no replay. BRC16943 not recovered here; historical 25<=M14<=27 and next structure 2046 unchanged. Account normative main 96e8bec105bd342e234ee9aa535838d13cb7b34a; Source normative main 3fee53c4cd6790bc1d4dd08276e6772464378288. Read applicable account entry, TASK role, research method, P000 V4 projection with verified canonical blob and Source V5, ACTIVE worldview, joint preservation, residual position and portable/continuation rules. Native identity-only status succeeded; no research authority granted. Owner read r4-20261130-0926Z-leased SUCCEEDED: as of 09:27:54 UTC, 550 tasks, 347 NEEDS_DISPATCH, 145 COMPLETE, 38 BLOCKED, 20 DORMANT, LEASED filter empty; Source changed during read, so this is a pinned historical projection, not live authority. Topic read r4-20261130-0926Z-ec49as-topic SUCCEEDED: NO_CANONICAL_PUBLICATION_DIRECTORY at that same pin. No shared CLAIM, new identity, formal Result or scheduling change. Independent portable continuation.

## 1. Setup and exact removal of fixed-side vertices

Let H be a finite directed reference cut network with nonnegative integer capacities, distinct fixed s,t and a set P of free terminals (arbitrary other hidden vertices). Let h(U) be its conditional mincut for terminal assignment U subset P minus its unrestricted s-t minimum m. K is the likewise normalized projected mincut of an arbitrary nonnegative rational candidate network, hence submodular and globally nonnegative. The upper fidelity target at integer r>=0 is h(U)<=r => K(U)<=h(U). Lower fidelity is the existing complementary condition (K>=h for h<=r and K>r for h>r). No lower-fidelity premise is needed for sections 1–3.

Assume the *reference* has zero extreme observations h(empty)=h(P)=0. Compute an unrestricted maximum s-t flow of value m. In its residual digraph, let I be vertices reachable from s and J those reaching t through positive arcs. I,J disjoint. For any feasible raw cut X, residual outgoing capacity equals original cut capacity minus m (net flow through X); hence raw residual minima are zero. The zero minimum for empty terminal assignment forces I disjoint from P; the zero minimum for full assignment forces J disjoint from P. I has no positive outgoing arc to its complement and J no positive incoming arc from its complement. For any feasible raw X, adding I cannot increase residual cut cost and subsequently removing J cannot increase it. These operations keep the terminal assignment. Thus the reference projected residual equals exactly
h(U)=min_{Y subset V', Y intersect P=U} c_R(Y,V'\\Y),
where V'=V\\(I union J) and R is the induced residual network on V'. Indeed the canonical cut I union Y has no additional outgoing capacity from or to I,J. This is an exact reduction, with no rounding and no discarded terminal or joint relation. It holds even with nonzero original baseline. Conversely, if either I or J meets a free terminal, the corresponding zero extreme premise fails, detectable in the same residual search. All capacities remain integral. Candidate need not have a small treewidth for the upper algorithm.

## 2. Bond upper certificate (arbitrary reduced directed network)

Take the weak undirected support G of R, ignoring loops and aggregating opposite/parallel arcs into one undirected adjacency (keep their directed capacities for costs). For each connected component W, let P_W=P intersect W. A bond shore X is a nonempty proper subset of W such that both G[X] and G[W\\X] are connected; both orientations are included. Define d(X)=c_R(X,W\\X). The following finite tests are equivalent to upper fidelity at radius r:

(a) K(empty)=0 and K(P_W)=0 for each W;
(b) for every oriented bond shore X with d(X)<=r, K(X intersect P)<=d(X).

Necessity: each component anchor has h=0. A bond X is a feasible raw cut (outside W all unselected), giving h(X intersect P)<=d(X). If d<=r, upper fidelity forces (b).

Sufficiency: choose any U with h(U)<=r and a minimum raw cut Y of R projecting to U. Its cost is h(U). Split Y into the connected components X of G[Y]. There are no arcs between them, so the raw cost of Y is the sum of their outgoing costs, all nonnegative. Since K is submodular and nonnegative, K(A union B)<=K(A)+K(B) and K(A intersect B)<=K(A)+K(B) for arbitrary A,B (subtract the other nonnegative lattice term). Hence it suffices to bound K(X intersect P) by the outgoing cost of each selected connected component X.

If X is its entire weak component W, the anchor in (a) gives zero. Otherwise let Y_1,...,Y_l be the connected components of G[W\\X]. Each Y_i is adjacent to X because W is connected. Therefore each W\\Y_i is connected (X together with all other Y_j), and is a bond shore. There are no arcs between distinct Y_i. Consequently d(W\\Y_i)=c_R(X,Y_i), and their sum equals the outgoing cost of X. Each such d is <=h(U)<=r. Moreover X intersect P is the intersection of (W\\Y_i) intersect P. Repeated intersection subadditivity and tests (b) bound K(X intersect P) by that exact sum. Repeated union subadditivity then yields K(U)<=h(U). Empty Y handled by (a). QED.

This proof compresses inference, not the literal cover of optimal endpoint cells. It avoids the predecessor's binomial cell-cover obstruction. It also avoids the conditional hidden-node anchor deficit: the bound uses costs of actual raw bond cuts, not their presumed projected optimality; necessity uses h<=raw cost, and sufficiency decomposes an actual minimum raw cut. It works for asymmetric directed weights, arbitrary hidden vertices, and arbitrary rational candidate capacities. The result is an upper verifier, not a lower verifier. For example h(U)=|U| (unary reference) fails the zero-extreme premise; do not discard pinned-reachable terminals or impose the zero-anchor test on that model.

## 3. Polynomial upper verification for hidden cactus references

Suppose the reduced undirected support G is a cactus (each edge belongs to at most one simple cycle; disconnected components allowed). Each bond has either one undirected crossing edge (a bridge), or exactly two edges of a common simple cycle. Proof: for any two distinct crossing edges of a bond, connect their endpoints within each connected shore by simple paths, obtaining a simple cycle crossing the cut at exactly those two edges. If a third edge crossed, pairing it with the first yields a different simple cycle through that first edge, contrary to cactus. A single crossing edge is a bridge. Conversely deleting a bridge gives two connected shores; deleting two distinct edges on a common cycle in a cactus gives two connected shores (an outside connection between the broken cycle paths would create a second cycle through an edge of the original cycle). Equivalently enumerate all singleton and pair edge deletions in each component, retain exactly two resulting connected components with all deleted edges crossing, and test both shores. This algorithm is sufficient without a cactus-recognition subroutine when the premise is given; the usual DFS block decomposition can also certify it.

Number of oriented bond queries <= 2*#bridges + 2*sum_cycles binom(length,2). Include at most 1+#components anchor queries, plus two baseline maxflows. All preprocessing, connectivity, raw cost arithmetic and conditional candidate maxflows are polynomial in original input binary length and graph size. A simpler enumeration of all edge pairs and connectivity checks also takes polynomial time. Thus upper fidelity has a polynomial exact algorithm for zero-extreme hidden cactus reference networks, independent of candidate topology, r magnitude, capacity denominator magnitude, reference hidden degree, number of cycles and block lengths. For a forest only linear-many bond/anchor mincut queries are required. This extends prior reference-tree upper verification beyond no-hidden-node reference graphs on this zero-extreme class. It also handles cactus references of unbounded total cycle rank and unbounded auxiliary-to-terminal boundary.

Combine with the earlier joint-treewidth integral-reference lower verifier (184aafaf7a5ea604f519364ef9f080970ef34d26:research_notes/portable_direct/EC49_JOINT_TREEWIDTH_CUT_FLOW_PARAMETERIZED_VERIFIER.md) to obtain full rational fidelity FPT(r,w) on this class, where w is the joint treewidth in that verifier. Its full lower algorithm is a cited prior result, not reimplemented here. If removing fixed s,t was the width convention, adding them to all bags costs at most two. The reference residual graph uses only original undirected adjacencies, then deletes vertices; no treewidth growth is incurred by this normalization. For unrestricted candidate width the polynomial claim concerns upper verification alone.

## 4. General block-size and conditional extensions

Each bond with at least two crossing edges lies within a single undirected biconnected edge block: the two-edge common-cycle proof gives this for each pair with a fixed edge; use ordinary block decomposition into maximal biconnected blocks and bridges. In a connected component, deleting all edges of one block leaves components each meeting that block in exactly one vertex (every vertex connects to the block via a path up to its first block vertex; an outside path between two block vertices would enlarge the block via a cycle). Thus any bond supported in that block is uniquely specified by the binary partition of its block vertices and the forced extension to the attached components. Enumerating all 2^b assignments per block (including nonbond cuts is safe: necessity holds for every raw cut of cost <=r) gives an exact upper verifier with O(n 2^b) candidate queries for maximum block vertex size b, after polynomial preprocessing. This is another structural FPT class; cactus enumeration improves on it for long cycles.

Conditional form: in a terminal pin cell L(A,B), let m_h and m_K be conditional minima of the original normalized functions. If m_h>r no upper checks are needed. Under already verified lower fidelity and m_h<=r, m_K>=m_h; if unequal the upper target fails at a reference minimizer. When equal, subtract m_h from both and use the same theorem on remaining free terminals provided the two relative extreme states A and P\\B both attain m_h and the trimmed residual graph is cactus (or has bounded block size). Use radius r-m_h. All cuts here remain inside the cell, and candidate is nonnegative after the conditional subtraction. This allows pin-cell applications with a nonzero conditional baseline, but does not give a small family of such cells in general.

Next: extend the bond reasoning to references with forced terminal states or mixed nonzero extreme costs, without requiring false candidate equality at raw nonoptimal anchors. Another route: local decompositions of bonds in width-2 blocks with many parallel paths. General FPT(r,w) remains open, and no native physical transfer has been established.

## 5. Actual supplementary computation

The following JavaScript ran in this round. It uses exact BigInt arithmetic, a dense residual Edmonds–Karp-style augmenting-path maxflow for reference normalization, independent raw cut enumeration for original and trimmed reference and candidate, exhaustive connected-shore bond comparison with singleton/pair deletion enumeration, and upper/full pointwise comparisons for r=0..4. It is a new supplementary finite experiment, not the frozen native experiment, not a candidate maxflow benchmark and not a large-scale runtime test. All 144 models are forest/cactus reference graphs with a positive fixed baseline and forced hidden source/sink-side vertices; the generated free hidden vertices and arbitrary candidate perturbations are included. The zero-extreme requirement is independently checked via the residual reachability. The general proof does not rely on these finite results.

```javascript
function experiment(){
 const o={models:0,largeDenominator:0,nonzeroBaseline:0,freeHiddenModels:0,cactusModels:0,forestModels:0,disconnectedModels:0,rawCuts:0,normalizationChecks:0,extremeChecks:0,bondSetsChecked:0,bondEnumerationChecks:0,anchorChecks:0,bondCapacityChecks:0,horizons:0,upperPass:0,fullPass:0,upperOnlyPass:0,disagreements:0};let seed=2026113009;
 const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
 const assert=(x,m)=>{if(!x){o.disagreements++;throw Error(m)}};
 const min=a=>a.reduce((x,y)=>x<y?x:y);
 function flow(n,E,s,t){let R=Array.from({length:n},()=>Array(n).fill(0n));for(let [a,b,c] of E)R[a][b]+=c;let f=0n;while(true){let p=Array(n).fill(-1),q=[s];p[s]=s;for(let i=0;i<q.length&&p[t]<0;i++)for(let v=0;v<n;v++)if(p[v]<0&&R[q[i]][v]>0n){p[v]=q[i];q.push(v)}if(p[t]<0)break;let d=null;for(let v=t;v!==s;v=p[v])d=d===null||R[p[v]][v]<d?R[p[v]][v]:d;for(let v=t;v!==s;v=p[v]){R[p[v]][v]-=d;R[v][p[v]]+=d}f+=d}return [f,R]}
 function reach(R,s,rev=false){let x=1<<s,q=[s];for(let i=0;i<q.length;i++)for(let v=0;v<R.length;v++)if(!(x&(1<<v))&&(rev?R[v][q[i]]:R[q[i]][v])>0n){x|=1<<v;q.push(v)}return x}
 function cut(E,x){let c=0n;for(let [a,b,w] of E)if((x&(1<<a))&&!(x&(1<<b)))c+=w;return c}
 function values(n,k,E,fixed){let a=Array(1<<k).fill(null),m=fixed?n-2:n;for(let x=0;x<(1<<m);x++){let u=x&((1<<k)-1),c=cut(E,fixed?x|(1<<(n-2)):x);o.rawCuts++;if(a[u]===null||c<a[u])a[u]=c}let b=min(a);return [b,a.map(x=>x-b)]}
 function comps(mask,edges,removed=[]){let res=[];while(mask){let x=mask&-mask,old=0;while(old!==x){old=x;for(let i=0;i<edges.length;i++)if(!removed.includes(i)){let [a,b]=edges[i],y=(1<<a)|(1<<b);if((mask&y)===y&&(x&y))x|=y}}res.push(x);mask^=x}return res}
 for(let t=0;t<144;t++){
  let n0=4+t%5,k=2+Math.floor(t/5)%(n0-1),R0=n0,T0=n0+1,s=n0+2,z=n0+3,n=n0+4,D=t%3===0?10n**35n+19n:t%3===1?7n:2n,E=[],und=[],hasCycle=false;
  for(let i=1;i<n0;){if(t%4===0&&rnd(4)===0){i++;continue}let a=rnd(i);if(t%3!==1&&i+1<n0&&rnd(2)===0){und.push([a,i],[i,i+1],[i+1,a]);hasCycle=true;i+=2}else{und.push([a,i]);i++}}
  for(let [a,b] of und){let c=rnd(5),d=rnd(5);if(c+d===0)c=1;if(c)E.push([a,b,BigInt(c)]);if(d)E.push([b,a,BigInt(d)])}
  let base=1n+BigInt(rnd(5));E.push([s,R0,base+3n],[R0,T0,base],[T0,z,base+2n]);
  for(let a=0;a<n0;a++){if(rnd(2))E.push([a,R0,1n+BigInt(rnd(3))]);if(rnd(2))E.push([T0,a,1n+BigInt(rnd(3))])}
  const [m,H]=values(n,k,E,true),[f,R]=flow(n,E,s,z);assert(f===m&&m===base,"baseline");o.nonzeroBaseline++;
  let I=reach(R,s),J=reach(R,z,true),P=(1<<k)-1;assert(!(I&J)&&!((I|J)&P),"zero extreme trim");o.extremeChecks+=2;
  let free=[];for(let a=0;a<n;a++)if(!((I|J)&(1<<a)))free.push(a);assert(free.length===n0,"free set");
  let F=[],edges=[];for(let a=0;a<free.length;a++)for(let b=0;b<free.length;b++){let c=R[free[a]][free[b]];if(c>0n)F.push([a,b,c]);if(a<b&&(c>0n||R[free[b]][free[a]]>0n))edges.push([a,b])}
  let [zero,V]=values(free.length,k,F,false);assert(zero===0n,"trim baseline");for(let u=0;u<=P;u++){assert(H[u]===V[u],"trim projection");o.normalizationChecks++}
  let components=comps((1<<free.length)-1,edges),bonds=[];
  if(components.length>1)o.disconnectedModels++;
  for(let W of components){
   let found=new Set(),actual=new Set(),ids=edges.map((e,i)=>((W&(1<<e[0]))&&(W&(1<<e[1])))?i:-1).filter(i=>i>=0);
   for(let x=(W-1)&W;x;x=(x-1)&W)if(comps(x,edges).length===1&&comps(W^x,edges).length===1)actual.add(x);
   function add(rem){let cc=comps(W,edges,rem);if(cc.length!==2)return;for(let i of rem){let [a,b]=edges[i];if(Boolean(cc[0]&(1<<a))===Boolean(cc[0]&(1<<b)))return}for(let x of cc)found.add(x)}
   for(let i=0;i<ids.length;i++){add([ids[i]]);for(let j=i+1;j<ids.length;j++)add([ids[i],ids[j]])}
   assert(found.size===actual.size&&[...actual].every(x=>found.has(x)),"cactus bond enumeration");o.bondEnumerationChecks++;o.bondSetsChecked+=actual.size;
   for(let x of found)bonds.push([x&P,cut(F,x)]);
  }
  let C=E.map(([a,b,c])=>[a,b,c*D]);
  switch(t%6){case 1:C[rnd(C.length)][2]+=1n;break;case 2:C[rnd(C.length)][2]=0n;break;case 3:for(let i=0;i<4;i++)C.push([rnd(n),rnd(n),1n+BigInt(rnd(10))]);break;case 4:C=E.map(([a,b,c])=>[a,b,c*(D-1n)]);break;case 5:C.push([rnd(k),rnd(k),D]);break}
  const [,K]=values(n,k,C,true);
  for(let r=0;r<=4;r++){
   const Rr=BigInt(r),upper=H.every((h,u)=>h>Rr||K[u]<=h*D),full=H.every((h,u)=>h<=Rr?K[u]===h*D:K[u]>Rr*D);
   let ok=K[0]===0n;o.anchorChecks++;for(let W of components){if(K[W&P]!==0n)ok=false;o.anchorChecks++}
   for(let [u,c] of bonds)if(c<=Rr){if(K[u]>c*D)ok=false;o.bondCapacityChecks++}
   assert(ok===upper,"bond upper equivalence");o.horizons++;if(upper)o.upperPass++;if(full)o.fullPass++;if(upper&&!full)o.upperOnlyPass++;
  }
  o.models++;if(D>100n)o.largeDenominator++;if(k<n0)o.freeHiddenModels++;if(hasCycle)o.cactusModels++;else o.forestModels++;
 }
 // Explicit nonzero-extreme boundary: unary reference h({p})=1; a faithful candidate must not be rejected by an unlicensed zero-anchor test.
 let [,H]=values(3,1,[[0,2,1n]],true);assert(H[0]===0n&&H[1]===1n,"nonzero extreme example");
 return o
}
console.log(experiment());
```

Actual output:
```json
{
  "models": 144,
  "largeDenominator": 48,
  "nonzeroBaseline": 144,
  "freeHiddenModels": 115,
  "cactusModels": 86,
  "forestModels": 58,
  "disconnectedModels": 20,
  "rawCuts": 127154,
  "normalizationChecks": 4532,
  "extremeChecks": 288,
  "bondSetsChecked": 1650,
  "bondEnumerationChecks": 177,
  "anchorChecks": 1605,
  "bondCapacityChecks": 3460,
  "horizons": 720,
  "upperPass": 556,
  "fullPass": 453,
  "upperOnlyPass": 103,
  "disagreements": 0
}
```
