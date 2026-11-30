# EC49 — Optimal-derivation language verifier: general rational fidelity is FPT(r,w)

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External finite directed-cut observer, not native physical attribution. This continues immutable predecessor f2b3b962f48377670d02f9fca86538cdbb78c97c:research_notes/portable_direct/EC49_RATIONAL_BRANCH_MOMENT_HUB_MODULATOR_VERIFIER.md (blob 6cee6f67ef2c1f99307ee1896714e45f289bd05c). Original frozen seed 20261128, 350 models, 1002 positions and capacity trajectories unchanged, not replayed. Native BRC frontier 25<=M14<=27, next structure 2046 unchanged; no native physical computation. New supplementary experiment seed 2026113015. This is an author theorem on the predecessor's precise observer, not a formal Result or review.

Global entries verified at immutable main 4d0ff44ccee1c105a70d95372466ab9262c3125f (entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e / 108cd58e0458070b5f1a8171d2f66c8c3d0aa613); P000 V4 projection checked against original canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, ACTIVE worldview, task role, informed research and math/output/code/journal rules read. Current normative EM main 9b1aed88a5ee8ba8c3b11b90bc9984d9b9b2513b: continuation, portable and P000 read at immutable ref; foundation startup, joint-preservation and residual observer contracts read. em_status succeeded for authenticated transport, no own research identity or execution authority established. Topic receipt r4-20261130-1530Z-ec49 SUCCEEDED, NO_CANONICAL_PUBLICATION_DIRECTORY, observed 2026-11-30T15:30:06.456335Z on that Source. Owner read r4-20261130-1530Z-leased last observed RUNNING at native runner; preserve original request. Independent non-overwriting portable note; no shared CLAIM or replacement identity. Activity/canonical integration pending.

## 1. Exact problem and result

H,C finite directed graphs, nonnegative integer capacities on H, nonnegative rational capacities on C. They share the same free terminals P and fixed source s and sink t; otherwise hidden vertices are disjoint (rename as needed). Let h(U), K(U) be their projected mincut functions minus their respective unrestricted global mincuts, for U subset P. For integer r>=0, T_r(x)=x when x<=r, TOP otherwise. Decide whether for every U, T_r(h(U))=T_r(K(U)). Let w be treewidth of the joint undirected support after deleting s,t. Input length L includes all capacity encodings. A decomposition is supplied or found by a standard FPT treewidth algorithm.

THEOREM. This exact full rational verification is FPT(r,w), without any restriction on the number, topology or terminal boundary of hidden nodes on either side. No bounded hub modulator, activation depth, torso width, double-zero extreme, or common denominator numerical bound is required. The proof below does not depend on the predecessor's separate lower cut-flow theorem. The fundamental new coordinate is the set of candidate boundary labels that realize the *global class-conditioned partial optimum for this very visible assignment*. An empty set is a retained obstruction, not a discarded state.

## 2. Normalization and decomposition

Normalize both graphs by unrestricted exact maxflows. For every full s-t cut X, its residual-network cut value is original cut minus maxflow value, by net flow conservation. Thus projected residual mincuts are h,K exactly. Reference residual arc capacities are nonnegative integers (integral flow); candidate residual arcs can be multiplied by D, the product of all original rational denominators, to obtain nonnegative integers. log D is polynomial in L; no loop depends on the numeric size of D. Residual support introduces no new undirected edge. Fixed s,t give constants/unary factors. Take a rooted nice decomposition of width w with empty root and leaves; introduce each residual arc/factor exactly once at a node containing its free scope (including constant-only nodes). For a node v with bag B_v, let P_v be all visible terminals occurring in its subtree, and R_v,C_v its reference and candidate hidden bag vertices. All forgotten hidden labels are existential, not part of visible assignments. Factors are assigned to nodes, so joins do not double-charge edges or constants.

For every visible assignment X on P_v define its deterministic reference key q_v(X)=(visible bag labels, t_v), with
t_v(alpha)=min(r+1, min partial reference residual cost for X and boundary reference labels alpha).
The inner minimum ranges over reference hidden vertices occurring below v except the prescribed bag labels. Nonnegative reference capacities make clipping commute with addition and minimum. Introduce-visible fixes its new bit, introduce-reference duplicates table across the new label, introduce-candidate leaves t unchanged. Forget-visible removes the bag bit, forget-reference minimizes over the removed label, forget-candidate leaves t unchanged. Reference factor adds its nonnegative integer cost with clipping; candidate factor leaves q unchanged. Join adds the two tables pointwise with clipping and matches visible bag labels. Therefore q is deterministic per X, and all legal combinations of child visible assignments with agreeing bag bits yield precisely the parent assignments. No count of reference hidden lifts enters q.

