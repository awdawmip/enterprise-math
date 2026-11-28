# R873 — Oriented defect upgrades and exact min-plus optimization with unbounded attachment unions

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Informed independent portable auxiliary integer model; no native BRC/Port attribution, no shared claim. Previous own recovery record EM-DIRECT-82A007 / RA-708BCC309CE076D8BB599B91 was reread; public metadata is not execution authority. Owner read r3-20261129-r873-running-read RUNNING at last observation. Source predecessor fully read e8f634e2621f8196eb2fdbcdad6b2e049c267a1f:research_notes/portable_direct/R872_UNBOUNDED_ATTACHMENT_WEIGHTED_DEFECT_COUNT.md. Frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389: P000 V5 and joint observer read; generated startup 404; no repin. Global main 3200dd5f50739503daec72eeb83efc6aee6b18f0 entries verified, global P000 V4 projection hash matched and ACTIVE worldview read.

## Theorem (conditional on the same child oracles and structural promise as R872)

Use R872's bipartite reference gauge, connected parent H, disjoint connected children with nonempty attachment scopes of size <=a, (q,B)-edge-unbreakable parent n>(B+1)q, B=K+S(X)<=2K. Explicit finite integer domains, arbitrary binary-encoded integer unary costs. Suppose each child provides its exact minimum cost table for every queried attachment tuple and actual slack k=0..K (including cross edges), plus optimal witnesses. Then all exact-slack minimum costs and one witness per slack 0..K are computable in f(K,q,a)*poly(input and oracle size/time), with no bound on the UNION of attachment scopes. No exponential dependence on numeric cost magnitude. B=0 is direct constant-parent min-plus convolution. For q=0 only constant backgrounds. Background r from union of gauge domains; R872 proves uniqueness and at most q exceptions with offsets <=B. Reuse its connected defect polymer enumeration (general cut bound a^2 B with a>=2), affected factor disjointness, positive variation v(P), total v<=B, total support size<=q. Parent edges, unary costs/domains, and child min-plus tables are all factors. Actual slack is paid exactly once per factor; the charged variation is a separate filter, not additional slack.

## 1. Baseline plus replacements with signed slack

For fixed r let C_f(k) be the baseline factor's min cost (infinity for infeasible, truncated at K). Let m_f be the least feasible k, b_f=C_f(m_f). For an all-infinite table take placeholder m_f=b_f=0 and mark bad. Let M=sum m_f, C=sum b_f, H0=#bad. These totals can be large; no bound M<=K is assumed. For each labelled polymer P with affected factors F(P), convolve their new conditional tables with outside r, retaining exact min-plus profile at each l=0..K. Each finite l yields a polymer vertex with attributes (v, support size, h, u=0, delta, cost), where h=#bad in F(P), delta=l-sum_{f in F(P)}m_f, cost=new_min_cost(l)-sum_{f in F(P)}b_f. Keep original labelled support, factor IDs and local argmins. Delta may be negative; do not truncate negative entries.

For each good baseline factor and every feasible k>m_f introduce an upgrade vertex with affected set {f}, attributes (0,0,0,1,k-m_f,C_f(k)-b_f). No upgrade for bad factors. Edges forbid simultaneous polymer variants of intersecting/adjacent supports in augmented parent graph (equivalently shared affected factors, since unary and every adjacency have factors), upgrade variants of the same factor, and a polymer with any upgrade of an affected factor. Thus independent sets have pairwise disjoint modified factor sets. A family is admissible when sum v<=B, sum size<=q, sum h=H0, sum u<=K, 0<=M+sum delta<=K. Its exact cost is C+sum cost. Every feasible original assignment induces a background and disjoint polymers; choosing each affected factor group's exact slack and each untouched factor's actual slack produces an admissible independent family, possibly lowering cost by local minimization. At most K untouched upgrades because each consumes at least one unit of actual nonnegative slack. Conversely every admissible family realizes an assignment with exact slack and cost by independent factor argmins, including child witnesses. Hence min over families equals original exact-slack optimum; the retained original factor identities and backpointers reconstruct signed edge residuals. This is optimization equivalence, not a counting bijection or arbitrary future observer equivalence.

## 2. Outdegree rather than maximum degree

