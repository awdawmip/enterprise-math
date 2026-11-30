# EC49 — Partial-flow canonical atoms, bounded reachability-degree FPT, and forced-port factorization

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. Informed portable TASK research, external finite directed-cut observer only. No native attribution or shared CLAIM.

Predecessor read in full: 068969b1aa83e3a66073bb969c71738be59d6474:research_notes/portable_direct/EC49_FLOW_ATOM_SPLITTING_AND_ZERO_LANGUAGE_COMPONENTS.md (blob 624ef956130bc90c5506783c17c92b91a7209011). Reuse normalized cut energies and the zero-separator uncrossing argument. Preserve predecessor's frozen seed 20261128, 350 models, 1002 positions and trajectories; no replay or repinning. Historical native frontier 25<=M14<=27, next 2046. No new native physical/BRC operation. This is supplementary abstract graph mathematics; not a physical model or native observer transfer.

Normative immutable snapshots read: global main 0eb946a1232aca41107ff8eefb172e72483263b2 (bootstrap/manual blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613, role/P000/worldview, research, math, code, output, activity and journal); EM main 5c0de86d12eb4793e32c27670bf6ee1be25eac1e (continuation, portable, method, P000 V5, joint observer, heartbeat and residual contracts). Authenticated control reads: r4-20261130-2235Z-leased SUCCEEDED, source 5c0de86d12eb4793e32c27670bf6ee1be25eac1e, as_of 2026-11-30T22:35:02.111851Z, completed 22:36:19.500650Z, 552 total, LEASED tasks empty, no further page. r4-20261130-2235Z-ec49 SUCCEEDED / NO_CANONICAL_PUBLICATION_DIRECTORY at 22:34:30.500711Z at that same Source. Own researcher/session capability unconfirmed; no shared mutation, no replacement identity. Activity association and canonical integration pending.

## 1. Setting and new full-fidelity theorem

Let H have nonnegative integer capacities, C nonnegative rational capacities, common observable free ports P, fixed source s and sink t, independent arbitrary hidden vertices. Replace each by its exact maxflow residual network, subtracting its own global minimum once. For U subset P, projected normalized energies h(U), K(U) are nonnegative submodular, h integral. Let T_r(x)=x if x<=r, TOP otherwise, r a nonnegative integer. These are the declared observers; exact full-energy factorization below also preserves future terminal-only additions and constrained minimization, not hidden-state queries.

Theorem A: if neither network has forced free ports in its common zero language (equivalently h(empty)=h(P)=K(empty)=K(P)=0), let Delta be the maximum degree of the undirected comparability graph of projected zero implications on P: distinct u,v are adjacent if u implies v or v implies u in the common zero language. After checking equality of the two zero languages, complete T_r fidelity is decidable in FPT(r,Delta), without a treewidth, hidden-node or rational denominator-value bound. More explicitly put k=r+1 and M=min(p,max(2k(Delta+1),2r Delta(Delta+1))). For Delta>=1 enumerate connected subsets of at most M ports, and all 2^|C| local assignments on each. The upper bound is p sum_{i=1}^M Delta^{2(i-1)} 2^i poly(L), where L is the encoded input size, plus polynomial preprocessing. Delta=0 and r=0 are decided directly by zero-language equality in this unforced case.

For general fixed/forced ports, Theorem B below still gives a new exact additive reduction, and the canonical atom lemmas hold without a degree bound. General FPT(r) alone remains open. FPT(r,Delta) is a genuine different structural route from FPT(r,w), since bounded terminal comparability degree need not bound the union network treewidth (e.g. orient a bounded-degree bipartite graph from one part to the other; the terminal comparability graph is that undirected graph).

## 2. Generalized atom decomposition, including fixed and forced ports

Write Q=P union {s,t}; assignments contain s and omit t. Let R be reachability of the normalized reference residual graph on Q, augmented with all arcs t->v and v->s, then transitively closed. Those added implications are tautological on assignments. Projected zero states are exactly R-successor-closed sets respecting the constants, by residual reachability closure. Assume candidate has the same zero language; candidate reaches zero on all reference-zero separators is sufficient for the lower-side part.

