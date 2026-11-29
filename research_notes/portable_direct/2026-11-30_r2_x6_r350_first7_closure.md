# X6 R350 — first-zero index 7 closure and compositional negative certificates

Independent informed research; author-checked, NOT_REVIEWED. Native task receipt r2-20261130-0510-x6-read SUCCEEDED at 2026-11-29T21:10:54.543975Z, Source ca853bcfffb8c8563cbb222969fcc55a8c7e403d: NO_CANONICAL_PUBLICATION_DIRECTORY; owner projection not evaluated. Authenticated connection verified; researcher identity and Activity not confirmed; no CLAIM or shared control mutation. Global entry blobs verified at 194f5be885a306cc6085d3b6810e284298a9f9e3. Read P000 V4/V5, ACTIVE worldview, joint/residual preservation, portable and continuation protocols, informed research method. Auxiliary exact observer algebra, not native dynamics or native residual attribution.

## Scope and proof

Continue R349 8b311f18614e14ad90d9e4982fa5d2957ebed1f9:research_notes/portable_direct/2026-11-30_r2_x6_r349_first6_closure.md (blob 8c15632575c7785ff3664396f88400bcf31e77c1). Reuse frozen P,E,N, R333 pencil argument, R344 exact solver, and inherited depth-five relaxed BRC joint observation capacity necessity. No repin. For each sorted five-set [7,j,c,d,e], reject sets with collinear triples (a nonsingular conic cannot contain three collinear points in the auxiliary projective representation). Otherwise the unique projective conic is W(e)U-U(e)W where U=L_ij L_cd and W=L_ic L_jd. Exact determinant, base zeros, full zero set and directed germ signs checked. Sets with more than five zeros are delegated to inherited R333 exclusion. Distinct exact-five sets identify distinct projective classes. The carrier retains 98 directed germs, 47 joint labels and 2225 linear mask pairs with the unchanged saturation restriction. For each exact-five class a root branch exceeds 31 labels or a root branch returns false in the inherited suffix recurrence. No coarse survivors; midpoint refinement not needed. All 40 second-index prefixes 8..47 covered, each C(50-j,3); their sum C(43,4)=123410.

## Compositional false-witness lemma (proof, implementation not yet tested)

Let C be the count of joint labels hit by a full residual Y, F_d the R349/R348 recursive predicate, M_d=2^d-1, and B(Y,d) the bank S at C(Y)=M_d and Q otherwise. R348 monotonicity is assumed at the same frozen carrier and banks. A false residual has a finite compositional certificate constructed as follows.

1. If C(Y)>M_d, choose one germ from each of M_d+1 distinct active labels. Their union W is false by capacity alone. In this direct case an inclusion-minimal capacity-only witness has exactly M_d+1 germs.
2. Otherwise false implies d<C(Y)<=M_d (the shortcut C<=d is true). For EVERY pair (A,B) in the bank B(Y,d), select a false child Y intersect A or Y intersect B at depth d-1. Such a child exists because the parent is false; a child exceeding M_{d-1} is also false. Recursively select a false witness W_{A,B} within that child. This recursion terminates at direct capacity leaves, including d=0.
3. Take the union W of those witnesses and a guard set H inside Y: if C(Y)=M_d, H contains one germ per active label of Y; otherwise H contains one germ from each of d+1 distinct active labels. Thus W is a subset of Y, retains the nontrivial branch of the recurrence and selects exactly the same bank as Y. For every bank pair its selected child of W contains W_{A,B}; that child is false by R348 monotonicity. Hence F_d(W)=false.

This gives a sound checkable proof DAG: capacity leaves check distinct joint tags, each recursive node checks its guard, bank coverage, child-subset membership and a false child certificate for every allowed pair. A witness can then exclude any super-residual at the same d via R348, and R349 greedy deletion can optionally shrink the union to inclusion-minimality. It is not enough to keep one false child for just one candidate split, nor to omit the saturation guard (a smaller residual could switch to the larger bank). No cardinality or runtime improvement over exact memoization is asserted. Full original residual, carrier, bank, depth and provenance remain retained. This is an auxiliary decision-certificate lemma, not actual tree feasibility or native-state compression.

## Executed evidence