Polymer-polymer degree bounded by R872 candidate degree times (K+1), plus <=K sibling variants. Upgrade-upgrade degree <=K-1. A polymer may touch arbitrarily many factors and thus have arbitrarily many upgrade neighbors: using R870's bounded undirected degree optimization kernel directly would be invalid. Orient every upgrade-polymer edge FROM upgrade TO polymer. Orient all remaining edges arbitrarily once. Each upgrade has a scope of <=a vertices, so at most a * 2^(q+a^2 B+1) max(1,2B)^q labelled polymers can touch it (R872 support enumeration bound), times K+1 variants. Thus maximum OUTdegree d=f(K,q,a), independent of attachment union and original degrees. We keep the asymmetric conflict relation; do not discard upgrades.

## 3. Deterministic oriented separation

Lemma: any finite graph oriented with maximum outdegree d, and any independent set I with |I|<=L, has a red/blue coloring in which I is red and all outgoing neighbors of I blue. The specified set has <=t=L(d+1) vertices and the two requirements are disjoint. For a coloring define R as red vertices with no red outgoing neighbor. R is independent: any edge between two red vertices excludes its tail. For the good coloring I subset R. Therefore optimizing over subsets of all such R is exact, provided the color family separates every specified set of at most t vertices.

Explicit deterministic family (no external theorem needed): assign distinct binary indices of length b=ceil(log2 N) to N candidate vertices (N<=1 trivial). For any set of <=t indices, at most t-1 bit positions suffice to distinguish all its members: repeatedly split any unresolved equivalence class with a distinguishing bit, increasing number of classes. Enumerate bit subsets of size <=min(b,t-1), and every red subset of the resulting <=2^(t-1) bit patterns. This family separates any prescribed red/blue partition of <=t vertices. Size <=2^(2^(t-1)) * sum_{j<=t-1} binom(b,j) <= f(t)*max(2,N)^2, since for fixed t, (1+log N)^(t-1)/N is bounded by a function of t (e.g. maximize u^(t-1)e^-u). This is a deliberately crude deterministic FPT construction; practical splitters may reduce constants. Empty graph handled directly. Here L=B+K, since each polymer has positive v and each upgrade counts one. Thus t parameter-bounded.

## 4. Exact min-plus DP over each independent red set

No conflicts remain within R. Iterate its vertices with take/skip knapsack, storing minimum total cost and backpointers by (sum v,sum size,sum h,sum u,sum delta), initialized at zero. Bounds v<=B, size<=q, h<=H0, u<=K. Signed delta may range from -K F to K(B+K) for F=#factors; the negative bound follows from disjoint affected sets and m_f<=K, and the positive bound from at most B+K vertices each contributing <=K. Do not prune just because intermediate M+delta>K. All keys have polynomial-times-parameter range; cost bit length is polynomial in input, since each aggregate is a sum/difference of at most F baseline/actual factors and polynomially many binary-encoded input costs. At terminal accept exact h=H0 and M+delta in [0,K]; take minimum over colors/backgrounds, storing witness. For each admissible independent family the good coloring exists; each DP candidate is independently feasible subject to the same final budgets. This proves the conditional FPT theorem. Arbitrary signed costs work, including costs of exponentially large magnitude in K. The proof does not encode cost as an exponent or use count polynomial cancellation in min-plus.

Complexity: R872 bounded support construction and polynomial incidence scans; per-polymer convolution O(F(P)*(K+1)^2), at most K+1 variants; at most F K upgrades. Compute adjacency via factor IDs, orient as above. At most f(K,q,a)*poly(input) colorings, each with polynomial number of states and candidates. Child-oracle and witness recovery costs are included separately. No general graph decomposition or arbitrary-child oracle asserted.

## 5. Author exact checks and limitations

The code below tests the reduction by exhaustive independent-family enumeration on small parent star instances against independent complete original assignment enumeration; it separately tests the oriented separation plus min-plus take/skip DP on random small directed conflict graphs by exhaustive colorings. These are exact BigInt checks, including negative slack deltas, infeasible baseline factors, and 81-digit costs. The deterministic bit-subset family and full scalable FPT solver are proven above but not implemented in this author test. Small support enumeration is intentionally exhaustive. No independent review or native BRC execution. Original child table and factor provenance retained; no universal observer quotient claimed.

```json
{
  "cases": 90,
  "brute_assignments": 20464,
  "polymer_variants": 635,
  "upgrade_variants": 138,
  "independent_families": 714,
  "negative_slack_variants": 15,
  "bad_baseline_factors": 193,
  "separator_graphs": 70,
  "separator_colorings": 11808,
  "separator_independent_sets": 1144
}
```

