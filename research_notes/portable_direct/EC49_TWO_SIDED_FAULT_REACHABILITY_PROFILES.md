# EC49 — Two-sided residual fidelity via bounded fault-reachability sink profiles

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. Informed unshared portable TASK research; Researcher identity unconfirmed, no CLAIM, no formal Result or independent review. External directed-cut observer, not native X6 transfer or BRC arithmetic.

## Provenance, frozen scope and control
GK canonical immutable main 3b1784b34a3c43e1fac5222b8ea7319722104868: verified entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613; research/project entries, ACTIVE human and machine worldview, full P000 V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc and applicable math policies read. EM normative main 3e445f2f46b7c008978eff33dac52337bee5c515: continuation protocol blob 2d02155f580b582c0f900ae2be45ed14c22fe41d, portable, method, residual and Source foundation projection e187042f8b16f974c962609b9c69c457e6a84a02 read. Predecessor immutable 37fe7181f609a72753d8944c026422ac2db6fe43:research_notes/portable_direct/EC49_FIXED_SINK_INTEGER_PAIR_FIDELITY_W1.md (blob 6840c60a1435bed21f9238ce532fae00ff529ca0); canonical common-cut theorem f40eb519d5c2826746ff949942e54754e69a8f23:research_notes/portable_direct/EC49_CANONICAL_JOINT_IMPORTANT_SEPARATOR_W1.md. Retain frozen historical seed 20261128, 350 models, 1002 positions/trajectories, BRC 25<=M14<=27, next physical 2046. No rerun/repin. BRC considered; new work uses the existing exact joint-identity coordinate and directed cut submodularity for an external observer, not native arithmetic.

Read-only active-owner request r4-20261201-0830-leased-ro SUCCEEDED, pinned Source 1e23001cda73d26fac0233b29485e9f5bdf57339, INV-969ccff168747db4529e2ff46c3a7db2, as_of 2026-12-01T08:31:10.329514Z, terminal 08:32:30.501987Z, total 552 (BLOCKED 38, COMPLETE 145, DORMANT 20, NEEDS_DISPATCH 349), filtered LEASED tasks empty. Source changed to 3e445f2f46b7c008978eff33dac52337bee5c515 at completion; fixed-snapshot observation only, no live write authority. Exact-topic r4-20261201-0830-ec49-exact SUCCEEDED at 08:32:43.592962Z at the latter Source, NO_CANONICAL_PUBLICATION_DIRECTORY for RS-EC49AS (directory absence only). No shared state changed, no other owner/session adopted; verified own Activity binding unavailable, association pending.

## 1. Model and small two-sided witnesses (integer reference, arbitrary real candidate)

Let H,K be finite directed networks on the same terminal labels, with nonnegative capacities, all labels embedded injectively in each graph. There are eligible variable source labels P and variable sink labels Q, possibly overlapping, plus disjoint mandatory source and sink sets A0,B0 (disjoint from variable labels). For disjoint A subset P and B subset Q define h(A,B)=lambda_H(A0 union A,B0 union B), k analogously, where lambda is the minimum outgoing cut of a side containing the sources and excluding the sinks. Unpinned terminals are FREE. Fidelity means h<=r implies k=h and h>r implies k>r, with integer r>=0. For integer h,k this is equality of min(r+1,h) and min(r+1,k).

Lemma 1. If h is integer-valued and K has arbitrary nonnegative real capacities, every failure on (A,B) has a failure on (A',B') with A' subset A, B' subset B, |A'|<=r+1 and |B'|<=r+1. Proof: for fixed B the cut value as a function of A is monotone submodular by directed cut submodularity on minimizing sides, exactly as the fixed-sink predecessor (normalization is not needed; the empty value may be positive because of A0). The same holds in B by reversing all arcs. For a nonnegative integer monotone submodular f, if f(A)>=j, repeatedly add an element of positive marginal until reaching j; if none exists before reaching j then by submodularity f(A)=f(current), contradiction. At most j elements suffice, including the case that the empty value already reaches j. If f(A)=j then the attained value is exactly j. If h>r and k<=r, choose such an h-basis at threshold r+1; k does not increase. If h=j<=r and k<j, choose a basis for j; k does not increase. If h=j and k>j, choose the h-basis T for j. If k(T)!=j it witnesses failure; otherwise some e has positive k marginal at T (else submodularity implies k(A)=k(T)), and T+e still has h=j and now k>j. This gives |A'|<=r+1 while B stays fixed. Repeat in the second argument with A' fixed. Both dimensions now obey the bound and the final pair still differs. This includes j=0, r=0, empty variable sides, and mandatory terminals. If neither capacity function has integrality the predecessor's fixed-sink rational counterexample already rules out a size bound independent of denominator.

