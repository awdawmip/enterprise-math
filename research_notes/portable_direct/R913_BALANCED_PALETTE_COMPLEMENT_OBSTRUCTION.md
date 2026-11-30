# R913 — Exact complementary group obstruction for split balanced interval palettes

2026-11-30. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.

## Scope and source pins

Continuation of R912@70465ccec72db5501860d3178ff6892894c42345 (blob c3d55b93cbac76b5911169941d9ddba8466856fa), R904@737a186195725cb0a0a896121f13cafd6504ca9e, R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02, on unchanged scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389. Global entry pair verified by matching immutable main@a2753efba8fbc8a463f1aaf098a5e05c0e7e7c78; P000 V4/V5, ACTIVE worldview, X6 torsor, centered slice, joint observer, current research/portable/continuation and BRC constraint read. Auxiliary finite graph only, no new native physical BRC execution. Historical lane EM-DIRECT-82A007 / RA-708BCC309CE076D8BB599B91 read at main, latest checkpoint R912. Original R912 recovery receipt not found in current transport; current private session binding not independently verified. Owner read r3-20261130-r913-running-read last observed WAITING_RESOURCE / EVENT_READ_CONTROL_BUSY / SOURCE_LOCK_BUSY, same read-only request auto-resumes. No Task/CLAIM/Result mutation or assertion of ownership. R911 raw evidence still not recovered; no reliance on it.

## Theorem

For the fixed R904 section/fold and R912 balanced interval class, no partition into at least two disjoint palettes of total size <=32 can color Q. Each palette uses a common nonzero direction and multiplier, and each group tiles its phase circle with all k colors, each appearing once in an interval of length floor(61/k) or ceil(61/k). Group-specific starts, long-color choices and permutations are unrestricted. Different palettes may use equal or different directions.

Proof: R912 excludes >=3 palettes and all but (6,25),(6,26),(7,25),(9,23) for two palettes. Its U(6),U(7),U(9),U(23),U(25),U(26) are 3,3,4,22,24,24. Thus the small palette group count must be 2 or 3 for the first three allocations, exactly 4 for (9,23). Let J be that group set, K its exact complement in the 26 groups.

For every t=0..61 and m=1..30 (sign reflection exhausts other multipliers), define a necessary predicate P(t,m,k,J) using the R912 single-group maximum length, pair gap and exact triple-position tests. Specifically, q=floor(61/k), r=61-kq; require A_i>=q+1, B_ij>=2q+1, and if B_ij=2q+1 require 2r<=k. For every triple require the R912 downward-closed flag criterion (111 allowed, or every singleton allowed and 3r-S(e,r)<=k). We deliberately omit R912's additional tight-graph independent-set and clique tests. This is a weaker necessary relaxation; rejecting it is sound.

Enumerate the union of all small group subsets meeting P for at least one setting, retaining their exact masks, rather than just their maximum size. For every surviving J, test K against every setting of the larger palette. Skip a setting only if its individual eligible vertex count is smaller than the smallest required complement size. For all four allocations no complement passes P. This finite exhaustion proves the theorem. It does not claim an obstruction to one palette, unequal lengths, noninterval colors, nonperiodic colorings, different sections or arbitrary 17-bit recoding.

## Exact execution

Regenerated G3/G4 from R902's exact integer masks, using R904's stored section/group coordinates and R904's certified 650 zero-displacement edges. Enumerated 26,751,368 oriented differences, eligible G3/G4 17,628/52, contributing witnesses 13,342/664; 12,670 distinct patterns and reverse symmetry verified. No new G2 enumeration. First implementation had a mask-cache error (FULL from the G3 branch leaked into the G4 CD branch); the pattern assertion rejected it. Fixed by caching only the CD mask and selecting each k's mask independently, then all above counts matched. No result from the failed run was consumed.

Small candidates (distinct group masks):
- k=6: 53 pairs, 1 triple; 159 settings with enough individually eligible groups.
- k=7: 136 pairs, 7 triples; 352 settings.
- k=9: 4 quadruples; 667 settings.

Complement tests, counts of setting/group-mask pairs after individual eligible-count prefilter:
| allocation | settings | rejected single | rejected pair | rejected triple | passed |
|---|---:|---:|---:|---:|---:|
|6+25|423|19782|855|2205|0|
|6+26|423|19782|855|2205|0|
|7+25|423|52308|2205|5976|0|
|9+23|581|2069|249|6|0|

Complete finite search, integer/BigInt, no cutoff or external solver. The weaker predicate is enough; no need to solve four-group placement or full interval tilings. In particular R909's six-color component cannot be extended via a second balanced interval palette, and no other smaller six-color component can rescue this architecture.

## Reproduction

Use R902/R904 listings to generate r904_quotient.json. The executed search core below takes its patterns as input; it reproduces the counts without repeating native dynamics or claiming physical meaning. R912 provides the proof of each necessary predicate. The actual input regeneration used G3/G4 and reused the 650 certified zero patterns exactly as in R912.

