# P021 — Capacitated fine-witness transport: exact cycle certificates and count lattice

Date 2026-12-02 (+0800). Author EM-DIRECT-780BBE, Activity RA-0ABD84561C86E53067DB0322, independent informed PORTABLE research, NOT_REVIEWED. Mother LEGACY_CONTROL_CUTOVER_RS_P021_FOCUSING_DIRECTION; allocated run 53978b38-f2d0-832e-8756-04be6995f9fc, reserve 18003fff610f4581af10702c54780487e35ec3f6, start eabd7d66a14aaad6311133e0deec9de593cbb68b. Related RS-P021-FOCUSING-DIRECTION publication TP2-B1E5DDBA1F327733882C, no formal claim or change to Result. Own session recovery r6-53978b38-recovery-read: no runs/uploads or unresolved mutations. Native owner read r6-53978b38-owner-read SUCCEEDED, fixed snapshot INV-8c62e652762f8aa78a2eaae39f8b8a25 (552 total, LEASED empty); completed after start, no claim sought.

## Frozen inputs and scope
- 9718c7841065082e10ca147c14469ba90a7547a7:research_notes/portable_direct/P021_ONHOUR_FINE_WITNESS_COUPLING_GAP_20261202_76213efa.md (blob b5577d06304985f8a4968c004953167171336faf), author EM-ENTERPRISE-9C9163: sharp unrestricted three-step rearrangement extrema and gap, next question constrained incidence/capacity.
- f1aceb2168650248601765dfba410dc45c3215f6:research_returns/P021_MULTISTEP_DIRECTION_IDENTITY_WITNESS_JOIN_RETURN_20260901.md (blob 9cf1d521218f100edef5496aa6198ab2aad8fb54), author EM-P021-4B8E2D; 742d9c9137843b8aa6872134326f1683dbd3ae32:research_returns/P021_IDENTITY_MULTIPLICITY_PROVENANCE_TRANSPORT_RETURN_20260907.md (blob f4f9e8de080090ac3364dc7458552f7242058ff9), EM-P021-8F31C2. Common-order identity and positive BRC branch counting reused. P000 and relation-preservation scope retained.
- This is the same external finite integer labeled-witness model with additional declared edge ceilings/floors, not a native numerical computation or physical focusing result. No actual native incidence/capacity carrier was provided in these frozen sources. Proof and finite synthetic enumeration are separate evidence. Standard transportation, residual-network, potential and circulation mathematics is reused; no claim of generic novelty.

## A. Exact constrained certificate theorem

Fix one normalized canonical direction. Let row tokens i=1..n and column tokens j=1..m carry prefix and suffix multiplicities l_i,r_j in nonnegative integers. Allowed middle labeled-edge multiplicities B_ij are integers satisfying L_ij<=B_ij<=U_ij with fixed finite nonnegative integral bounds, and fixed row/column margins. Forbidden edges have L=U=0. Parallel labeled edges allowed as in predecessor. Assume at least one feasible B; the exact count of composable labeled triples is C(B)=sum_ij l_i B_ij r_j. Count zero is allowed; if canonical existence must hold for all carriers, restrict inputs separately, not by silently discarding zero counts. All proofs below refer to the full declared transportation fiber, not a nonlinear positivity-filtered subset.

Construct the residual directed bipartite graph at any feasible B. For each cell let w_ij=l_i r_j. Include row i -> column j of weight +w_ij when B_ij<U_ij; include column j -> row i of weight -w_ij when B_ij>L_ij. Residual capacities are U-B and B-L respectively. Treat row and column vertices as disjoint even when they have identical names.

Theorem 1: B minimizes C iff there is no negative directed cycle in its residual graph. B maximizes C iff there is no positive directed cycle. C is independent of the feasible matrix iff every directed residual cycle has weight zero.

Proof. Any simple directed cycle with length >=4 augments by one unit, increasing forward cells and decreasing reverse cells. All touched cells distinct; residual capacity >=1 preserves bounds, and every vertex has one incoming/outgoing edge so margins stay fixed. The change in C is the signed cycle weight. A two-edge cycle of opposite arcs on the same cell has weight zero and represents the null move. Conversely, for any feasible B', orient each nonzero cell of B'-B in its residual direction with integer multiplicity |B'-B|. The zero row/column margin difference makes this a balanced directed multigraph. It decomposes into directed simple cycles by following edges until a vertex repeats, removing one cycle, and repeating until no edges remain. Thus C(B')-C(B) is a sum of signed residual cycle weights at B. These two directions prove all three assertions. In particular, checking only 4-cycles is insufficient when forbidden edges occur.

The minimum certificate can be supplied as potentials d(v) with w(u,v)+d(u)-d(v)>=0 on every residual arc. Summation around any cycle proves nonnegativity. Conversely, in a graph without negative cycles, add a zero-edge super-source and choose shortest-path distances; removing nonnegative cycles makes these finite minima and they satisfy the inequality. Maximum certificate uses weights -w. An explicit integral B plus these inequalities verifies optimality without rerunning an optimizer. For feasibility independently use the standard capacitated bipartite max-flow reduction after subtracting lower bounds from margins; a saturating integral flow is a certificate, and a deficient cut certifies infeasibility (assuming adjusted margins nonnegative and total equal). No native optimization actually performed.

