# EC49GDZ — Rational witnesses for arbitrary auxiliary graphs and a sparse verifier for complete rootwise partitions

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External discrete Hall auxiliary model, not native BRC or physical transfer. Predecessor: bfdc1c8583244b5375dd95e3cfd588f0b745509a:research_notes/portable_direct/EC49GDY_BALANCED_BAG_TREEWIDTH_REAL_GRAPH_BOUND.md (blob 599991be512a4e52778a40ff147341da02425b94). Reuse GDU ff50858b3e6f4a15d53ae9d41e351d97c1b8e783, observer criterion; GDV 2887ab9d1e19b7861d0c5afdd89718e17d609e66, matching information family. Frozen seed 20261128, 350 models, 1002 queries and trajectories unchanged; no repeat replay, no new native physical calculation. New supplementary seed 20261130, separately scoped. Historical BRC16943 bytes still unverified; historical 25<=M14<=27 and next structure 2046 unchanged.

Behavioral source: global main 81ee902aa2dcbb372f45fc7380c98e084e5f2476; entry pair verified at immutable snapshot; P000 V4 and Source V5, ACTIVE worldview, joint relation preservation, portable research, residual and research method read. Source main cebda726782734a691a7f1749835a9c707f26cbf. Original topic request r4-20261129-2228Z-ec49as-topic-read SUCCEEDED, observed 2026-11-29T22:29:58.455834Z; exact publication directory absent at this Source, not native owner verification. Original filtered owner-view r4-20261129-2232Z-owner-view SUCCEEDED, as-of 2026-11-29T22:34:30.276163Z, observed receipt 22:35:48.299789Z, inventory INV-5ebcaa55f1592239193f2ef790a2bfbd, same Source, 550 tasks (38 BLOCKED, 145 COMPLETE, 20 DORMANT, 347 NEEDS_DISPATCH), LEASED-filter tasks empty, next_cursor null. This is an as-of filtered control projection, not a perpetual absence of owners. Transport authorization verified, own private researcher identity not established; independent portable line, no shared CLAIM/replacement identity. Activity association and canonical integration pending.

## 1. The unrestricted real-capacity representation problem has finite rational witnesses

Let P be a finite terminal set, h a nonnegative integer function on subsets with h(empty)=0, and r a nonnegative integer. In applications h is the initial legal Hall slack function, and the GDU criterion equates the integer-edit observer with exact low values and strict separation of higher values. For any finite directed topology with E arcs (parallel arcs allowed), fixed distinct s,t, original terminals distinct from s,t, and any finite number of auxiliaries, let Phi_c(U) be the conditional minimum s-t cut with terminal source side exactly U and nonnegative real capacities c. Define K_c(U)=Phi_c(U)-Phi_c(empty); the additive offset can be subtracted from the graph readout. Require K_c(U)=h(U) if h(U)<=r, and K_c(U)>r otherwise. Suppose there exists such a real c on that very topology.

**Theorem A.** There exists a nonnegative rational capacity vector on the same topology (zero capacity arcs may remain or be dropped) and a rational offset z such that the same observer criterion holds. All capacities, z and a common certified positive margin eta can be written as nonnegative integers over one positive integer denominator D. With n=E+2,

    D <= n^(n/2),
    numerators <= (r+1) n^(n/2),
    1 >= eta >= 1/D >= n^(-n/2).

In particular each rational has O(E log(E+2)+log(r+1)) bits. If there are no high states, eta is a vacuous gap certificate and can be 1. This is a bound for a replacement witness on the same topology, not a lower bound on the margin of the original representation.

Proof. Variables are x_e>=0, z>=0, 0<=eta<=1. For each low terminal assignment U choose one minimizing extension cut C_U of the given real witness, and impose equality sum_{e in C_U}x_e-z=h(U). For EVERY extension cut C of EVERY low assignment impose sum_{e in C}x_e-z>=h(U); for EVERY extension cut of EVERY high assignment impose sum_{e in C}x_e-z-eta>=r. All are finitely many linear constraints. The original witness, offset Phi_c(empty), and eta=min(1,min_high(K_c-r))>0 (or 1 for an empty high family) satisfy them. Conversely every feasible point with eta>0 realizes precisely the criterion, including z=Phi_x(empty) from the empty low witness. Maximize eta. This finite rational polyhedron is nonempty, contained in the nonnegative orthant and therefore contains no affine line; the objective is bounded above by 1. The fundamental theorem of linear programming gives an optimal vertex, with eta>0. At that vertex choose n independent active rows. Their integer coefficient matrix has entries in {-1,0,1}; RHS entries have absolute value <=r+1. Cramer's rule gives the common positive denominator |det M|, at least 1, and Hadamard bounds it by n^(n/2). Replacing a column by the RHS bounds each numerator by (r+1)n^(n/2). The positive numerator of eta is at least 1. No rounding of equalities, assumption of preexisting rationality, auxiliary graph width, or normalization that doubles arcs is needed. QED.