Four actual JavaScript BigInt runs of the unchanged R349 solver. Rows [j,total,no-three-collinear,high,direct,recursive], all survivor counts zero. Batch fields [start,end,classes,high,c0,uniqueMasks,directMasks,recursiveMasks,checks,calls,rollingChecksum128]. Verified row coverage and per-batch sums; unique masks are batch-local counts, not globally deduplicated.
```json
{
  "rows": [
    [
      8,
      11480,
      9965,
      9,
      9060,
      896
    ],
    [
      9,
      10660,
      8351,
      0,
      7778,
      573
    ],
    [
      10,
      9880,
      7909,
      9,
      7338,
      562
    ],
    [
      11,
      9139,
      7542,
      5,
      6911,
      626
    ],
    [
      12,
      8436,
      8043,
      1,
      7656,
      386
    ],
    [
      13,
      7770,
      7384,
      0,
      6925,
      459
    ],
    [
      14,
      7140,
      6608,
      0,
      6234,
      374
    ],
    [
      15,
      6545,
      5371,
      1,
      4940,
      430
    ],
    [
      16,
      5984,
      5747,
      0,
      5496,
      251
    ],
    [
      17,
      5456,
      5220,
      0,
      4992,
      228
    ],
    [
      18,
      4960,
      4696,
      13,
      3618,
      1065
    ],
    [
      19,
      4495,
      3646,
      9,
      3417,
      220
    ],
    [
      20,
      4060,
      3394,
      10,
      3137,
      247
    ],
    [
      21,
      3654,
      2881,
      2,
      2639,
      240
    ],
    [
      22,
      3276,
      3082,
      0,
      2702,
      380
    ],
    [
      23,
      2925,
      2627,
      1,
      2522,
      104
    ],
    [
      24,
      2600,
      1638,
      1,
      1573,
      64
    ],
    [
      25,
      2300,
      2021,
      0,
      1864,
      157
    ],
    [
      26,
      2024,
      1771,
      0,
      1686,
      85
    ],
    [
      27,
      1771,
      1681,
      0,
      1546,
      135
    ],
    [
      28,
      1540,
      1417,
      0,
      1331,
      86
    ],
    [
      29,
      1330,
      1228,
      0,
      1146,
      82
    ],
    [
      30,
      1140,
      1059,
      0,
      1012,
      47
    ],
    [
      31,
      969,
      906,
      0,
      874,
      32
    ],
    [
      32,
      816,
      738,
      0,
      705,
      33
    ],
    [
      33,
      680,
      604,
      1,
      573,
      30
    ],
    [
      34,
      560,
      486,
      0,
      434,
      52
    ],
    [
      35,
      455,
      362,
      0,
      344,
      18
    ],
    [
      36,
      364,
      307,
      0,
      290,
      17
    ],
    [
      37,
      286,
      229,
      0,
      221,
      8
    ],
    [
      38,
      220,
      79,
      0,
      71,
      8
    ],
    [
      39,
      165,
      121,
      0,
      117,
      4
    ],
    [
      40,
      120,
      40,
      0,
      39,
      1
    ],
    [
      41,
      84,
      64,
      0,
      61,
      3
    ],
    [
      42,
      56,
      16,
      0,
      16,
      0
    ],
    [
      43,
      35,
      25,
      0,
      25,
      0
    ],
    [
      44,
      20,
      4,
      0,
      4,
      0
    ],
    [
      45,
      10,
      3,
      0,
      3,
      0
    ],
    [
      46,
      4,
      3,
      0,
      3,
      0
    ],
    [
      47,
      1,
      0,
      0,
      0,
      0
    ]
  ],
  "batches": [
    [
      8,
      8,
      9956,
      9,
      566,
      8522,
      7779,
      743,
      1638086,
      2447,
      "377d26a5cadb4b8841fcff4471b91b9e"
    ],
    [
      9,
      13,
      39214,
      15,
      2157,
      33458,
      31356,
      2102,
      4372481,
      5972,
      "84a55ad0b47f03276dbc7b9bd8491c22"
    ],
    [
      14,
      23,
      43236,
      36,
      3157,
      37398,
      34444,
      2954,
      6215503,
      8684,
      "95fd7e2fa32faec955021c911951f8c9"
    ],
    [
      24,
      47,
      14800,
      2,
      1637,
      11998,
      11311,
      687,
      1239797,
      1708,
      "79e6cc0325107099c6dd7cc5ff777160"
    ]
  ],
  "sums": {
    "total": 123410,
    "admissible": 107268,
    "high": 62,
    "direct": 99303,
    "recursive": 7903,
    "classes": 107206,
    "checks": 13465867,
    "calls": 18811,
    "c0": 7517,
    "uniqueMasks": 91376,
    "survivors": 0
  }
}
```
Cumulative exact-five classes (previous reported 1060764): 1167970. Cumulative combinations (previous reported 1263052): 1386462 of 2349060. Earlier classification and R333 necessity not independently re-proved. Mother bound remains 1<=K6<=2. Next first index 8, second index 9. Compositional certificates and negative witness benchmarking remain unimplemented; do not re-run completed prefixes solely for performance testing.