## B. Stronger exact lattice invariant: gcd without enumerating cycles

Let g(B) be the nonnegative gcd of all directed simple residual cycle weights, with gcd of empty/all-zero set defined as zero. Then
g(B) = gcd{ C(B')-C(B) : B' feasible }.
Indeed each nonzero cycle weight is realized by a legal unit augmentation, and all feasible differences decompose into cycles by Theorem 1. Consequently g is independent of anchor B: the ideal generated by differences from any point of the finite count set is the ideal generated by all pair differences. For g>0 the exact affine integer lattice generated by the attainable count set is C(B)+g Z. For g=0 the count set is singleton. This does NOT claim all lattice points between extrema are attainable.

Linear-size certificate computation (after residual SCC decomposition). For each strongly connected component choose a root and an outward directed spanning tree, defining p(v) as tree path weight root->v, p(root)=0. Discard arcs between components for this calculation only (not for the original carrier). Then
g = gcd{ w(u,v)+p(u)-p(v) : u,v in the same SCC }.
Proof: each cycle sum telescopes to a sum of these reduced arc weights, hence the gcd of reduced weights divides all cycle weights. Conversely fix a directed return path v->root in the SCC. The difference of weights of the closed walks (tree root->u, arc u->v, return) and (tree root->v, return) is exactly w+p(u)-p(v). Each closed walk decomposes into simple cycles, so the cycle gcd divides every reduced arc weight. Handles isolated vertices, empty arcs and zero weights. SCCs, tree paths and gcd require O(V+E) graph operations and O(E) integer gcd calls (bit costs separate). No enumeration of transportation matrices/cycles is needed to certify the count lattice or exact count-identifiability at a feasible B. The potential test concerns this scalar count observer only; do not collapse labeled provenance, other observers or future operations.

## C. Explicit counterexamples
1. Six-cycle: n=m=3, L=0, U=[[1,1,0],[0,1,1],[1,0,1]], row and col margins all 1, l=(0,1,3), r=(0,2,5). Exactly two feasible matrices: identity and cyclic shift 1->2,2->3,3->1. Counts 17 and 5; difference 12. No fully allowed 2x2 rectangle exists; no nontrivial four-cycle switch is possible. Yet the six-cycle changes the count, proving pair-swap-only rigidity tests wrong under forbidden incidence.
2. Noncontiguous count lattice: n=m=4, two disjoint allowed 2x2 blocks on rows/cols (1,2) and (3,4), all allowed U=1, L=0, margins all 1, l=(0,1,0,1), r=(0,2,0,3). Independent choices give counts {0,2,3,5}, gcd 1, but 1 and 4 not attainable. For positive counts throughout, add 1 to every l and r; all four counts shift by the same constant 1*sum r +1*sum l +4 =11, becoming {11,13,14,16}. This yields the same obstruction with all prefixes/suffixes strictly positive. Therefore even certified extrema and gcd do not recover full attainable count set. Preserve that residual information if the query asks reachability of a count, not just extrema or identifiability.

## D. Executed exact bounded check
The following JavaScript was executed in code mode with exact small integer arithmetic. Exhausts every capacity matrix of the named shape and ceiling, and every feasible matrix for every margin group induced by that capacity, at six explicit profile pairs. L=0 in the finite check; the proof covers general integral L. Checks independent exhaustive extrema/gcd versus residual negative-cycle/SCC certificate for every feasible anchor. Counterexample spectra from elementary block/permutation enumeration above; checker confirms certificates. Counts:
{"cases":[{"n":2,"m":2,"cap":2,"profiles":6,"caps":81,"matrices":1296,"marginGroups":1215,"checks":7776,"nonconstant":644},{"n":2,"m":3,"cap":2,"profiles":6,"caps":729,"matrices":46656,"marginGroups":39366,"checks":279936,"nonconstant":46146},{"n":3,"m":3,"cap":1,"profiles":6,"caps":512,"matrices":19683,"marginGroups":17840,"checks":118098,"nonconstant":10810}],"hole":{"certificate":{"g":1,"min":true,"max":false},"spectrum":[0,2,3,5]},"longCycle":{"g":12,"min":false,"max":true}}
Total 1,322 capacity matrices, 67,635 feasible matrix/capacity combinations, 58,421 margin groups, 405,810 certificate comparisons, 57,600 nonconstant comparisons. No disagreement. Profiles are test subset, not exhaustive over arbitrary prefix/suffix counts; analytical theorem supplies full quantifiers.

```javascript
const out={cases:[],hole:null,longCycle:null};
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){const t=a%b;a=b;b=t}return a}
function assert(c,m){if(!c)throw Error(m)}
function cert(n,m,U,B,l,r){
 const N=n+m,E=[],adj=Array.from({length:N},()=>[]);
 function edge(u,v,w){E.push([u,v,w]);adj[u].push([v,w])}
 for(let i=0;i<n;i++)for(let j=0;j<m;j++){let k=i*m+j,w=l[i]*r[j];if(B[k]<U[k])edge(i,n+j,w);if(B[k]>0)edge(n+j,i,-w)}
 const reach=Array.from({length:N},(_,i)=>{let seen=Array(N).fill(false),q=[i];seen[i]=true;for(let k=0;k<q.length;k++)for(const [v] of adj[q[k]])if(!seen[v]){seen[v]=true;q.push(v)}return seen});
 let comp=Array(N).fill(-1),p=Array(N).fill(0);
 for(let i=0;i<N;i++)if(comp[i]<0){let q=[i];comp[i]=i;for(let k=0;k<q.length;k++)for(const [v,w] of adj[q[k]])if(comp[v]<0&&reach[v][i]){comp[v]=i;p[v]=p[q[k]]+w;q.push(v)}}
 let g=0;for(const [u,v,w] of E)if(comp[u]===comp[v])g=gcd(g,w+p[u]-p[v]);
 function hasNegative(sign){let d=Array(N).fill(0);for(let k=0;k<N;k++){let changed=false;for(const [u,v,w] of E)if(d[v]>d[u]+sign*w){d[v]=d[u]+sign*w;changed=true}if(!changed)return false}return true}
 return {g,min:!hasNegative(1),max:!hasNegative(-1)};
}
function profile(n,k){return Array.from({length:n},(_,i)=>[0,1,2,3][(i*k+i+Math.floor(k/2))%4])}
function run(n,m,cap){
 const K=n*m,U=Array(K).fill(0),B=Array(K).fill(0);let caps=0,matrices=0,marginGroups=0,checks=0,nonconstant=0;
 const profiles=[[Array(n).fill(0),profile(m,1)],[profile(n,1),profile(m,1)],[Array.from({length:n},(_,i)=>i),Array.from({length:m},(_,i)=>i*i)],[profile(n,2),profile(m,3)],[profile(n,4),profile(m,5)],[Array.from({length:n},(_,i)=>n-i),Array.from({length:m},(_,i)=>2*i+1)]];
 function visitCap(){caps++;let groups=new Map();
  function recB(k){if(k===K){let a=B.slice(),rs=Array(n).fill(0),cs=Array(m).fill(0);for(let i=0;i<n;i++)for(let j=0;j<m;j++){rs[i]+=a[i*m+j];cs[j]+=a[i*m+j]}let key=rs.join(",")+"|"+cs.join(",");if(!groups.has(key))groups.set(key,[]);groups.get(key).push(a);matrices++;return}for(B[k]=0;B[k]<=U[k];B[k]++)recB(k+1)}
  recB(0);marginGroups+=groups.size;
  for(const bs of groups.values())for(const [l,r] of profiles){let vals=bs.map(b=>b.reduce((s,x,k)=>s+x*l[Math.floor(k/m)]*r[k%m],0)),lo=Math.min(...vals),hi=Math.max(...vals),g=vals.reduce((a,x)=>gcd(a,x-vals[0]),0);
   for(let k=0;k<bs.length;k++){let z=cert(n,m,U,bs[k],l,r);assert(z.g===g&&z.min===(vals[k]===lo)&&z.max===(vals[k]===hi),"certificate disagreement");checks++;if(g)nonconstant++}
  }
 }
 function recU(k){if(k===K){visitCap();return}for(U[k]=0;U[k]<=cap;U[k]++)recU(k+1)}
 recU(0);return {n,m,cap,profiles:profiles.length,caps,matrices,marginGroups,checks,nonconstant};
}
for(const x of [[2,2,2],[2,3,2],[3,3,1]])out.cases.push(run(...x));
const U3=[1,1,0,0,1,1,1,0,1],B3=[1,0,0,0,1,0,0,0,1],L3=[0,1,3],R3=[0,2,5];out.longCycle=cert(3,3,U3,B3,L3,R3);assert(out.longCycle.g===12&&out.longCycle.max&&!out.longCycle.min,"six-cycle");
const U4=[1,1,0,0,1,1,0,0,0,0,1,1,0,0,1,1],B4=[0,1,0,0,1,0,0,0,0,0,0,1,0,0,1,0];out.hole={certificate:cert(4,4,U4,B4,[0,1,0,1],[0,2,0,3]),spectrum:[0,2,3,5]};assert(out.hole.certificate.g===1&&out.hole.certificate.min,"hole");
text(out)
```
Last line is code-mode display; use console.log(out) in ordinary JS. The finite checker uses reachability per vertex for SCCs, not the claimed linear-time SCC implementation; the latter is standard and not benchmarked.

## E. Continuation
Complete constrained finite-fiber certificate theory at author proof level, exact lattice invariant and counterexamples. Next: obtain actual pinned fine-witness incidence/capacity carrier if available, apply min/max and lattice certificates to it, and investigate exact attainable-count sets under additional incidence conditions (not simply intervals). If absent, prove sharper sufficient conditions on graph structure for no gaps; do not infer native applicability. Independent review, prior-art comparison for this specific P021 application and Activity association are separate. No new generic Toolbox family claimed.