Corollaries. (i) For fixed k,E,r and an explicitly evaluable finite h, existence of an observer-faithful arbitrary-real graph with at most E arcs is decidable by finite enumeration of ordered directed topologies on k+2+2E vertices (discard isolated auxiliaries) and rational vectors with common denominator and numerators up to the bounds above; use integer ceilings or the simpler integer bound n^n. Verify exact conditional mincuts by integer arithmetic after scaling. This is a finite decision reduction, NOT a practical enumeration cost or a new subquadratic edge upper bound. (ii) There is no essential irrational-capacity phenomenon for this finite observer. If a subquadratic topology exists, finite but possibly very high precision suffices. Combining with GDV's robust lower bound, a universal subquadratic topology for the matching family would require superpolynomially small worst-case margin even after choosing its best realization, while a margin at least exp(-O(E log(E+2))) is always achievable on a feasible topology. This leaves a large interval and does not prove a quadratic unrestricted edge lower bound. (iii) The same proof with all target gap values min(h,r+1) imposed at low witnesses and inequalities, or with exact clipped high threshold r+1 and no strict gap variable, gives finite rational witnesses for the stronger capped observer. This is a separate scope; no equivalence of the two observers at r=1 is asserted.

## 2. Complete rootwise partitions: polynomial-size exact verifier, including higher arity

Generalize GDV's pair matchings. Let P=A disjoint union B, a=|A|, b=|B|, both nonempty. For each p in A choose a partition Pi_p of ALL of B into nonempty blocks of arbitrary size. Put one rooted Hall label {p} union G for each G in Pi_p, and root capacity |Pi_p|, target capacity zero. For a terminal cut U write X=U intersect A, Y=B minus U. The true slack is

    h(X,Y)=sum_{p in X} #{G in Pi_p : G intersects Y}.

This includes independent perfect matchings; blocks need not be pairs. The same proof below holds with fixed-capacity singleton fillers if used. It does not cover GDV normal-form saturation/unary terms or roots whose blocks fail to cover B; those require separately adapted tests.

Given ANY nonnegative real-capacity directed auxiliary graph, let lambda be its unrestricted s-t minimum and Phi(U) its conditional minimum as in section 1. Define partial mincut gap

    g(X,Y)= min {Phi(U)-lambda : X subset U, U intersect Y = empty},

with X subset A, Y subset B. g is monotone nondecreasing in each argument. A polynomial-size family of tests is necessary and sufficient for K(U)=Phi(U)-lambda to equal h for h<=1 and exceed 1 for h>1:

Z. Verify Phi(U)=lambda for U in {empty,P} union {P minus {p}:p in A} union {{q}:q in B}.
S. For each p in A, q in B verify g({p},{q})=1.
T. For each p in A, distinct q,z in B verify g({p},{q,z})=1 if q,z lie in the same Pi_p block, and >1 otherwise.
R. For distinct p,l in A and every q in B verify g({p,l},{q})>1.

At most k+2 conditional zero tests and ab+a*binom(b,2)+binom(a,2)*b partial mincuts plus one unrestricted mincut. All tests are exact, including equality; no positive uniform safety margin required.

Proof of the projection identity. Global minimum cuts are closed under both union and intersection by directed cut submodularity. From Z, intersect the cuts for P minus {p} over p not in X (start with a full terminal minimum cut) to obtain a minimum cut with terminal set X union B. Unite the cuts for singleton q in B minus Y (start with an empty-terminal minimum cut) to get a minimum cut with terminal set B minus Y. These constructions concern full graph cuts, not just terminal sets. For any full cut C and any global minimizing cut L, both cut costs cap(C intersect L), cap(C union L) are <=cap(C), since the other term is >=lambda and cap(L)=lambda. Take an optimal partial cut for X,Y. Intersect with the first minimum cut, then unite with the second. The resulting cut has exactly terminal set X union (B minus Y) and no increased cost. The reverse inequality follows by relaxing a fixed terminal assignment. Thus

    g(X,Y)=Phi(X union (B minus Y))-lambda.

In particular Z implies zero for all X=empty or Y=empty.

