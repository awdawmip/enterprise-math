# R874 - Directed conflict markers and weighted representative min-plus DP

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Independent informed portable auxiliary integer model, continuing R873. No native BRC/Port attribution or shared claim. Own historical session/Activity association reread: EM-DIRECT-82A007 / RA-708BCC309CE076D8BB599B91, no execution authority asserted. Previous owner query r3-20261129-r873-running-read SUCCEEDED, as_of 2026-11-28T18:21:10.013424Z, RUNNING filter empty; new query r3-20261129-r874-running-read QUEUED / SOURCE_LOCK_BUSY at last observation. Frozen scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389: P000 V5 and joint relation observer read; generated startup returned 404, no repin. Global main f11051e15c6203579f0752cad0d3eea303df23b1 entries verified at immutable ref, global P000 V4 and ACTIVE worldview read. Source R873 reread at c4e6da54b2a607d32fa65d08116a5e1582e75855:research_notes/portable_direct/R873_ORIENTED_DEFECT_MINPLUS_OPTIMIZATION.md.

## 1. Two typed marker channels give an exact directed conflict observer

Let G be any finite loopless conflict graph with each edge oriented once and max outdegree d. Each candidate v has a fixed integer attribute vector g(v) and arbitrary binary-encoded signed integer cost c(v). Select independent sets of cardinality <= L. Retain their exact attribute sums, minimal cost and one realizing witness. No count or arbitrary-future observer claim.

Use two distinct markers a(v), b(v) per vertex. Define A(I) = {a(v):v in I} union {b(w):w in N+(I)}, and F(J) = {a(w):w in J union N+(J)} union {b(v):v in J}. Then A(I) intersect F(J) is empty iff I,J are disjoint and no edge joins them, in either orientation. Proof: a-intersections detect shared vertices and edges J->I, b-intersections detect edges I->J. There are no cross-type intersections. Shared outneighbors alone are not conflicts; replacing this representation by ordinary set intersection of closed out-neighborhoods would be incorrect. Bounds |A(I)| <= (d+1)|I|, |F(J)| <= (d+2)|J|. Both signs of directed conflict are preserved without bounding indegree.

## 2. Elementary weighted representative reduction (no color family)

Given a finite weighted family of rows (A,c,witness), each marker set A has size <= p. For integer q>=0, find a subfamily preserving, for EVERY forbidden marker set X of size <=q, the minimum cost among rows disjoint from X, including existence and a witness. Empty family returns empty. Choose cheapest row R and retain it. If q=0 or R has empty marker set, stop. Otherwise, for each a in A(R) recursively solve the subfamily of rows avoiding a, with budget q-1; union all retained rows.

Proof by induction on q. If X avoids R, R is globally cheapest and admissible. Otherwise choose a in X intersect A(R). Every row avoiding X avoids a. In that recursive family a row avoids X iff it avoids X minus {a}, whose size is at most q-1. The induction gives a minimum witness. Subfamily membership ensures no false lower minimum. The number of retained rows is at most 1+p+...+p^q, including p=0, and at most original family size. Direct recursive time O((1+p+...+p^q) * input family size * polynomial marker/cost bit length), by scans; dedup and memoization can reduce actual work. Equal marker sets may keep their cheapest row, and an empty cheapest marker set ends recursion. This is a weighted representative family construction specialized to bounded forbidden queries, not a counting reduction. It replaces R873's large deterministic bit-subset coloring family for optimization.

## 3. Prefix DP with exact future-scope projection

Process candidates in any fixed order. At prefix j, group independent families I by (|I|,sum g). Store a weighted representative family of A(I), costs and original candidate witnesses, with p=(d+1)|I|, q=(d+2)(L-|I|). For efficiency one can project A(I) onto U_j=union of F({v}) over unprocessed v; every future F(J) is a subset of U_j. This projection changes no admissibility query, and U_j shrinks monotonically. Optionally cap q by the remaining candidate count times d+2. Skip/take the next candidate v; test compatibility via A(I) intersect F({v}); add its attributes and cost and union A({v}); project to U_{j+1}; regroup and reduce. No partial signed resource is pruned based on a nonnegative budget assumption.

Induction invariant: for every independent future J with |J|<=L-|I|, the retained row bucket has a least-cost prefix compatible with J exactly when the full prefix bucket does. For skip use J in old representative guarantee. For take use J union {v}, independent if a feasible extension exists; its cardinality fits old q. Replacing the prefix preserves the old attributes, compatible v and J, and cost can only improve. Both cases are realized by actual independent families; final reduction preserves all such minima. At end J empty, one cheapest witness per exact key suffices. Projection remains safe during a take because the old projected markers retain all bits in F({v}) and U_{j+1} subset U_j. This gives a deterministic FPT algorithm when L,d are parameter-bounded and the number of attainable aggregate keys is polynomial-times-parameter. A bound on the latter is necessary for arbitrary binary-encoded attributes, unlike costs.

