# EC49 — Variable-horizon observer verification is coNP-complete with one auxiliary vertex

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External discrete Hall auxiliary model, not native physical transfer. Predecessor 2ab34629f0de1d58b36da027fe951e7dd094dbd0:research_notes/portable_direct/EC49_AFTER_GDZ_GENERAL_HORIZON_WITNESS_LATTICE_VERIFIER.md (blob 74bb8b8059b5b93695d632890f07a93e24cab064). Reuse its exact low/strict high criterion and fixed-r verifier; GDZ rational witness Theorem A at 390377a8b5e52feaec0375f686cb3029928bbce6:research_notes/portable_direct/EC49GDZ_RATIONAL_WITNESS_AND_SPARSE_PARTITION_VERIFIER.md (blob 563dcf9e92d36db8a36599fe73aee423383599af). Frozen seed 20261128, 350 models, 1002 query locations and trajectories unchanged; no frozen replay. New deterministic exhaustive supplementary domain below, not an alteration of frozen inputs. BRC16943 original archive bytes not newly verified; historical physical frontier 25<=M14<=27, next structure 2046 unchanged.

Behavioral sources: global canonical main 798572c82caa13437dec3b3666cccbb9b755b5af (entry pair checked against immutable SHA; P000 V4 projection canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc); EM current normative 123bd4fd86ae4e58a6c7fb404da80a3cb5f168d1. Read P000 V5, ACTIVE worldview, joint preservation, heartbeat and residual position, portable protocol and method. Transport authenticated but own private research identity not confirmed; independent portable derivation, no shared CLAIM or replacement identity. Activity and canonical integration pending. Topic query r4-20261130-0034Z-ec49as-topic SUCCEEDED at 00:34:56Z; RS-EC49AS publication directory absent at that exact Source, no native owner evaluation by that query. Owner filtered query r4-20261130-0034Z-leased SUCCEEDED; snapshot INV-1901aab87e52318a56fc4fadb1f2d314 as of 2026-11-30T00:36:25.604415Z, same Source, 550 tasks (347 NEEDS_DISPATCH,145 COMPLETE,38 BLOCKED,20 DORMANT), LEASED tasks empty, next_cursor null, event digest 6ada23d68be393fd1081bf691be36863861f4e7975248a10025cc94307fe764a. This is bounded/as-of control evidence, not authority.

## 1. Decision problem and theorem

Input: explicit legal rooted Hall model h on k terminals, finite directed candidate graph with nonnegative rational capacities, source and sink, and integer horizon r>=0 encoded as part of input. Let Phi(U) be the minimum graph cut with terminal source side U, K(U)=Phi(U)-Phi(empty). Test K=h when h<=r, and K>r when h>r. This criterion also enforces Phi(empty)=min Phi because h>=0. The stronger clipped criterion min(K,r+1)=min(h,r+1) is a separate problem for real/rational carriers.

Theorem: variable-r verification is coNP-complete, even for an explicitly expanded unweighted Hall label list with only unary and binary rooted supports, integer candidate capacities, at most ONE auxiliary vertex, and r and all capacity magnitudes polynomially bounded (so hardness persists under unary encoding). Moreover the construction guarantees exact equality on EVERY low state, K<=h everywhere, and all violations have h=r+1, K=r. Thus even when the lower-layer equalities are promised true, verifying the strict high separation is coNP-hard. The same reduction gives coNP-completeness for the stronger clipped criterion on this class.

Membership: a failing terminal subset U is a polynomial-length certificate. Compute h by explicit label counting (or weighted sums), Phi(U) and Phi(empty) by two exact rational-capacity mincuts, contracting forced terminals, and compare against r. Rational capacities scale by a common denominator whose bit length is at most the sum of input denominator bit lengths; exact maxflow is polynomial in bit length. Negative K is also detected. This proves complement in NP and hence verification in coNP. No need to supply a full auxiliary assignment certificate.

## 2. Reduction from CLIQUE

Take simple undirected graph G=(V,F) with n>=2, and target size 2<=s<=n. (CLIQUE remains NP-complete in this range; trivial other cases can be mapped to fixed answers.) Let d=n-1 and M=n^2+1, C=s-1. For U subset V write m=|U|, e(U) number of induced undirected edges. Define

    h0(U)= sum_{v in U}(M+d-deg_G(v)) + |delta_G(U)|
         = (M+d)m-2 e(U),
    h(U)=h0(U)+m.
    B=(M+d)s-s(s-1)=Ms+s(n-s),
    r=B+C.

This is a legal rooted Hall slack: for each undirected edge {v,w}, use two distinct unit labels with support {v,w}, one rooted at v, the other at w. Rooted violation count is |delta_G(U)|. Add a_v=M+d-deg(v)+1 units of nonnegative unary slack at v (permanent excluded support). Equivalently original Hall capacity c_v=deg(v)+a_v=M+d+1; the labels are the two indexed copies per edge, with the declared root allocation legal since c_v>=deg(v). Thus h(empty)=0 and h>=0. No negative weights, and unary slack can be expanded into O(n^3) unit labels as in the predecessor; every support is at most singleton after removing its root.

Candidate graph: use both directions of each undirected edge with unit capacity; an arc v->t of capacity M+d-deg(v) for each terminal; one new auxiliary z, arcs v->z of capacity 1 for every terminal v; arc z->t capacity C. Source is isolated (a valid s-t graph with all terminal assignments possible). Given U, the cut cost with z outside is h0(U)+m, and with z inside is h0(U)+C. Therefore Phi(empty)=0, K(U)=h0(U)+min(m,C)<=h(U).