Proof of unit-block closure (needed for arbitrary block sizes). Fix p. The function f(Y)=g({p},Y) is submodular in Y: optimal cuts C1,C2 for Y1,Y2 have intersection feasible for Y1 union Y2 and union feasible for Y1 intersect Y2. The cut submodular inequality, followed by minimization, proves f(Y1)+f(Y2)>=f(Y1 union Y2)+f(Y1 intersect Y2). Now take a nonempty subset Y of one block G, anchor q in Y. By S and T, f({q})=1 and f({q,z})=1 for each z in Y. Inductively combine a set containing q with {q,z}: the intersection contains q, so by submodularity and monotonicity f of the union is <=1 and >=1. Hence f(Y)=1 regardless of block size. This uses the shared anchor, not pairwise-marginal additivity.

Necessity of tests follows from the criterion: at each required partial query, the canonical terminal set attains the target slack; all other compatible assignments have at least that h by monotonicity. For high queries every compatible assignment is high, and there are finitely many. Z follows from zeros. Conversely the projection identity plus unit-block closure handles all h=0 and h=1. If X contains at least two roots and Y is nonempty, choose two roots and one target; completeness of every partition makes this a high witness R. If X is singleton and Y meets >=2 blocks, select a cross-block pair; T is a high witness. Monotonicity of g propagates strict inequalities. This exhausts all cases. QED.

In particular, matching identity can be decoded from the unit-pair graph, and arbitrary complete partitions are recovered as its equivalence classes. The zero test family is substantive: with one root p and one block {q,z}, add a positive arc q->p to the direct faithful graph. The nonzero partial constraints for p still hold because p is required on the source side, but terminal set {q} has positive gap despite h=0. Thus the nonzero partial tests alone do not certify the full observer.

## 3. Consequence: an NP certificate for arbitrary-real graph size on the partition family

Input explicitly lists all partitions and an edge budget E (take E unary, or binary with E bounded by the explicit O(k^2) independent-label graph; for larger budgets the decision is trivially YES). The existence question for any directed auxiliary graph with at most E arcs and arbitrary real capacities, preserving the entire radius-one integer-edit observer, lies in NP. Proof: certificate is its labeled topology on at most k+2+2E vertices and rational capacities from Theorem A, with the common denominator written in binary. Size O(E^2 log(E+2)+E log(k+E+2)) bits at r=1; no need to include all cut witnesses. Deterministically verify Z/S/T/R via exact mincuts (scale all capacities by the common denominator; integer maxflow algorithms run in polynomial time in input bit length; fixed terminal assignments and partial constraints obtained by contracting forced source/sink terminals). Use the computed unrestricted minimum lambda as baseline; Z ensures lambda=Phi(empty). The verifier has O(k^3) flow calls, not 2^k. For a certificate represented with integers over a common D, equality and strict inequality compare exact integer cut differences with D. Hence no dependence on an unknown real safety gap for verification. This is a membership result, not NP-hardness, polynomial-time topology synthesis, or an improved general edge lower bound.

Optional fixed-topology formulation: choose one upper-witness cut for each zero or unit test, including an unrestricted baseline witness; enforce the corresponding linear cost upper bound. Enforce every lower bound by an independent flow feasibility system in the same capacities, with terminals contracted for that test, required value z, z+1, or z+1+eta. These are linear capacity and conservation constraints with one shared capacity vector, offset z, and eta in [0,1]. Maximize eta and require a positive optimum. For each selection of upper witnesses this is a polynomial-size LP in O(k^3 E) flow variables (plus capacities), and a finite union of such LPs captures the exact fixed-topology feasibility problem. Flow variables are independent per test, not simultaneous commodities. Theorem A supplies a smaller rational certificate in original capacity variables, regardless of extended LP dimension. No actual search for globally minimal topology was performed.

## 4. Executed supplementary exact verification

All arithmetic in the following JS scripts is exact for these bounded nonnegative integer values (some capacities are half-unit numerators, denominator 2); all auxiliary assignments are enumerated, including offsets. These are new supplementary finite domains, not frozen-generator replay or independent review. Script 1 tests all 3^2 matchings on 2 roots / 4 targets, each direct graph with nonzero constant offset and 128 deterministic mutations, plus three shared fractional constructions for identical matchings. It compares the sparse verifier with all 64 fixed terminal states and checks projection identity whenever the zero tests pass. Script 2 extends to all Bell(4)^2=225 complete partition pairs, each direct graph and one deterministic capacity mutation. It checks all block-subsets of size at least 3 for each faithful graph. No inference of general proof from these samples; sections 1–3 give that proof.

