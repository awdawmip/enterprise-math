# EC49 — A cut–flow witness parameterized verifier on bounded joint treewidth

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External discrete Hall model, not native X6 physical transfer. Immutable predecessor 0cb7e474c46effd9050bf51852d8b81bbbeafde6:research_notes/portable_direct/EC49_VARIABLE_HORIZON_VERIFICATION_CONP_COMPLETE.md (blob fe3c91e08b40072e7a038faa404d26802699e419). Reuse its exact low/strict high criterion and its coNP-completeness result; the reduction there does not settle parameterized hardness in r. Earlier general fixed-r witness lattice: 2ab34629f0de1d58b36da027fe951e7dd094dbd0:research_notes/portable_direct/EC49_AFTER_GDZ_GENERAL_HORIZON_WITNESS_LATTICE_VERIFIER.md. Frozen seed 20261128, 350 models, 1002 query locations and trajectories unchanged; no replay and no repinning. The new supplementary small graph instances use seed 20261130 and are explicitly separate. BRC16943 archive bytes not recovered in this run; historical native frontier 25<=M14<=27 and next structure 2046 unchanged.

Normative reads: account canonical 9878868e28c07b4224ec1c9635f24a85e1da14e1 (both entries checked at immutable ref; P000 V4 projection checked against canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, ACTIVE worldview, research entry/method, journal, identity rules). Project normative 560c8944c2c706c84be3dc242b5620c34ece9e0a (P000 V5, heartbeat, residual position, joint preservation, portable and continuation protocols and method). Actual authenticated transport, own private research identity unconfirmed; independent portable derivation, no shared CLAIM, replacement identity or task publication. Activity and canonical integration remain separate pending items. Topic request r4-20261130-0133Z-ec49as-topic SUCCEEDED at 2026-11-30T01:33:41.622747Z; RS-EC49AS publication directory absent at exact Source, not an owner evaluation. Filtered LEASED inventory request r4-20261130-0133Z-leased SUCCEEDED; snapshot INV-d2f9d6b08b1632719542e1faf980236d as of 2026-11-30T01:34:17.230548Z, same Source, 550 tasks (347 NEEDS_DISPATCH,145 COMPLETE,38 BLOCKED,20 DORMANT), LEASED empty, next_cursor null, event digest 6ada23d68be393fd1081bf691be36863861f4e7975248a10025cc94307fe764a. Source drifted by completion, no current write authority inferred.

## 1. Exact separation into two cut–flow optimization families

Let P be k ports. H is an explicit legal nonnegative integer rooted Hall function h(U), U subset P, h(empty)=0. Weighted labels remain weighted, without expansion. Build a directed network H with fixed source s and sink t: for a weight-w joint label rooted at p with non-root support F, put p->z of capacity w and z->q of capacity w for every q in F. With fixed U, if p is outside, take z outside; if p is inside and all F inside, take z inside; otherwise the optimum is w (taking z outside costs w, taking z inside costs at least w). Empty supports can be discarded, unary residuals go directly to t. Thus projected mincut exactly equals h(U). This is the original rooted-label graph, not a new physical representation.

Candidate rational network C has conditional cut value Phi(U); K(U)=Phi(U)-Phi(empty). First compute the unrestricted s-t minimum m and Phi(empty). If they differ, choose a global mincut and its terminal projection U; K(U)<0, so exact observer verification fails. Otherwise choose any maximum s-t flow f of value m, and form the nonnegative residual network C'. For every cut S containing s not t, its residual crossing capacity equals original crossing capacity minus net f(S,V\S)=original minus m. Hence every projected mincut in C' is exactly K(U)>=0. Rational capacity bit length is polynomial under common denominator scaling. Residual arcs only reverse or duplicate existing edges, so the underlying undirected support graph does not acquire new adjacencies. All subsequent formulas refer to C'.

Define, with inf empty = +infinity,
    mu_j = min { K(U) : h(U)>=j }  (1<=j<=r+1),
    nu_j = min { h(U) : K(U)>j }   (0<=j<=r).
