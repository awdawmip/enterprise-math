# EC49 — Promised high-layer failure is W[1]-hard even on a unit reference star

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. Informed portable TASK research, external directed-cut observer only. No native transfer, shared CLAIM or formal Result. 

Predecessor: 244d23ed9d7148aca6ff4ca199b41112d20d487c:research_notes/portable_direct/EC49_CANONICAL_PARTIAL_FLOW_ATOMS_BOUNDED_DEGREE_FPT.md (blob 34cdf57fb9e4999d3f10e8b572c1d172659bff55; read actual content). Earlier unpromised hardness: cff788622658db11f7c4fc5a685695ae488edf7f:research_notes/portable_direct/EC49_RECURSIVE_MINIMUM_LANGUAGE_AND_HIGH_LAYER_HARDNESS.md (historical locator). Frozen seed 20261128, 350 models, 1002 positions and trajectories retained from predecessor; no replay/repinning; historical BRC 25<=M14<=27, next 2046. No new native operation. Current normative read global main c4bbfd7ad678d82c0b03b80943e0794d6768e959 and EM main edf4355f4fd273bf588100174faa3ce90818f5ed; P000, joint/residual preservation and ACTIVE worldview retained. Exact topic read r4-20261201-0729-ec49 SUCCEEDED, NO_CANONICAL_PUBLICATION_DIRECTORY at 2026-11-30T23:30:44.170863Z, same EM Source. LEASED inventory original request r4-20261201-0729-leased, pending at last observation before proof work; terminal state to be journaled. Own researcher identity unconfirmed; no shared mutations.

## Theorem (promise-preserving parameterized reduction)

Let h be the normalized integer projected directed cut function, K the normalized rational candidate, P the free ports, T_r(x)=x when x<=r and TOP otherwise. The complement of complete T_r fidelity is W[1]-hard parameterized by r, even under the promises:
* h and K have identical zero languages, no forced free ports.
* K(U)=h(U) for every h(U)<=r (all low layers).
* K(U)<=h(U) for every U.
* H is a unit-capacity directed star with center y a free port; C is an acyclic directed network whose projected terminal reachability is the same directed star (only leaves imply y).
* All candidate arc capacities have a common denominator at most k for a reduction from k-Clique, and all capacities are nonnegative.

Consequently complete fidelity is co-W[1]-hard with parameter r. An FPT(r) deterministic verifier (or FPT(r) promised high-layer error detector) would imply FPT=W[1]. This is not an unconditional time lower bound. The previous XP(r), FPT(r,w), FPT(r,Delta) theorems are compatible. The result closes the previous promised-hardness gap, not the question of exact parameterized membership. The projected comparability graph has vertex cover <=1, hence adding that parameter to r does not yield FPT unless the collapse occurs. Reference treewidth <=1; union treewidth not bounded by this reduction.

## Construction

Take a simple undirected graph G=(V,E), k>=4. k-Clique is W[1]-complete (standard theorem; see Downey and Fellows, Parameterized Complexity, Springer 1999, DOI 10.1007/978-1-4612-0515-9; small k can be handled in polynomial time). Put M=binom(k,2), r=M-1, d=(M-1)/k. For each graph edge e create a free port p_e, and one more free port y. Fixed s,t are isolated in both networks, so the global minima are 0. H contains just arcs p_e -> y of capacity 1. For C create hidden node a_e for each edge and b_v for each vertex. Add p_e -> a_e of capacity 1, a_e -> b_v of capacity 1 for both endpoints v of e, and b_v -> y of capacity d. No other positive arcs. All encoded sizes are polynomial, radius O(k^2). No capacities depending exponentially on the graph size.

When y is selected both costs are zero (select all hidden nodes). When y is excluded let S be the selected edge ports, identify with edges. Then h(S)=|S| and

 K(S)=min_{T subset S} (|S minus T| + d |N(T)|),        (1)

where N(T) is the set of incident original vertices. Proof: unselected p_e never require a_e selected; removing such a_e from the source side cannot increase cost. With any chosen b-vertices W, a selected p_e can either cut p_e->a_e at cost 1 or include a_e and pay the count of its endpoints outside W. Thus minimum is exactly 0 if both endpoints are in W, 1 otherwise. This gives equivalent expression min_{W subset V} (|{e in S:e not subset W}|+d|W|). Taking W=N(T) proves one inequality in (1); taking T={e in S:e subset W} and N(T) subset W proves the other. This establishes (1) with literal unit arcs, not an ideal infinite capacity gadget. K is nondecreasing in S (each fixed W expression is), K<=h by T empty, and K(S)=0 iff S empty since d>0. This verifies both zero language and lack of forced ports; no other terminal reachability is created.

## Density threshold lemma

For any T with t=|T|<=M and v=|N(T)|, the only way to have t>d v is t=M and v=k, when T contains every edge on its k vertices.

Proof. If v=0 then t=0. For 1<=v<k, t<=v(v-1)/2 <= v(k-2)/2 < d v because d=(k-1)/2-1/k and k>=4. If v=k, d v=M-1 and t is integral, so strict excess requires t=M. If v>=k+1 then d v>=d(k+1)=M-1+d>=M (d>=1), impossible for t<=M. Conversely a k-clique's M edges satisfy d v=M-1<M. 

## Correctness and promise

