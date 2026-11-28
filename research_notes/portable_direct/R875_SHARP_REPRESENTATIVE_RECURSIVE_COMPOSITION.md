# R875 - Sharp weighted representative dimension and recursive conflict-interface composition

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Informed portable auxiliary integer relation model; no native BRC/Port or shared claim. Own historical session association EM-DIRECT-82A007 / RA-708BCC309CE076D8BB599B91 verified by recovery_status, no execution authority. R874 owner query r3-20261129-r874-running-read SUCCEEDED, as_of 2026-11-28T19:24:52.169399Z, RUNNING filter empty. New query r3-20261129-r875-running-read last observed RUNNING / NATIVE_RUNNER. Frozen science pin a72226e2430ffa4786321ac86e7f0c599d5f0389 P000 V5 and joint observer read; frozen generated startup 404, no repin. Global main c3148114cb0a10a17f60c986df32275888ca2050 entries verified by matching immutable blob metadata, V4 and ACTIVE worldview read. Current control read 8d0883fede70db3253639f38125eb57a0336232e. Predecessor 54ef6a7d47b11e45a577e098bab7e9c7d057a583:research_notes/portable_direct/R874_REPRESENTATIVE_DEFECT_MINPLUS.md read in full.

## 1. Sharp dimension bound for the R874 weighted forbidden-query observer

Let rows have marker sets A of size <=p over a finite universe U, integer costs c, and original witnesses. The observer is min cost over A disjoint from X for every X subset U of size <=q, with one minimizing witness and empty-minimum convention +infinity. Pad each A to size p using the first p-|A| of p fixed dummy elements outside U (queries never contain dummies). In a field with at least |U|+p distinct elements, give each real/dummy element distinct alpha and vector v(alpha)=(1,alpha,...,alpha^(p+q-1)). Any at most p+q distinct columns are independent by the Vandermonde determinant. For a padded A take the exterior vector w_A= wedge of its p columns in dimension r=p+q. (For p=0 the exterior power is the field; for q=0 one cheapest row suffices.) Its dimension is H=binom(p+q,p).

Sort rows by nondecreasing cost, ties arbitrary; keep a row iff its exterior vector is linearly independent of previously retained vectors. A discarded vector is a linear combination of retained vectors of no greater cost. For any X of size <=q, wedge with its columns: w_A wedge w_X is nonzero exactly when A avoids X, by distinctness and Vandermonde independence. If a cheapest feasible row was discarded, at least one of its spanning earlier rows has nonzero wedge, hence avoids X with no greater cost. Kept rows are genuine witnesses, so no smaller false minimum can occur. Thus the retained family is exactly representative and has at most H rows. This improves the R874 elementary bound sum_{j=0}^q p^j in the large-q regime (use the minimum of valid bounds if needed). With U of size p+q and all p-subsets as rows, query X=U minus A uniquely admits A, so every row is necessary. The binomial bound is sharp for the general observer, not necessarily for the specific conflict-graph-derived family.

This is an adaptation of standard weighted uniform-matroid representative-family theory, not a novelty claim for the underlying algebra. See Fomin, Lokshtanov, Panolan, Saurabh, Efficient Computation of Representative Families with Applications in Parameterized and Exact Algorithms, JACM 63(4), 2016, DOI 10.1145/2886094, https://arxiv.org/abs/1304.4626; product families https://arxiv.org/abs/1402.3909. Our application preserves R874's typed conflict observer and original witnesses.

Complexity: choose a prime > |U|+p (Bertrand gives at most twice max(2,|U|+p), trial division is polynomial in explicit universe size; a standard primality method may replace it). Field operations have polynomial bit cost. For each row form its wedge successively in O(p*r*2^r) field operations or by minors, then greedy elimination O(H^2) field operations, with cost sorting and input/witness handling additional polynomial factors. No probabilistic collision or floating-point test is needed. The actual test implementation uses fixed prime 1009 and explicit universe/rank checks; its small bitmask bound is an implementation limit, not a theorem assumption.

## 2. Arbitrary binary partition tree of directed conflict candidates

R874: A(I)={a(v):v in I} union {b(w):w in N+(I)}; F(J)={a(w):w in J union N+(J)} union {b(v):v in J}. For independent sets the empty intersection A(I) intersect F(J) is equivalent to disjoint compatible union. Bounds |A(I)| <= (d+1)|I| and |F(J)| <= (d+2)|J|. For any node T of a binary partition tree of candidate vertices, set U_T=union_{v outside T} F({v}). Store per exact key (c=|I|,sum g(I)) rows with A_T(I)=A(I) intersect U_T, full F(I) (or its witness-derived equivalent), cost and witness. Keep weighted representatives for all X subset U_T of size <= q_T=(d+2)(L-c); p_T<=(d+1)c. A leaf has empty and singleton choices. Internal node T with disjoint children T1,T2 joins pairs of child rows with c1+c2<=L, A_T1(I) intersect F(J)=empty. This tests full compatibility because F(J) subset U_T1. Add costs, keys, union witnesses, project the union of child A markers onto U_T, and reduce again. U_T subset U_T1 and U_T2, so no required projected marker was discarded. Keep full F (do not project it onto the same U_T without an additional proof).