Corollary 1 (full pinning). For P=Q the common variable universe, equality for all complete partitions (A,P\A) is equivalent to equality on every disjoint partial pair (A,B). In each graph the partially pinned cut is exactly the minimum of the fully pinned cuts over all completions: any feasible cut determines a completion; each completion is a special case of the partial constraints. The observation map which keeps exact values <=r and sends every value >r to one top symbol commutes with finite minima. Thus equality on all full partitions implies equality on all partial pairs; the converse is immediate. This also holds for the rational candidate. A small partial mismatch certifies the existence of a fully pinned mismatch, but does not assert that every completion mismatches. To extract a specific completion in polynomial time, choose an optimal cut/side of the lower-valued observer and read off its full terminal partition. The other observer's value on that completion is at least its partial value, so the two still mismatch when their partial observations differ. Consequently unrestricted failure is in W[P] via the two small sets and polynomial exact min-cut, and an explicit XP bound is O(p^(r+1) q0^(r+1) poly(L)) with p=|P|, q0=|Q| (use max(1,p), max(1,q0), parameter factors). This is a two-sided witness from separate submodularity, rather than a claim of joint submodularity across both sides.

## 2. Radius-r fault-reachability profiles and exact computation

For the rest, both networks have nonnegative integer capacities. Contract each mandatory terminal group separately (if nonempty), cap positive arc capacities at r+1 and expand to distinct unit parallel arcs, removing zero arcs and loops. The expansion preserves every truncated cut and costs O((r+1)L) in explicit size, where L is the original encoding length. Use the same graph for all queries. A unit failure set X has |X|<=r. For a source a and potential sinks b,c define

 b ~_(a,r) c iff for EVERY X with |X|<=r, [b in Reach_{D-X}(a)] = [c in Reach_{D-X}(a)].

Include any contracted mandatory sink among the eligible sink labels. A source may itself be a potential sink, but queries never pin it to both sides. A coincident singleton target has no separator; it is always reachable. The relation is an equivalence relation. Let q_a be its number of classes (zero if no possible targets), and q be the maximum over source labels and both networks, including a contracted mandatory source. This is an actual computable input parameter, not an imposed upper bound on the number of terminals. Unreachable targets may form one class. For every target subset B, choose one representative for each of its occupied classes, denoted R_a(B). For every admissible deletion X, X separates a from B iff X separates a from R_a(B); hence the important separator families of size <=r are EXACTLY equal, including actual arc IDs, not only costs. Minimality and dominance can be evaluated within the same radius, since a dominating or smaller separator has no larger cost. This equivalence is exact for every fixed-network budget-r deletion observation; it is not a statement for graph edits, larger budgets or raw terminal identity observers.

Lemma 2 (constructible without enumerating deletions). For each a, form F_a = union over eligible b of I_r(a,b), the important edge separator lists for singleton target b; use the empty list when a=b. Compute the Boolean reachability signature of each possible sink across F_a. Then b,c have identical signatures iff b~_(a,r)c. One implication follows since each test deletes <=r arcs. If a deletion distinguishes b,c, orient the pair so b is unreachable and c reachable. It is an a-b separator; remove redundant edges and then choose a dominating (or equal-reach) important separator Y of no larger size. Existence follows from maximizing reachability under that finite budget among separators dominating X. Y still excludes b, retains c, and belongs to F_a. Hence signatures differ. Standard important-separator enumeration supplies <=4^r separators per fixed source and target set, FPT enumeration time. For edge separators the previous note gives the branching proof; see also Anand, Lee, Li, Saranurak, ICALP 2025, https://doi.org/10.4230/LIPIcs.ICALP.2025.12 for the standard directed bound (edge subdivision with protected original vertices) and their stronger all-subsets theorem. The latter is relevant background, not used as a claim of a parameter-only global bound. Thus profile partition preprocessing is f(r)poly(L) even when q is large: at most |Q plus mandatory|*4^r tests per a, each ordinary reachability. A quotient that preserves every one of the declared single-source deletion observations cannot merge two distinct classes: the definition supplies a distinguishing deletion. In a weighted interpretation, a budget-r deletion of parallel copies changes reachability only when all copies of an original arc have been deleted; capping at r+1 preserves all such low-budget tests.

