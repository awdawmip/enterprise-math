# EC49 — Sparse terminal-flow endpoint cells and exact projected minimum-cut lattices

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External finite directed-cut/Hall observer, not a native physical BRC experiment. No formal Result, canonical admission or independent review. Predecessor actual bytes 573a15238515c96787ca1adb545380de26eb9d7d:research_notes/portable_direct/EC49_CONDITIONAL_ANCHOR_TWO_BLOCK_CORRECTION.md (blob cbe8d3a2abc1481ca2d53f68bc9c562228d114ca). Also compare 2ab34629f0de1d58b36da027fe951e7dd094dbd0:research_notes/portable_direct/EC49_AFTER_GDZ_GENERAL_HORIZON_WITNESS_LATTICE_VERIFIER.md (blob 74bb8b8059b5b93695d632890f07a93e24cab064). Preserve seed 20261128, 350 frozen models, 1002 positions, original capacity trajectories; no replay or repin. BRC16943 archive not recovered in this round; historical physical 25<=M14<=27, next structure 2046 unchanged.

Normative account main de7dac4399649a8169cfd9e029bdbdf5b5097865: immutable entry hashes verified; global P000 V4 startup projection matched canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview human and machine read. Project main 969acf227e3bd521e4bd885cd2c42327550ce914: continuation, portable, P000 V5, Heartbeat, joint preservation, residual position and method read. Transport status succeeded, not research authority. Prior owner request r4-20261130-0625Z-leased SUCCEEDED (historical as-of 06:28:00 UTC, empty LEASED). Current topic r4-20261130-0729Z-ec49as-topic SUCCEEDED at 07:30:08 UTC, NO_CANONICAL_PUBLICATION_DIRECTORY at pinned Source. Current owner request r4-20261130-0729Z-leased QUEUED on admission; first receipt read BACKEND_IDENTITY_CHECK_UNAVAILABLE, operation_sent=false. Retain original request; no repeat submission or shared CLAIM. Private research identity not established. Independent portable work only; Activity linkage and integration pending.

## 1. Hidden separator obstruction (exact)

The previous two-block proof must not use a conditional raw reference cut as a true projected lower bound. A minimal witness: three terminals a,b,c and one hidden hub z, bidirectional unit arcs between each terminal and z, no other arcs (fixed s,t isolated). Then h(U)=min(|U|,3-|U|). Under z=1, the conditional branch H1(U)=3-|U|. The branch is tight at {a,b} and {b,c} but not at their intersection {b}: h({b})=1, H1({b})=2. Even the perfectly faithful candidate K=h violates K>=H1 at that intermediate state. Thus the tight branch family need not be intersection closed, and the missing lower certificate is real. This does not refute the preceding theorem for actual terminal separators.

## 2. New theorem: flow endpoint cells

Let H and C be finite directed reference and candidate networks, nonnegative capacities, common k free terminals P, distinguished fixed source/sink (all other vertices may be hidden and differ between networks). H has integer capacities encoded in binary; C has arbitrary nonnegative rational capacities (real case gives oracle query theorem). Let Phi_H(U), Phi_C(U) be conditional minimum s-t cuts with exact terminal source-side U. Put lambda_H=min_U Phi_H(U), lambda_C similarly, h=Phi_H-lambda_H, K=Phi_C-lambda_C. Both are nonnegative submodular. The target for integer r>=0 is K(U)=h(U) if h(U)<=r, and K(U)>r otherwise. In the original rooted Hall case h(empty)=0, so the required empty baseline is implied by this test. No hidden separator or additivity assumption.

For disjoint A,B subsets of P, define cell L(A,B)={U:A subset U, U intersection B empty}, m=min_cell h, g=min_cell K. Let C_j(k) be the number of disjoint ordered pairs A,B with |A|<=j, |B|<=j: sum over a<=min(j,k), b<=min(j,k-a) of binom(k,a)binom(k-a,b). The following is necessary and sufficient:

* Compute both global baselines.
* For every cell with |A|,|B|<=r+1, compute m and g by partial constrained mincut; require g>=m if m<=r and g>r if m>r.
* For every cell with |A|,|B|<=r and m<=r, use the residual graph of one maximum reference flow with A pinned in, B pinned out to produce the least minimum-cut terminal set and its one-terminal forward-closure generators. Require K(G)<=m for each generator G.