There are at most Q=2^(w+1)(r+2)^(2^(w+1)) possible keys per node.

## 3. First pass: exact candidate minima within reference-key classes

For every attained key q and candidate boundary labeling beta in {0,1}^C_v, define
L_v(q,beta)=min_{X:q_v(X)=q} min_{candidate internal labels consistent with X,beta} partial scaled candidate residual cost.
There is always a candidate internal assignment (all variables Boolean, no hard constraints; fixed terminals handled by substitution), so attained keys have finite minima. Nonattained keys are omitted. This is not K for any specific visible X. It is the exact joint minimum over an entire reference class. The table is computed by standard weighted transitions with q deterministic: introduce-visible picks its bit, introduce-candidate picks its label; forget-visible and forget-candidate minimize over the corresponding child key or label; reference operations update q; candidate factors add their scaled cost; join adds child minima with identical candidate boundary labels and compatible reference keys. Minimize across every allowed transition producing the parent state (q,beta).

Formally a transition e to a parent state (q,beta) has zero, one, or two child states (q_i,beta_i) and local integer weight d_e. Its value is d_e+sum_i L_i(q_i,beta_i). The transition is tight when that value equals L_v(q,beta). Tightness is an exact integer comparison, not an approximation. Store or recompute all tight transitions. At a join any two visible assignments with agreeing bag bits combine, and independent child hidden assignments with agreeing candidate bag bits combine. Thus every finite table optimum is attained, including when its child witnesses differ across distinct beta.

At empty root q is a scalar j in 0,...,r+1 (r+1 is TOP); beta is the unique empty label. L_root(j) is min over all candidate lifts of all visible X with clipped reference value j. Consequently the whole lower condition is precisely L_root(j)>=Dj for j<=r and L_root(r+1)>Dr for an attained high class. Test this first. A nonempty low class with L_root(j)>Dj already fails upper fidelity. The remaining case is L_root(j)=Dj, for which the problem is whether EVERY visible assignment in that class attains this same optimum.

## 4. Second pass: determinize the optimal-derivation language, not the rational energies

For a fixed visible assignment X on P_v define its optimal-boundary signature
G_v(X)={beta: there exists a candidate lift for this X,beta whose partial cost equals L_v(q_v(X),beta)}.
An equivalent definition is existence of a derivation using only tight first-pass transitions. Proof by induction: if an actual minimizing lift for the fixed X achieves the class optimum, every used child state must achieve its own class optimum. Otherwise replacing just that child by a witness of its lower L (which may change forgotten visible labels) keeps the child reference key, bag labels and candidate boundary, so keeps the parent state and strictly lowers its cost, contradiction. Conversely tightness and compatible optimal child witnesses for the *same prescribed X* construct a lift with exactly L_v. This argument uses local factor additivity, preservation of the deterministic reference key and bag compatibility, not submodular maximization, nor a claim that each actual X has an optimal boundary label.

For each node retain the *attained pairs* (q,G), including G=empty. Optionally retain exact number of visible assignments of each pair; counts are not needed for decision. For an introduce node, fix the newly introduced visible bit if any; for a forget node, project visible bag bit but retain the underlying visible assignment, or project candidate hidden label existentially via tight transitions. For each tuple of attained child pairs (q_i,G_i) with matching visible bag labels (and local visible bit where needed), the parent q is deterministic. Compute a single parent mask G by scanning every tight transition to (q,beta) with those child keys and with beta_i in G_i for every child. Include beta iff such transition exists. At a join this requires compatible candidate boundary labels; the same beta must be witnessed on both sides. Multiple existential witnesses for one X set the same bit, not multiple counts. At a leaf start with the empty visible assignment and all optimal boundary labels (empty leaf has the single empty label). Union attained pairs over tuples. If counting, multiply counts for disjoint child interiors at joins, sum counts for distinct tuples producing the same pair; introduce-visible branches on its two different assignments, forget-visible retains assignments. This is exact because child visible assignments agree on the shared bag and restrict uniquely from their union. Candidate existential nondeterminism is completely internal to mask calculation; it is not counted as distinct visible assignments.