The lower-separation half of the observer criterion is equivalent to
    mu_j >= j (1<=j<=r), and mu_(r+1) > r.
Proof: If h(U)<=r and K(U)<h(U), then h(U)>0 and j=h(U) witnesses failure of the first inequality. If h(U)>r and K(U)<=r, j=r+1 witnesses failure of the strict inequality. Conversely, a violation of mu_j>=j for j<=r gives h>=j and K<j, hence a low-state underestimation or a high state at/below r; failure of the last inequality is exactly a high-state intrusion. Integrality of h is essential to the finite list. The complementary upper-separation half is equivalent to nu_j>j for every 0<=j<=r: a low h state with K>h gives j=h; any violating nu_j gives h<=j<=r<K+(r-j) and K>j>=h. Combining both halves yields exactly K=h on h<=r and K>r on h>r. In the last converse only K>j>=h is needed. If K<=h globally is already proved, the upper half is automatic.

## 2. Main primitive: minimum projected cut with an independent integer flow witness

Let A and B be two networks sharing the ports and the fixed s,t, with disjoint auxiliary vertices (rename if needed). Let A have nonnegative rational capacities (objective), B nonnegative integer capacities (witness). Given integer b>=1, compute
    M_b(A,B)=min { A(U): B(U)>=b },
where A(U), B(U) are projected minimum cut values. Let w be the treewidth of the underlying undirected union graph of A and B, including the shared terminals and fixed endpoints. A width-w tree decomposition may be supplied; orient it as a nice tree decomposition with introduce-edge nodes, each arc appearing exactly once. No virtual superterminal edges are added to this graph.

Lemma: M_b can be computed exactly in N * 2^{O(w+1)} * (b+1)^{O(w+1)} * poly(L) time on a supplied nice decomposition of N nodes, with L the input arithmetic bit length (including sizes/labels). Objective capacities need not be integers, bounded or rounded. If desired a suitable decomposition can be obtained separately by standard parameterized treewidth algorithms; the displayed bound is for the supplied decomposition.

Flow witness equivalence. For any U put S0={s} union U, T0={t} union (P\U). B(U)>=b iff an integer flow of total supply b exists with divergences nonnegative on S0, nonpositive on T0, and zero on B auxiliaries. In one direction, contract S0 and T0 into the source and sink for the ordinary integral maxflow/mincut theorem, take b units, decompose into b unit source-to-sink paths and discard cycles; lift paths to the original endpoints (internal arcs within the contracted groups need not be used). Therefore every vertex can have total incoming and outgoing flow at most b, and each arc flow is in [0,b]. In the other direction, every extension cut has net divergence b, so its capacity is at least b. This proves equivalence and the bounded path witness property without changing the width.

DP state at a bag:
* one bit for each shared terminal and each A auxiliary in the bag (s fixed 1, t fixed 0); B-only auxiliaries need no bit;
* for every B vertex in the bag, the integer divergence d_v accumulated on already introduced arcs, in [-b,b];
* total positive supply z in [0,b] contributed by forgotten S0 vertices.
The table value is the minimum exact cost of A-arcs introduced below this bag among partial realizations of the state. Infinity denotes no realization. Only this cost is minimized; it need not be part of the state. Bits on common terminals select the same U for both networks; B auxiliary vertices are not assigned to the A cut.

At leaf take empty state, zero cost. Introduce vertex: choose its allowed bit, initialize divergence zero. Introduce A arc u->v: add its rational capacity if bits are (1,0). Introduce B arc: choose integer x in [0,min(capacity,b)], add x to d_u and subtract x from d_v, discard states outside [-b,b]. If a loop exists, it can be removed. Forget vertex: its divergence is now final; require zero at B auxiliary, >=0 on source-side terminals and <=0 on sink-side terminals; add source-side divergence to z and reject z>b. Forget bits and balances. Join: children agree on bag bits, add their divergence vectors and z values and costs, enforce bounds, minimize by state. Every arc was introduced once and every forgotten vertex counted once. At empty root accept z=b, take minimum table cost. Total divergence over all vertices is zero, so the demand is also b. A terminal not incident to any B arc has zero divergence.