The total number of exact mincut calls is at most 2+2 C_(r+1)(k)+(k+1) C_r(k), with polynomial extra work per cell in full binary input length. Can reuse the reference residual graph obtained for the first test, deduplicate generators, and stop on the first failure. For fixed r the query bound is polynomial in k alone, independent of reference incidence count, hidden node count and numeric capacity size; each query still has polynomial network-size and bit complexity. Compared with the previous indexed label/incident-witness enumeration this is a different coordinate and a graph-general extension, not uniformly fewer queries on sparse Hall inputs. For real capacities, arithmetic/oracle complexity only; polynomial binary time is claimed for rational data.

## 3. Proof of endpoint coverage

Take an integral maximum s-t flow f0 of H without free terminal restrictions. For any full cut containing s and excluding t, its capacity in the residual network is original cut capacity minus lambda_H, since net f0 crossing that cut equals lambda_H. Thus h(U) is the conditional mincut of a nonnegative integer residual network, with zero unconstrained minimum. Parallel/antiparallel residual arcs may be retained or summed exactly.

For a fixed U, add super source/sink with forcing arcs (finite capacity > sum of original residual capacities) to s and terminals in U, and from t and terminals outside U. By integrality there is an integral flow of value h(U). For j<=h(U), decompose a maximum flow into integral path flows and cycles; discard cycles and retain exactly j units of paths, splitting path multiplicities if needed. Remove the forcing arcs. Each path has one start from {s} union U and one end from {t} union (P minus U). Let A,B be the free start/end terminals used. Then A subset U, B disjoint U, |A|<=j, |B|<=j. The retained flow is feasible with only these terminal restrictions, since all other vertices have zero net imbalance unless they are path endpoints. Therefore m(A,B)>=j. If j=h(U), inclusion of U in the cell yields m=j. For h(U)>r use j=r+1 and obtain m>=r+1. For j=0 use empty A,B and m=0. This covers low states by cells in which they are genuine projected minimizers, and high states by certified high-minimum cells. No assumption about the optimal hidden assignment being identical across states.

Necessity of first test: for every U in a cell h(U)>=m. Faithfulness implies K(U)>=m if m<=r (for h>r, K>r>=m), and K(U)>r for m>r. Finite minima preserve strictness. Sufficiency for the lower side: select the endpoint cell from the preceding paragraph with j=h(U) when low, or r+1 when high. The tested g provides the desired pointwise lower bound. For j=0 normalization already ensures K>=0.

## 4. Exact minimum-cut lattice restores upper equality

For a cell with m<=r, take one max flow of the original reference graph with forcing arcs for A,B,s,t (strictly greater than the sum of finite capacities). Its minimum cuts are precisely the residual-forward-closed source sides excluding the super sink; forcing arcs enforce pins. This is a lattice under union/intersection. Projection to P commutes with union and intersection, so the family M={U in cell:h(U)=m} is itself a lattice. Each such U has a minimum raw extension. The least residual closure of the super source projects to G0. For each free terminal v, close the source together with v under positive residual arcs; skip if super sink reached, else project to Gv. Each generator lies in M. For any U in M its minimum raw extension contains every closure for v in U and G0; union of their projections equals U. These are the complete generators, at most k+1, constructed by reachability after a single maxflow.

The first test gives K>=m everywhere on that cell. If each generator K<=m, then for two minimum states V,W already satisfying K<=m, submodularity yields K(V union W)<=K(V)+K(W)-K(V intersection W)<=m, because the intersection remains in the same cell and has lower bound m. Iterate over generators; every minimum terminal state has K=m. Endpoint coverage applies this to every U with h(U)<=r. Necessity immediate since generator h=m. Thus both sides proved. This retains true projected intermediate minima despite hidden nodes; it does not assert that a particular fixed hidden-separator branch is tight under intersection.

## 5. Scope and next action