Induction gives exactly all attained (q,G). At root of low class j with L_root(j)=Dj, the unique empty beta belongs to G_root(X) iff the candidate projection equals j for that X. Therefore upper fidelity is equivalent to absence of an attained pair (j,empty) for every such class. Together with the first-pass lower and minimum equality tests this decides the original full observer. The method detects arbitrarily small positive rational gaps exactly, even if all candidate branch costs are distinct and all global hub families are unbounded.

IMPORTANT: merely keeping the union of masks over a class is wrong: one visible assignment may attain the optimum while another cannot. The attained family of masks, including empty, is the necessary retained joint coordinate for this algorithm. Likewise computing a minimum independently over reference states without retaining q would allow substitution to change the reference observer. This construction preserves exactly the declared decision observer and optional optimal-visible-language counts; it is not a representation of all individual rational energies or a physical branch erasure certificate.

## 5. Parameter and bit complexity

Let B=2^(w+1), Q=B(r+2)^B. Per node first pass at most QB states, second pass at most Q*2^B pairs. For a conservative bound, enumerate at most Q^2 child reference-key pairs, B^3 candidate label triples, and 2^(2B) child mask pairs, with polynomial-in-B table operations and exact integer comparisons. Unary nodes are covered by the same bound. Total arithmetic/combinatorial work O(N Q^2 2^(2B) B^4) for nice decomposition size N; memory O(N(QB+Q*2^B)*poly(B,L)), allowing backpointers. All L values are bounded by sum of scaled original/residual capacities, hence polynomial bit length in L; optional counts <=2^|P| have O(|P|) bits. Multiplication of counts and exact integer arithmetic are polynomial in bit lengths. Computing the flow normalizations is polynomial in input bit length (e.g. Edmonds-Karp after denominator clearing); nice-decomposition transformation is polynomial in N and w; standard FPT treewidth preprocessing when needed is separate. Thus T=f(r,w)poly(L,N) with no dependence on a global number of candidate branches or candidate capacity precision other than input bit length.

Witness extraction: store for each attained pair a child tuple realizing it. If root lower fails, traceback minimizing transitions recovers visible X and candidate lift; the root reference class certifies the violation. If root low minimum exceeds Dj, traceback any attained pair in that class. If root low equality holds but empty mask attained, traceback its realizing visible assignment. On that assignment no tight candidate lift exists and all lifts are >=Dj, so K>j; optional exact mincut of that fixed X returns numeric gap. For positive verification all attained root pairs are checked. Output witness length is polynomial. The general theorem is proved using nice-tree nodes; executable supplement below implements grouped binary-tree column bags (each column one port, one reference hidden and one candidate hidden, each edge of the column tree arbitrary within-side cross-column arcs); its tuple calculation is exactly the local composition with child boundary minimization and then tight-mask propagation. This tests genuinely branching joins, not only paths. Generic nice-decomposition software and independent review are not yet executed.

## 6. Supplementary exact experiment

Independent deterministic BigInt code below. Small models have 3--6 visible terminals, 3--6 reference and candidate hidden vertices, random directed arcs and unary offsets on trees with both fixed and random parent structure. Reference and candidate residual identities checked on every raw cut in each enumerated table; some reference tables are additionally enumerated to choose zero-state-preserving perturbations (included in raw counts). Exact optimal-language cardinalities and minima for every attained root class compared with full visible/hidden enumeration. Large models have connected unbounded candidate hidden trees, each touching a distinct port, and branching column trees. Exact reference copied to candidate and a tiny 1/D unary increment on one leaf in paired cases. All-zero is normalized zero; that singleton has reference value <=3 by setting all hidden bits zero; therefore the increment is a genuine upper error at r=3 and global lower still holds. Large cases use DP, not exponential enumeration. Common denominator D=10^35+19 in the high-precision family. No physical interpretation, no independent review. Next: independent adversarial proof review, general nice-tree implementation, compare old FPT/XP interfaces, and assess which original EC49 mother-objective requirements this theorem actually closes.

Actual output:

