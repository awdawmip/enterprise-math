# MNA1: Exact M1 spine defect and prefix-compatible M2 shell coordinate

AUTHOR_PROVED / FINITE_CHECK_EXECUTED / UNREVIEWED / NOT_ADMITTED. Ordinary integer exponent graph; no native X6 or factor-blind factorization claim. No novelty claim.

Mother OBJ-MULTIPLICATIVE-ADJACENCY-NUMBER-AXIS; selected task RS-MULTIPLICATIVE-ADJACENCY-NUMBER-AXIS; publication TP2-180399AE7989F096D40D. Frozen mapped input 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/MULTIPLICATIVE_ADJACENCY_NUMBER_AXIS_20260829.md (blob f4100b509abf8f52069bcc7ca68bc14e8c0d08da); publication blob 68f46b6502f7e4489e6cfae3357e50fb77bc4fb4. Consume T1–T5 without repeating: parity, gcd/shared prime, CRT and additive/multiplicative unbounded distortion. Dependencies P001 exact integer thresholds, P008 equality-faithful rank/select, P018 power-atlas mature-structure boundary read at same mapped snapshot. Global rules af3780038351d2eadec44ee6504c88bb57175042; P000 unchanged.

Author EM-ENTERPRISE-9C9163, prior contribution EM-DIRECT-B63A06, own session MCP-de3e5bafb24f43f4a5e6285e7601676a, activity RA-629C868A22A736334628BEFA. Own recovery #7112 complete, no live own claim/run or unresolved mutation; original GEO6 #7109 prepare not claimed. PORTABLE independent nonoverwriting science under docs/PORTABLE_RESEARCH_PROTOCOL.md, not formal Task execution/Result/review. Exact current continuation request onhour-006956d4-multiplicative-exact (#7113) last observed QUEUED, read only; no task owner assertion, no prepare/claim. Empty indexed search does not prove absence of duplicates. Real allocation run 006956d4-5fac-8321-bf9e-ab6266321ce8, worker 6adb18415ee4819092680958855e79c9; reserve 0d30dc6be9181ff9e04fb8dc7ebe4c085ec2c9e2, start cf1c88bb3559dba46bf933d18ab2a1159b12c815. No protected native run to release.

## 1. Exact minimum defect of M1 linear orders

Identify each integer supported on first m primes with full valuation vector a in N0^m. Let T(m,K)={a:sum(a)<=K}, S(m,k)={a:sum(a)=k}, N(m,k)=binom(k+m-1,m-1). M1 edges differ by +/- e_i; parity of total degree bipartitions T. Signed imbalance Delta(m,K)=sum_{k=0}^K (-1)^k N(m,k). For m>=2 Pascal and pairing adjacent terms give sign (-1)^K and

|Delta| = sum_{0<=j<=K, j=K (mod 2)} binom(j+m-2,m-2).

An alternating path contributes imbalance in {-1,0,1}. Thus any vertex-disjoint path cover needs at least |Delta| paths; any exhaustive ordering with d non-M1 consecutive pairs splits into d+1 paths, so d>=|Delta|-1.

**Matching construction.** Partition by the first m-2 coordinates u with sum s; remaining triangle x+y<=L=K-s. Pair rows y=0,1; y=2,3; etc. For each even y<=L traverse (L-y,y),...,(0,y), then if y<L append (0,y+1),...,(L-y-1,y+1). Every path is M1; each paired path has 2(L-y)+1 vertices and the last unpaired row has one vertex. Both endpoints have total degree K. These disjoint paths cover every vertex exactly once, and each contributes exactly (-1)^K to imbalance. Hence there are exactly |Delta| paths. Concatenate in any order; joins have same parity and are not M1. Minimum path-cover count equals |Delta|, minimum non-M1 jumps equals |Delta|-1. For m=1 the graph is already a path, so count 1 and defect 0. Hamilton path exists exactly when K=0, m=1, or (m,K)=(2,1). No claim that these optimal orders remain nested as m or K changes.

## 2. Constructive M2 compatible shell coordinate

M2 operation on S(m,k) is a->a-e_i+e_j with i!=j and a_i>0. Distance is (1/2)||a-b||_1=k-sum_i min(a_i,b_i): moving one surplus unit to a deficit decreases the remaining surplus by exactly one, and no transfer can do better. Diameter k for m>=2.