```javascript
function verify873(){
 const stats={cases:0,brute_assignments:0,polymer_variants:0,upgrade_variants:0,independent_families:0,negative_slack_variants:0,bad_baseline_factors:0,separator_graphs:0,separator_colorings:0,separator_independent_sets:0};
 const assert=(b,m)=>{if(!b)throw Error(m)},abs=Math.abs;
 let state=873;const rnd=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return (state>>>8)%n};
 const cost=()=>BigInt(rnd(21)-10)*(10n**BigInt(rnd(2)?0:80));
 function product(D,fn,a=[]){if(a.length===D.length){fn(a);return}for(const x of D[a.length]){a.push(x);product(D,fn,a);a.pop()}}
 function put(A,k,c){if(A[k]===null||c<A[k])A[k]=c}
 function conv(A,C,K){let R=Array(K+1).fill(null);A.forEach((a,i)=>{if(a!==null)C.forEach((c,j)=>{if(c!==null&&i+j<=K)put(R,i+j,a+c)})});return R}
 function solve(D,E,J,K,k0){
  let n=D.length,B=K+k0,q=B,ans=Array(K+1).fill(null);
  let A=Array.from({length:n},()=>new Set()),F=[];
  function factor(scope,evalf){F.push({scope,evalf});for(let u of scope)for(let v of scope)if(u!==v)A[u].add(v)}
  D.forEach((d,u)=>factor([u],([x])=>{let z=Array(K+1).fill(null);if(d.has(x))z[0]=d.get(x);return z}));
  E.forEach(([u,v,c])=>factor([u,v],([x,y])=>{let z=Array(K+1).fill(null),k=abs(c+x-y);if(k<=K)z[k]=0n;return z}));
  J.forEach(({scope,domain,c})=>factor(scope,y=>{let z=Array(K+1).fill(null);for(let [x,w] of domain){let k=y.reduce((s,a,i)=>s+abs(c[i]+a-x),0);if(k<=K)put(z,k,w)}return z}));
  let supports=[];
  for(let mask=1;mask<2**n;mask++){
   let S=Array.from({length:n},(_,i)=>i).filter(i=>mask&(1<<i));if(S.length>q)continue;
   let reach=new Set([S[0]]);for(let u of reach)for(let v of A[u])if(S.includes(v))reach.add(v);if(reach.size===S.length)supports.push(S)
  }
  for(let r of new Set(D.flatMap(d=>[...d.keys()]))){
   let base=F.map(f=>f.evalf(f.scope.map(()=>r))),m=base.map(z=>z.findIndex(x=>x!==null)),bad=m.filter(x=>x<0).length;
   stats.bad_baseline_factors+=bad;
   let bcost=base.map((z,i)=>m[i]<0?0n:z[m[i]]),bslack=m.map(x=>Math.max(x,0)),M=bslack.reduce((a,b)=>a+b,0),C=bcost.reduce((a,b)=>a+b,0n);
   let P=[];
   for(let S of supports){
    let affected=F.map((f,i)=>f.scope.some(u=>S.includes(u))?i:-1).filter(i=>i>=0),h=affected.filter(i=>m[i]<0).length,ds=affected.reduce((a,i)=>a+bslack[i],0),dc=affected.reduce((a,i)=>a+bcost[i],0n);
    product(S.map(u=>[...D[u].keys()].filter(x=>x!==r&&abs(x-r)<=B)),vals=>{
     let y=u=>S.includes(u)?vals[S.indexOf(u)]:r;
     let v=E.reduce((z,[u,w])=>z+abs(y(u)-y(w)),0)+J.reduce((z,j)=>z+Number(j.scope.some(u=>y(u)!==y(j.scope[0]))),0);
     if(v<1||v>B)return;
     let z=[0n,...Array(K).fill(null)];
     for(let i of affected)z=conv(z,F[i].evalf(F[i].scope.map(y)),K);
     z.forEach((w,k)=>{if(w!==null){P.push({affected,v,s:S.length,h,u:0,d:k-ds,c:w-dc,labels:S.map((u,i)=>[u,vals[i]])});stats.polymer_variants++;if(k-ds<0)stats.negative_slack_variants++}})
    })
   }
   base.forEach((z,i)=>{if(m[i]>=0)z.forEach((w,k)=>{if(w!==null&&k>m[i]){P.push({affected:[i],v:0,s:0,h:0,u:1,d:k-m[i],c:w-bcost[i],labels:[]});stats.upgrade_variants++}})});
   let used=new Set();
   function visit(start,v,s,h,u,d,c,sel){
    if(h===bad&&M+d>=0&&M+d<=K){
     put(ans,M+d,C+c);stats.independent_families++;
     let y=Array(n).fill(r);for(let p of sel)for(let [i,x] of p.labels)y[i]=x;
     let z=[0n,...Array(K).fill(null)];for(let f of F)z=conv(z,f.evalf(f.scope.map(i=>y[i])),K);
     assert(z[M+d]!==null&&z[M+d]<=C+c,"parent witness");
    }
    for(let i=start;i<P.length;i++){
     let p=P[i];if(v+p.v>B||s+p.s>q||h+p.h>bad||u+p.u>K||p.affected.some(j=>used.has(j)))continue;
     p.affected.forEach(j=>used.add(j));visit(i+1,v+p.v,s+p.s,h+p.h,u+p.u,d+p.d,c+p.c,[...sel,p]);p.affected.forEach(j=>used.delete(j))
    }
   }
   visit(0,0,0,0,0,0,0n,[]);
  }
  return ans;
 }
 for(let i=0;i<90;i++){
  let K=1+rnd(2),k0=K===1&&i%3===0?1:0,B=K+k0,n=2+(B+1)*B,E=Array.from({length:n-1},(_,j)=>[0,j+1,j===0?k0:0]);
  let D=Array.from({length:n},()=>new Map((rnd(4)===0?[1]:[0,1]).map(x=>[x,cost()]))),J=[];
  for(let j=0;j<1+rnd(4);j++){let S=new Set();let l=1+rnd(Math.min(3,n-1));while(S.size<l)S.add(1+rnd(n-1));J.push({scope:[...S],domain:new Map((rnd(4)===0?[1]:[0,1]).map(x=>[x,cost()])),c:Array(l).fill(0)})}
  let got=solve(D,E,J,K,k0),want=Array(K+1).fill(null);
  product([...D,...J.map(j=>j.domain)].map(d=>[...d.keys()]),x=>{stats.brute_assignments++;let k=E.reduce((z,[u,v,c])=>z+abs(c+x[u]-x[v]),0),w=D.reduce((z,d,u)=>z+d.get(x[u]),0n);J.forEach((j,i)=>{w+=j.domain.get(x[n+i]);j.scope.forEach((v,l)=>k+=abs(j.c[l]+x[v]-x[n+i]))});if(k<=K)put(want,k,w)});
  assert(got.every((x,i)=>x===want[i]),"opt "+i+" "+got+" vs "+want);stats.cases++;
 }
 // Test the orientation/separation lemma and the conflict-free min-plus subset DP.
 for(let it=0;it<70;it++){
  let n=4+rnd(6),O=Array.from({length:n},()=>new Set()),w=Array.from({length:n},cost),lim=1+rnd(3),want=Array(lim+1).fill(null),got=Array(lim+1).fill(null);
  for(let i=0;i<n;i++)for(let j=0;j<2;j++){let v=rnd(n);if(v!==i)O[i].add(v)}
  for(let mask=0;mask<2**n;mask++){
   let S=Array.from({length:n},(_,i)=>i).filter(i=>mask&(1<<i));
   if(S.length<=lim&&S.every(i=>[...O[i]].every(j=>!S.includes(j)))){put(want,S.length,S.reduce((a,i)=>a+w[i],0n));stats.separator_independent_sets++}
   let R=S.filter(i=>[...O[i]].every(j=>!S.includes(j)));
   assert(R.every(i=>[...O[i]].every(j=>!R.includes(j))),"separation");
   let dp=[0n,...Array(lim).fill(null)];for(let i of R)for(let k=lim;k>=1;k--)if(dp[k-1]!==null)put(dp,k,dp[k-1]+w[i]);
   dp.forEach((x,k)=>{if(x!==null)put(got,k,x)});stats.separator_colorings++;
  }
  assert(got.every((x,k)=>x===want[k]),"color DP");stats.separator_graphs++;
 }
 return stats;
}
console.log(JSON.stringify(verify873(),null,2));
```

Next: implement efficient deterministic separation and test a large many-attachment optimization instance; then investigate recursive small-cut decomposition with bounded single-child boundary while retaining arbitrary attachment unions, including nonbipartite signed lift. General K-only exact optimization/counting for arbitrary graphs remains open; native BRC/Port correspondence pending.