Soundness: each accepting state reconstructs a cut assignment for A and a feasible integer B flow of supply b; hence its cut cost is at least M_b. Completeness: choose a minimizing terminal U, an optimal A extension and the simple unit path witness from the lemma. Every partial divergence stays in [-b,b], since incoming and outgoing path counts each are at most b; every partial finalized supply is <=b. Its restrictions survive all transitions. The optimum is attained by the DP (or both sides are infinity). Thus the imposed partial bound loses no optimum. No assumption of acyclicity, bounded vertex degree, or bounded capacity magnitudes.

State count at a bag of size w+1 is at most
    2^(w+1) (2b+1)^(w+1) (b+1).
A direct join can square this count and flow-edge introduction tries b+1 possibilities; both retain the displayed parameter dependence. All objective costs are sums of subsets of input rational capacities; common denominator bit length <= sum of denominator bit lengths. Exact integer arithmetic on scaled objectives and cost comparisons take polynomial bit cost. The supplied decomposition size and preprocessing are included in N and L. The toy implementation below uses a full-length balance array for simplicity, while the complexity bound uses only bag-local balances.

## 3. FPT consequences

Theorem A (precision-independent lower-half verification). For any explicitly weighted legal Hall h and any rational nonnegative candidate capacities, after the normalization check, lower-separation verification is fixed-parameter tractable in (r,w), for joint width w of H and C' with a supplied decomposition. For each 1<=j<=r+1 use the primitive with A=C', B=H, b=j to compute mu_j. Runtime N*2^{O(w+1)}*(r+2)^{O(w+1)}*poly(L), absorbing the r+1 calls. Numerator/denominator sizes affect only polynomial bit cost; witness flows are integral on the original H. In particular if K<=h is proved globally, this is a complete observer verifier, even when candidate rational capacities have arbitrarily fine precision. Same conclusion for the high-state intrusion check alone with b=r+1, testing mu_(r+1)>r. This directly treats the one-sided promise from the previous coNP-hardness theorem; bounded joint width is a genuine additional hypothesis (that reduction's original graph may have unbounded width).

Theorem B (full integral verification). When candidate capacities are integral, C' is integral, and nu_j=M_(j+1)(H,C') for 0<=j<=r. Swapping the roles gives a full FPT verifier in (r,w), with the same asymptotic bound. Integer weights are used directly, no expansion proportional to capacity magnitudes. It applies to arbitrary directed auxiliary graphs at bounded joint width, not just one auxiliary or a forest.

Theorem C (common denominator extension). For rational candidate capacities with common positive integer denominator D, scale C' by D for the witness network only. Then nu_j=M_(Dj+1)(H,D C') for 0<=j<=r. Theorem A plus these queries gives full exact verification in N*2^{O(w+1)}*(D(r+1)+2)^{O(w+1)}*poly(L), fixed-parameter in (r,w,D). No claim of polynomial dependence on log D for this upper-half algorithm. In particular this is not a general FPT theorem for unrestricted joint width or arbitrary rational precision in the full two-sided test.

A useful obstruction to collapsing the two halves: for one port p, h(U)=1 if p in U else 0, K(U)=(1+epsilon) if p in U else 0, with rational epsilon>0. At r=1 the lower-half test passes but the upper equality fails; for any proposed fixed rounding mesh, sufficiently small epsilon rounds down to equality. This is a bounded-width counterexample to a naive precision-free rounding verifier, not a hardness proof for rational upper verification.

## 4. Exact supplementary finite verification

Deterministic seed 20261130; 24 generated candidate cases (repetitions permitted) with three ports, one joint two-target label, one unary label and one binary label, each of unit weight. Candidate network has one auxiliary and D in {1,2}; integer numerators are copied, increased or decreased by one, or an extra unary arc is inserted. All these graphs have zero baseline because s is isolated. The script compares both threshold query families against brute projected cuts over every terminal subset and both possible auxiliary placements. The test uses a decomposition joining two branches through the terminal bag; the extra mixed join checks split both networks across the two branches, so the nonzero balance addition is exercised. It is not a performance benchmark, a native BRC experiment or a complete enumeration of all bounded-width graphs. An earlier, larger exploratory JS harness timed out before reporting a complete result; no counts from it are used. The following complete, reduced check did execute.