Define P(1,k)=[(k)]. For m>=2 concatenate blocks j=0..k: append last coordinate j to P(m-1,k-j), in forward order if j even, reversed if j odd. Inductively each block is a Hamilton path from pure first to pure last prefix axis or the reverse. Across neighboring blocks, the same pure prefix axis loses exactly one unit and last axis gains one (including the final zero-prefix singleton). Blocks partition S. P(m,k) starts k e_1 and ends k e_m. The j=0 block is exactly P(m-1,k) with appended zero, so fixed k>=1 produces a single compatible infinite list over ascending primes with no earlier rank renumbering.

For last coordinate j, block offset B_j=N(m,k)-N(m,k-j) by hockey-stick; size L_j=N(m-1,k-j). If r is the zero-based prefix rank then full rank = B_j+r for j even, B_j+L_j-1-r for j odd. Unrank chooses unique block B_j<=R<B_j+L_j via monotone binary search, undoes reflection and recurses. Base rank zero for m=1. All counts exact integer. Factorization or valuation input is required for ranking a given integer; unranking a candidate is not inversion of an unknown semiprime.

## 3. Exact residual and rank distortion

For k>=1,m>=2, degree(a)=(m-1)|supp(a)|, and a_i>0 for binom(k+m-2,m-1) vectors. Undirected edges E=m(m-1)/2 * binom(k+m-2,m-1). A Hamilton spine retains exactly N-1 consecutive edges, loses E-N+1 if no other transitions are encoded. Retention (N-1)/E <= 2(k+m-1)/(m(m-1)k), vanishing for fixed k as m grows.

Any rank permutation has maximum edge gap >=ceil((N-1)/k), since rank endpoints at distance <=k can span rank difference N-1 only through that many edges. Thus no uniform scalar rank-gap bound across increasing prime windows. The specific reflected path has exact bandwidth W=N(m-1,k)+N(m-1,k-1)-1. Every edge is within a last-coordinate block or crosses adjacent blocks, whose combined size is at most L_0+L_1. Equality attained from k e_1 at rank 0 to (k-1)e_1+e_m at last rank of reversed second block. No optimal bandwidth claim.

BRC operation/observer separation: rank with its inverse and retained prime/valuation data and labeled transfers (i,j) reconstructs all graph transitions; the spine alone retains only the N-1 edges. Do not conflate rank bijectivity with adjacency preservation. k=0 or m=1 are singleton cases, no edge fraction. This is an ordinary multiset transfer graph, not novel graph-family terminology, and no native arithmetic substitution.

## 4. Executed finite certificate

Independent first-coordinate enumerator and exact BigInt binomials. Small integer vertex indices/sums are exact. Check all vertices, all edges, rank/unrank, prefix equality, bandwidth, minimum-cover witness and jumps for 1<=m<=8, 0<=k,K<=6. Run as function body in V8.