The new route solves fixed-radius exact verification for arbitrary integer reference directed-cut graphs with hidden vertices using terminal-count rather than incidence-count exponent. It supplies a polynomial certificate-verification route for fixed r in the earlier rational-witness setting, assuming the earlier topology and encoding bound at its actual scope. It is XP in r, not FPT(r,w); no resolution of arbitrary rational upper-side isolated optimization or the quadratic edge lower bound. It is not a proof of native physical transfer. A next concrete question: can endpoint cells be selected via bounded-treewidth representative families without losing their minimum-cut lattice generators? The lower-only flow DP does not yet solve the universal generator upper requirement. In particular retain the distinction between raw hidden branch minima and true projected minima. No frozen input changed.

## 6. Executed exact supplementary experiment

The following JavaScript actually executed. 90 deterministic generated directed reference graphs with 4..6 terminals and 1..3 hidden vertices, including positive baselines and arbitrary directed cycles. Candidate variants are exact scaled copy, single fractional increment, edge deletion, fractional arcs added and capacity doubling. 30 use D=10^35+19. All cuts and Edmonds-Karp residual operations use BigInt, no float. Independent exhaustive raw assignment tables verify fixed and partial flow values, generator membership and generation of all projected minimum states. Cells up to four endpoints on each side are precomputed once, and reused over r=0..3; fixed candidate generator values are cached after independent maxflow comparison. This is a finite correctness experiment, not a general runtime benchmark. No original frozen generator was rerun.