In R873 apply the exact key (cardinality, v, support size, h, u, signed delta). There v<=B, support<=q_parent, h<=H0<=#factors, u<=K, L=B+K and signed delta between -K F_total and K L; the lower bound follows from disjoint affected factors. Nonnegative keys can be safely bounded, signed delta must be retained. R873 outdegree d=f(K,q_parent,a). Thus the number of keys and bit lengths is polynomial-times-parameter; representatives are bounded by (1+p+...+p^q) with p,q parameter-bounded. Each input vertex generates at most twice the previous rows before reduction. Overall O(N * keys * f(L,d) * polynomial bit cost), where N is number of candidate vertices, excluding R872/R873 factor-oracle construction costs, which remain as previously accounted. Compared with exhaustive color-family iteration, there is one prefix pass with local representative reductions, not a claim of universal lower runtime. The original factor IDs, local argmins, signed residual coordinates and selected witness remain available. The algorithm retains only exact-key minima under the declared future conflict/attribute/cost extension horizon; arbitrary future queries and counts require a richer carrier.

## 4. Actual exact author tests

The code below is the executed verification and implementation. 160 seeded small directed conflict graphs, exhaustive subset comparison of every exact aggregate key, including signed resources and 81-digit positive/negative costs. A separate large original relation model is a binary gauge star parent with 100 leaves, one leaf having 60 children and every other leaf one child. K=2, zero-residual reference. Since the parent has 100 leaves, every budget-feasible parent assignment has the center value as its unique majority background. Every connected non-background polymer is one leaf. For each background, an upgrade flips an individual child relative to its parent; a polymer flips its leaf and conditionally optimizes all associated child factors at exact slack 1 or 2. Conflicts between a polymer and all its child upgrades are oriented from upgrade to polymer; variants for the same leaf conflict. All candidates consume at least one unit of actual slack so L=K suffices for this instance. This is a direct R873 special case with unbounded attachment union and high indegree. We independently compute exact global cost profiles by group convolution over original choices and verify reconstructed original witnesses for every slack and background. No claim of general scalable R872 factor enumeration or recursive decomposition; the large test uses its explicit star structure.

```json
{
  "stats": {
    "random_graphs": 160,
    "brute_subsets": 54496,
    "exact_keys": 3481,
    "prune_calls": 17715,
    "branch_nodes": 18059,
    "rows_before": 20349,
    "rows_after": 18058,
    "peak_bucket_before": 6,
    "peak_bucket_after": 5
  },
  "large": {
    "vertices": 260,
    "parent_leaves": 100,
    "child_factors": 159,
    "K": 2,
    "backgrounds": [
      {
        "background": 0,
        "candidates": 359,
        "max_outdegree": 2,
        "max_undirected_degree": 61,
        "dp_rows_before": 3082,
        "dp_rows_after": 2274,
        "profile": [
          "-8399999999999999999999999999999999999999999999999999999999999999999999999999999935",
          "-11399999999999999999999999999999999999999999999999999999999999999999999999999999951",
          "-14399999999999999999999999999999999999999999999999999999999999999999999999999999951"
        ]
      },
      {
        "background": 1,
        "candidates": 359,
        "max_outdegree": 2,
        "max_undirected_degree": 61,
        "dp_rows_before": 3076,
        "dp_rows_after": 2268,
        "profile": [
          "499999999999999999999999999999999999999999999999999999999999999999999999999999860",
          "-3600000000000000000000000000000000000000000000000000000000000000000000000000000064",
          "-6400000000000000000000000000000000000000000000000000000000000000000000000000000083"
        ]
      }
    ],
    "global_profile": [
      "-8399999999999999999999999999999999999999999999999999999999999999999999999999999935",
      "-11399999999999999999999999999999999999999999999999999999999999999999999999999999951",
      "-14399999999999999999999999999999999999999999999999999999999999999999999999999999951"
    ]
  },
  "assertion_failures": 0
}
```