Choose any jointly feasible collection of positive flow paths from selected to excluded terminal vertices in the reference network (or in the candidate when the zero languages coincide), and add reversed endpoint implications to R. In the candidate case original path endpoints are also reference implications for valid assignments. On the unforced slice, each path endpoint is a free port, and implication equivalence gives actual reference reachability. In the forced case, if candidate endpoint u->v holds vacuously in the common zero language, it is still in R: all implications valid on the fixed-bit zero language are exactly augmented reachability. Indeed if u does not reach v, closing {s,u} excludes {t,v}; otherwise one of the constant/forced implications in augmented R would supply the missing path.

Let C_1,...,C_l be SCCs of the augmented graph in topological order. If s,t lie in distinct SCCs, t's is first and s's last because of the tautological arcs. If they lie together all Q belongs to that SCC. Define S_i=union_{j>i} C_j and U_i=(U_full intersect C_i) union S_i, where U_full=U union {s}. Every U_i is valid, and every proper suffix separator S_i is a common zero. Let w_i be the total mass of paths in C_i (endpoints cannot split because both directed implications are present).

Successive submodular uncrossing with the proper suffixes proves h(U)>=sum_i h(U_i), K(U)>=sum_i K(U_i). Each retained path subfamily remains jointly capacity-feasible and crosses every extension of U_i, proving h(U_i)>=w_i for reference paths or K(U_i)>=w_i for candidate paths. In particular, for a full optimal flow, the respective inequalities are exact termwise and in total. For a partial reference flow of k units, sum_i h(U_i)>=k, without claiming equality to h(U). This extends the predecessor's full-flow atom construction beyond its zero-anchor slice.

## 3. Canonical background lemma and interval hull

For an atom C_i put Z_i={v outside C_i: some a in C_i reaches v in original augmented R (before adding reversals)}. The assignment V_i=(U_full intersect C_i) union Z_i has exactly the same h and K values as U_i. If C_i contains s or t, its topological suffix is respectively empty or all outside vertices, so this is immediate. Otherwise Z_i and Z_i union C_i are valid common zeros: closure of successors and SCC membership forbid a path returning from an external successor into C_i. For any allowed suffix B with Z_i subset B and B intersect C_i empty, B and B union C_i are also common zeros. For X subset C_i apply submodularity first to Z_i union X and B, then to B union X and Z_i union C_i. The two inequalities give f(Z_i union X)=f(B union X) for f=h,K. The same proof works for any such zero background B with B union C_i zero, not only topological suffixes. This fixes a canonical background without sacrificing a witness.

If C_i has positive path mass, let E_i be endpoints of its path pieces. Every vertex z in C_i is on an R-interval between two vertices of E_i: choose a closed walk in the augmented graph passing through z and a reverse arc in C_i. The preceding and following reverse arcs (cyclically) delimit an original-R segment through z, unless z itself is already an endpoint. Thus C_i subset union_{a,b in E_i}[a,b]_R. It is also connected in the undirected original comparability graph, since reverse arcs only join already comparable endpoints. On the unforced slice all positive SCCs avoid s,t; consequently |C_i|<=|E_i|(Delta+1).

## 4. Bounded witnesses for both sides of full fidelity

Lower failure means K(U)<h(U)<=r or h(U)>r and K(U)<=r. Put k'=min(h(U),r+1)>0. Extract a jointly feasible integral partial reference flow of k' units, decomposed into at most k' unit paths (weighted pieces are fine). Then K(U)<k', so some positive atom has K(U_i)<w_i<=h(U_i); also K(U_i)<=K(U). It is a lower failure itself: if h(U_i)<=r use the strict inequality, otherwise K(U_i)<=r in the high case, or K(U_i)<=K(U)<r in the low case. The canonical V_i preserves both values. Its endpoint count is at most 2(r+1), hence size at most 2(r+1)(Delta+1) without forced ports. This also recovers the promised high-layer statement under lower agreement on all low layers, with a partial flow rather than an optimal flow of potentially unbounded mass.

