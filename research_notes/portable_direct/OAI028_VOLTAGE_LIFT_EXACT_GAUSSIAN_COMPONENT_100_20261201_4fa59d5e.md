# OAI028 — periodic voltage lift and exact maximum 100 at the diagonal step threshold

Date 2026-12-01. Mother MP-OAI028-GAUSSIAN-PRIME-WALKS. Portable independent informed research, ChatGPT author, actual worker 6aca19ad73b48191855f3936035e18f4, platform run 4fa59d5e-24c4-8325-bd14-c75e78b30070. Native Researcher-ID unconfirmed; no Task/CLAIM/Result/review mutation. AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_FINITE_CHECK / NOT_REVIEWED. No novelty assertion about external literature.

## Frozen sources and scope
- awdawmip/enterprise-math@7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-OAI7-028-A-20261007-6F2A81.md (blob 989d52e87be04770277694a0bdd17530fcb3dd70); immutable publication TP2-F062BB4BD4A4B8501766.
- openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a:preprints/Bounded-Step-Walks-on-Gaussian-Primes-September-26-2026/build/main.tex and periodicity.tex (latter blob 73a1088e05c8a0651dba73553345d894618ce5a1).
- P000 and ACTIVE residual fidelity remain fixed. This is external Gaussian arithmetic on Z[i], not a native 2D plane or X6/BRC arithmetic attribution. No native transfer asserted. Retaining displacement voltage rather than collapsing to residue adjacency is the relevant residual-faithful principle.
- The preprint's all-D finite sieve theorem is NOT independently verified here. Its conditional periodicity proposition is independently proved below.