## 3. Bounded sink-profile coordinate for both variable sides

Precompute, for each a, a table indexed by the subsets J of its q_a classes. Table entry I_r(a,R_J) contains the entire important separator family (at most 4^r lists of at most r arc identities). Table size in occurrence slots <=2^q*r*4^r per source, plus row structure; class lookup b -> class_a(b) is retained as a binary relation between source and target labels. Empty target subset has the one empty separator; infeasible entries have no separator. They must be distinguished. If a representative coincides with a, the corresponding target-set entry is infeasible. If it merely shares a class with a, that class is unseparable within budget, which is handled by the same rule.

The canonical simultaneous important-cut proof f40eb519... applies verbatim to any fixed set B of excluded vertices (replace the single y by B). In its proof union and intersection cut sides exclude all of B and submodularity is unchanged. For disjoint A,B (now including any mandatory vertices) we have the exact identity

 min(r+1,lambda_D(A,B)) =
 min(r+1, min_{Y_a in I_r(a,R_a(B)), a in A} |union_{a in A} Y_a|).

If the true joint cut has cost <=r, the maximal-reach minimum cut restricts simultaneously to important a-B cuts whose union is that exact cut; the profile replacement does not alter those lists. Conversely the union of any chosen separators separates A from B. Empty A gives zero; a nonempty selection containing an infeasible row gives infinity before truncation. This formula preserves all queries, partial restrictions and full completions at this radius for a fixed graph. It retains arc identity across all selected rows even though the local representative target sets need not be the same. It repairs the previous five-arc fork/merge obstruction: for each a the two targets have distinct radius-one profiles (delete the corresponding terminal's last arc), but the table entry for BOTH profiles has the central bottleneck as an important cut, not the last-arc choices from the singleton entries.

q may be much smaller than the number of reachable sink terminals. Example: arbitrarily many sinks joined in a directed cycle with r+1 parallel arcs on each link. Once any one is reachable after <=r failures, they all are, so they form one profile for every a outside the cluster. This is an unbounded sink universe with q=1 when those are all eligible sinks. For arbitrary many independent sink branches, q can grow unboundedly even when r=1 (deleting one branch distinguishes its target). The parameter is not bounded by r in general.

## 4. Deterministic W[1] membership and classification

Theorem. Integer two-sided failure belongs to W[1] parameterized by (r,q); fidelity belongs to co-W[1]. This includes arbitrary shared-role full port pinning by Corollary 1. It imposes no bound on hidden topology, degree, depth or number of eligible targets. Proof: preprocess tables as above in f(r,q)poly(L) time. Guess the number of variable source and target positions t,u <=r+1 using Lemma 1. Mandatory source/sink groups are contracted to at most one each. Include a mandatory source as a fixed row if present, and its fixed identity in a singleton color class; a mandatory target can be handled analogously. Thus <=2r+4 positions in total. Enumerate the bounded complete abstract pattern of (i) all source row class counts, ordered list lengths and slot equality/non-equality relations across all table entries, separately in H,K; (ii) for every source-position/target-position pair the class index of the target in that row, separately in H,K. The total number of arc slots is at most 2(r+2)2^q r4^r; row-list counts are also bounded. Fixed ordering of each actual row and local classes can be arbitrary deterministic. The number of patterns is a computable function of r,q alone (Bell-number factor for all equality relations). For each pattern mark occupied classes using the target-position indices, select the corresponding table entries, compute the two truncated values via union class counts, and keep only differing patterns. The computation depends only on parameters.

For each retained pattern make a colored graph. A color position contains vertices for possible actual labels of the required role, or just its fixed label for a mandatory position. Source-position vertices must match their complete row shapes and within-row equality/non-equality pattern in both networks. Edges between source positions require distinct labels and the entire cross-row equality AND inequality pattern in each network. Edges between source and target positions check the stated class index in each network by lookup, plus distinct labels where the two role universes overlap. Edges between target positions enforce distinct labels. All mandatory singleton constraints are checked the same way; empty-position case is evaluated directly. The selected row slots' equality relation is checked pairwise in full; the sink membership information is checked pairwise in full. Therefore a colorful clique realizes exactly the joint pattern, not just an upper bound on a cut cost, and gives a genuine discrepancy. Conversely every small mismatch yields its actual retained pattern and colorful clique. Each graph has O((r+1)L) vertices, construction f(r,q)poly(L), with explicit identity bit lengths charged; no super-polynomial preprocessing in the input length. Combine disjoint pattern graphs padded by universal dummy vertices to common target size <=2r+4, with no edges between components; handle all zero-size cases as constant instances. This is a single deterministic FPT reduction to ordinary Clique, proving membership. If a network is reversed, its source rows attach to target positions and its target-class checks attach to source positions; the same pairwise compatibility works, so orientations may be chosen independently in H,K to use the smaller actual maximum profile count. The theorem above needs only a common orientation, no reversal for correctness.

Hardness and exact scope: previous integer unit-star / incidence reduction ed7c0534d5d36865a86be30f6263562419a0c675 proves W[1]-hardness for a singleton fixed sink and integer candidate, with all lower layers faithful. For disjoint role sets, allow this sink to be selectable (empty sink set gives both zero); q=1. To make the two sides genuinely variable with arbitrarily many selectable sinks, replace the sole sink y by a cluster including y with r+1 parallel arcs on every link of a directed cycle; old source-to-sink connections enter y only. For every nonempty chosen target subset and every deletion of <=r unit arcs, reaching y is equivalent to reaching any chosen cluster vertex, so truncated old cuts are preserved; no new errors when the target subset is empty. All targets have one profile per source, including unreachable sources. This transformation has polynomial size with parameter factor. Thus co-W[1]-completeness already at q=1 for disjoint variable roles, even with an unbounded sink universe. For a common fully pinned variable universe, take the old source ports and y as all terminals with no mandatory vertices, using source ports of indegree zero and y of outdegree zero. When y is pinned to sink, full assignment cuts give the old fixed-sink observer (unselected source vertices, having no incoming arcs, can be pinned to sink at no increase). When y is pinned to source there are no paths to the remaining source-port sinks, so both cuts are zero. For each source port, target profiles partition into at most three classes: itself (always reachable), y (possibly separable), and every other source port (unreachable). For y, at most two classes. Therefore the full-pinning problem is co-W[1]-complete even for q<=3. The previous ETH exclusion f(r)L^{o(sqrt(r))} on these integer subclasses is inherited by these transformations; no linear integer exponent or general unbounded-profile W[1] membership is claimed.

## 5. Finite verification and remaining questions

Exact supplementary checks on 120 deterministic network pairs, 60 disjoint-role pairs and 60 overlapping/shared-role pairs, some with mandatory terminal pairs, 5..8 vertices, at most 16 unit arc identities, directed cycles and parallel arcs allowed. Some equal graph pairs, some independent. All disjoint variable query pairs, radii 0..3. For each graph compare brute cut and independent augmenting-path flow; compute profile signatures from important singleton separators obtained by exhaustive reachable sides and compare with all actual failure sets of size <=r. Compare each table entry against the actual target-set important list, compare joint union values and equality-pattern reconstruction against brute cuts. Check the two-sided small-witness theorem for integer and denominator-3 rational candidates, and full vs partial equivalence for shared-role pairs. No floating arithmetic or overflow in this finite domain. The script does NOT execute the production FPT enumeration or construct all colorful Clique instances, and the rational weighted tests do not claim profile classification for rational weights. The mathematical proof covers arbitrary finite integer graphs and the real-candidate witness bound separately. Finite data are supplementary, not independent review.

Actual output (two executions in the JS computation environment, identical):

```json
{
  "pairs": 120,
  "disjoint_role_pairs": 60,
  "shared_role_pairs": 60,
  "models": 240,
  "queries": 11772,
  "cut_flow_checks": 23544,
  "profile_pair_checks": 58184,
  "profile_rows": 3320,
  "profile_strict_merges": 2685,
  "local_list_checks": 155224,
  "union_checks": 94176,
  "identity_pattern_checks": 94176,
  "integer_radius_checks": 480,
  "rational_radius_checks": 480,
  "integer_failures": 298,
  "rational_failures": 407,
  "integer_small_witnesses": 298,
  "rational_small_witnesses": 407,
  "full_partial_checks": 480,
  "failures": 0
}
```

Reproduction (Node.js, no packages):

```js
function check(){
  let seed=0xec490830;
  const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n};
  const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
  const ids=(n,m)=>Array.from({length:n},(_,i)=>i).filter(i=>m&(1<<i));
  const sub=m=>{let a=[];for(let x=m;;x=(x-1)&m){a.push(x);if(!x)return a}};
  const stat={pairs:0,disjoint_role_pairs:0,shared_role_pairs:0,models:0,queries:0,cut_flow_checks:0,profile_pair_checks:0,profile_rows:0,profile_strict_merges:0,local_list_checks:0,union_checks:0,identity_pattern_checks:0,integer_radius_checks:0,rational_radius_checks:0,integer_failures:0,rational_failures:0,integer_small_witnesses:0,rational_small_witnesses:0,full_partial_checks:0,failures:0};
  function ok(v,m){if(!v){stat.failures++;throw Error(m)}}
  function gen(n){let E=[];for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&rnd(6)===0&&E.length<16){E.push([u,v]);if(rnd(8)===0&&E.length<16)E.push([u,v])}return {n,E}}
  function reach(g,A,X){let R=A,old;do{old=R;for(let i=0;i<g.E.length;i++){let [u,v]=g.E[i];if(!(X&(1<<i))&&(R&(1<<u)))R|=1<<v}}while(R!==old);return R}
  function boundary(g,R){let X=0;for(let i=0;i<g.E.length;i++){let [u,v]=g.E[i];if((R&(1<<u))&&!(R&(1<<v)))X|=1<<i}return X}
  function raw(g,A,B,w){let best=Infinity;for(let R=0;R<(1<<g.n);R++)if((R&A)===A&&!(R&B)){let X=boundary(g,R),z=w?ids(g.E.length,X).reduce((s,i)=>s+w[i],0):pop(X);best=Math.min(best,z)}return best}
  function flow(g,A,B){let n=g.n,s=n,t=n+1,C=Array.from({length:n+2},()=>Array(n+2).fill(0)),big=g.E.length+1;for(let[u,v]of g.E)C[u][v]++;for(let i of ids(n,A))C[s][i]=big;for(let i of ids(n,B))C[i][t]=big;let f=0;for(;;){let P=Array(n+2).fill(-1),Q=[s];P[s]=s;for(let k=0;k<Q.length&&P[t]<0;k++)for(let v=0;v<n+2;v++)if(P[v]<0&&C[Q[k]][v]){P[v]=Q[k];Q.push(v)}if(P[t]<0)return f;let d=big;for(let v=t;v!==s;v=P[v])d=Math.min(d,C[P[v]][v]);for(let v=t;v!==s;v=P[v]){C[P[v]][v]-=d;C[v][P[v]]+=d}f+=d}}
  function important(g,a,B,r){let L=[];for(let R=0;R<(1<<g.n);R++)if((R&(1<<a))&&!(R&B)){let X=boundary(g,R),c=pop(X);if(c<=r&&reach(g,1<<a,X)===R)L.push({R,X,c})}return L.filter(x=>!L.some(y=>y.R!==x.R&&(x.R&y.R)===x.R&&y.c<=x.c)).map(x=>x.X).sort((a,b)=>a-b)}
  function delMasks(m,r){let out=[0];function rec(i,X,k){if(!k)return;for(let j=i;j<m;j++){let Y=X|(1<<j);out.push(Y);rec(j+1,Y,k-1)}}rec(0,0,r);return out}
  function table(g,AP,BP,r){let rows=new Map(),D=delMasks(g.E.length,r),targets=ids(g.n,BP);for(let a of ids(g.n,AP)){
    let F=[...new Set(targets.flatMap(b=>important(g,a,1<<b,r)))],sig=(b,L)=>L.map(X=>(reach(g,1<<a,X)>>b)&1).join("");
    let groups=new Map(),cls=new Map(),reps=[];
    for(let b of targets){let key=sig(b,F);if(!groups.has(key)){groups.set(key,reps.length);reps.push(b)}cls.set(b,groups.get(key))}
    let brute=targets.map(b=>sig(b,D));for(let i=0;i<targets.length;i++)for(let j=0;j<targets.length;j++){ok((cls.get(targets[i])===cls.get(targets[j]))===(brute[i]===brute[j]),"profile");stat.profile_pair_checks++}
    stat.profile_rows++;if(reps.length<targets.length)stat.profile_strict_merges++;
    let L=[];for(let U=0;U<(1<<reps.length);U++){let B=ids(reps.length,U).reduce((m,i)=>m|(1<<reps[i]),0);L.push(important(g,a,B,r))}
    rows.set(a,{cls,reps,L})
  }return rows}
  function union(lists,r,pattern){let best=r+1;
    if(!pattern){function go(i,X){if(pop(X)>=best)return;if(i===lists.length){best=pop(X);return}for(let Y of lists[i])go(i+1,X|Y)}go(0,0);return best}
    let rel=new Map(),next=0,rows=lists.map(L=>L.map(X=>ids(30,X).map(e=>{if(!rel.has(e))rel.set(e,next++);return rel.get(e)})));
    function go(i,X){if(X.size>=best)return;if(i===rows.length){best=X.size;return}for(let Y of rows[i])go(i+1,new Set([...X,...Y]))}go(0,new Set());return best
  }
  function bad(h,k,r,d){return h<=r?k!==h*d:k<=r*d}
  for(let z=0;z<120;z++){
    let shared=z>=60,n=shared?5+rnd(3):5+rnd(4),P=shared?(1<<(3+rnd(n-3)))-1:0,AP=shared?P:((1<<(2+rnd(2)))-1),BP=shared?P:(((1<<(n-1))-1)^AP);
    let a0=0,b0=0;if(shared&&z%2===0){let free=ids(n,((1<<n)-1)^P);if(free.length>=2){a0=1<<free[0];b0=1<<free[1]}}
    let g=gen(n),h=z%3===0?{n,E:g.E.map(e=>e.slice())}:gen(n);
    let w=h.E.map(()=>1+rnd(5)),Q=[];
    for(let A of sub(AP))for(let B of sub(BP))if(!(A&B)){let S=A|a0,T=B|b0,x=raw(g,S,T),y=raw(h,S,T);ok(x===flow(g,S,T)&&y===flow(h,S,T),"flow");stat.cut_flow_checks+=2;Q.push({A,B,S,T,x,y,v:raw(h,S,T,w)});stat.queries++}
    stat.pairs++;stat.models+=2;if(shared)stat.shared_role_pairs++;else stat.disjoint_role_pairs++;
    for(let r=0;r<=3;r++){
      for(let G of [g,h]){
        let R=table(G,AP|a0,BP|b0,r);
        for(let q of Q){let L=[];for(let a of ids(n,q.S)){let row=R.get(a),U=ids(n,q.T).reduce((m,b)=>m|(1<<row.cls.get(b)),0),actual=important(G,a,q.T,r);ok(JSON.stringify(row.L[U])===JSON.stringify(actual),"local list");stat.local_list_checks++;L.push(row.L[U])}
          let v=Math.min(r+1,G===g?q.x:q.y);ok(union(L,r,false)===v,"union");stat.union_checks++;ok(union(L,r,true)===v,"pattern");stat.identity_pattern_checks++}
      }
      let full=Q.filter(q=>(q.A|q.B)===P);
      for(let [field,d,label] of [["y",1,"integer"],["v",3,"rational"]]){
        let F=Q.filter(q=>bad(q.x,q[field],r,d));let small=F.some(q=>pop(q.A)<=r+1&&pop(q.B)<=r+1);
        ok(!F.length||small,"small witness");stat[label+"_radius_checks"]++;
        if(F.length){stat[label+"_failures"]++;if(small)stat[label+"_small_witnesses"]++}
        if(shared){ok(F.length>0===full.some(q=>bad(q.x,q[field],r,d)),"full/partial");stat.full_partial_checks++}
      }
    }
  }
  return stat
}
console.log(check());
```

## Next
Study whether the full class-table dependence can be replaced by bounded jointly budget-preserving row fragments even when q is unbounded, leveraging the all-subsets important separator theorem without an input exponent depending on r. Also study stronger integer ETH exponents. Existing native science pin is unchanged. Activity association and independent mathematical review remain pending.