```javascript
function experiment(){
const C={models:0,terminalCuts:0,auxAssignments:0,hLabelChecks:0,muQueries:0,nuQueries:0,observerChecks:0,lowerValid:0,fullValid:0,mixedJoinQueries:0,joinPairs:0,nonzeroBothJoins:0,errors:0};
let seed=20261130;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);
const check=(ok,info)=>{if(!ok){C.errors++;throw Error(JSON.stringify(info))}};
function solve(cut,flow,P,N,B,mixed=false){
 const F=new Set([...P,...flow.flatMap(e=>e.slice(0,2))]),V=new Set([...P,...cut.flatMap(e=>e.slice(0,2))]),T=new Set(P);
 const put=(m,x)=>{const k=x.mask+"|"+x.b.join(",")+"|"+x.z,old=m.get(k);if(!old||old.c>x.c)m.set(k,x)};
 function intro(t,v){const m=new Map();for(const x of t.values())for(const bit of v===0?[1]:v===1?[0]:V.has(v)?[0,1]:[0])put(m,{...x,mask:x.mask|(bit<<v)});return m}
 function forget(t,v){const m=new Map();for(const x of t.values()){const d=x.b[v],side=(x.mask>>v)&1;let z=x.z;if(F.has(v)){if(T.has(v)){if(side?d<0:d>0)continue;if(side)z+=d}else if(d!==0)continue}if(z>B)continue;const b=x.b.slice();b[v]=0;put(m,{mask:x.mask&~(1<<v),b,z,c:x.c})}return m}
 function edge(t,e,type){const [u,v,w]=e,m=new Map();for(const x of t.values()){if(type==="cut"){put(m,{...x,c:x.c+(((x.mask>>u)&1)&&!((x.mask>>v)&1)?w:0)});continue}for(let q=0;q<=Math.min(w,B);q++){const b=x.b.slice();b[u]+=q;b[v]-=q;if(Math.abs(b[u])>B||Math.abs(b[v])>B)continue;put(m,{...x,b})}}return m}
 const bag=mixed?[...new Set([...P,...F,...V])].sort((a,b)=>a-b):P;
 function branch(ce,fe){let t=new Map();put(t,{mask:0,b:Array(N).fill(0),z:0,c:0});for(const v of bag)t=intro(t,v);const a=[...new Set([...ce,...fe].flatMap(e=>e.slice(0,2)))].filter(v=>!bag.includes(v));for(const v of a)t=intro(t,v);for(const e of ce)t=edge(t,e,"cut");for(const e of fe)t=edge(t,e,"flow");for(const v of a)t=forget(t,v);return t}
 let left,right;
 if(mixed){left=branch(cut.filter((_,i)=>i%2===0),flow.filter((_,i)=>i%2===0));right=branch(cut.filter((_,i)=>i%2===1),flow.filter((_,i)=>i%2===1))}
 else{left=branch(cut,[]);right=branch([],flow)}
 const groups=new Map();for(const y of right.values()){if(!groups.has(y.mask))groups.set(y.mask,[]);groups.get(y.mask).push(y)}let t=new Map();
 for(const x of left.values())for(const y of groups.get(x.mask)??[]){C.joinPairs++;if(x.b.some(Boolean)&&y.b.some(Boolean))C.nonzeroBothJoins++;const b=x.b.map((d,i)=>d+y.b[i]);if(b.some(d=>Math.abs(d)>B)||x.z+y.z>B)continue;put(t,{mask:x.mask,b,z:x.z+y.z,c:x.c+y.c})}
 for(const v of bag)t=forget(t,v);let out=Infinity;for(const x of t.values())if(x.z===B)out=Math.min(out,x.c);return out
}
function brute(G,P,u){const aux=[...new Set(G.flatMap(e=>e.slice(0,2)))].filter(v=>!P.includes(v));let best=Infinity;for(let a=0;a<2**aux.length;a++){let mask=(u<<2)|1;for(let i=0;i<aux.length;i++)if(a>>i&1)mask|=1<<aux[i];let c=0;for(const [v,w,x] of G)if((mask>>v&1)&&!(mask>>w&1))c+=x;best=Math.min(best,c);C.auxAssignments++}return best}
for(let m=0;m<24;m++){
 const P=[0,1,2,3,4],D=1+(Math.floor(m/4)%2),p=2+rand(3),others=P.slice(2).filter(q=>q!==p),p2=2+rand(3),H=[[p,5,1],[5,others[0],1],[5,others[1],1],[p2,1,1],[others[0],p,1]],K=H.map(([u,v,w])=>[u===5?6:u,v===5?6:v,D*w]);const N=7;
 if(m%4===1)K[rand(K.length)][2]--;if(m%4===2)K[rand(K.length)][2]++;if(m%4===3)K.push([2+rand(3),1,1]);
 let h=[],a=[];C.models++;for(let u=0;u<8;u++){C.terminalCuts++;h[u]=brute(H,P,u);a[u]=brute(K,P,u);const inU=v=>((u<<2|1)>>v)&1,direct=Number(inU(p)&&others.some(q=>!inU(q)))+inU(p2)+Number(inU(others[0])&&!inU(p));C.hLabelChecks++;check(h[u]===direct,{m,u,h:h[u],direct})}
 let mu=[],nu=[];for(let j=1;j<=3;j++){const v=solve(K,H,P,N,j),expect=Math.min(...a.filter((_,u)=>h[u]>=j));C.muQueries++;check(v===expect,{m,j,v,expect,kind:"mu"});mu[j]=v}
 for(let j=0;j<=2;j++){const v=solve(H,K,P,N,D*j+1),expect=Math.min(...h.filter((_,u)=>a[u]>=D*j+1));C.nuQueries++;check(v===expect,{m,j,v,expect,kind:"nu"});nu[j]=v}
 if(m<4)for(const j of [1,2]){const v=solve(K,H,P,N,j,true);C.mixedJoinQueries++;check(v===mu[j],{m,j,v,expected:mu[j],kind:"mixed"})}
 for(let r=0;r<=2;r++){const low=mu[r+1]>D*r&&Array.from({length:r},(_,i)=>mu[i+1]>=D*(i+1)).every(Boolean),upper=Array.from({length:r+1},(_,i)=>nu[i]>i).every(Boolean),low0=h.every((v,u)=>v<=r?a[u]>=D*v:a[u]>D*r),full0=h.every((v,u)=>v<=r?a[u]===D*v:a[u]>D*r);C.observerChecks++;check(low===low0&&(low&&upper)===full0,{m,r,low,upper,low0,full0});if(low)C.lowerValid++;if(low&&upper)C.fullValid++}
}
return C
}
console.log(JSON.stringify(experiment()));
```

Actual executed output (same function invoked via text): `{"models":24,"terminalCuts":192,"auxAssignments":768,"hLabelChecks":192,"muQueries":72,"nuQueries":72,"observerChecks":72,"lowerValid":58,"fullValid":34,"mixedJoinQueries":8,"joinPairs":20816,"nonzeroBothJoins":2688,"errors":0}`.

## 5. Next frontier

Open: parameterized complexity in r alone without a joint treewidth bound; full exact rational verifier FPT in (r,w) independent of D; and variable-r synthesis hardness. The asymmetric cut–flow primitive isolates the rational upper-separation problem: maximize the candidate cut value over low Hall states without enumerating exponentially fine flow balances. Try using the prior witness lattice and local closure/cut dual certificates to eliminate D, or prove a matching obstruction. The independent arbitrary-real radius-one quadratic representation bound also remains open. Preserve frozen physical inputs and do not repeat completed experiments.