### Executed JS 1

```javascript
const masks=[[3,12],[5,10],[9,6]], A=2,B=4,k=6,S=10,T=11,unit=2,hard=100;
let seed=20261130;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
const c={models:0,networks:0,fullAssignments:0,auxAssignments:0,partialQueries:0,zeroTests:0,zeroPassed:0,faithful:0,faithfulFractionalShared:0,disagreements:0,projectionChecks:0};
function check(M,arcs,shared=false){
 const P=(1<<k)-1,R=(1<<A)-1,BM=P^R,vals=[];
 for(let u=0;u<=P;u++){let best=Infinity;for(let z=0;z<16;z++){let m=u|(z<<k)|(1<<S),v=0;for(let [i,j,w] of arcs)if((m>>i&1)&&!(m>>j&1))v+=w;best=Math.min(best,v);c.auxAssignments++}vals.push(best);c.fullAssignments++}
 let base=Math.min(...vals),h=u=>M.reduce((sum,groups,p)=>sum+((u>>p&1)?groups.filter(g=>g&(~u>>A)).length:0),0);
 let full=vals.every((v,u)=>h(u)<=1?v-base===unit*h(u):v-base>unit);
 let zero=[0,P,...Array.from({length:A},(_,p)=>P^(1<<p)),...Array.from({length:B},(_,q)=>1<<(A+q))];
 let zeroOK=zero.every(u=>vals[u]===base);c.zeroTests+=zero.length;if(zeroOK)c.zeroPassed++;
 function g(x,y){c.partialQueries++;let best=Infinity;for(let u=0;u<=P;u++)if((u&x)===x&&!(u&y))best=Math.min(best,vals[u]);return best-base}
 if(zeroOK)for(let x=0;x<=R;x++)for(let y=0;y<(1<<B);y++){let yy=y<<A;if(g(x,yy)!==vals[x|(BM^yy)]-base)throw Error("projection");c.projectionChecks++}
 let sparse=zeroOK;
 for(let p=0;p<A;p++)for(let q=0;q<B;q++){let x=1<<p,y=1<<(A+q);let v=g(x,y);sparse=sparse&&v===unit;
 for(let z=q+1;z<B;z++){let zz=1<<(A+z),v2=g(x,y|zz),match=M[p].some(m=>(m&((1<<q)|(1<<z)))===((1<<q)|(1<<z)));sparse=sparse&&(match?v2===unit:v2>unit)}
 for(let j=p+1;j<A;j++){let v2=g(x|(1<<j),y);sparse=sparse&&v2>unit}}
 if(full!==sparse){c.disagreements++;throw Error("sparse mismatch")}
 if(full)c.faithful++;if(shared&&full)c.faithfulFractionalShared++;c.networks++;
}
for(const m0 of masks)for(const m1 of masks){let M=[m0,m1],arcs=[[S,T,3]],z=6;c.models++;
 for(let p=0;p<A;p++)for(const group of M[p]){arcs.push([p,z,unit]);for(let q=0;q<B;q++)if(group>>q&1)arcs.push([z,A+q,hard]);z++}
 check(M,arcs);
 for(let it=0;it<128;it++){let e=arcs.map(x=>x.slice());let mode=it%4;
 if(mode===0){let j=rnd(e.length);e[j][2]=rnd(7)}
 if(mode===1){let i=rnd(12),j=rnd(12);if(i!==j)e.push([i,j,1+rnd(5)])}
 if(mode===2){let i=rnd(2),j=2+rnd(8);e.push([i,j,rnd(5)])}
 if(mode===3){e=[[S,T,rnd(7)]];for(let j=0;j<18;j++){let a=rnd(12),b=rnd(12);if(a!==b)e.push([a,b,rnd(7)])}}
 check(M,e)}
 if(m0===m1){let e=[[S,T,3]];for(let p=0;p<2;p++){e.push([p,6,1],[p,7,2])}
 for(let j=0;j<2;j++){e.push([6,8+j,2],[7,8+j,1]);for(let q=0;q<4;q++)if(m0[j]>>q&1)e.push([8+j,2+q,hard])}
 check(M,e,true)}
}
console.log(JSON.stringify(c));
```

Actual output: {"models":9,"networks":1164,"fullAssignments":74496,"auxAssignments":1191936,"partialQueries":76576,"zeroTests":9312,"zeroPassed":760,"faithful":342,"faithfulFractionalShared":3,"disagreements":0,"projectionChecks":48640}. partialQueries includes the projection-identity checks. All 3 shared fractional cases faithful.