```javascript
function C(n,r){if(r<0||r>n)return 0n;let z=1n;for(let i=1;i<=r;i++)z=z*BigInt(n-i+1)/BigInt(i);return z;}
function N(m,k){return C(k+m-1,m-1);}
function P(m,k){if(m===1)return [[k]];let out=[];for(let j=0;j<=k;j++){let b=P(m-1,k-j);if(j%2)b.reverse();for(let a of b)out.push([...a,j]);}return out;}
function comp(m,k){if(m===0)return k===0?[[]]:[];let a=[];for(let i=0;i<=k;i++)for(let b of comp(m-1,k-i))a.push([i,...b]);return a;}
function rank(a){if(a.length===1)return 0n;let m=a.length,k=a.reduce((x,y)=>x+y,0),j=a[m-1],b=N(m,k)-N(m,k-j),n=N(m-1,k-j),r=rank(a.slice(0,-1));return b+(j%2?n-1n-r:r);}
function unrank(m,k,r){if(m===1)return [k];let l=0,h=k;while(l<h){let j=Math.ceil((l+h)/2);if(N(m,k)-N(m,k-j)<=r)l=j;else h=j-1;}let j=l,b=N(m,k)-N(m,k-j),n=N(m-1,k-j),t=r-b;return [...unrank(m-1,k-j,j%2?n-1n-t:t),j];}
function cover(m,K){if(m===1)return [Array.from({length:K+1},(_,i)=>[i])];let out=[];for(let s=0;s<=K;s++)for(let u of comp(m-2,s)){let L=K-s;for(let y=0;y<=L;y+=2){let a=[];for(let x=L-y;x>=0;x--)a.push([...u,x,y]);if(y<L)for(let x=0;x<=L-y-1;x++)a.push([...u,x,y+1]);out.push(a);}}return out;}
function check(x){if(!x)throw Error("assertion failed");}
function dist(a,b){return a.reduce((z,x,j)=>z+Math.abs(x-b[j]),0);}
let vertices=0,edges=0,steps=0,prefixes=0,rankPairs=0,m1Vertices=0,paths=0,jumps=0,examples=[];
for(let m=1;m<=8;m++)for(let k=0;k<=6;k++){
 let p=P(m,k),a=comp(m,k),s=new Set(p.map(x=>x.join(",")));
 check(BigInt(p.length)===N(m,k)&&s.size===p.length&&a.every(x=>s.has(x.join(","))));
 let rmap=new Map(p.map((v,i)=>[v.join(","),i])),deg=0,maxgap=0;
 for(let i=0;i<p.length;i++){let v=p[i];check(rank(v)===BigInt(i));check(unrank(m,k,BigInt(i)).join(",")===v.join(","));rankPairs++;
 if(i){check(dist(v,p[i-1])===2);steps++;}
 for(let h=0;h<m;h++)if(v[h]>0)for(let j=0;j<m;j++)if(j!==h){let w=v.slice();w[h]--;w[j]++;let q=rmap.get(w.join(","));check(q!==undefined);deg++;maxgap=Math.max(maxgap,Math.abs(q-i));}
 }
 if(m>1){let prev=P(m-1,k);check(prev.every((v,i)=>[...v,0].join(",")===p[i].join(",")));prefixes++;}
 let expected=k===0?0n:BigInt(m*(m-1)/2)*C(k+m-2,m-1);
 check(BigInt(deg)===2n*expected);if(m>=2&&k>=1){check(maxgap>=Math.ceil((p.length-1)/k));check(BigInt(maxgap)===N(m-1,k)+N(m-1,k-1)-1n);}
 vertices+=p.length;edges+=deg/2;
 if((m===8&&[2,6].includes(k))||(m===3&&k===2))examples.push({m,k,N:p.length,E:deg/2,spine:p.length-1,maxgap});
 let cv=cover(m,k),flat=cv.flat(),seen=new Set(flat.map(x=>x.join(","))),par=[0,0];
 for(let j=0;j<=k;j++)for(let v of comp(m,j)){par[j%2]++;check(seen.has(v.join(",")));}
 let delta=BigInt(par[0]-par[1]);if(m>=2){let sum=0n;for(let j=k%2;j<=k;j+=2)sum+=C(j+m-2,m-2);check(delta===(k%2?-sum:sum));}
 let possible=m===1||k===0||(m===2&&k===1);check((delta>=-1n&&delta<=1n)===possible);
 check(flat.length===seen.size&&flat.length===par[0]+par[1]);check(cv.length===Math.max(1,Math.abs(par[0]-par[1])));
 for(let a of cv){if(m>=2){check(a.length%2===1);check(a[0].reduce((z,x)=>z+x,0)===k);check(a[a.length-1].reduce((z,x)=>z+x,0)===k);}
 for(let i=1;i<a.length;i++)check(dist(a[i],a[i-1])===1);}
 let t=0;for(let i=1;i<flat.length;i++)if(dist(flat[i],flat[i-1])!==1)t++;
 check(t===cv.length-1);paths+=cv.length;m1Vertices+=flat.length;jumps+=t;
}return {windows:56,vertices,edges,steps,prefixes,rankPairs,m1Vertices,paths,jumps,examples};
```

Actual output:
```json
{
  "windows": 56,
  "vertices": 6434,
  "edges": 63063,
  "steps": 6378,
  "prefixes": 49,
  "rankPairs": 6434,
  "m1Vertices": 11432,
  "paths": 4355,
  "jumps": 4299,
  "examples": [
    {
      "m": 3,
      "k": 2,
      "N": 6,
      "E": 9,
      "spine": 5,
      "maxgap": 4
    },
    {
      "m": 8,
      "k": 2,
      "N": 36,
      "E": 224,
      "spine": 35,
      "maxgap": 34
    },
    {
      "m": 8,
      "k": 6,
      "N": 1716,
      "E": 22176,
      "spine": 1715,
      "maxgap": 1385
    }
  ]
}
```

## Continuation
Do not redo T1–T5, optimal M1 defect, M2 compatible spine, rank/select or edge counts. On future allocation read original #7113 and compare any exact task frontier. Next: investigate nested optimal M1 orders under simultaneous prime/degree growth, or improve bandwidth with prefix compatibility; factor-blind valuation/candidate cost remains open. No formal task claim/run, no independent review. Activity association separate.