If m<=C, K=h, so no violation. If m>=s, K=h0+C and h>K. Such a state is an observer violation exactly when K<=r: if K>r both are high, and if K<=r either h is low with unequal values or h is high with failure of strict separation.

If m>=s+1, h0>=Mm (each unary summand >=M and cut nonnegative), hence h0>=M(s+1)>B since M>s(n-s). So K>r. If m=s, K<=r iff h0<=B iff 2e(U)>=s(s-1). Simplicity of G gives equality exactly when U is an s-clique. At such a cut h0=B, K=r, h=r+1. At every other m>=s cut, h0>B or (at clique) h0=B, so h>=B+s=r+1, proving all low states are exact even on invalid instances.

Thus G contains an s-clique iff the candidate FAILS the observer criterion. The construction is polynomial, uses one auxiliary and 2|F|+2n+1 arcs, integer capacities O(n^2), r=O(n^3), and an explicitly polynomial-size Hall instance. The same proof applies to clipped integer values since high is equivalent to >=r+1 and all witnesses differ across the clipping boundary. CLIQUE NP-completeness and the complement mapping prove the theorem. QED.

This is verification hardness, not NP-hardness of the minimum-edge existence decision. The previous fixed-r verifier remains polynomial, but a uniform polynomial verification algorithm when r is part of the input would imply P=NP. No parameterized lower bound in r follows: r depends on n as well as s. This reduction does not claim that all large-horizon inputs are hard.

## 3. Variable-horizon synthesis upper bound

For explicitly described legal integer rooted Hall h, the existence problem for an arbitrary-real nonnegative directed auxiliary network with <=E edges preserving the horizon-r observer is in Sigma_2^P (r binary or unary). Reuse GDZ Theorem A: a feasible topology has same-topology rational capacities with O(E log(E+2)+log(r+1)) bits per edge and a common denominator. Remove isolated auxiliaries; at most k+2+2E vertices. If E binary exceeds the straightforward explicit weighted rooted-support graph bound, answer YES (root-to-label edge weight, label-to-support edges at least that weight, unary direct sink edges). Thus certificate length polynomial in the explicit model and r bit length. Existentially guess graph and rational capacities, universally quantify k-bit U, then deterministically verify exact low/strict high criterion using mincut as in section 1. This is a polynomial predicate. Fixed-r NP membership from predecessor is stronger in its own scope. Neither Sigma_2^P-hardness nor variable-r NP membership established.

## 4. Executed supplementary verification

Enumerate every simple labelled graph on n=2,3,4,5 vertices and every s=2..n. Enumerate each terminal subset and both possible states of z via exact integer arithmetic. Independently compute induced edge count and boundary cut + unary cost; check energy identity and equivalence of each mismatch to an s-clique. All integers small enough for exact JS number arithmetic and bitwise masks. The two z costs are evaluated analytically as the two explicit cut assignments; no actual maximum-flow solver executed. Domain complete for these n, not evidence for runtime scaling or independent review.

```javascript
const C={graphs:0,instances:0,terminalAssignments:0,auxiliaryAssignments:0,cliqueYes:0,invalid:0,mismatchAssignments:0,errors:0};
for(let n=2;n<=5;n++){
 const pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 const pop=u=>{let c=0;for(;u;u&=u-1)c++;return c};
 for(let g=0;g<2**pairs.length;g++){
  C.graphs++;const edges=pairs.filter((_,i)=>g>>i&1),deg=Array(n).fill(0);for(const [i,j] of edges){deg[i]++;deg[j]++}
  const M=n*n+1,d=n-1;
  for(let s=2;s<=n;s++){
   C.instances++;const cap=s-1,r=cap+(M+d)*s-s*(s-1);
   let yes=false,bad=false;
   for(let u=0;u<2**n;u++){
    C.terminalAssignments++;let m=pop(u),inside=0,cut=0,unary=0;
    for(let i=0;i<n;i++)if(u>>i&1)unary+=M+d-deg[i];
    for(const [i,j] of edges){let x=u>>i&1,y=u>>j&1;inside+=x*y;cut+=x^y}
    const h0=cut+unary,h=h0+m,K=Math.min(h0+m,h0+cap);C.auxiliaryAssignments+=2;
    const clique=m===s&&inside===s*(s-1)/2;
    const mismatch=h<=r?K!==h:K<=r;
    if(h0!==(M+d)*m-2*inside||mismatch!==clique){C.errors++;throw Error(JSON.stringify({n,g,s,u,h,K,r,clique,mismatch}))}
    if(clique)yes=true;if(mismatch){bad=true;C.mismatchAssignments++}
   }
   if(yes)C.cliqueYes++;if(bad)C.invalid++;if(yes!==bad)throw Error("bad reduction");
  }
 }
}
console.log(JSON.stringify(C));
```

Actual executed output (same code using text(C) instead of console.log): {"graphs":1098,"instances":4306,"terminalAssignments":134280,"auxiliaryAssignments":268560,"cliqueYes":1822,"invalid":1822,"mismatchAssignments":6720,"errors":0}.

## 5. Next scientific frontier

The generic fixed-r witness lattice and the present coNP-completeness theorem give a genuine fixed-versus-variable-horizon boundary. Next: seek efficient parameterized verification with dependence f(r)*poly(k+I+E), or prove parameterized hardness via a reduction with r bounded solely by the source parameter (the present reduction does not supply that). Separately, variable-r synthesis lower bounds and fixed-r=1 arbitrary-real quadratic representation lower bound remain open. The GDZ rational denominator bound and GDV robust precision obstruction remain available; no improvement of those bounds claimed here. Retain the original frozen physical inputs and do not repeat finished verifier experiments.