```javascript
function verify874(){
 const stats={random_graphs:0,brute_subsets:0,exact_keys:0,prune_calls:0,branch_nodes:0,rows_before:0,rows_after:0,peak_bucket_before:0,peak_bucket_after:0};
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const put=(m,k,r)=>{if(!m.has(k)||m.get(k).cost>r.cost)m.set(k,r)};
 // Weighted representative family by forbidden-marker branching.
 function reduce(rows,q){
  stats.prune_calls++;stats.rows_before+=rows.length;stats.peak_bucket_before=Math.max(stats.peak_bucket_before,rows.length);
  let unique=new Map();for(let r of rows)put(unique,r.mask,r);
  let a=[...unique.values()].sort((x,y)=>x.cost<y.cost?-1:x.cost>y.cost?1:0);
  let keep=new Set(),seen=new Set();
  function visit(ids,depth){
   if(!ids.length)return;
   let key=depth+":"+ids.join(",");if(seen.has(key))return;seen.add(key);stats.branch_nodes++;
   let i=ids[0];keep.add(i);if(!depth||!a[i].mask||ids.length===1)return;
   for(let bits=a[i].mask;bits;bits&=bits-1n){let bit=bits&-bits;visit(ids.filter(j=>!(a[j].mask&bit)),depth-1)}
  }
  visit(a.map((_,i)=>i),q);
  let out=[...keep].map(i=>a[i]);stats.rows_after+=out.length;stats.peak_bucket_after=Math.max(stats.peak_bucket_after,out.length);return out
 }
 function solve(V,O,L,limits=[]){
  let n=V.length,d=Math.max(0,...O.map(s=>s.size)),A=[],F=[],suf=Array(n+1).fill(0n),dim=V[0]?.attrs.length??0;
  let ma=i=>1n<<BigInt(2*i),mb=i=>1n<<BigInt(2*i+1);
  for(let i=0;i<n;i++){
   let a=ma(i),f=ma(i)|mb(i);
   for(let j of O[i]){a|=mb(j);f|=ma(j)}
   A.push(a);F.push(f)
  }
  for(let i=n-1;i>=0;i--)suf[i]=suf[i+1]|F[i];
  let key=(c,s)=>[c,...s].join(","),zero=Array(dim).fill(0),dp=new Map([[key(0,zero),[{count:0,s:zero,cost:0n,mask:0n,ids:[]}]]]);
  for(let i=0;i<n;i++){
   let buckets=new Map();
   function add(r){let k=key(r.count,r.s);if(!buckets.has(k))buckets.set(k,[]);buckets.get(k).push(r)}
   for(let rows of dp.values())for(let r of rows){
    add({...r,mask:r.mask&suf[i+1]});
    if(r.count===L||(r.mask&F[i]))continue;
    let s=r.s.map((x,j)=>x+V[i].attrs[j]);
    if(limits.some((v,j)=>v!==null&&s[j]>v))continue; // only for nonnegative resources
    add({count:r.count+1,s,cost:r.cost+V[i].cost,mask:(r.mask|A[i])&suf[i+1],ids:[...r.ids,i]})
   }
   dp=new Map();for(let [k,rows] of buckets){let q=(d+2)*Math.min(L-rows[0].count,n-i-1);dp.set(k,reduce(rows,q))}
  }
  let result=new Map();for(let [k,rows] of dp)for(let r of rows)put(result,k,r);
  for(let r of result.values()){
   assert(r.ids.every(i=>[...O[i]].every(j=>!r.ids.includes(j))),"independence");
   assert(r.ids.reduce((z,i)=>z+V[i].cost,0n)===r.cost,"witness cost");
   assert(r.s.every((x,j)=>x===r.ids.reduce((z,i)=>z+V[i].attrs[j],0)),"witness attrs");
  }
  return {result,d,maxdeg:Math.max(0,...O.map((s,i)=>new Set([...s,...O.map((q,j)=>q.has(i)?j:-1).filter(j=>j>=0)]).size))}
 }
 let seed=874;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
 const weight=()=>BigInt(rand(31)-15)*(10n**BigInt(rand(2)?0:80));
 for(let trial=0;trial<160;trial++){
  let n=5+rand(6),L=1+rand(4),V=Array.from({length:n},()=>({attrs:[rand(3),rand(9)-4],cost:weight()})),O=Array.from({length:n},()=>new Set());
  for(let i=0;i<n;i++)for(let j=0;j<2;j++){let v=rand(n);if(v!==i&&!O[v].has(i))O[i].add(v)}
  let want=new Map();for(let m=0;m<2**n;m++){
   stats.brute_subsets++;let ids=Array.from({length:n},(_,i)=>i).filter(i=>m&(1<<i));if(ids.length>L||ids.some(i=>[...O[i]].some(j=>ids.includes(j))))continue;
   let s=[0,1].map(j=>ids.reduce((z,i)=>z+V[i].attrs[j],0)),cost=ids.reduce((z,i)=>z+V[i].cost,0n);put(want,[ids.length,...s].join(","),{cost})
  }
  let got=solve(V,O,L).result;
  assert(got.size===want.size,"key size "+trial);for(let [k,r] of want)assert(got.get(k)?.cost===r.cost,"opt "+trial+" "+k);
  stats.random_graphs++;stats.exact_keys+=want.size;
 }
 // Large original binary-gauge star parent, many child factors. Exact profile via two independent algorithms.
 let K=2,leaves=100,children=Array.from({length:leaves},(_,i)=>i===0?60:1),parentCosts=Array.from({length:leaves+1},()=>[weight(),weight()]),childCosts=children.map(n=>Array.from({length:n},()=>[weight(),weight()]));
 function conv(A,B){let C=Array(K+1).fill(null);for(let i=0;i<=K;i++)if(A[i]!==null)for(let j=0;i+j<=K;j++)if(B[j]!==null){let z=A[i]+B[j];if(C[i+j]===null||z<C[i+j])C[i+j]=z}return C}
 function group(i,r,x){let t=Array(K+1).fill(null);t[Number(r!==x)]=parentCosts[i+1][x];for(let c of childCosts[i])t=conv(t,[c[x],c[1-x],null]);return t}
 let want=Array(K+1).fill(null),got=Array(K+1).fill(null),large=[];
 for(let r of [0,1]){
  let direct=[parentCosts[0][r],null,null],base=parentCosts[0][r],V=[],O=[];
  function add(v){let id=V.length;V.push(v);O.push(new Set());return id}
  for(let i=0;i<leaves;i++){
   let a=group(i,r,r),b=group(i,r,1-r),min=a.map((z,k)=>z===null?b[k]:b[k]===null?z:z<b[k]?z:b[k]);direct=conv(direct,min);
   let baseGroup=parentCosts[i+1][r]+childCosts[i].reduce((z,c)=>z+c[r],0n);base+=baseGroup;
   let upgrades=childCosts[i].map((c,j)=>add({attrs:[0,1,1],cost:c[1-r]-c[r],i,j,kind:"upgrade"}));
   let variants=[];for(let k=1;k<=K;k++)if(b[k]!==null){let v=add({attrs:[1,0,k],cost:b[k]-baseGroup,i,k,kind:"polymer"});for(let u of upgrades)O[u].add(v);for(let u of variants)O[u].add(v);variants.push(v)}
  }
  let before=stats.rows_before,after=stats.rows_after,answer=solve(V,O,K,[K,K,K]),profile=Array(K+1).fill(null);
  for(let rr of answer.result.values()){let k=rr.s[2],cost=base+rr.cost;if(profile[k]===null||cost<profile[k])profile[k]=cost}
  assert(profile.every((x,k)=>x===direct[k]),"large exact profile");
  // Recover original assignment from the selected variants; independently check all returned profiles.
  for(let k=0;k<=K;k++){
   let best=[...answer.result.values()].filter(z=>z.s[2]===k).sort((a,b)=>a.cost<b.cost?-1:a.cost>b.cost?1:0)[0];
   let p=Array(leaves).fill(r),c=children.map(n=>Array(n).fill(r));
   for(let id of best.ids){let v=V[id];if(v.kind==="upgrade")c[v.i][v.j]=1-r;else{
    p[v.i]=1-r;c[v.i].fill(1-r);
    if(v.k===2){let idx=0,delta=childCosts[v.i][0][r]-childCosts[v.i][0][1-r];for(let j=1;j<c[v.i].length;j++){let dd=childCosts[v.i][j][r]-childCosts[v.i][j][1-r];if(dd<delta){idx=j;delta=dd}}c[v.i][idx]=r}
   }}
   let cost=parentCosts[0][r],slack=0;
   for(let i=0;i<leaves;i++){cost+=parentCosts[i+1][p[i]];slack+=Number(p[i]!==r);for(let j=0;j<c[i].length;j++){cost+=childCosts[i][j][c[i][j]];slack+=Number(c[i][j]!==p[i])}}
   assert(cost===profile[k]&&slack===k,"large original witness");
   if(want[k]===null||direct[k]<want[k])want[k]=direct[k];if(got[k]===null||profile[k]<got[k])got[k]=profile[k]
  }
  large.push({background:r,candidates:V.length,max_outdegree:answer.d,max_undirected_degree:answer.maxdeg,dp_rows_before:stats.rows_before-before,dp_rows_after:stats.rows_after-after,profile:profile.map(String)})
 }
 assert(got.every((x,k)=>x===want[k]),"global exact profile");
 return {stats,large:{vertices:1+leaves+children.reduce((a,b)=>a+b,0),parent_leaves:leaves,child_factors:children.reduce((a,b)=>a+b,0),K,backgrounds:large,global_profile:got.map(String)},assertion_failures:0}
}
console.log(JSON.stringify(verify874(),null,2));
```

Next: combine weighted representative pruning with recursive small-cut decomposition; investigate whether partial boundary markers can be carried across child interfaces without a global attachment union, and whether stronger weighted representative bounds or output-sensitive dominance reduce the parameter constants. General K-only exact optimization/counting remains open; native correspondence pending.