Proof of join completeness for arbitrary future forbidden X subset U_T of size <= (d+2)(L-c1-c2): take an optimal compatible full pair I,J avoiding X. In T1, forbid X union F(J), whose cardinality is <= (d+2)(L-c1), and all markers are in U_T1. Representation yields I' of same key, no more expensive, still compatible with J and avoiding X. In T2, forbid X union F(I'), of size <= (d+2)(L-c2), within U_T2. Replace J by J' of same key and no greater cost, compatible with I' and avoiding X. The resulting pair occurs in the actual join. Every produced pair is genuine, so equality holds. Reducing again preserves the observer by section 1. At root U_T empty, query X empty suffices. By induction all exact-key minima and one realizing original witness are preserved. The same certificate works for any partition tree, not just ordered prefixes, without claiming counts or arbitrary observer preservation. Signed aggregate attributes are retained exactly; no unsafe nonnegative pruning is used.

Per key row count <= binom(p_T+q_T,p_T) <= 2^((d+2)L), since p_T+q_T <= (d+2)L. Thus the representation bound is single exponential in (d+2)L (not a single exponential in K when d=f(K,q,a)). If J is a bound on intermediate exact key count, each of O(N) nodes generates at most J^2 * 2^(2(d+2)L) pairs before reduction, with field work parameter bounded and polynomial in explicit input and integer bit lengths. Construct U_T from marker incidence; direct construction polynomial; balanced tree permits dependency depth O(log N) of joins but no actual parallel execution or unconditional runtime speedup asserted. In R873 the same bounded-key argument from R874 applies, conditional on its factor interfaces, bounded d and candidate construction. This solves recursive composition of candidate families, NOT the recursive small-cut decomposition of arbitrary original relation graphs: cross-block factor ownership and bounded candidate outdegree still need a theorem.

## 3. Exact author computation

100 seeded weighted set families: compare every forbidden query of size <=q with the uncompressed family. Fixed-prime finite-field arithmetic uses exact small integer products and remainder; costs use BigInt, including signed 81-digit values. Tight p=2,q=3 example. 100 seeded directed graphs, randomly partitioned candidate order, compare each exact aggregate key and witness to complete original subset exhaustion. Large 151-vertex inward star, max indegree 150, L=3: compare independent direct leaf DP plus center singleton against recursive representative DP. This tests the candidate layer, not a general recursive original factor decomposition. No external solver was executed.

```json
{
  "stats": {
    "family_tests": 100,
    "query_tests": 2637,
    "family_rows": 2245,
    "representative_rows": 385,
    "graph_tests": 100,
    "brute_subsets": 22912,
    "exact_keys": 1592,
    "join_pairs": 22603,
    "reductions": 8006,
    "rank_rows_before": 23393,
    "rank_rows_after": 8367,
    "peak_rank": 17,
    "field_rows": 545
  },
  "tight": {
    "p": 2,
    "q": 3,
    "rows": 10
  },
  "large": {
    "vertices": 151,
    "max_outdegree": 1,
    "max_indegree": 150,
    "L": 3,
    "exact_keys": 152,
    "join_pairs": 16868,
    "rows_before": 16715,
    "rows_after": 3977
  },
  "assertion_failures": 0
}
```