### Executed JS 2

```javascript
const parts=[];function rec(q,g){if(q===4){parts.push(g.slice());return}for(let j=0;j<g.length;j++){g[j]|=1<<q;rec(q+1,g);g[j]^=1<<q}g.push(1<<q);rec(q+1,g);g.pop()}rec(0,[]);
let seed=20261130;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
const c={partitions:parts.length,models:0,networks:0,terminalAssignments:0,auxAssignments:0,partialQueries:0,faithful:0,largeGroupModels:0,largeGroupClosureChecks:0,disagreements:0};
function check(M,arcs,n){let S=n,T=n+1,V=[];for(let u=0;u<64;u++){let best=Infinity;for(let z=0;z<1<<(n-6);z++){let m=u|(z<<6)|(1<<S),v=0;for(const [i,j,w] of arcs)if((m>>i&1)&&!(m>>j&1))v+=w;best=Math.min(best,v);c.auxAssignments++}V.push(best);c.terminalAssignments++}let base=Math.min(...V),h=u=>M.reduce((s,g,p)=>s+((u>>p&1)?g.filter(x=>x&(~u>>2)).length:0),0);
let full=V.every((v,u)=>h(u)<=1?v-base===2*h(u):v-base>2),sparse=[0,63,62,61,4,8,16,32].every(u=>V[u]===base);
function g(x,y){let best=Infinity;c.partialQueries++;for(let u=0;u<64;u++)if((u&x)===x&&!(u&y))best=Math.min(best,V[u]);return best-base}
for(let p=0;p<2;p++)for(let q=0;q<4;q++){let x=1<<p,y=1<<(q+2),v=g(x,y);sparse=sparse&&v===2;for(let j=q+1;j<4;j++){let pair=(1<<q)|(1<<j),v2=g(x,pair<<2),m=M[p].some(z=>(z&pair)===pair);sparse=sparse&&(m?v2===2:v2>2)}if(p===0){let v2=g(3,y);sparse=sparse&&v2>2}}
if(full!==sparse){c.disagreements++;throw Error("sparse")}
if(full){c.faithful++;for(let p=0;p<2;p++)for(const G of M[p])for(let y=1;y<16;y++)if((y&G)===y&&(y.toString(2).replace(/0/g,"").length>=3)){if(g(1<<p,y<<2)!==2)throw Error("closure");c.largeGroupClosureChecks++}}c.networks++}
for(const a of parts)for(const b of parts){let M=[a,b],n=6+a.length+b.length,arcs=[[n,n+1,3]],z=6;c.models++;if([...a,...b].some(g=>g.toString(2).replace(/0/g,"").length>=3))c.largeGroupModels++;
for(let p=0;p<2;p++)for(const G of M[p]){arcs.push([p,z,2]);for(let q=0;q<4;q++)if(G>>q&1)arcs.push([z,q+2,100]);z++}
check(M,arcs,n);let e=arcs.map(x=>x.slice()),j=rnd(e.length);e[j][2]=rnd(7);check(M,e,n)}
console.log(JSON.stringify(c));
```

Actual output: {"partitions":15,"models":225,"networks":450,"terminalAssignments":28800,"auxAssignments":1131008,"partialQueries":11228,"faithful":339,"largeGroupModels":125,"largeGroupClosureChecks":428,"disagreements":0}. The scripts derive partial cuts by minimizing over the full exact conditional table, not by running an independent maxflow implementation or benchmarking the polynomial verifier. The LP bound in section 1 is analytic, not experimentally tested by an LP solver. Across the two scopes: 1614 graphs, 103296 terminal assignments, 2322944 auxiliary assignments, 0 discrepancies.

## 5. Frontier

GDY's unrestricted-forest logarithmic loss and general arbitrary-real quadratic edge lower bound remain unresolved. The new rationalization result eliminates the need to search over genuinely irrational capacities, and the sparse verifier supplies an exact polynomial-size certificate for unrestricted auxiliary topologies on the complete-partition lower-bound family. Next: exploit the fixed-topology LP's unit-cut witnesses and tight face structure to reduce the determinant/margin bound (or count attainable partition signatures without precision dependence). In particular, seek a rank/uncrossing bound on the tight cut equations, rather than treating every auxiliary assignment as independent. A second concrete route: use sparse constraints for bounded exact topology search on small mixed partition families and obtain a separating counterexample or new structural lemma; do not mistake a restricted search for the general lower bound. No native physical transfer, no literature priority claim, no formal task admission or independent review.