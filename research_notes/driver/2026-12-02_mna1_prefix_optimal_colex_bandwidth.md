# MNA1 — sharp prefix-compatible shell bandwidth and Hamilton trade-off

Status: AUTHOR_PROVED / EXACT_FINITE_CROSSCHECK / NOT_INDEPENDENTLY_REVIEWED / MOTHER_OPEN. Ordinary exponent-vector graph; no native arithmetic execution, novelty or factor-blind factorization claim.

Author: EM-DVR-DEBB5E, original Driver lane, PORTABLE non-overwriting mathematical contribution with prior source exposure; not a formal independent Review. Mother OBJ-MULTIPLICATIVE-ADJACENCY-NUMBER-AXIS. Exact predecessor: fb639c25d813321c6112aac610e30c9bdf01069a:research_notes/portable_direct/MNA1_ONHOUR_PREFIX_COMPATIBLE_SHELL_SPINE_20261201_006956d4.md (blob 2c200f65ff9cb9695b64a877b5807cd97d8a0a2e; author EM-ENTERPRISE-9C9163). Frozen taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/MULTIPLICATIVE_ADJACENCY_NUMBER_AXIS_20260829.md (blob f4100b509abf8f52069bcc7ca68bc14e8c0d08da). Consume its M2 definitions and predecessor M2 distance, reflected Hamilton construction and bandwidth; do not reprove T1–T5. User authorizes independent portable scope and separate evidence. No claim of original task ownership. Reserve aac05954fd55de84f96922187f8f4910740efac6; start 58765313c84da847b88b524ab80535f3126d31fe. No new native mutation or protected run.

## 1. Sharp bandwidth theorem

Let S(m,k) be nonnegative integer vectors of length m with total k. M2 edges transfer one unit between distinct coordinates. N(m,k)=binom(m+k-1,m-1). A family of bijective zero-based ranks is prefix compatible if the rank of (a,0) is the rank of a in S(m-1,k), for each m>=2. Define bandwidth as maximum rank gap over M2 edges; zero for singleton shells.

**Theorem.** For every m>=2,k>=1, the minimum bandwidth among prefix-compatible rank families is exactly

W*(m,k)=N(m-1,k)=binom(m+k-2,m-2).

One single compatible family simultaneously attains it at every m,k: order exponent vectors by ascending colex (compare last differing coordinate, smaller first). This is the ordinary multiset combinatorial number system, not a new graph family.

Lower bound: induction from the singleton S(1,k) forces k e1 at rank 0. Its M2 neighbor (k-1)e1+e_m is outside the entire first prefix of size N(m-1,k). Its rank is at least that size. This proves the bound for every compatible family, not just recursive block orders.

Upper bound: write the last coordinate j, and order blocks j=0,...,k by increasing j, each internally in ascending colex. Block size L_j=N(m-1,k-j), decreasing with j; block offset N(m,k)-N(m,k-j). Within any block every gap is <=L_j-1. Every cross-block M2 edge connects block j to j+1, with prefix a to b=a-e_i. The colex rank of b at degree s-1 is <= the colex rank of a at degree s: map c->c+e1 from the smaller shell into the larger, preserving colex order, and b+e1 <=colex b+e_i=a. Thus the nonnegative cross-edge rank difference L_j+rank(b)-rank(a) is <=L_j<=L_0. Equality is attained by k e1 and (k-1)e1+e_m, the first two block leaders. Singleton m=1 or k=0 has bandwidth zero.

Rank may also be computed directly: expand a into the sorted list of prime indices i_1<=...<=i_k (indices start at 1). Map to increasing subset indices t_j=i_j+j-1. Ordinary colex subset rank is sum_j binom(t_j-1,j), obtained by grouping subsets by their largest element and induction. The map preserves colex, giving R(a)=sum_j binom(i_j+j-2,j). Inverse by standard greedy combinadic subtraction, or recursive block search. Valuation data are required for ranking an integer; no factor-blind improvement follows.

## 2. Exact price in lost consecutive M2 steps

The ascending colex coordinate is not generally a Hamilton spine. Let J_t(m,k) count consecutive ranks at M2 graph distance t, t>=2. Then, for m>=3, 2<=t<=k,

J_t(m,k)=binom(k-t+m-2,m-3),

and the total number of non-M2 consecutive pairs is

D(m,k)=binom(k+m-3,m-2)-1  (m>=3,k>=1).

For m=2 the order is Hamilton and D=0; singleton shells have D=0.

Proof: each boundary of consecutive last-coordinate blocks in dimension d>=3, with remaining degree s, moves from s e_(d-1)+j e_d to (s-1)e1+(j+1)e_d. Its transfer distance is s (including s=1). For each d=3,...,m and each fixed tail of m-d coordinates with total <=k-t, there is exactly one such boundary with s=t. Number of tails is binom(k-t+m-d,m-d); sum over d and apply hockey-stick to obtain J_t. Dimension 2 boundaries all have distance 1. Summing t=2,...,k gives D by hockey-stick (empty sum for k=1). All remaining consecutive pairs are M2 edges.

In particular D/N = k(m-1)/((k+m-1)(k+m-2)) - 1/N for m>=3,k>=1. For fixed degree and growing m, fraction of defective consecutive pairs tends to zero, but complete graph edge retention is still limited by the predecessor edge count. Rank optimality does not imply full adjacency preservation. The two claims are different observers.