Upper failure means h(U)=j<=r and K(U)>j. After zero comparison j>0. Take a full optimal candidate flow, potentially rational and with many paths. Its splitting gives K(U)=sum K(U_i), h(U)>=sum h(U_i), so a positive candidate atom has K(U_i)>h(U_i), and h(U_i)<=j. The crucial bound on its distinct endpoints uses an optimal reference extension cut of energy j. At most j positive reference residual arcs cross it. For each such arc e=(a,b), let A_e be selected free terminals reaching a and B_e excluded free terminals reachable from b. Discard pairs with either side empty. Every u in A_e, v in B_e is comparable (u reaches v); because the sides are disjoint, |A_e|,|B_e|<=Delta. Every violating terminal implication u->v crosses at least one of these cut arcs on a reference path, hence its endpoints occur in the union of the A_e and B_e. With common zero language and no forced ports, every candidate flow endpoint pair is such a violating reference implication; neither constant is an endpoint. Therefore all distinct candidate endpoints number at most 2j Delta, regardless of rational precision or number of flow paths. Canonical upper failure has |C_i|<=2r Delta(Delta+1). This bound uses the integer reference cut certificate, not a lower bound on candidate rational arc weights.

To decide complete fidelity: compare projected zero languages by residual reachability and fixed bits (polynomial, a differing implication has a concrete violating assignment). If unequal, report a zero failure. If equal with no forced bits, enumerate connected nonempty port subsets C of size at most M and all local X subset C. Use the canonical strict successor closure Z(C) outside C, directly evaluate h(X union Z(C)) and K(X union Z(C)) by two exact mincuts. Every error is covered by the preceding proofs. For arbitrary enumerated C the assignment is still valid, so no false positive even when C is not an SCC. Connected sets of size i can be generated by depth-first walks of length 2(i-1) in the comparability graph, since a spanning tree has such a traversal; deduplication optional. This accounts for p Delta^{2(i-1)} generation bound, 2^i local assignments, polynomial closure/mincut and witness output in bit length. No decomposition or optimal-flow search is required in the actual verifier, only the proof of coverage. No upper/lower promise remains. The proof is an observer-specific compression, not an assertion of global hidden-state equivalence.

## 5. Theorem B: exact joint reachability-component factorization with forced ports

The previous weak zero-language decomposition was restricted to the zero-anchor slice. Here is a general replacement using actual residual reachability in both graphs rather than the projected zero language alone.

For each normalized network first discard arcs leaving t or entering s; they never cross valid cuts. Ignore zero arcs. For any hidden vertex, test whether some terminal in Q reaches it and whether it reaches some terminal in Q, allowing length-zero paths for terminals. Retain the vertices satisfying both (the active subgraph). Put every vertex not reachable from Q on the excluded side, and every remaining vertex unable to reach Q on the selected side. No positive arc incident to a discarded vertex can cross with these choices: a reachable vertex cannot point to an unreachable one; a vertex unable to reach a terminal cannot point to one that can; other incident arcs are out of excluded or into selected vertices. Nonnegative costs prove exact equality of projected minima before and after this elimination.

Every active vertex has a terminal ancestor and descendant. They are in one weak component of actual terminal reachability; all of its terminal ancestors/descendants share that component. An active arc u->v makes the ancestor of u comparable to the descendant of v, so its endpoints belong to the same terminal component. Therefore the active graph factors by actual terminal reachability weak components. Use the union of the two graphs' actual terminal reachability graphs on Q (not the tautological arcs of section 2) to get a common partition B_1,...,B_m. Each graph's active edges are internal to this partition. Their normalized projected cut functions factor additively over these blocks for every port assignment, including violations of forced bits. Each block has minimum zero since each graph is globally normalized and costs nonnegative.

A common zero anchor can be found by taking any reference zero assignment A and evaluating K(A). If positive there is a zero fidelity failure. Otherwise, for each block enumerate its free-port assignments with other blocks held at A. The resulting values are exactly the individual block energies, since the other blocks contribute zero. Nonnegativity and integer reference imply full T_r equality iff all block T_r checks pass. If b=max number of free ports in a joint block, complexity O(p 2^b poly(L)), independent of r, w, denominator size, and forced-port count. This preserves exact full projected energies and hence declared future terminal-only cost addition and minimization; it does not preserve hidden-state observations. The result can also be used to run Theorem A separately in blocks without forced bits.

The use of actual joint reachability matters. With ports a,b, let h=1-a+b (arcs s->a and b->t of capacity one) and K=h+b(1-a) (add arc b->a of capacity one). The two zero languages coincide and force a=1,b=0. All isolated deviations from that anchor agree, but at a=0,b=1 the costs are 2 and 3. Thus a zero-language-only splitting across the forced anchors is unsound. Reversing H and C yields a genuine promised high failure at r=2: low layers coincide, while joint violation has h=3,K=2. Adding isolated free ports does not remove it. A constant-merged SCC in section 2 can contain all ports, so no general forced-port bound in Delta alone is asserted.