```json
{
  "small_models": 96,
  "large_models": 6,
  "raw_reference_cuts": 239040,
  "raw_candidate_cuts": 133056,
  "residual_identity_checks": 372096,
  "radius_cases": 576,
  "lower_pass": 499,
  "full_pass": 298,
  "upper_errors": 201,
  "root_cell_checks": 2336,
  "root_optimal_language_counts": 2336,
  "tuple_transitions": 26404,
  "mask_combinations": 39070,
  "branching_tuples": 20390,
  "peak_reference_cells": 30,
  "peak_mask_cells": 40,
  "large_cases": [
    {
      "ports": 31,
      "connected_candidate_hidden": 31,
      "scale": "100000000000000000000000000000000019",
      "tiny_error": false,
      "lower": true,
      "full": true,
      "visible_states": "2147483648",
      "root_cells": 4
    },
    {
      "ports": 31,
      "connected_candidate_hidden": 31,
      "scale": "100000000000000000000000000000000019",
      "tiny_error": true,
      "lower": true,
      "full": false,
      "visible_states": "2147483648",
      "root_cells": 4
    },
    {
      "ports": 63,
      "connected_candidate_hidden": 63,
      "scale": "100000000000000000000000000000000019",
      "tiny_error": false,
      "lower": true,
      "full": true,
      "visible_states": "9223372036854775808",
      "root_cells": 4
    },
    {
      "ports": 63,
      "connected_candidate_hidden": 63,
      "scale": "100000000000000000000000000000000019",
      "tiny_error": true,
      "lower": true,
      "full": false,
      "visible_states": "9223372036854775808",
      "root_cells": 4
    },
    {
      "ports": 127,
      "connected_candidate_hidden": 127,
      "scale": "100000000000000000000000000000000019",
      "tiny_error": false,
      "lower": true,
      "full": true,
      "visible_states": "170141183460469231731687303715884105728",
      "root_cells": 4
    },
    {
      "ports": 127,
      "connected_candidate_hidden": 127,
      "scale": "100000000000000000000000000000000019",
      "tiny_error": true,
      "lower": true,
      "full": false,
      "visible_states": "170141183460469231731687303715884105728",
      "root_cells": 4
    }
  ],
  "inconsistencies": 0
}
```

