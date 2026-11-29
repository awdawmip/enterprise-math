# EC49GDW — Precision-free lower bound for small auxiliary interaction separators

2026-11-29 UTC / 2026-11-30 Asia/Shanghai. AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External discrete Hall auxiliary model. No native BRC operation or physical bridge claim.

Predecessor: 2887ab9d1e19b7861d0c5afdd89718e17d609e66:research_notes/portable_direct/EC49GDV_RADIUS_ONE_PARTITION_ROBUST_GRAPH_BOUND.md (blob 3022e433c56edbe484dfaf2c386862c1dee83d0e), read in full relevant scope. Reuse GDU's real-observer criterion and GDV's fixed-capacity independent perfect-matching family and robust lower bound; no repinning the earlier frozen seed 20261128, 350 models, 1002 queries, or five-state trajectory. GDV explicitly requests no repeated normal-form replay. New tests below target the new structural claims. Global main normative snapshot 75b86254ee30ec4742306b9f3aa9fae272bb96ec; EM control/behavior 7f8bc1b995f6f6eae90cd85db58962feb5436c38. Global P000 V4 projection canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc verified against source metadata; Source V5/mandatory companion projection, ACTIVE worldview, research entry, portable protocol, residual contract and current method read. No change to P000 or scientific inputs.

Control: status succeeded; original topic request r4-20261129-1928Z-ec49as-topic-read SUCCEEDED, Source 7f8bc1b995f6f6eae90cd85db58962feb5436c38, observed 19:29:56 UTC; no canonical publication directory for RS-EC49AS, no native owner evaluation for that absent directory. Original bounded inventory request r4-20261129-1928Z-owner-view SUCCEEDED, same Source, as-of 19:30:42 UTC, ten governance rows of 550, counts BLOCKED 38, COMPLETE 145, DORMANT 20, NEEDS_DISPATCH 347. These do not prove global owner absence. No own private session binding confirmed; independent non-overwriting portable branch, no shared CLAIM, replacement identity or canonical Task mutation. Activity association and canonical integration pending. Physical archive BRC16943 original bytes unverified, historical 25<=M14<=27 and next structure 2046 unchanged.

## 1. Theorem: lower bound without any precision or gap hypothesis

Take the GDV family: A contains a roots, B contains b targets, b even, a,b proportional to k=a+b. Each root p has an arbitrary independent perfect matching M_p of B. One label for each matched pair, support {p,q,z}; c_p=b/2 and target capacities zero, all labels assigned legally to roots. For selected roots X and excluded targets Y, h(X,Y)=sum over p in X of the number of pairs in M_p intersecting Y. The Q=a*binom(b,2) terminal assignments U_{p,q,z} selecting p alone among roots and all targets except q,z have h=1 for a matched pair and 2 otherwise. Their threshold signatures distinguish N=((b-1)!!)^a inputs, log_2 N=Omega(k^2 log k). The capacities are identical across this family.

Consider any finite directed cut graph with k labeled terminals, source/sink, arbitrary auxiliary vertices and E nonnegative finite real-capacity arcs. Its conditional minimum cut value Phi(U) fixes terminal assignment U. For observer faithfulness at radius 1 the GDU criterion implies K(U)=Phi(U)-Phi(empty)=h(U) when h<=1 and K(U)>1 otherwise. It suffices here that the Q queries distinguish <=1 from >1 relative to Phi(empty); no margin is assumed.

Form the undirected auxiliary interaction graph H, ignoring terminal/source/sink vertices and ignoring orientation/multiplicity. Suppose there is a set C of at most s auxiliary vertices whose removal leaves components of at most b0 vertices each (max empty=0). Then a uniform bound over the GDV matching family satisfies

    k^2 log k = O(E [log(k+E+2)+s+b0]).

All constants in the counting bound are absolute. More precisely the number of distinct signatures representable with <=E arcs and such a separator/component bound is at most 2^{O(E[log(k+E+2)+s+b0])}. This is a bound for threshold classifiers, hence also for faithful observers, and is independent of bit complexity, rationality, or positive margin of capacities.

Proof: remove isolated auxiliary vertices and relabel remaining ones; V<=k+2+2E. Enumerate topology by ordered directed arc lists, allowing parallel arcs. There are at most (E+1)V^{2E} topologies for <=E arcs. For each topology satisfying the bound, fix any one admissible C deterministically, independent of capacities. Use m<=E variables for the actual arc capacities.