```javascript
function verify875(){
 const P=1009, mod=x=>((x%P)+P)%P, inv=x=>{let y=1,k=P-2;while(k){if(k&1)y=mod(y*x);x=mod(x*x);k>>=1}return y};
 const assert=(x,m)=>{if(!x)throw Error(m)}, uniq=a=>[...new Set(a)].sort((x,y)=>x-y), union=(a,b)=>uniq([...a,...b]), dis=(a,b)=>!a.some(x=>b.includes(x));
 const stats={family_tests:0,query_tests:0,family_rows:0,representative_rows:0,graph_tests:0,brute_subsets:0,exact_keys:0,join_pairs:0,reductions:0,rank_rows_before:0,rank_rows_after:0,peak_rank:0,field_rows:0};
 const byCost=(a,b)=>a.cost<b.cost?-1:a.cost>b.cost?1:0;
 function combinations(n,k){let out=[];function rec(a,start){if(a.length===k){out.push(a);return}for(let i=start;i<=n-(k-a.length);i++)rec([...a,i],i+1)}rec([],0);return out}
 function reduce(rows,q,U){
  if(!rows.length)return [];
  stats.reductions++;stats.rank_rows_before+=rows.length;
  let sorted=[...rows].sort(byCost),unique=new Map();
  for(let row of sorted){let key=row.A.join(",");if(!unique.has(key))unique.set(key,row)}
  sorted=[...unique.values()];let p=Math.max(...sorted.map(x=>x.A.length));
  q=Math.min(q,U.length);
  if(!p||!q||!sorted[0].A.length||sorted.length===1){let out=[sorted[0]];stats.rank_rows_after++;stats.peak_rank=Math.max(1,stats.peak_rank);return out}
  // Fixed field only for these bounded tests. Marker labels mapped injectively.
  let labels=new Map(U.map((x,i)=>[x,i+1]));assert(U.length+p<P,"field capacity");
  let r=p+q;assert(r<31,"test bitmask size");
  const coords=combinations(r,p).map(a=>a.reduce((m,i)=>m|(1<<i),0)),D=coords.length;
  function vector(A){
   let ids=A.map(x=>labels.get(x));assert(ids.every(x=>x!==undefined),"projected label");
   for(let i=0;i<p-A.length;i++)ids.push(U.length+1+i);
   let w=new Map([[0,1]]);
   for(let x of ids){
    let pow=[1];for(let j=1;j<r;j++)pow.push(mod(pow[j-1]*x));
    let t=new Map();for(let [mask,v] of w)for(let j=0;j<r;j++)if(!(mask&(1<<j))){
     let higher=mask>>>(j+1),par=0;while(higher){par^=1;higher&=higher-1}
     let m=mask|(1<<j);t.set(m,mod((t.get(m)||0)+(par?-1:1)*v*pow[j]))
    }w=t
   }
   return coords.map(m=>w.get(m)||0)
  }
  let basis=new Map(),keep=[];
  for(let row of sorted){
   let a=vector(row.A);stats.field_rows++;
   for(let j=0;j<D;j++)if(a[j]){
    if(basis.has(j)){let b=basis.get(j),v=a[j];for(let k=j;k<D;k++)a[k]=mod(a[k]-v*b[k])}
    else{let z=inv(a[j]);for(let k=j;k<D;k++)a[k]=mod(a[k]*z);basis.set(j,a);keep.push(row);break}
   }
   if(keep.length===D)break
  }
  assert(keep.length<=D,"dimension");stats.rank_rows_after+=keep.length;stats.peak_rank=Math.max(stats.peak_rank,keep.length);return keep
 }
 let seed=875;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}, weight=()=>BigInt(rand(31)-15)*(10n**BigInt(rand(2)?0:80));
 const min=(rows,X)=>{let a=rows.filter(r=>dis(r.A,X)).sort(byCost);return a[0]?.cost??null};
 for(let t=0;t<100;t++){
  let U=Array.from({length:5+rand(4)},(_,i)=>i),p=1+rand(3),q=rand(4),rows=Array.from({length:10+rand(25)},()=>({A:uniq(Array.from({length:rand(p+1)},()=>rand(U.length))),cost:weight()})), R=reduce(rows,q,U);
  for(let k=0;k<=q;k++)for(let X of combinations(U.length,k)){assert(min(rows,X)===min(R,X),"family query "+t);stats.query_tests++}
  stats.family_tests++;stats.family_rows+=rows.length;stats.representative_rows+=R.length
 }
 let tightU=[0,1,2,3,4],tight=combinations(5,2).map((A,i)=>({A,cost:BigInt(i)})),tightR=reduce(tight,3,tightU);assert(tightR.length===10,"tight bound");for(let row of tight)assert(min(tightR,tightU.filter(x=>!row.A.includes(x)))===row.cost,"tight query");
 const put=(m,k,r)=>{if(!m.has(k)||m.get(k).cost>r.cost)m.set(k,r)};
 function solve(V,O,L,order){
  let n=V.length,d=Math.max(0,...O.map(a=>a.length)),A=O.map((a,i)=>uniq([2*i,...a.map(j=>2*j+1)])),F=O.map((a,i)=>uniq([2*i,2*i+1,...a.map(j=>2*j)])),all=Array.from({length:n},(_,i)=>i);
  const query=ids=>ids.reduce((z,i)=>union(z,F[i]),[]),key=(c,s)=>[c,...s].join(","),zero=V[0].g.map(()=>0),empty={c:0,s:zero,cost:0n,A:[],F:[],ids:[]};
  function tree(ids){
   let U=query(all.filter(i=>!ids.includes(i))),project=a=>a.filter(i=>U.includes(i));
   if(ids.length===1){let i=ids[0],v=V[i],m=new Map([[key(0,zero),[empty]]]);if(L)m.set(key(1,v.g),[{c:1,s:v.g,cost:v.cost,A:project(A[i]),F:F[i],ids:[i]}]);return m}
   let mid=Math.floor(ids.length/2),a=tree(ids.slice(0,mid)),b=tree(ids.slice(mid)),out=new Map();
   for(let aa of a.values())for(let bb of b.values()){
    if(aa[0].c+bb[0].c>L)continue;
    for(let x of aa)for(let y of bb){stats.join_pairs++;if(!dis(x.A,y.F))continue;
     let z={c:x.c+y.c,s:x.s.map((v,j)=>v+y.s[j]),cost:x.cost+y.cost,A:project(union(x.A,y.A)),F:union(x.F,y.F),ids:[...x.ids,...y.ids]},k=key(z.c,z.s);
     if(!out.has(k))out.set(k,[]);out.get(k).push(z)
    }
   }
   for(let [k,rows] of out)out.set(k,reduce(rows,(d+2)*(L-rows[0].c),U));return out
  }
  let out=new Map();for(let [k,rows] of tree(order))for(let x of rows)put(out,k,x);
  for(let x of out.values()){
   assert(x.ids.length===x.c&&x.ids.every(i=>O[i].every(j=>!x.ids.includes(j))),"witness independence");
   assert(x.ids.reduce((z,i)=>z+V[i].cost,0n)===x.cost,"witness cost");
   assert(x.s.every((v,j)=>v===x.ids.reduce((z,i)=>z+V[i].g[j],0)),"witness g")
  }return out
 }
 function check(got,want){assert(got.size===want.size,"key size");for(let [k,r] of want)assert(got.get(k)?.cost===r.cost,"key optimum "+k)}
 for(let t=0;t<100;t++){
  let n=5+rand(5),L=1+rand(3),V=Array.from({length:n},()=>({g:[rand(3),rand(5)-2],cost:weight()})),O=Array.from({length:n},()=>[]);
  for(let i=0;i<n;i++)for(let a=0;a<2;a++){let j=rand(n);if(i!==j&&!O[i].includes(j)&&!O[j].includes(i))O[i].push(j)}
  let want=new Map();for(let m=0;m<2**n;m++){
   stats.brute_subsets++;let ids=Array.from({length:n},(_,i)=>i).filter(i=>m&(1<<i));if(ids.length>L||ids.some(i=>O[i].some(j=>ids.includes(j))))continue;
   let s=[0,1].map(j=>ids.reduce((z,i)=>z+V[i].g[j],0));put(want,[ids.length,...s].join(","),{cost:ids.reduce((z,i)=>z+V[i].cost,0n)})
  }
  let order=Array.from({length:n},(_,i)=>i);for(let i=n-1;i>0;i--){let j=rand(i+1);[order[i],order[j]]=[order[j],order[i]]}
  check(solve(V,O,L,order),want);stats.graph_tests++;stats.exact_keys+=want.size
 }
 let n=151,L=3,V=Array.from({length:n},()=>({g:[rand(3),rand(5)-2],cost:weight()})),O=Array.from({length:n},(_,i)=>i?[0]:[]),want=new Map([["0,0,0",{c:0,s:[0,0],cost:0n}]]);
 // independent direct DP: either center alone, or any subset of leaves.
 for(let i=1;i<n;i++)for(let r of [...want.values()])if(r.c<L){let c=r.c+1,s=r.s.map((v,j)=>v+V[i].g[j]),cost=r.cost+V[i].cost;put(want,[c,...s].join(","),{c,s,cost})}
 put(want,[1,...V[0].g].join(","),{cost:V[0].cost});
 let before={...stats},got=solve(V,O,L,Array.from({length:n},(_,i)=>i));check(got,want);
 return {stats,tight:{p:2,q:3,rows:tightR.length},large:{vertices:n,max_outdegree:1,max_indegree:n-1,L,exact_keys:got.size,join_pairs:stats.join_pairs-before.join_pairs,rows_before:stats.rank_rows_before-before.rank_rows_before,rows_after:stats.rank_rows_after-before.rank_rows_after},assertion_failures:0}
}
console.log(JSON.stringify(verify875(),null,2));
```

Next: construct original-relation recursive decomposition with factor-ownership and bounded-outdegree certificates, or find an obstruction to compositional construction. Test whether boundary-conditioned local rows can carry the required F/A markers without multiplying scalar anchors. General K-only counting/optimization and native correspondence remain open.