## Exact reproduction

Frozen R349 code, only invocation ranges changed.
```js
const P=[[0,1,12],[1,17,391],[0,1,11],[2,5,73],[2,5,5],[1,9,74],[1,9,69],[3,17,187],[2,5,112],[1,0,51],[1,0,0],[1,0,34],[6,15,158],[1,1,23],[2,5,47],[3,0,68],[6,15,154],[19,28,440],[0,1,0],[1,17,22],[1,17,61],[1,4,74],[1,30,126],[1,4,152],[0,0,1],[1,17,69],[1,17,9],[3,77,235],[1,17,87],[1,4,100],[3,40,38],[3,1,116],[3,38,40],[3,53,25],[2,34,83],[2,73,395],[0,1,18],[1,17,595],[1,0,66],[1,17,217],[1,0,132],[1,11,55],[1,0,88],[1,9,225],[1,0,153],[4,0,153],[1,4,230],[1,0,198],[2,8,109],[2,0,99],[1,0,306]], E=[[0,1,0],[2,1,1],[3,4,2],[5,6,3],[5,7,4],[6,7,5],[8,9,5],[4,10,6],[3,11,7],[12,13,8],[14,15,9],[16,17,10],[18,19,11],[18,20,12],[5,21,13],[18,22,14],[23,21,15],[24,1,16],[25,19,16],[23,22,17],[25,6,18],[18,26,19],[18,27,20],[18,28,21],[29,27,22],[18,30,23],[18,4,24],[31,19,25],[18,32,26],[14,33,27],[18,33,28],[18,34,29],[21,7,30],[2,22,31],[18,35,32],[36,37,33],[21,38,34],[39,40,35],[20,41,36],[29,42,37],[25,41,38],[6,41,39],[43,44,40],[31,45,41],[8,34,42],[46,47,43],[48,49,44],[37,50,45],[46,35,46]], N=[[187,12,-1],[204,11,-1],[5,-2,0],[9,-1,0],[85,7,-2],[51,2,-1],[0,1,-1],[34,1,-1],[187,20,-9],[68,1,-3],[176,22,-9],[22,0,-1],[61,0,-1],[74,0,-1],[126,0,-1],[4,-1,0],[17,-1,0],[156,-1,-1],[69,0,-1],[9,0,-1],[235,0,-3],[87,0,-1],[104,-1,-1],[38,0,-3],[5,0,-2],[39,-1,-1],[40,0,-3],[26,-1,-1],[25,0,-3],[83,0,-2],[102,-7,-1],[204,-11,1],[395,0,-2],[289,18,-1],[66,2,-1],[132,5,-1],[44,1,-1],[88,3,-1],[88,7,-3],[132,-7,-1],[153,8,-1],[153,5,-4],[117,-2,-2],[198,8,-1],[198,5,-4],[306,17,-1],[234,-1,-1]];
function run(P,E,N,first,secondStart,secondEnd){
 const assert=(x,m)=>{if(!x)throw Error(m)}, sg=x=>x>0n?1:x<0n?-1:0, dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a},norm=v=>{let g=v.reduce(gcd,0n);if(!g)return v;if(v.find(x=>x)<0n)g=-g;return v.map(x=>x/g)}, prod=(a,b)=>[a[0]*b[0],a[1]*b[1],a[2]*b[2],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[2]*b[0],a[1]*b[2]+a[2]*b[1]],mon=p=>prod(p,p).map((x,i)=>i<3?x:x/2n),add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),canon=(a,b)=>a<b?[a,b]:[b,a];
 P=P.map(p=>p.map(BigInt));N=N.map(p=>p.map(BigInt));const M=P.map(mon), germs=[], tags=Array(47).fill(0n);for(const [u,v,k] of E){assert(dot(P[u],N[k])===0n&&dot(P[v],N[k])===0n&&cross(P[u],P[v]).some(Boolean),"incidence");for(const [a,b] of [[u,v],[v,u]]){let bit=1n<<BigInt(germs.length);germs.push([a,b,bit,sub(sub(mon(add(P[a],P[b])),M[a]),M[b])]);tags[k]|=bit}}
 const key=(a,b)=>a.toString(16)+":"+b.toString(16),mask=s=>{let a=0n,b=0n;for(const [u,v,bit] of germs){let t=s[u]||s[v];if(t>0)a|=bit;else if(t<0)b|=bit}return canon(a,b)};
 const L=P.map((p,i)=>P.map((q,j)=>cross(p,q))),V=new Map();for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let v=norm(L[i][j]);assert(v.some(Boolean),"duplicate ray");V.set(v.join(),v)}
 const bank=new Map(),put=s=>{const [a,b]=mask(s);bank.set(key(a,b),[a,b])};
 for(const v of V.values()){const sv=P.map(p=>sg(dot(v,p)));put(sv);for(let i=0;i<P.length;i++){if(sv[i])continue;let r=P[i],w=cross(v,r),sw=P.map((p,j)=>sv[j]?0:sg(dot(w,p))),su=P.map((p,j)=>sv[j]||sw[j]?0:sg(dot(r,p)));for(const a of [-1,1]){put(sv.map((x,j)=>x||a*sw[j]));for(const b of [-1,1])put(sv.map((x,j)=>x||a*sw[j]||b*su[j]))}}}
 const S=N.map(n=>mask(P.map(p=>sg(dot(n,p))))),Q=[...new Map([...S,...bank.values()].map(([a,b])=>[key(a,b),[a,b]])).values()];assert(germs.length===98&&tags.length===47&&V.size===1028&&Q.length===2225,"carrier");
 let cm=new Map(),memo=Array.from({length:6},()=>new Map()),checks=0,calls=0;
 function pop32(x){x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return (((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24}
 const pairEven=E.reduce((s,_,i)=>s|(1n<<BigInt(2*i)),0n);
 const dupl=tags.filter(t=>{let c=0;for(let i=0;i<E.length;i++)if(t&(3n<<BigInt(i*2)))c++;return c>1}).map(t=>E.map((_,i)=>3n<<BigInt(i*2)).filter(x=>x&t));
 function count(s){let c=cm.get(s);if(c!==undefined)return c;let b=(s|(s>>1n))&pairEven;c=0;while(b){c+=pop32(Number(b&0xffffffffn));b>>=32n}for(const group of dupl){let k=group.filter(x=>x&s).length;if(k>1)c-=k-1}cm.set(s,c);return c}
 for(const t of tags)assert(count(t)===1,"tag count");
 function can(s,d){let m=memo[d],v=m.get(s);if(v!==undefined)return v;calls++;let c=count(s);if(c>2**d-1)v=false;else if(c<=d)v=true;else{v=false;let cap=2**(d-1)-1;for(const [a,b] of (c===2**d-1?S:Q)){checks++;let x=a&s,y=b&s,cx=count(x),cy=count(y);if(cx>cap||cy>cap)continue;if(cx<cy)[x,y]=[y,x];if(can(x,d-1)&&can(y,d-1)){v=true;break}}}m.set(s,v);return v}
 const col=(a,b,c)=>dot(L[a][b],P[c])===0n, stats=[], masks=new Map(),survivors=[];let c0=0,classes=0, exactMaskChecks=0, high=0;let checksum=0n;const mod=(1n<<128n)-1n;
 for(let j=secondStart;j<=secondEnd;j++){let i=first;let row={prefix:[i,j],total:0,admissible:0,high:0,direct:0,recursive:0,survive:0};for(let c=j+1;c<49;c++)for(let d=c+1;d<50;d++)for(let e=d+1;e<51;e++){row.total++;let z=[i,j,c,d,e],ok=true;for(let x=0;x<3;x++)for(let y=x+1;y<4;y++)for(let k=y+1;k<5;k++)if(col(z[x],z[y],z[k]))ok=false;if(!ok)continue;row.admissible++;
  let U=prod(L[i][j],L[c][d]),W=prod(L[i][c],L[j][d]),u=dot(U,M[e]),v=dot(W,M[e]);assert(u&&v,"pencil base");let q=norm(U.map((x,k)=>v*x-u*W[k])),ev=M.map(m=>dot(q,m)),zz=ev.flatMap((x,k)=>x?[]:[k]);assert(z.every(k=>ev[k]===0n),"base zeros");if(zz.length>5){row.high++;high++;continue}assert(zz.join()===z.join(),"exact zero set");let [aa,bb,cc,dd,ee,ff]=q;assert(4n*aa*bb*cc+dd*ee*ff-aa*ff*ff-bb*ee*ee-cc*dd*dd!==0n,"nonsingular");classes++;if(!cc)c0++;
  let a=0n,b=0n;for(const [u,v,bit,h] of germs){let t=sg(ev[u]||dot(q,h)||ev[v]);assert(t,"zero germ");if(t>0)a|=bit;else b|=bit} [a,b]=canon(a,b);let k=key(a,b),state=masks.get(k);if(state===undefined){let ca=count(a),cb=count(b);assert(ca===tags.filter(t=>t&a).length&&cb===tags.filter(t=>t&b).length,"count crosscheck");exactMaskChecks++;state=Math.max(ca,cb)>31?"direct":!(can(a,5)&&can(b,5))?"recursive":"survive";masks.set(k,state)}
  row[state]++;if(state==="survive")survivors.push({z,q:q.map(String),mask:[a.toString(16),b.toString(16)],labels:[count(a),count(b)]});for(const x of [...q,a,b,BigInt(state==="direct"?1:state==="recursive"?2:3)])checksum=(checksum*1000003n+x)&mod;
 }stats.push(row)}
 return {stats,classes,high,c0,uniqueMasks:masks.size,maskStatus:[...masks.values()].reduce((a,x)=>(a[x]=(a[x]||0)+1,a),{}),checks,calls,bank:Q.length,rays:V.size,exactMaskChecks,checksum:checksum.toString(16),survivors};
}





function refine(P,E,N,targets){
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a),norm=(a,un=false)=>{let g=a.reduce(gcd,0n);return g?a.map(x=>x/(un&&a.find(Boolean)<0n?-g:g)):a},sg=x=>x>0n?1:x<0n?-1:0,canonical=(a,b)=>a<b?[a,b]:[b,a],add=(a,b)=>a.map((x,i)=>x+b[i]), mon=([a,b,c])=>[a*a,b*b,c*c,a*b,a*c,b*c],assert=(p,m)=>{if(!p)throw Error(m)};
const orig=P.map(p=>p.map(BigInt)); N=N.map(n=>n.map(BigInt)); P=[];let idx=new Map(),G=[],tag=Array(47).fill(0n),even=0n,coarse=[];
function id(p){p=norm(p);let k=p.join();if(!idx.has(k)){idx.set(k,P.length);P.push(p)}return idx.get(k)}
for(let [i,j,k] of E){let a=orig[i],b=orig[j];assert(!dot(N[k],a)&&!dot(N[k],b),"incidence");let u=id(a),v=id(b),m=id(add(a,b));assert(u!==v&&u!==m&&v!==m,"degenerate");even|=1n<<BigInt(G.length);coarse.push(G.length,G.length+3);for(let [x,y] of [[u,m],[m,u],[m,v],[v,m]]){let bit=1n<<BigInt(G.length);G.push([x,y,bit]);tag[k]|=bit}}
assert(G.length===196,"germs");
const mask=s=>{let a=0n,b=0n;for(let [u,v,bit] of G){let z=s[u]||s[v];if(z>0)a|=bit;else if(z<0)b|=bit}return canonical(a,b)};
function project(s){let r=0n;for(let j=0;j<coarse.length;j++)if(s&(1n<<BigInt(coarse[j])))r|=1n<<BigInt(j);return r}
let rays=new Map();for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let v=norm(cross(P[i],P[j]),true);if(v.some(Boolean))rays.set(v.join(),v)}
let qs=new Map(),signs=new Set();function put(s){let key=s.join();if(signs.has(key))return;signs.add(key);let [a,b]=mask(s);qs.set(a+","+b,[a,b])}
for(let v of rays.values()){let sv=P.map(p=>sg(dot(v,p)));put(sv);for(let i=0;i<P.length;i++)if(!sv[i]){let w=cross(v,P[i]),sw=P.map((p,j)=>sv[j]?0:sg(dot(w,p))),su=P.map((p,j)=>sv[j]||sw[j]?0:sg(dot(P[i],p)));for(let e of [-1,1]){put(sv.map((z,j)=>z||e*sw[j]));for(let f of [-1,1])put(sv.map((z,j)=>z||e*sw[j]||f*su[j]))}}}
let Q=[...qs.values()],S=N.map(n=>mask(P.map(p=>sg(dot(n,p))))),ordered=[...new Map([...S,...Q].map(([a,b])=>[a+","+b,[a,b]])).values()];
let dup=tag.map(t=>t&even).filter(t=>t&&(t&(t-1n)));
function pc32(x){x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return (((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24}
let cm=new Map();function count(s){let old=cm.get(s);if(old!==undefined)return old;let a=(s|(s>>1n)|(s>>2n)|(s>>3n))&even,n=0;while(a){n+=pc32(Number(a&0xffffffffn));a>>=32n}a=(s|(s>>1n)|(s>>2n)|(s>>3n))&even;for(let d of dup)if((a&d)===d)n--;cm.set(s,n);return n}
function slow(s){return tag.reduce((n,t)=>n+(t&s?1:0),0)}
for(let [a,b] of ordered)for(let t of [a,b,a|b])assert(count(t)===slow(t),"bank count");
let memo=Array.from({length:6},()=>new Map()),checks=0,calls=0;
function solve(s,d){let c=count(s);if(c<=d)return true;if(c>2**d-1)return false;let prior=memo[d].get(s);if(prior!==undefined)return prior;calls++;let cap=2**(d-1)-1,bank=c===2**d-1?S:ordered,seen=new Set(),opts=[];for(let [a,b] of bank){checks++;let [x,y]=canonical(a&s,b&s);let cx=count(x),cy=count(y);if(cx>cap||cy>cap)continue;if(cx<=d-1&&cy<=d-1){memo[d].set(s,true);return true}let key=x+","+y;if(seen.has(key))continue;seen.add(key);opts.push([x,y,cx,cy])}opts.sort((a,b)=>Math.max(a[2],a[3])-Math.max(b[2],b[3])||(a[2]+a[3])-(b[2]+b[3]));for(let [x,y,cx,cy] of opts){if(cx<cy)[x,y]=[y,x];if(solve(x,d-1)&&solve(y,d-1)){memo[d].set(s,true);return true}}memo[d].set(s,false);return false}
let results=[];for(let t of targets){let q=t.q.map(BigInt),ev=P.map(p=>dot(q,mon(p))),a=0n,b=0n;for(let [u,v,bit] of G){let s=sg(ev[u]||(dot(q,mon(add(P[u],P[v])))-ev[u]-ev[v])||ev[v]);assert(s,"zero germ");if(s>0)a|=bit;else b|=bit} [a,b]=canonical(a,b);assert(canonical(project(a),project(b)).map(x=>x.toString(16)).join()===t.mask.join(),"coarse mask projection");assert(count(a)===slow(a)&&count(b)===slow(b),"root count");let first=count(a)>=count(b)?a:b,second=first===a?b:a;let feasible=solve(first,5)&&solve(second,5);results.push({z:t.z,q:t.q,mask:[a,b].map(x=>x.toString(16)),labels:[count(a),count(b)],state:feasible?"relaxedFeasible":"excluded",checks,calls})}
return {points:P.length,germs:G.length,rays:rays.size,signPatterns:signs.size,linearPartitions:Q.length,bank:ordered.length,checks,calls,results};
}



const batches=[run(P,E,N,7,8,8),run(P,E,N,7,9,13),run(P,E,N,7,14,23),run(P,E,N,7,24,47)];
console.log(JSON.stringify(batches,null,2));
```