Fix one of the Q+1 terminal assignments (including empty) and one of the at most 2^s side assignments to C. Source and sink are fixed. There are no arcs between different free auxiliary components. Hence the conditional cut value at that C assignment is exactly

    F_{U,c}(w)=L_{U,c,0}(w)+sum_D min_{Z subset D} L_{U,c,D,Z}(w),

where the L are linear forms with 0/1 coefficients in the arc capacities w, counting the corresponding disjoint groups of arcs. D ranges over the free components. Every component has at most 2^{b0} local forms. This is a conditional cut decomposition, not a replacement by pairwise marginal energies.

Stage I: compare all pairs of local forms for every U,c,D. At most M1=(Q+1) 2^s V 2^{2b0} affine hyperplanes are needed (identically zero forms can be skipped). The sign-cell partition includes equality faces. The number of realizable sign patterns of M affine hyperplanes in m dimensions is at most sum_{j=0}^m 2^j binom(M,j), with binomial terms zero for j>M. For completeness this follows by adding one hyperplane: the increase in sign patterns is at most twice the number of sign patterns on that hyperplane, because each intersected existing relatively open cell can gain at most two pieces; restriction dimension at most m-1. Induction from m=0 or M=0 proves the bound. In particular the count is <=(1+2M)^m for m>=1. Restricting to nonnegative capacities only reduces it.

Within each stage-I sign cell, choose a deterministic minimizing local form per component (ties permitted). Each F_{U,c} now equals one fixed linear form throughout the cell.

Stage II: to recover the minimum over C assignments for empty and compare the Q query minima to it plus 1, use all pairwise differences F_{empty,c}-F_{empty,c'} and all F_{U,c}-F_{empty,c'}-1. At most M2=(Q+1)2^{2s} hyperplanes suffice within this cell. Their sign patterns determine a minimizing empty assignment and whether at least one query assignment is <= its value plus 1. Hence each refined cell has one signature, even on equality faces. Count per topology <=(1+2M1)^m (1+2M2)^m. Taking logs, using Q<=k^3 and V<=k+2+2E, and multiplying by topology count proves the claimed 2^{O(E[log(k+E+2)+s+b0])}. E=0 yields only a constant classifier and cannot cover the nontrivial family. Comparing to log N proves the theorem.

Define chi(H)=min_C (|C|+largest component size of H-C). Equivalently for a uniform chi<=L, absorb s+b0 into O(L) in the bound (choose a deterministic minimizer, both <=L). In particular, for any fixed C0, if chi<=C0 log k then worst-case E=Omega(k^2) even for unrestricted exact real capacities. The GDV integer construction has no edges between auxiliary nodes, chi<=1, E=O(k^2) and gap >=1, so the worst-case bound is tight in this class (for any bound allowing chi=1). This covers all independent hubs, bounded auxiliary components, and a logarithmic core of interacting vertices with logarithmic remaining component sizes, and permits cycles inside a component. It does not assume that the given graph has two layers.

For E=o(k^2) and L=O(log k), the fraction of matching models with such a graph is 2^{-Omega(k^2 log k)}. Combining with GDV section 3B's independent counting bound for robust margin eta>=k^{-C1}, by a union bound, for any fixed C0,C1 and any E(k)=o(k^2), all but a fraction 2^{-Omega(k^2 log k)} of this family admit no <=E faithful graph with either chi<=C0 log k OR eta>=k^{-C1}. Thus a hypothetical subquadratic general representation must pay both nonlocal auxiliary interaction and very small energy gap on the same hard inputs. This is not a proof that unrestricted graphs are quadratic; it gives a structural route to the remaining case beyond GDV's precision obstruction.

## 2. Exact topology identification for the two-layer hub subclass

A simpler stronger statement for a particular class is useful as a diagnostic. Consider only p->hub->q arcs with nonnegative capacities alpha_{ph}, beta_{hq}, and optional direct p->q arcs gamma_{pq}. There are no other weighted arcs. For p alone selected, excluded targets Y, the conditional cost is

    K_p(Y)=sum_h min(alpha_{ph}, sum_{q in Y} beta_{hq})+sum_{q in Y} gamma_{pq}.