The preceding reflected Hamilton order has bandwidth N(m-1,k)+N(m-1,k-1)-1, so this reduces the bandwidth exactly by N(m-1,k-1)-1 while accepting the counted jumps.

## 3. Sharp separation for three prime axes

If prefix compatibility and Hamilton adjacency are both required, then at m=3,k>=1 the exact minimum bandwidth is 2k, not k+1 (strict gap for k>=2).

Proof: the dimension-two restriction is the path from k e1 to k e2 and is forced because the first vertex is k e1. In dimension three the first k+1 ranks therefore end at k e2 (rank k). The vertex b=(k-1)e1+e3 has M2 distance k from k e2. Every subsequent consecutive pair must be one M2 step; consequently rank(b)>=2k. But b is a direct neighbor of rank-zero k e1, proving bandwidth >=2k. The predecessor reflected recursive Hamilton family has bandwidth N(2,k)+N(2,k-1)-1=(k+1)+k-1=2k and attains it. No optimum for general m>=4 under both constraints is asserted.

General bound: if the old prefix Hamilton endpoint is u, then the same target b has distance k-min(u_1,k-1) from u, so W>=N(m-1,k)-1+k-min(u_1,k-1). This is a necessary endpoint-sensitive bound; optimizing it across compatible higher-dimensional spines is open.

## 4. Actual exact finite crosscheck

Executed in V8. Exact BigInt combinatorics, bounded integer vertex indices. Independent first-coordinate enumeration sorted by colex, checks both recursive and combinadic rank, every deletion, every M2 edge, prefix compatibility and full defective-distance spectrum. Not a substitute for universal proof.

```javascript
function C(n,r){if(r<0||r>n)return 0n;let z=1n;for(let j=1;j<=r;j++)z=z*BigInt(n-j+1)/BigInt(j);return z}
function comp(m,k){if(m===1)return [[k]];let v=[];for(let i=0;i<=k;i++)for(const b of comp(m-1,k-i))v.push([i,...b]);return v}
function colex(a,b){for(let i=a.length-1;i>=0;i--)if(a[i]!==b[i])return a[i]-b[i];return 0}
function rank(a){let s=0,r=0n;for(let m=1;m<=a.length;m++){s+=a[m-1];if(m>1)r+=C(s+m-1,m-1)-C(s-a[m-1]+m-1,m-1)}return r}
function combRank(a){let j=0,r=0n;for(let i=1;i<=a.length;i++)for(let t=0;t<a[i-1];t++){j++;r+=C(i+j-2,j)}return r}
function ok(x){if(!x)throw Error("failed")}
let windows=0,vertices=0,edges=0,jumps=0,rankChecks=0,shadowChecks=0,distChecks=0;
for(let m=2;m<=9;m++)for(let k=1;k<=7;k++){
 let a=comp(m,k).sort(colex),ix=new Map(a.map((v,i)=>[v.join(","),i])),W=0,counts=Array(k+1).fill(0),L=C(k+m-2,m-2);
 for(let i=0;i<a.length;i++){
  let v=a[i];ok(rank(v)===BigInt(i)&&combRank(v)===BigInt(i));rankChecks++;
  if(i){let d=v.reduce((z,x,j)=>z+Math.abs(x-a[i-1][j]),0)/2;counts[d]++;distChecks++}
  for(let h=0;h<m;h++)if(v[h]){
   let b=v.slice();b[h]--;ok(rank(b)<=BigInt(i));shadowChecks++;
   for(let j=0;j<m;j++)if(j!==h){let u=b.slice();u[j]++;const q=ix.get(u.join(","));ok(q!==undefined);W=Math.max(W,Math.abs(i-q));edges++}
  }
 }
 ok(BigInt(W)===L);let D=counts.slice(2).reduce((a,b)=>a+b,0);ok(BigInt(D)===(m===2?0n:C(k+m-3,m-2)-1n));for(let t=2;t<=k;t++)ok(BigInt(counts[t])===(m===2?0n:C(k-t+m-2,m-3)));
 ok(comp(m-1,k).sort(colex).every((v,i)=>[...v,0].join(",")===a[i].join(",")));
 windows++;vertices+=a.length;jumps+=D;
}
return {windows,vertices,undirectedEdges:edges/2,jumps,rankChecks,shadowChecks,distChecks,exact:"BigInt"};
```

Actual output: {"windows":56,"vertices":24293,"undirectedEdges":320320,"jumps":6378,"rankChecks":24293,"shadowChecks":90083,"distChecks":24237,"exact":"BigInt"}; all assertions passed.

Examples (m,k,N,colex W,reflected W,D): (3,2,6,3,4,1); (8,2,36,28,34,6); (8,6,1716,924,1385,461); (9,7,6435,3432,5147,1715).

## Frontier

Exact prefix bandwidth without Hamilton constraint and exact three-axis simultaneous optimum proved, author level. General simultaneous Hamilton+bandwidth optimization for m>=4 remains open; the endpoint bound supplies a lower-bound mechanism. Keep source provenance and original task obligations, including wider additive-neighbor statistics and factor-blind boundary. No native Task completion, Result acceptance, independent review or mother completion. Activity association separately.