For |S|<=r all T subset S satisfy |T|<=d|N(T)|, so (1) yields K(S)=|S| (T empty attains equality). This holds for every input graph, including YES graphs. There are no upper errors anywhere. If G has a k-clique choose its M edges as S: h(S)=M and K(S)=M-1=r (only T=S can give a strict reduction; all proper T do not). Thus a genuine high error occurs. If G has no k-clique, the lemma gives K(S)=|S| for all |S|<=M. Every larger S contains a size-M subset; monotonicity gives K(S)>=M>r. If |E|<M there are no larger states and the same argument applies. Thus full fidelity iff no k-clique; failure iff clique. All low layers are faithful by construction. Parameter mapping r=binom(k,2)-1 is independent of n. The high-error promise problem has W[1]-hard YES side, and the full-fidelity YES side is co-W[1]-hard. No claim of W[1] membership in general.

Integer variant: multiply every capacity in both networks by k and set r'=k(M-1). Reference edge capacities become k and all candidate capacities integer. The same proof applies because only multiples of k occur on the reference side, low layers exactly correspond, and T_{r'} commutes with multiplication by k including TOP. Hardness therefore persists for both integral networks, albeit the reference star is then weighted. The input encoding has O(log k) capacity bits per arc. Both versions have the same projected star reachability. 

## Significance and next

The previous clique reduction failed the low-layer premise; this one satisfies it identically and shows the difficulty is concentrated in one high-degree flow atom with overlapping incidence resources. High-degree hubs cannot universally be collapsed based on projected zero language, even if its vertex cover is 1. Candidate incidence is where the joint information lies. Scope: abstract terminal cut observer, not native physics or a statement about arbitrary hidden-state observations. A meaningful remaining direction is structural restrictions on the candidate's hidden incidence (e.g. bounded neighborhood overlap/treewidth), exact classification or a matching ETH exponent lower bound. The radius-only FPT goal for the unrestricted input is now conditionally excluded; independent adversarial review is pending.

## Supplementary exact finite check

Enumerate all labeled simple graphs for n=1..5, both k=4,5 even when n<k (these are valid NO cases). For every selected-edge state, compare scaled integer form of (1) against the resource-set expression. For n<=4 also enumerate every hidden assignment for both y bits in the literal network. Check low promise, zero language, no upper error, and exact clique equivalence. All arithmetic is integer Number in this tiny domain (maximum total cut well below 2^53), equivalent to exact multiplication of capacities by k; no floating point rounding. Counts are finite evidence only; the general reduction above is mathematical.

Actual output:
```json
{
  "graphParameterPairs": 2198,
  "cliqueYes": 68,
  "cliqueNo": 2130,
  "selectedEdgeStates": 119618,
  "resourceCutChecks": 3802924,
  "coverageSubsets": 2105482,
  "rawNetworkCuts": 1004088,
  "rawProjectedStates": 3040,
  "lowPromiseChecks": 115095,
  "upperBoundChecks": 119618,
  "highErrors": 82,
  "zeroLanguageChecks": 119618
}
```

Executable Node.js:
```javascript
function experiment(){
const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
const ck=(c,m)=>{if(!c)throw Error(m)};
const out={graphParameterPairs:0,cliqueYes:0,cliqueNo:0,selectedEdgeStates:0,resourceCutChecks:0,coverageSubsets:0,rawNetworkCuts:0,rawProjectedStates:0,lowPromiseChecks:0,upperBoundChecks:0,highErrors:0,zeroLanguageChecks:0};
for(let n=1;n<=5;n++){
 const all=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)all.push((1<<i)|(1<<j));
 for(let G=0;G<(1<<all.length);G++){
  const es=all.filter((_,i)=>G>>i&1), m=es.length, N=1<<m;
  const neighbors=new Int32Array(N),sz=new Int32Array(N);
  for(let S=1;S<N;S++){let bit=S&-S, i=31-Math.clz32(bit);neighbors[S]=neighbors[S^bit]|es[i];sz[S]=sz[S^bit]+1;}
  for(let k=4;k<=5;k++){
   const M=k*(k-1)/2,r=M-1,d=M-1;
   let clique=false;for(let W=0;W<(1<<n);W++)if(pop(W)===k&&es.filter(e=>(e&W)===e).length===M)clique=true;
   out.graphParameterPairs++;out[clique?"cliqueYes":"cliqueNo"]++;
   let fail=false;
   for(let S=0;S<N;S++){
    out.selectedEdgeStates++;
    let a=k*sz[S];
    for(let T=S;;T=(T-1)&S){a=Math.min(a,k*(sz[S]-sz[T])+d*pop(neighbors[T]));out.coverageSubsets++;if(!T)break;}
    let b=Infinity;
    for(let W=0;W<(1<<n);W++){let uncovered=0;for(let i=0;i<m;i++)if((S>>i&1)&&(es[i]&W)!==es[i])uncovered++;b=Math.min(b,k*uncovered+d*pop(W));out.resourceCutChecks++;}
    ck(a===b,"coverage versus resource cuts");
    if(n<=4){
     for(let y=0;y<=1;y++){let raw=Infinity;
      for(let T=0;T<N;T++)for(let W=0;W<(1<<n);W++){
       let val=k*pop(S&~T)+(y?0:d*pop(W));
       for(let i=0;i<m;i++)if(T>>i&1)val+=k*pop(es[i]&~W);
       raw=Math.min(raw,val);out.rawNetworkCuts++;
      }
      ck(raw===(y?0:a),"raw graph projection");out.rawProjectedStates++;
     }
    }
    ck((a===0)===(S===0),"zero language");out.zeroLanguageChecks++;
    ck(a<=k*sz[S],"no upper errors");out.upperBoundChecks++;
    if(sz[S]<=r){ck(a===k*sz[S],"low promise");out.lowPromiseChecks++;}
    else if(a<=k*r){fail=true;out.highErrors++;}
   }
   ck(fail===clique,"clique equivalence");
  }
 }
}
return out;
}
console.log(JSON.stringify(experiment(),null,2));
```