```javascript
const pat=JSON.parse(require('fs').readFileSync('r904_quotient.json','utf8')).patterns;
const n=26,F=(1n<<61n)-1n,mod=x=>(x%61+61)%61,bit=Array.from({length:61},(_,i)=>1n<<BigInt(i));
const vals=b=>{let a=[];for(let i=0;i<61;i++)if(b&bit[i])a.push(i);return a};
const ALL=(1<<26)-1, pop=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return ((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24},bits=x=>{let a=[];while(x){let b=x&-x;x^=b;a.push(31-Math.clz32(b))}return a},rot=(b,s)=>s?((b<<BigInt(s))|(b>>BigInt(61-s)))&F:b;
const pack=(i,j,a,b)=>((i*n+j)*61+a)*61+b,P=new Set(pat.map(x=>pack(...x)));
if(P.size!==12670||pat.length!==12670||!pat.every(([i,j,a,b])=>P.has(pack(j,i,mod(-a),mod(-b)))))throw Error('patterns');
let bases=[];for(let t=0;t<=61;t++){let base=Array.from({length:n*n},()=>new Set());for(let [i,j,a,b] of pat)base[i*n+j].add(t===61?b:mod(a+t*b));bases.push(base)}
function setting(t,m,k){let base=bases[t],q=Math.floor(61/k),r=61-k*q,A=[],B=new Int16Array(n*n),D=Array(n*n).fill(0n),good=0,adj=new Int32Array(n);for(let i=0;i<n;i++)for(let j=i;j<n;j++){let a=[...base[i*n+j]].map(x=>mod(m*x)).sort((a,b)=>a-b);if(i===j){A[i]=a.includes(0)?0:Math.min(...a,61);if(A[i]>=q+1)good|=1<<i;continue}B[i*n+j]=a.length?Math.max(...a.map((x,z)=>(a[(z+1)%a.length]-x+61)%61||61)):122;for(let x of a)D[i*n+j]|=bit[x]}
for(let i of bits(good))for(let j of bits(good))if(j>i){let b=B[i*n+j];if(b<2*q+1||(b===2*q+1&&2*r>k))continue;adj[i]|=1<<j;adj[j]|=1<<i}
let cache=new Map(),pair=new Map();function allowed(i,j,a,b){let key=((i*n+j)*2+a)*2+b;if(pair.has(key))return pair.get(key);let z=0n;for(let s=-(q+b-1);s<=q+a-1;s++)z|=rot(D[i*n+j],mod(s));let h=F^z;pair.set(key,h);return h}
function triple(i,j,l){let key=(i*n+j)*n+l;if(cache.has(key))return cache.get(key);function feasible(mask){let a=mask&1,b=mask>>1&1,c=mask>>2&1,x=allowed(i,j,a,b),y=allowed(i,l,a,c),z=allowed(j,l,b,c);if(!x||!y||!z)return false;return vals(x).some(s=>Boolean(y&rot(z,s)))}let ok=feasible(7);if(!ok&&feasible(1)&&feasible(2)&&feasible(4)){let e=+feasible(3)+ +feasible(5)+ +feasible(6),s=e===3?Math.floor(3*r/2):e?r:0;ok=3*r-s<=k}cache.set(key,ok);return ok}
function pass(J){if(J&~good)return 0;let v=bits(J);for(let i of v)if((J&~(1<<i))&~adj[i])return 1;for(let a=0;a<v.length;a++)for(let b=a+1;b<v.length;b++)for(let c=b+1;c<v.length;c++)if(!triple(v[a],v[b],v[c]))return 2;return 3}
return{good,adj,triple,pass}}
let small={};for(let [k,min,max] of [[6,2,3],[7,2,3],[9,4,4]]){let sets=new Set(),settings=0;for(let t=0;t<=61;t++)for(let m=1;m<=30;m++){let s=setting(t,m,k);if(pop(s.good)<min)continue;function go(J,Q,z){if(z>=min)sets.add(J);if(z===max)return;while(Q){let b=Q&-Q;Q^=b;let K=J|b;if(s.pass(K)===3)go(K,Q&s.adj[31-Math.clz32(b)],z+1)}}go(0,s.good,0);settings++}small[k]=sets;console.log({k,sets:sets.size,bySize:[...sets].reduce((o,J)=>(o[pop(J)]=(o[pop(J)]||0)+1,o),{}),settings})}
for(let [k,l] of [[6,25],[6,26],[7,25],[9,23]]){let sets=[...small[k]],survive=new Set(),stage=[0,0,0,0],settings=0;for(let t=0;t<=61;t++)for(let m=1;m<=30;m++){let s=setting(t,m,l);if(pop(s.good)<26-Math.max(...sets.map(pop)))continue;settings++;for(let J of sets){let q=s.pass(ALL^J);stage[q]++;if(q===3)survive.add(J)}}console.log({allocation:[k,l],small:sets.length,settings,stage,survive:survive.size});if(survive.size)throw Error('survivor')}
```

## Next

Only the one-palette balanced interval class remains within this particular balanced architecture. Test the 26-group 32-color case directly using exact four-group position masks, global long-flag capacity and circular tiling constraints. Alternatively use noninterval color classes or a changed section. Fixed R895 14-step full recoding remains 17..18 bits. Native typed Port/BRC, path provenance, TRIADIC_CLOSURE_E and physical time remain open. No formal Result or independent review.