```javascript
function experiment(){
 const out={models:0,terminalStates:0,referenceRawCuts:0,candidateRawCuts:0,referenceFixedFlowChecks:0,candidateFixedFlowChecks:0,positiveBaselineModels:0,nonzeroEmptyResidualModels:0,largeDenominatorModels:0,partialCells:0,partialMinChecks:0,minimumLatticeChecks:0,generatorChecks:0,horizons:0,faithful:0,mismatch:0};
 let seed=20261130; const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
 function cut(E,mask){let v=0n;for(const [u,w,c] of E)if((mask&(1<<u))&&!(mask&(1<<w)))v+=c;return v}
 function table(k,m,E,key){let n=k+m+2,v=[];for(let u=0;u<(1<<k);u++){let best=null;for(let a=0;a<(1<<m);a++){let c=cut(E,u|(a<<k)|(1<<(n-2)));out[key]++;if(best===null||c<best)best=c}v.push(best)}return v}
 function flow(k,m,E,A,B){
  const n=k+m+2,S=n,T=n+1,N=n+2, R=Array.from({length:N},()=>Array(N).fill(0n));
  let inf=1n;for(const [u,v,c] of E){R[u][v]+=c;inf+=c}
  R[S][n-2]+=inf;R[n-1][T]+=inf;
  for(let i=0;i<k;i++){if(A&(1<<i))R[S][i]+=inf;if(B&(1<<i))R[i][T]+=inf}
  let val=0n;
  while(true){const p=Array(N).fill(-1),q=[S];p[S]=S;for(let i=0;i<q.length&&p[T]<0;i++){let u=q[i];for(let v=0;v<N;v++)if(p[v]<0&&R[u][v]>0n){p[v]=u;q.push(v)}}
   if(p[T]<0)break;let d=inf;for(let v=T;v!==S;v=p[v])if(R[p[v]][v]<d)d=R[p[v]][v];for(let v=T;v!==S;v=p[v]){R[p[v]][v]-=d;R[v][p[v]]+=d}val+=d;
  }
  function closure(extra){let seen=Array(N).fill(false),q=[S];seen[S]=true;if(extra>=0&&!seen[extra]){seen[extra]=true;q.push(extra)}for(let i=0;i<q.length;i++)for(let v=0;v<N;v++)if(!seen[v]&&R[q[i]][v]>0n){seen[v]=true;q.push(v)}if(seen[T])return null;let mask=0;for(let i=0;i<k;i++)if(seen[i])mask|=1<<i;return mask}
  const gens=new Set([closure(-1)]);for(let i=0;i<k;i++){let x=closure(i);if(x!==null)gens.add(x)}
  return {val,gens:[...gens]};
 }
 const pop=x=>{let z=0;while(x){x&=x-1;z++}return z};
 const min=a=>a.reduce((x,y)=>x<y?x:y);
 for(let trial=0;trial<90;trial++){
  let k=4+trial%3,m=1+(Math.floor(trial/3)%3),n=k+m+2,P=(1<<k)-1,D=trial%3===0?10n**35n+19n:trial%3===1?7n:2n;
  let H=[];for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&rnd(5)===0)H.push([u,v,BigInt(1+rnd(4))]);H.push([n-2,n-1,BigInt(1+rnd(5))]);
  let C=H.map(([u,v,c])=>[u,v,c*D]);const mode=trial%5;
  if(mode===1){let e=C[rnd(C.length)];e[2]+=1n}
  if(mode===2){let e=C[rnd(C.length)];e[2]=0n}
  if(mode===3){for(let i=0;i<3;i++)C.push([rnd(n),rnd(n),BigInt(1+rnd(4))])}
  if(mode===4){for(let e of C)e[2]*=2n}
  const Hraw=table(k,m,H,"referenceRawCuts"),Craw=table(k,m,C,"candidateRawCuts"),hbase=min(Hraw),cbase=min(Craw);
  let h=Hraw.map(v=>v-hbase),K=Craw.map(v=>v-cbase);
  out.models++;out.terminalStates+=P+1;if(hbase>0n)out.positiveBaselineModels++;if(h[0]>0n)out.nonzeroEmptyResidualModels++;if(D>100n)out.largeDenominatorModels++;
  if(flow(k,m,H,0,0).val!==hbase||flow(k,m,C,0,0).val!==cbase)throw Error("base mismatch");
  let fixed=[];for(let u=0;u<=P;u++){let a=flow(k,m,H,u,P^u).val,b=flow(k,m,C,u,P^u).val;out.referenceFixedFlowChecks++;out.candidateFixedFlowChecks++;if(a!==Hraw[u]||b!==Craw[u])throw Error("fixed mismatch");fixed.push(b-cbase)}
  let cells=[];
  for(let A=0;A<=P;A++)for(let B=0;B<=P;B++)if(!(A&B)&&pop(A)<=4&&pop(B)<=4){
    out.partialCells++;let x=flow(k,m,H,A,B),y=flow(k,m,C,A,B),hm=x.val-hbase,km=y.val-cbase;
    let admiss=[];for(let u=0;u<=P;u++)if((u&A)===A&&!(u&B))admiss.push(u);
    if(hm!==min(admiss.map(u=>h[u]))||km!==min(admiss.map(u=>K[u])))throw Error("partial mismatch");out.partialMinChecks+=2;
    let low=admiss.filter(u=>h[u]===hm);
    for(let g of x.gens){out.generatorChecks++;if(!low.includes(g))throw Error("generator not minimum")}
    for(let u of low){let union=0;for(let g of x.gens)if((g&u)===g)union|=g;if(union!==u)throw Error("lattice generation mismatch");out.minimumLatticeChecks++}
    cells.push({a:pop(A),b:pop(B),hm,km,maxgen:x.gens.map(g=>fixed[g]).reduce((a,b)=>a>b?a:b)});
  }
  for(let r=0;r<=3;r++){let R=BigInt(r),full=h.every((v,u)=>v<=R?K[u]===v*D:K[u]>R*D),pass=true;
   for(let c of cells){if(c.a<=r+1&&c.b<=r+1){if(c.hm<=R?c.km<c.hm*D:c.km<=R*D)pass=false}
    if(c.a<=r&&c.b<=r&&c.hm<=R&&c.maxgen>c.hm*D)pass=false}
   out.horizons++;if(full)out.faithful++;if(pass!==full){out.mismatch++;throw Error("verifier mismatch")}
  }
 }
 return out;
}
console.log(experiment());
```

Actual output:
```json
{
  "models": 90,
  "terminalStates": 3360,
  "referenceRawCuts": 15680,
  "candidateRawCuts": 15680,
  "referenceFixedFlowChecks": 3360,
  "candidateFixedFlowChecks": 3360,
  "positiveBaselineModels": 90,
  "nonzeroEmptyResidualModels": 57,
  "largeDenominatorModels": 30,
  "partialCells": 30750,
  "partialMinChecks": 61500,
  "minimumLatticeChecks": 45428,
  "generatorChecks": 43477,
  "horizons": 360,
  "faithful": 256,
  "mismatch": 0
}
```