This follows by independent minimization of each hub's side. If q,z form a true matched pair, then K_p({q})=K_p({z})=K_p({q,z})=1. Every summand is nonnegative and monotone under target exclusion. Equality of both singleton sums with the union sum forces termwise equality. In particular gamma_{pq}=gamma_{pz}=0; since all targets are matched, all direct positive arcs vanish. For any hub active at p, either both beta_{hq},beta_{hz} are zero, or both positive and at least alpha_{ph}. Indeed if one is zero and the other positive the singleton terms differ. If both are positive and one strictly below alpha, its singleton min is strictly smaller than the pair min. Therefore all positive target arcs of an active hub saturate the incoming p capacity, and its support is a union of entire matched pairs for that root. Define S_p(q)={h:alpha_{ph}>0 and beta_{hq}>0}. For all q, sum_{h in S_p(q)}alpha_{ph}=1. For any q,z, K_p({q,z})=sum_{h in S_p(q) union S_p(z)}alpha_{ph}; it equals 1 exactly when S_p(q)=S_p(z), by strictly positive alpha and the singleton equalities. Thus the perfect matching signature is determined entirely by the positive arc topology, irrespective of real weights. This gives a second direct topology-only counting proof of the quadratic bound for this subclass. For multiple selected roots the local row condition need not by itself imply global observer faithfulness; the finite test checks that distinction explicitly. A generic graph need not have this topology.

## 3. Counterexample: the topology-only identification cannot be extended to arbitrary interacting graphs

For one root p and even b>=4, use b auxiliary vertices u_i and fixed labeled targets q_i. All p->u_i arcs have capacity alpha=3/8; all u_i->q_i have capacity 2; every ordered distinct pair u_i->u_j has a positive arc. For any desired perfect matching M, set its two directions to capacity 2 and all remaining ordered arcs to beta=1/[8(b-2)]. The positive graph topology is independent of M.

Fix p selected and excluded target set Y. For any auxiliary excluded set Z, the exact cut cost is alpha|Z|+sum_{i notin Z,j in Z} w_ij+2|Y\Z|. If Y is not contained in Z, or Z splits any matching pair, the cut costs at least 2. Otherwise Z is a union of m full pairs containing Y and its cost is

    3m/4 + (2m)(b-2m)/[8(b-2)].

For m=0 this is 0, for m=1 exactly 1, and for m>=2 at least 3/2. Consequently conditional optimum is 0 for Y empty, 1 when Y touches exactly one pair, and >=3/2 when Y touches two or more pairs. If p not selected, choose all u_i excluded for zero cost for every Y. This satisfies the GDU radius-one real-observer criterion with margin >=1/2. All matchings, including different ones, use exactly the same positive topology, but capacities change the observer. For several roots replicate the component separately: if at least two selected roots and Y nonempty then each contributes >=1. This remains faithful but uses O(a b^2) arcs and is not a subquadratic construction. In particular, pure topology counting for all positive-capacity graphs would be invalid; the theorem in section 1 genuinely uses a bound on auxiliary interactions, not topology-only recoverability.

## 4. Actual computations

No re-run of the predecessor's 350-model frozen generator is claimed: its exact prior input and evidence remain linked and unchanged. The new supplementary finite domains are (i) every two-layer graph with two roots, four targets, two hubs, no direct arcs, each of 12 capacities in {0,1/2,1}, checking each graph's possible matching rows and the full observer for all row candidates; (ii) every perfect matching for b=4,6,8, fixed cyclic topology and exact rational capacities, checking every terminal/auxiliary assignment; (iii) 128 deterministic auxiliary-separator graphs with four terminals, two core auxiliary vertices, and free components of sizes two and one, integer capacities in {0,1,2,3}, comparing complete enumeration to componentwise conditional minimization. The third domain is a formula check for general directed graphs, not a proof of the counting theorem. All comparisons use exact small integer numerators. The proof above is the general result, not extrapolation from these finite tests.

Executable JavaScript (actually executed):