## 6. Finite supplementary evidence and next question

The standalone exact BigInt experiment below generates deterministic random normalized graph pairs with and without forced terminals, stars with/without forced common sink, sparse alternating paths with rational perturbations, and the forced coupling examples. It computes independent projected tables by exhaustive full cuts, compares active trimming and joint block decomposition, and checks the canonical partial/full flow atom witness for every actual mismatch at the listed radii. For unforced equal-zero pairs it also verifies the integer cut endpoint cover, the degree bound and the bounded connected-subset search against complete enumeration. D=10^35+19. This is finite supplementary evidence; the general statements use the proofs above. The connected-subset test uses deduplicated growth rather than the DFS-walk enumeration in the complexity proof; no large-scale runtime benchmark is claimed.

Next: remove or weaken Delta dependence, particularly for high-degree comparable hubs, and sharpen forced-port atom search beyond exact joint-block factorization. General FPT(r) and promised hardness remain open. A high-degree star already shows that large Delta alone need not imply hard instances. Do not replay frozen physical experiments.

Actual executed output:
```json
{
  "models": 151,
  "unforcedCommonZeroModels": 98,
  "forcedCommonZeroModels": 53,
  "rawCuts": 42656,
  "activeTrimChecks": 5812,
  "jointBlockAdditivityChecks": 5812,
  "jointBlockFidelityChecks": 518,
  "lowerErrors": 565,
  "upperErrors": 850,
  "partialFlows": 565,
  "fullCandidateFlows": 850,
  "atomChecks": 1480,
  "canonicalBackgroundChecks": 75645,
  "endpointCoverChecks": 547,
  "degreeBoundChecks": 866,
  "localWitnessChecks": 1415,
  "localSearchComparisons": 346,
  "forcedAtomChecks": 538,
  "constantMergedAtoms": 16,
  "maxPorts": 10,
  "maxDegree": 6,
  "maxActiveAtom": 8
}
```