Executable code (Node.js, no dependencies):
```javascript
function experiment(){
  let seed=2026113015>>>0;
  const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
  const out={small_models:0,large_models:0,raw_reference_cuts:0,raw_candidate_cuts:0,residual_identity_checks:0,radius_cases:0,lower_pass:0,full_pass:0,upper_errors:0,root_cell_checks:0,root_optimal_language_counts:0,tuple_transitions:0,mask_combinations:0,branching_tuples:0,peak_reference_cells:0,peak_mask_cells:0,large_cases:[],inconsistencies:0};
  const ck=(b,m)=>{if(!b){out.inconsistencies++;throw Error(m)}};
  const min=(a,b)=>a<b?a:b, sum=a=>a.reduce((x,y)=>x+y,0n);
  const add=(E,u,v,c)=>{c=BigInt(c);if(c>0n&&u!==v)E.push([u,v,c])};
  const cut=(E,label)=>E.reduce((a,[u,v,c])=>a+(label(u)&&!label(v)?c:0n),0n);
  function residual(E,k){
    const s=2*k,t=s+1,n=t+1,A=Array.from({length:n},()=>new Map());
    const get=(u,v)=>A[u].get(v)??0n;
    const inc=(u,v,d)=>A[u].set(v,get(u,v)+d);
    for(const [u,v,c] of E)inc(u,v,c);
    let flow=0n;
    while(true){
      const prev=Array(n).fill(-1),Q=[s];prev[s]=s;
      for(let i=0;i<Q.length&&prev[t]===-1;i++)for(const [v,c] of A[Q[i]])if(c>0n&&prev[v]===-1){prev[v]=Q[i];Q.push(v)}
      if(prev[t]===-1)break;
      let f=null;
      for(let v=t;v!==s;v=prev[v])f=f===null?get(prev[v],v):min(f,get(prev[v],v));
      for(let v=t;v!==s;v=prev[v]){inc(prev[v],v,-f);inc(v,prev[v],f)}
      flow+=f;
    }
    const R=[];for(let u=0;u<n;u++)for(const [v,c] of A[u])add(R,u,v,c);
    return {E:R,flow};
  }
  function brute(E,R,k,key){
    const s=2*k,t=s+1,v=[];
    for(let p=0;p<1<<k;p++){
      let best=null;
      for(let z=0;z<1<<k;z++){
        const lab=i=>i===s?1:i===t?0:i<k?(p>>i)&1:(z>>(i-k))&1;
        const c=cut(R.E,lab);
        out[key]++;out.residual_identity_checks++;
        ck(cut(E,lab)-R.flow===c,"residual identity");
        best=best===null?c:min(best,c);
      }v.push(best);
    }return v;
  }
  function factor(E,k,parent){
    const s=2*k,t=s+1,local=Array.from({length:k},()=>[]),edge=Array.from({length:k},()=>[]);
    const col=v=>v<2*k?v%k:-1;
    for(const e of E){
      const a=col(e[0]),b=col(e[1]);
      if(a<0||b<0||a===b)local[Math.max(0,a,b)].push(e);
      else{const i=parent[a]===b?a:b;ck(parent[i]===(i===a?b:a),"edge support");edge[i].push(e)}
    }
    const L=local.map((es,i)=>Array.from({length:4},(_,m)=>cut(es,v=>v===s?1:v===t?0:v===i?(m>>1)&1:m&1)));
    const B=edge.map((es,i)=>Array.from({length:16},(_,m)=>cut(es,v=>{
      const j=col(v),a=j===i?(m&3):(m>>2);return v<k?(a>>1)&1:a&1;
    })));
    return {L,B};
  }
  function dp(H,C,k,parent,r,D){
    const ch=Array.from({length:k},()=>[]);
    for(let i=1;i<k;i++)ch[parent[i]].push(i);
    const cap=x=>x>BigInt(r)?r+1:Number(x);
    const mix=(lists,fn,cur=[],i=0)=>{if(i===lists.length){fn(cur);return}for(const v of lists[i])mix(lists,fn,[...cur,v],i+1)};
    function visit(i){
      const kids=ch[i],cs=kids.map(visit),T=new Map(),trans=[];
      for(let x=0;x<2;x++)mix(cs.map(t=>[...t.values()]),child=>{
        out.tuple_transitions++;if(kids.length>=2)out.branching_tuples++;
        const h=[0,1].map(z=>cap(H.L[i][2*x+z]+sum(child.map((s,j)=>min(...[0,1].map(q=>BigInt(s.t[q])+H.B[kids[j]][(2*x+z)*4+2*s.x+q]))))));
        const childMin=[0,1].map(y=>child.map((s,j)=>min(...[0,1].map(q=>s.lo[q]+C.B[kids[j]][(2*x+y)*4+2*s.x+q]))));
        const lo=[0,1].map(y=>C.L[i][2*x+y]+sum(childMin[y]));
        const key=[x,...h].join(",");
        if(!T.has(key))T.set(key,{x,t:h,lo:lo.slice(),sig:new Map()});
        else{const s=T.get(key);s.lo=s.lo.map((v,y)=>min(v,lo[y]))}
        trans.push({key,x,child,childMin,lo});
      });
      for(const tr of trans){
        const s=T.get(tr.key);
        mix(tr.child.map(v=>[...v.sig]),parts=>{
          out.mask_combinations++;
          let mask=0;
          for(let y=0;y<2;y++){
            if(tr.lo[y]!==s.lo[y])continue;
            const ok=tr.child.every((v,j)=>[0,1].some(q=>
              (parts[j][0]&(1<<q))!==0&&v.lo[q]+C.B[kids[j]][(2*tr.x+y)*4+2*v.x+q]===tr.childMin[y][j]));
            if(ok)mask|=1<<y;
          }
          const n=parts.reduce((p,v)=>p*v[1],1n);
          s.sig.set(mask,(s.sig.get(mask)??0n)+n);
        });
      }
      out.peak_reference_cells=Math.max(out.peak_reference_cells,T.size);
      out.peak_mask_cells=Math.max(out.peak_mask_cells,[...T.values()].reduce((n,s)=>n+s.sig.size,0));
      return T;
    }
    const tree=visit(0),R=new Map();
    for(const s of tree.values()){
      const j=Math.min(...s.t),lo=min(...s.lo);
      if(!R.has(j))R.set(j,{lo,count:0n,opt:0n});
      else R.get(j).lo=min(R.get(j).lo,lo);
    }
    for(const s of tree.values()){
      const j=Math.min(...s.t),o=R.get(j);
      for(const [mask,n] of s.sig){
        o.count+=n;
        if([0,1].some(y=>(mask&(1<<y))!==0&&s.lo[y]===o.lo))o.opt+=n;
      }
    }
    ck(sum([...R.values()].map(v=>v.count))===1n<<BigInt(k),"visible count");
    const lower=[...R].every(([j,o])=>j<=r?o.lo>=BigInt(j)*D:o.lo>BigInt(r)*D);
    const full=lower&&[...R].every(([j,o])=>j>r||o.lo===BigInt(j)*D&&o.opt===o.count);
    return {R,lower,full};
  }
  function compare(H,C,k,parent,D,radii){
    const HR=residual(H,k),CR=residual(C,k),HF=factor(HR.E,k,parent),CF=factor(CR.E,k,parent);
    const h=brute(H,HR,k,"raw_reference_cuts"),c=brute(C,CR,k,"raw_candidate_cuts");
    for(const r of radii){
      out.radius_cases++;
      const v=dp(HF,CF,k,parent,r,D),expected=new Map();
      for(let i=0;i<h.length;i++){
        const j=h[i]>BigInt(r)?r+1:Number(h[i]),p=c[i];
        if(!expected.has(j))expected.set(j,{lo:p,count:0n,opt:0n});
        const q=expected.get(j);q.lo=min(q.lo,p);q.count++;
      }
      for(let i=0;i<h.length;i++){const j=h[i]>BigInt(r)?r+1:Number(h[i]);if(c[i]===expected.get(j).lo)expected.get(j).opt++}
      ck(v.R.size===expected.size,"root keys");
      for(const [j,e] of expected){
        const a=v.R.get(j);ck(a.lo===e.lo&&a.count===e.count,"root min/count");out.root_cell_checks++;
        ck(a.opt===e.opt,"optimal visible language count");out.root_optimal_language_counts++;
      }
      const low=h.every((x,i)=>x<=BigInt(r)?c[i]>=x*D:c[i]>BigInt(r)*D);
      const full=h.every((x,i)=>x<=BigInt(r)?c[i]===x*D:c[i]>BigInt(r)*D);
      ck(v.lower===low&&v.full===full,"verdict");
      if(low)out.lower_pass++;if(full)out.full_pass++;if(low&&!full)out.upper_errors++;
    }
  }
  for(let m=0;m<96;m++){
    const k=3+rnd(4),D=m%3===0?10n**35n+19n:m%3===1?7n:1n,s=2*k,t=s+1,H=[],C=[];
    const p=[-1,...Array.from({length:k-1},(_,i)=>m%2===0?Math.floor(i/2):rnd(i+1))];
    add(H,s,t,1+rnd(5));
    for(let i=0;i<k;i++){
      for(const v of [i,k+i]){add(H,s,v,rnd(4));add(H,v,t,rnd(4))}
      add(H,i,k+i,1+rnd(4));add(H,k+i,i,rnd(4));
      if(i)for(const u of [i,k+i])for(const v of [p[i],k+p[i]]){add(H,u,v,rnd(3));add(H,v,u,rnd(3))}
    }
    for(const [u,v,c] of H)add(C,u,v,c*D);
    if(m%4!==0){
      const hr=residual(H,k),h=brute(H,hr,k,"raw_reference_cuts"),a=h.findIndex(x=>x===0n);
      if(m%4===1||m%4===2)for(let i=0;i<k;i++)if((i+m)%3===0)add(C,(a>>i)&1?s:i,(a>>i)&1?i:t,1n);
      if(m%4===2||m%4===3){const e=C.find(e=>e[0]<2*k&&e[1]<2*k&&e[2]>0n);if(e)e[2]-=1n}
      if(m%4===3){add(C,k+(k-1),t,BigInt(rnd(3))*D+1n)}
    }
    compare(H,C,k,p,D,[0,1,2,3,5,8]);out.small_models++;
  }
  for(const k of [31,63,127])for(const bad of [false,true]){
    const D=10n**35n+19n,s=2*k,t=s+1,H=[],C=[],p=[-1,...Array.from({length:k-1},(_,i)=>Math.floor(i/2))];
    add(H,s,t,7);
    for(let i=0;i<k;i++){
      add(H,i,t,1);add(H,i,k+i,2);add(H,k+i,i,1);
      if(i){add(H,k+i,k+p[i],1);add(H,k+p[i],k+i,1)}
    }
    for(const [u,v,c] of H)add(C,u,v,c*D);
    if(bad)add(C,k-1,t,1n);
    const HR=residual(H,k),CR=residual(C,k),v=dp(factor(HR.E,k,p),factor(CR.E,k,p),k,p,3,D);
    ck(v.lower&&v.full===!bad,"large expected verdict");
    out.large_models++;
    out.large_cases.push({ports:k,connected_candidate_hidden:k,scale:D.toString(),tiny_error:bad,lower:v.lower,full:v.full,visible_states:(1n<<BigInt(k)).toString(),root_cells:v.R.size});
  }
  return out;
}
console.log(JSON.stringify(experiment(),null,2));
```