```js
function run(){
 const ck=(x,m)=>{if(!x)throw Error(m)}, pc=x=>{let n=0;for(;x;x&=x-1)n++;return n}, bits=(x,n)=>Array.from({length:n},(_,i)=>i).filter(i=>x>>i&1);
 const st={twoLayer:{graphs:0,rowCandidateGraphs:0,rowPairSignatureChecks:0,activeHubSaturationChecks:0,allTerminalAssignments:0,explicitAuxiliaryAssignments:0,fullFaithfulGraphs:0,distinctFaithfulMatchingSignatures:0},cyclic:[],separator:{graphs:0,terminalAssignments:0,directAuxAssignments:0,componentLocalChoices:0},mismatches:0};
 const v=new Int32Array(12), S=new Set();
 for(let id=0;id<3**12;id++){
  st.twoLayer.graphs++;let z=id;for(let i=0;i<12;i++){v[i]=z%3;z=Math.floor(z/3)}
  const A=(p,h)=>v[2*p+h], B=(h,q)=>v[4+4*h+q];
  const f=(p,Y)=>Math.min(A(p,0),bits(Y,4).reduce((s,q)=>s+B(0,q),0))+Math.min(A(p,1),bits(Y,4).reduce((s,q)=>s+B(1,q),0));
  const M=[];let good=true;
  for(let p=0;p<2&&good;p++){
   for(let q=0;q<4;q++)if(f(p,1<<q)!==2){good=false;break}
   if(!good)break;
   let deg=[0,0,0,0], pairs=[];
   for(let q=0;q<4;q++)for(let r=q+1;r<4;r++)if(f(p,(1<<q)|(1<<r))===2){pairs.push((1<<q)|(1<<r));deg[q]++;deg[r]++}
   if(!deg.every(x=>x===1)){good=false;break}M.push(pairs);
  }
  if(!good)continue;
  st.twoLayer.rowCandidateGraphs++;
  let sig="";
  for(let p=0;p<2;p++){
   const support=q=>Number(A(p,0)>0&&B(0,q)>0)+2*Number(A(p,1)>0&&B(1,q)>0);
   for(let h=0;h<2;h++)for(let q=0;q<4;q++)if(A(p,h)>0&&B(h,q)>0){ck(B(h,q)>=A(p,h),"unsaturated hub");st.twoLayer.activeHubSaturationChecks++}
   for(let q=0;q<4;q++)for(let r=q+1;r<4;r++){
    let paired=M[p].includes((1<<q)|(1<<r));ck((support(q)===support(r))===paired,"topology signature");st.twoLayer.rowPairSignatureChecks++;sig+=paired?"1":"0";
   }
  }
  let faithful=true;
  for(let X=0;X<4;X++)for(let Y=0;Y<16;Y++){
   let truth=bits(X,2).reduce((s,p)=>s+M[p].filter(m=>m&Y).length,0);
   let local=0;for(let h=0;h<2;h++)local+=Math.min(bits(X,2).reduce((s,p)=>s+A(p,h),0),bits(Y,4).reduce((s,q)=>s+B(h,q),0));
   let brute=Infinity;
   for(let Z=0;Z<4;Z++){
    let c=0;for(let h=0;h<2;h++)c+=(Z>>h&1)?bits(Y,4).reduce((s,q)=>s+B(h,q),0):bits(X,2).reduce((s,p)=>s+A(p,h),0);
    brute=Math.min(brute,c);st.twoLayer.explicitAuxiliaryAssignments++;
   }
   ck(local===brute,"hub cut");st.twoLayer.allTerminalAssignments++;
   if(truth<=1?local!==2*truth:local<=2)faithful=false;
  }
  if(faithful){st.twoLayer.fullFaithfulGraphs++;S.add(sig)}
 }
 st.twoLayer.distinctFaithfulMatchingSignatures=S.size;
 function matches(mask,b){if(!mask)return [[]];let p=bits(mask,b)[0],out=[];for(let q of bits(mask&~(1<<p),b))for(let tail of matches(mask&~(1<<p)&~(1<<q),b))out.push([(1<<p)|(1<<q),...tail]);return out}
 for(let b of [4,6,8]){
  const N=1<<b,D=8*(b-2),alpha=3*(b-2),hard=2*D;
  const row={b,denominator:D,models:0,terminalAssignments:0,explicitAuxiliaryAssignments:0,minimumHighNumerator:null,minimumHighDenominator:D,distinctSignatures:0};
  const sigs=new Set();
  for(const M of matches(N-1,b)){
   row.models++;
   let costs=Array.from({length:N},(_,Z)=>{
    let c=alpha*pc(Z);
    for(let i=0;i<b;i++)if(!(Z>>i&1))for(let j=0;j<b;j++)if(Z>>j&1)c+=M.includes((1<<i)|(1<<j))?hard:1;
    return c;
   });
   let sig="";
   for(let root=0;root<=1;root++)for(let Y=0;Y<N;Y++){
    let truth=root?M.filter(m=>m&Y).length:0, best=Infinity;
    for(let Z=0;Z<N;Z++){
     let val=costs[Z]-(root?0:alpha*pc(Z))+hard*pc(Y&~Z);best=Math.min(best,val);row.explicitAuxiliaryAssignments++;
    }
    ck(truth<=1?best===D*truth:2*best>=3*D,"cyclic fixed-topology classifier");
    if(truth>1)row.minimumHighNumerator=Math.min(row.minimumHighNumerator??Infinity,best);
    if(root&&pc(Y)===2)sig+=best===D?"1":"0";
    row.terminalAssignments++;
   }
   ck(!sigs.has(sig),"cyclic signature");sigs.add(sig);
  }
  row.distinctSignatures=sigs.size;st.cyclic.push(row);
 }
 let seed=20261129;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const C=[6,7], comps=[[8,9],[10]], V=11, tag=i=>i<8?-1:i<10?0:1;
 for(let it=0;it<128;it++){
  const edges=[];for(let i=0;i<V;i++)for(let j=0;j<V;j++)if(i!==j&&!(tag(i)>=0&&tag(j)>=0&&tag(i)!==tag(j))){let w=rnd(4);if(w)edges.push([i,j,w])}
  const fixed=edges.filter(([i,j])=>tag(i)<0&&tag(j)<0), groups=comps.map((_,g)=>edges.filter(([i,j])=>tag(i)===g||tag(j)===g));
  const cut=(arcs,S)=>arcs.reduce((x,[i,j,w])=>x+((S>>i&1)&&!(S>>j&1)?w:0),0);
  for(let U=0;U<16;U++){
   const base=U|(1<<4);let brute=Infinity,split=Infinity;
   for(let Z=0;Z<32;Z++){brute=Math.min(brute,cut(edges,base|(Z<<6)));st.separator.directAuxAssignments++}
   for(let c=0;c<4;c++){
    let pin=base|(c<<6),cost=cut(fixed,pin);
    for(let g=0;g<comps.length;g++){
     let best=Infinity;
     for(let z=0;z<1<<comps[g].length;z++){
      let S=pin;for(let j=0;j<comps[g].length;j++)if(z>>j&1)S|=1<<comps[g][j];
      best=Math.min(best,cut(groups[g],S));st.separator.componentLocalChoices++;
     }
     cost+=best;
    }
    split=Math.min(split,cost);
   }
   ck(brute===split,"separator conditional cut");st.separator.terminalAssignments++;
  }
  st.separator.graphs++;
 }
 return st;
}
console.log(JSON.stringify(run(),null,2));
```