Executable evidence (Node.js):
```javascript
function experiment(){
 const D=10n**35n+19n;let seed=0x49120601;
 const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed*n/4294967296)};
 const ck=(x,m)=>{if(!x)throw Error(m)};
 const stats={models:0,unforcedCommonZeroModels:0,forcedCommonZeroModels:0,rawCuts:0,activeTrimChecks:0,jointBlockAdditivityChecks:0,jointBlockFidelityChecks:0,lowerErrors:0,upperErrors:0,partialFlows:0,fullCandidateFlows:0,atomChecks:0,canonicalBackgroundChecks:0,endpointCoverChecks:0,degreeBoundChecks:0,localWitnessChecks:0,localSearchComparisons:0,forcedAtomChecks:0,constantMergedAtoms:0,maxPorts:0,maxDegree:0,maxActiveAtom:0};
 const bit=i=>1<<i, on=(x,i)=>!!(x&bit(i)), mask=g=>g.reduce((x,i)=>x|bit(i),0);
 function closure(R){let n=R.length;for(let k=0;k<n;k++)for(let i=0;i<n;i++)if(R[i][k])for(let j=0;j<n;j++)if(R[k][j])R[i][j]=true;return R}
 function reach(n,E){let R=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j));for(const [u,v,c] of E)if(c>0n)R[u][v]=true;return closure(R)}
 function tables(n,p,E){let T=[],W=[];for(let U=0;U<bit(p);U++){let best=null,w=0;for(let a=0;a<bit(n-p-2);a++){let X=U|bit(p)|(a<<(p+2)),c=0n;for(const [u,v,z] of E)if(on(X,u)&&!on(X,v))c+=z;stats.rawCuts++;if(best===null||c<best){best=c;w=X}}T.push(best);W.push(w)}return {T,W}}
 function weak(R){let n=R.length,G=[],used=new Set();for(let i=0;i<n;i++)if(!used.has(i)){let g=[i];used.add(i);for(let k=0;k<g.length;k++)for(let j=0;j<n;j++)if(!used.has(j)&&(R[g[k]][j]||R[j][g[k]])){used.add(j);g.push(j)}G.push(g)}return G}
 function scc(R){let n=R.length,G=[],used=new Set();for(let i=0;i<n;i++)if(!used.has(i)){let g=[];for(let j=0;j<n;j++)if(R[i][j]&&R[j][i]){g.push(j);used.add(j)}G.push(g)}G.sort((a,b)=>R[b[0]].filter(Boolean).length-R[a[0]].filter(Boolean).length);return G}
 function trim(n,p,E){let e=E.filter(([u,v,c])=>c>0n&&u!==p+1&&v!==p);let R=reach(n,e),active=Array.from({length:n},(_,i)=>Array.from({length:p+2},(_,j)=>j).some(j=>R[j][i])&&Array.from({length:p+2},(_,j)=>j).some(j=>R[i][j]));return {e:e.filter(([u,v])=>active[u]&&active[v]),R,active}}
 function flow(n,p,E,U,limit){let s=n,t=n+1,N=n+2,orig=Array.from({length:N},()=>Array(N).fill(0n)),M=1n;
 for(const [u,v,c] of E){orig[u][v]+=c;M+=c}
 for(let i=0;i<p+2;i++)if(i===p||(i<p&&on(U,i)))orig[s][i]=M;else orig[i][t]=M;
 let R=orig.map(a=>a.slice()),value=0n;
 function path(A){let par=Array(N).fill(-1),q=[s];par[s]=s;for(let i=0;i<q.length&&par[t]<0;i++)for(let v=0;v<N;v++)if(par[v]<0&&A[q[i]][v]>0n){par[v]=q[i];q.push(v)}return par[t]<0?null:par}
 function bottleneck(A,par){let c=null;for(let v=t;v!==s;v=par[v]){let z=A[par[v]][v];c=c===null||z<c?z:c}return c}
 for(let par;(limit===null||value<limit)&&(par=path(R));){let c=bottleneck(R,par);if(limit!==null&&c>limit-value)c=limit-value;value+=c;for(let v=t;v!==s;v=par[v]){R[par[v]][v]-=c;R[v][par[v]]+=c}}
 let F=orig.map((a,u)=>a.map((c,v)=>c>R[u][v]?c-R[u][v]:0n)),paths=[],sum=0n;
 for(let par;(par=path(F));){let c=bottleneck(F,par),u=par[t],v=u;while(par[u]!==s)u=par[u];ck(u<p+2&&v<p+2,"endpoint terminal");paths.push([u,v,c]);sum+=c;for(let w=t;w!==s;w=par[w])F[par[w]][w]-=c}
 ck(sum===value,"flow decomposition");return {value,paths};
 }
 function bad(h,K,r){return h<=BigInt(r)?K!==D*h:K<=D*BigInt(r)}
 function atom(p,R,paths,U,h,K,mode,k,r,unforced,delta,lower){
 let m=p+2,all=bit(m)-1,A=R.map(x=>x.slice());for(const [u,v] of paths){ck(R[u][v],"forward reach");A[v][u]=true}closure(A);let G=scc(A),suffix=all,totalH=0n,totalK=0n,found=false,free=bit(p)-1;
 for(let i=0;i<G.length;i++){let g=G[i],C=mask(g);suffix^=C;let V=((U|bit(p))&C)|suffix;ck(on(V,p)&&!on(V,p+1),"valid atom fixed bits");if(i<G.length-1)ck(h[suffix&free]===0n&&K[suffix&free]===0n,"zero separator");
 let mass=0n,end=new Set();for(const [u,v,c] of paths){ck(on(C,u)===on(C,v),"unsplit path");if(on(C,u)){mass+=c;end.add(u);end.add(v)}}
 totalH+=h[V&free];totalK+=K[V&free];if(mode==="ref")ck(h[V&free]>=mass,"reference partial lower");else ck(K[V&free]>=mass,"candidate full lower");
 let Z=0;for(const a of g)for(let b=0;b<m;b++)if(!on(C,b)&&R[a][b])Z|=bit(b);
 let W=((U|bit(p))&C)|Z;ck(on(W,p)&&!on(W,p+1),"canonical fixed bits");ck(h[W&free]===h[V&free]&&K[W&free]===K[V&free],"canonical equality");stats.canonicalBackgroundChecks++;
 if(!on(C,p)&&!on(C,p+1))for(let B=0;B<bit(p);B++){let z=B|bit(p);if((z&C)===0&&(z&Z)===Z&&h[B]===0n&&K[B]===0n&&h[(z|C)&free]===0n&&K[(z|C)&free]===0n){let Y=z|((U|bit(p))&C);ck(h[Y&free]===h[W&free]&&K[Y&free]===K[W&free],"background invariance");stats.canonicalBackgroundChecks++}}
 if(mass>0n){stats.atomChecks++;stats.maxActiveAtom=Math.max(stats.maxActiveAtom,g.length);if(on(C,p)||on(C,p+1))stats.forcedAtomChecks++;if(on(C,p)&&on(C,p+1))stats.constantMergedAtoms++;
 for(const z of g){ck([...end].some(a=>[...end].some(b=>R[a][z]&&R[z][b])),"endpoint interval hull")}
 if(unforced){ck(!on(C,p)&&!on(C,p+1),"unforced positive atom");ck(g.length<=end.size*(delta+1),"degree atom bound");stats.degreeBoundChecks++}
 if(lower?((h[W&free]<=BigInt(r)&&K[W&free]<D*h[W&free])||(h[W&free]>BigInt(r)&&K[W&free]<=D*BigInt(r))):(h[W&free]<=BigInt(r)&&K[W&free]>D*h[W&free]))found=true;
 }
 }
 ck(totalH<=h[U]&&totalK<=K[U],"superadditivity");if(mode==="cand")ck(totalK===K[U],"candidate exact conservation");else ck(totalH>=k,"partial flow captured");
 ck(found,"canonical atom witness");stats.localWitnessChecks++;
 }
 function model(p,n,H,nc,C,rs){
 stats.models++;stats.maxPorts=Math.max(stats.maxPorts,p);let ht=tables(n,p,H),ct=tables(nc,p,C),h=ht.T,K=ct.T,th=trim(n,p,H),tc=trim(nc,p,C),hh=tables(n,p,th.e).T,KK=tables(nc,p,tc.e).T,free=bit(p)-1;
 for(let U=0;U<=free;U++){ck(h[U]===hh[U]&&K[U]===KK[U],"trim preservation");stats.activeTrimChecks++}
 ck(h.some(x=>x===0n)&&K.some(x=>x===0n),"normalized");
 let J=Array.from({length:p+2},(_,i)=>Array.from({length:p+2},(_,j)=>th.R[i][j]||tc.R[i][j]));
 let blocks=weak(J).map(g=>mask(g)&free).filter(x=>x!==0),ha=h.indexOf(0n),ka=K.indexOf(0n),same=h.every((v,U)=>(v===0n)===(K[U]===0n));
 for(let U=0;U<=free;U++){ck(h[U]===blocks.reduce((a,B)=>a+h[(U&B)|(ha&~B)],0n)&&K[U]===blocks.reduce((a,B)=>a+K[(U&B)|(ka&~B)],0n),"joint additive");stats.jointBlockAdditivityChecks++}
 for(const r of rs){let global=h.some((x,U)=>bad(x,K[U],r));let local=K[ha]!==0n||blocks.some(B=>h.some((x,U)=>(U&~B)===(ha&~B)&&bad(x,K[U],r)));ck(global===local,"joint block full fidelity");stats.jointBlockFidelityChecks++}
 if(!same)return;
 let unforced=h[0]===0n&&h[free]===0n;if(unforced)stats.unforcedCommonZeroModels++;else stats.forcedCommonZeroModels++;
 let R=th.R.slice(0,p+2).map(a=>a.slice(0,p+2));for(let i=0;i<p+2;i++){R[p+1][i]=true;R[i][p]=true}closure(R);
 let adj=Array.from({length:p},(_,i)=>Array.from({length:p},(_,j)=>j).filter(j=>i!==j&&(R[i][j]||R[j][i]))),delta=Math.max(0,...adj.map(x=>x.length));if(unforced)stats.maxDegree=Math.max(stats.maxDegree,delta);
 for(const r of rs){let kMax=BigInt(r+1),global=h.some((x,U)=>bad(x,K[U],r));
 for(let U=0;U<=free;U++){if(!bad(h[U],K[U],r))continue;
 let lower=h[U]>BigInt(r)||K[U]<D*h[U];
 if(lower){stats.lowerErrors++;let k=h[U]<kMax?h[U]:kMax;ck(k>0n,"positive lower target");let F=flow(n,p,th.e,U,k);stats.partialFlows++;ck(F.value===k,"partial integer flow");atom(p,R,F.paths,U,h,K,"ref",k,r,unforced,delta,true)}
 else {stats.upperErrors++;let F=flow(nc,p,tc.e,U,null);stats.fullCandidateFlows++;ck(F.value===K[U],"candidate maxflow");
 if(unforced){let cover=new Set(),cut=ht.W[U],cross=th.e.filter(([u,v])=>on(cut,u)&&!on(cut,v));ck(BigInt(cross.length)<=h[U],"integer crossing support");
 for(const [a,b] of cross){let A=[],B=[];for(let i=0;i<p;i++){if(on(U,i)&&th.R[i][a])A.push(i);if(!on(U,i)&&th.R[b][i])B.push(i)}if(A.length&&B.length){ck(A.length<=delta&&B.length<=delta,"pair cover degree");for(let x of [...A,...B])cover.add(x)}}
 let end=new Set();for(const [u,v] of F.paths){ck(cover.has(u)&&cover.has(v),"candidate endpoints in integer cut cover");end.add(u);end.add(v)}
 ck(BigInt(end.size)<=2n*h[U]*BigInt(delta),"endpoint bound");stats.endpointCoverChecks++}
 atom(p,R,F.paths,U,h,K,"cand",F.value,r,unforced,delta,false)}
 }
 if(unforced){let M=Math.min(p,Math.max(2*(r+1)*(delta+1),2*r*delta*(delta+1))),sets=new Set(),todo=[];for(let i=0;i<p;i++){sets.add(bit(i));todo.push(bit(i))}let found=false;
 for(let z=0;z<todo.length;z++){let B=todo[z],sz=0,Z=0;for(let i=0;i<p;i++)if(on(B,i)){sz++;for(let j=0;j<p;j++)if(!on(B,j)&&R[i][j])Z|=bit(j)}
 for(let X=B;;X=(X-1)&B){if(bad(h[Z|X],K[Z|X],r))found=true;if(X===0)break}
 if(sz<M)for(let i=0;i<p;i++)if(on(B,i))for(let j of adj[i])if(!on(B,j)){let B2=B|bit(j);if(!sets.has(B2)){sets.add(B2);todo.push(B2)}}}
 ck(global===found,"bounded-degree algorithm");stats.localSearchComparisons++}
 }
 }
 for(let z=0;z<120;z++){let p=2+rand(5),n=p+2+rand(3),H=[],C=[],forced=z%2===1,anchor=bit(p);
 for(let i=0;i<n;i++)if(i!==p&&i!==p+1&&rand(2))anchor|=bit(i);
 for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&(forced?!(on(anchor,u)&&!on(anchor,v)):u!==p&&u!==p+1&&v!==p&&v!==p+1)&&rand(10)<3)H.push([u,v,BigInt(1+rand(4))]);
 for(const [u,v,c] of H){let zc=c*D;if(z%3===1)zc+=BigInt(rand(5));if(z%3===2)zc=BigInt(1+rand(4))*D+BigInt(rand(3));C.push([u,v,zc])}
 model(p,n,H,n,C,[0,1,2,3])}
 for(let r=1;r<=3;r++)for(let m=r+1;m<=6;m++)for(let f=0;f<2;f++){let p=m+1,H=[],C=[],z=p+2,y=m;
 for(let i=0;i<m;i++){H.push([i,y,1n]);C.push([i,z,D])}C.push([z,y,BigInt(r)*D]);if(f){H.push([y,p+1,BigInt(r+2)]);C.push([y,p+1,BigInt(r+2)*D])}model(p,p+2,H,p+3,C,[r])}
 for(let p=2;p<=10;p+=2){let H=[],C=[];for(let i=0;i<p-1;i++){let u=i%2?i+1:i,v=i%2?i:i+1;H.push([u,v,1n]);C.push([u,v,D+(i===0?1n:0n)])}model(p,p+2,H,p+2,C,[1,2])}
 {let p=5,H=[[p,0,1n],[1,p+1,1n]],C=[[p,0,D],[1,p+1,D],[1,0,D]];model(p,p+2,H,p+2,C,[1,2]);model(p,p+2,[[p,0,1n],[1,p+1,1n],[1,0,1n]],p+2,[[p,0,D],[1,p+1,D]],[1,2])}
 return stats
}
console.log(JSON.stringify(experiment(),null,2));
```