## 1. Conditional periodic obstruction and strengthened quotient
Let A be invariant under Q Z² and let S be a finite symmetric set of nonzero integer displacements. Its undirected graph is locally finite. If it has no infinite simple walk, every component is finite (König's lemma: the tree of finite simple paths from a root is finitely branching and an infinite connected component yields arbitrarily long finite simple paths). If x,y in the same component satisfy y-x in Q Z² nonzero, translation by y-x maps that component to itself because it is an automorphism and maps x to y. Iterating gives infinitely many distinct points, contradiction. Thus each component injects into A mod Q, and its size is at most |A mod Q| ≤ Q². Without periodicity no uniform bound follows: disjoint finite paths of lengths 1,2,... are a counterexample even at degree ≤2.

For split rational primes p, excluding both conjugate Gaussian factors is equivalent to N(z) != 0 mod p. Over F_p the two distinct lines of norm zero have union 2p-1 points. CRT gives |A mod Q|=product (p-1)^2. A stronger effective criterion keeps every quotient edge labelled by its actual step s (including parallel edges or loops if present). In each quotient component choose a root lift and assign integer lift coordinates h(v) along spanning-tree paths. All edges must satisfy h(v)=h(u)+s. A failing edge produces a closed quotient walk of nonzero displacement, hence an infinite component by repeating translations. Conversely if every equation holds, every lifted path ends at its uniquely prescribed h(v) plus the root translation; the lifted component is finite and has exactly the quotient component's size. This also gives a concrete finite certificate even when naive quotient connectivity loses winding. No assumption of zero winding is made.

Let M be the largest certified finite component. A Gaussian prime divisible by a selected prime factor is an associate of that factor; the excluded primes E are finite (8 per split rational prime, 4 for the ramified prime 2 if included). Every Gaussian-prime component not meeting E has size ≤M. Every component meeting E is contained in the union of E and avoiding components adjacent to E; coarse bound |E|+|S||E|M, yielding global max(M,that bound). A better exact bound is to flood only the finitely many actual lifted components attached to E, then restrict to Gaussian primes. Unlike using quotient sizes alone this preserves which translates meet E and accounts for shared adjacent components and reconnection through exceptions. Axis primes are handled by irreducibility: nonzero axis coordinate of absolute value rational prime congruent to 3 mod 4. For D<1 graph has no edges. For 1≤D<sqrt(2), every unit edge has opposite parity of x+y at endpoints, and the only even-parity Gaussian primes are the four associates of 1+i. Each of these has exactly two Gaussian-prime unit neighbors of norm 5; the other two neighbors are units. Each of the eight norm-5 neighbors has only one such even-parity neighbor; all remaining Gaussian primes are isolated. Exact maximum is 3.

## 2. Exact finite result for sqrt(2) ≤ D < 2
All nonzero lattice displacements of norm squared at most 2 are the eight unit and diagonal steps. Delete the four ramified associates of 1+i and the 24 associates of split factors over 5,13,17. Every remaining Gaussian prime has odd x+y and nonzero norm mod each p. On the odd-parity lattice use (x,y)=(1+u+v,u-v). Its allowed internal steps are precisely u/v unit steps (diagonals in x,y). Norm is (1+u+v)^2+(u-v)^2. Since Q=5*13*17=1105 is odd, translating both u,v by inverse of 2 modulo Q converts the norm constraint to 2(U²+V²) != 0 mod p. Thus the four-neighbor finite quotient of the odd-parity sieve can be checked in either chart.

Actual first algorithm: enumerate the translated chart Q²=1,221,025 residues, retaining norm nonzero modulo each p; breadth-first quotient search with integer lift potentials. All edges consistent; 589,824 retained residues in 115,542 components; largest lift size 80. Actual second algorithm: direct affine chart, independently enumerate all Q² residues, flood integer lifts using residue-indexed visited sets, explicitly reject distinct lift coordinates for the same residue and overlapping components. Again 589,824 residues, 115,542 components, max 80. All arithmetic in these finite checks is exact integer arithmetic representable in JS Number (indices and squared coordinates well below 2^53). Both checks run in V8. CRT count 16*144*256=589824.

Let E contain every integer point with norm 2,5,13,17; the range [-4,4]^2 covers all. Flood the graph on the odd-parity sieve union E using all eight steps, seeded at E. Finite termination justified by bound above. First algorithm independently flooded exception components one at a time: exactly one component, 104 points, all 28 E, box [-11,11]^2. Second algorithm seeded all E simultaneously, obtained the same 104 points. Restrict to Gaussian primes by trial division of squared norm off axis, and absolute coordinate with p=3 mod 4 on axis. Exactly 100 points survive and all 100 are connected by the eight steps. Thus every actual prime component meeting E is contained in those 100 and this set itself is a connected actual component. Every other component has at most 80 vertices. Consequently the global exact maximum component size is 100, attained, for sqrt(2) ≤ D < 2. This does not rely on the preprint's all-D theorem. As an external known-threshold result its literature novelty has not been assessed.

## 3. Reproducible exact second check
The following JS has no external dependencies. Replace console.log by text in Code Mode if needed. It reproduces the finite quotient and exception calculation. The direct chart and shifted chart are mathematically conjugate but computed independently. The code checks every retained residue and every outgoing permitted internal step, and the exceptional flood checks all eight step neighbors before termination.
```javascript
const ps=[5,13,17],Q=1105,N=Q*Q;
const ok=new Uint8Array(N),done=new Uint8Array(N);
let allowed=0;
for(let v=0;v<Q;v++)for(let u=0;u<Q;u++){
  let x=1+u+v,y=u-v;
  if(ps.every(p=>(x*x+y*y)%p!==0)){ok[v*Q+u]=1;allowed++}
}
const ds=[[1,0],[-1,0],[0,1],[0,-1]],res=(u,v)=>((v%Q+Q)%Q)*Q+(u%Q+Q)%Q;
let max=0,count=0,total=0;
for(let i=0;i<N;i++)if(ok[i]&&!done[i]){
  let q=[[i%Q,Math.floor(i/Q)]],local=new Map([[i,q[0]]]);done[i]=1;
  for(let j=0;j<q.length;j++){
    let [u,v]=q[j];
    for(let [a,b] of ds){
      let x=u+a,y=v+b,k=res(x,y);
      if(!ok[k])continue;
      if(local.has(k)){let t=local.get(k);if(t[0]!==x||t[1]!==y)throw Error("nonzero lift");continue}
      if(done[k])throw Error("component overlap");
      done[k]=1;local.set(k,[x,y]);q.push([x,y])
    }
  }
  count++;total+=q.length;max=Math.max(max,q.length)
}
if(allowed!==589824||count!==115542||total!==allowed||max!==80)throw Error("quotient result");
let E=[];
for(let x=-4;x<=4;x++)for(let y=-4;y<=4;y++)if([2,...ps].includes(x*x+y*y))E.push([x,y]);
const key=(x,y)=>x+","+y,es=new Set(E.map(t=>key(...t)));
const inUnion=(x,y)=>es.has(key(x,y))||((x+y)%2!==0&&ps.every(p=>(x*x+y*y)%p!==0));
let whole=new Map(E.map(t=>[key(...t),t])),q=[...E];
for(let j=0;j<q.length;j++){
  let [x,y]=q[j];
  for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if(a||b){
    let u=x+a,v=y+b,k=key(u,v);
    if(!whole.has(k)&&inUnion(u,v)){whole.set(k,[u,v]);q.push([u,v])}
  }
  if(q.length>28+28*8*80)throw Error("bound violation")
}
const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
const gp=(x,y)=>x===0||y===0?((Math.abs(x||y)%4===3)&&prime(Math.abs(x||y))):prime(x*x+y*y);
let G=new Map([...whole].filter(([k,[x,y]])=>gp(x,y))),visited=new Set(),actual=[];
for(let [k,z] of G){
  if(visited.has(k))continue;let q=[z];visited.add(k);
  for(let j=0;j<q.length;j++){
    let [x,y]=q[j];
    for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if(a||b){
      let kk=key(x+a,y+b);if(G.has(kk)&&!visited.has(kk)){visited.add(kk);q.push(G.get(kk))}
    }
  }
  actual.push({size:q.length,meetsE:q.some(t=>es.has(key(...t)))})
}
if(E.length!==28||whole.size!==104||G.size!==100||actual.length!==1||actual[0].size!==100||!actual[0].meetsE)throw Error("exception result");
console.log({allowed,count,total,max,whole:whole.size,actualPrimeVertices:G.size,actualSizes:actual,globalBound:Math.max(max,...actual.map(x=>x.size))});
```

Actual output: allowed=589824, count=115542, total=589824, max=80, whole=104, actualPrimeVertices=100, actualSizes=[{size:100,meetsE:true}], globalBound=100. The earlier independent shifted-chart computation obtained identical counts and bound 80 before exceptions; the separate exception flood returned size 104.

## 4. Remaining question
The uniform conditional periodicity reduction is established, including D<1 and axis exceptions. At D≥2 the parity-reduced odd lattice admits additional steps, so this certificate cannot be reused unchanged. The next discriminating unit is to construct a certified finite sieve for D=2 using the actual extra steps and exact lifted voltage constraints (or retrieve a verified existing certificate), with an economical representation avoiding full product-period enumeration. General all-D entropy/sieve argument remains open for this researcher's verification. No mathematical admission or review claimed.