Actual output:
```json
{
  "twoLayer": {
    "graphs": 531441,
    "rowCandidateGraphs": 6,
    "rowPairSignatureChecks": 72,
    "activeHubSaturationChecks": 48,
    "allTerminalAssignments": 384,
    "explicitAuxiliaryAssignments": 1536,
    "fullFaithfulGraphs": 0,
    "distinctFaithfulMatchingSignatures": 0
  },
  "cyclic": [
    {
      "b": 4,
      "denominator": 16,
      "models": 3,
      "terminalAssignments": 96,
      "explicitAuxiliaryAssignments": 1536,
      "minimumHighNumerator": 24,
      "minimumHighDenominator": 16,
      "distinctSignatures": 3
    },
    {
      "b": 6,
      "denominator": 32,
      "models": 15,
      "terminalAssignments": 1920,
      "explicitAuxiliaryAssignments": 122880,
      "minimumHighNumerator": 56,
      "minimumHighDenominator": 32,
      "distinctSignatures": 15
    },
    {
      "b": 8,
      "denominator": 48,
      "models": 105,
      "terminalAssignments": 53760,
      "explicitAuxiliaryAssignments": 13762560,
      "minimumHighNumerator": 88,
      "minimumHighDenominator": 48,
      "distinctSignatures": 105
    }
  ],
  "separator": {
    "graphs": 128,
    "terminalAssignments": 2048,
    "directAuxAssignments": 65536,
    "componentLocalChoices": 49152
  },
  "mismatches": 0
}
```

## 5. Next

The unrestricted real radius-one general Hall bound is still open. The next discriminating question is whether graphs with small auxiliary treewidth but large component size can be covered by a sharper sign-pattern bound, or whether a large interacting component and vanishing gap genuinely allow a subquadratic construction. Explore separator recursion / min-cut lattice structural constraints, keeping the same matching family. GDV's robust counting and GDW's structural counting are both retained; do not repeat frozen normal-form or supplemental runs unless needed for an actual changed statement. No native physical BRC progress.
