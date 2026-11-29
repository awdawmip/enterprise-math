# X6 R348 — first-zero-index 5 closure; residual inclusion lemma

Independent informed research, author-checked, NOT_REVIEWED. Native exact topic receipt r2-20261130-0310-x6-read SUCCEEDED, observed 2026-11-29T19:10:05.087076Z, Source 00ab70b6b5c4403d8b05bf635708cbc7b830479c: NO_CANONICAL_PUBLICATION_DIRECTORY, native owner projection not evaluated. Researcher identity and CLAIM unconfirmed; no shared state mutation. Current global entries fetched, immutable entry snapshot b7adbad530b6489a1f91db1d968fa64d6175b3bc; P000 V4/V5, ACTIVE worldview, joint/residual preservation and portable/continuation rules fetched. Exact auxiliary coefficient algebra on the frozen X6 observer, not native dynamics or a native residual attribution.

## Mathematical scope and coverage
Continue R347 at 480729c4cc6c8ca21ccfcdf20fe5845cf4e1a0ec:research_notes/portable_direct/2026-11-30_r2_x6_r347_first4_closure.md, blob d2d12d13efff5ab95f86f039f8439ba6b68f86fc. Reuse its R344 coarse solver, P,E,N and exact-five pencil construction without changing any carrier, label or observation condition. For each sorted five-set [5,j,c,d,e] with 6<=j<=47, reject triples on a common auxiliary projective line (a nonsingular conic cannot contain such a triple); construct Q=W(e)U-U(e)W for U=L_ij L_cd and W=L_ic L_jd. Evaluate on all 51 endpoint rays, verify the base zeros and determinant. If more than five zeros, use inherited R333 high-incidence exclusion (not independently re-proved here). Otherwise the five-set determines the unique projective coefficient class; different exact-five sets cannot duplicate it. Retain 98 directed germs, 47 joint support labels, 2225 linear observation masks and the inherited depth-5 suffix necessity including the saturated-count restricted bank. The sign of each nonzero germ is evaluated exactly by its first nonzero coefficient. Each distinct coarse root mask has label counts crosschecked against direct tag intersection. Four actual BigInt executions (one for [5,6], then three for [5,7]–[5,47]) produced the following rows. No coarse survivor, so no midpoint refinement was run. This extends the prior exclusion only on the fixed carrier/necessary model.

## Residual inclusion lemma (extension of R347's exact-state equality; novelty not asserted)
Let T be the fixed finite directed-germ universe, C(X) the number of joint support labels hit by X, and F_d the exact Boolean relaxed suffix recurrence implemented by can in the inherited solver. Let S be the restricted saturated bank and Q the ordinary bank, with S subset Q. Each observation is a pair (a,b) of germ masks; children are X intersect a and X intersect b. The recurrence rejects C(X)>2^d-1, accepts C(X)<=d within the capacity, and otherwise tests existence of a bank pair with both children at capacity <=2^(d-1)-1 and recursively feasible. For d=0 the result is exactly C(X)=0. Then for any X subset Y subset T and 0<=d<=5, F_d(Y) implies F_d(X).

Proof by induction on d. C is monotone by its definition as support-label incidence. For d=0 this is immediate. If F_d(Y) holds, C(Y)<=2^d-1, hence X passes the capacity test. If C(X)<=d, X is accepted. Otherwise C(Y)>=C(X)>d, so the successful recurrence for Y supplies a bank pair. If X is saturated then C(X)=2^d-1 forces Y saturated as well and the same restricted bank is admissible. If X is not saturated, its ordinary bank includes the restricted bank, so again the pair is admissible. Each child of X is a subset of the corresponding child of Y, hence passes its capacity test and is feasible by the induction hypothesis. Thus the same pair witnesses F_d(X). The proof also applies to the R346 refined recurrence, provided the saturated bank is a subset of the ordinary bank and child masks are intersections; its early successful child shortcut is exactly the c<=d-1 acceptance condition.

Consequently a known false residual X implies every superset Y is false at the same d on the same exact carrier/bank. A known true residual Y implies every subset X is true for that *relaxed* recurrence. One can cache inclusion-minimal false and inclusion-maximal true masks separately at each depth without changing any predicate result; exact directed-germ identities must be retained. In particular, if a refined root branch contains a previously excluded residual at depth 5, that alone suffices to transfer its exclusion, even absent the full-pair equality of R347. This is a proved optimization opportunity, not an implemented or benchmarked change in this run. It does not certify a real observing tree from relaxed feasibility. No transfer between different carriers, depths or changed bank rules is asserted.

## Executed results
Rows are [second index, total, no-three-collinear, high, direct, recursive, survive]. Row totals are C(50-j,3). All 42 rows consecutive and classification identities and batch counts checked in a separate aggregation of the executed outputs. Checksums are the inherited 128-bit rolling checksums, not cryptographic digests. Unique masks counted within each batch, not globally deduplicated.
```json
{
  "rows": [
    [
      6,
      13244,
      10811,
      14,
      9939,
      858,
      0
    ],
    [
      7,
      12341,
      11748,
      2,
      10581,
      1165,
      0
    ],
    [
      8,
      11480,
      10673,
      1,
      9894,
      778,
      0
    ],
    [
      9,
      10660,
      8323,
      0,
      7258,
      1065,
      0
    ],
    [
      10,
      9880,
      7882,
      0,
      7192,
      690,
      0
    ],
    [
      11,
      9139,
      7514,
      0,
      6658,
      856,
      0
    ],
    [
      12,
      8436,
      8009,
      0,
      7308,
      701,
      0
    ],
    [
      13,
      7770,
      7349,
      0,
      6848,
      501,
      0
    ],
    [
      14,
      7140,
      6572,
      0,
      5951,
      621,
      0
    ],
    [
      15,
      6545,
      5346,
      0,
      4812,
      534,
      0
    ],
    [
      16,
      5984,
      5715,
      0,
      5238,
      477,
      0
    ],
    [
      17,
      5456,
      5189,
      0,
      4901,
      288,
      0
    ],
    [
      18,
      4960,
      4245,
      0,
      3346,
      899,
      0
    ],
    [
      19,
      4495,
      3653,
      0,
      3414,
      239,
      0
    ],
    [
      20,
      4060,
      3400,
      0,
      3197,
      203,
      0
    ],
    [
      21,
      3654,
      3220,
      0,
      2805,
      415,
      0
    ],
    [
      22,
      3276,
      3056,
      0,
      2771,
      285,
      0
    ],
    [
      23,
      2925,
      2605,
      0,
      2427,
      178,
      0
    ],
    [
      24,
      2600,
      1387,
      0,
      1290,
      97,
      0
    ],
    [
      25,
      2300,
      2021,
      0,
      1825,
      196,
      0
    ],
    [
      26,
      2024,
      1771,
      0,
      1623,
      148,
      0
    ],
    [
      27,
      1771,
      1681,
      0,
      1537,
      144,
      0
    ],
    [
      28,
      1540,
      1417,
      0,
      1266,
      151,
      0
    ],
    [
      29,
      1330,
      1228,
      0,
      1106,
      122,
      0
    ],
    [
      30,
      1140,
      1059,
      0,
      926,
      133,
      0
    ],
    [
      31,
      969,
      906,
      0,
      874,
      32,
      0
    ],
    [
      32,
      816,
      738,
      0,
      598,
      140,
      0
    ],
    [
      33,
      680,
      604,
      0,
      558,
      46,
      0
    ],
    [
      34,
      560,
      486,
      0,
      462,
      24,
      0
    ],
    [
      35,
      455,
      362,
      0,
      342,
      20,
      0
    ],
    [
      36,
      364,
      307,
      0,
      252,
      55,
      0
    ],
    [
      37,
      286,
      229,
      0,
      167,
      62,
      0
    ],
    [
      38,
      220,
      79,
      0,
      66,
      13,
      0
    ],
    [
      39,
      165,
      121,
      0,
      110,
      11,
      0
    ],
    [
      40,
      120,
      40,
      0,
      35,
      5,
      0
    ],
    [
      41,
      84,
      64,
      0,
      56,
      8,
      0
    ],
    [
      42,
      56,
      16,
      0,
      15,
      1,
      0
    ],
    [
      43,
      35,
      25,
      0,
      25,
      0,
      0
    ],
    [
      44,
      20,
      4,
      0,
      4,
      0,
      0
    ],
    [
      45,
      10,
      3,
      0,
      3,
      0,
      0
    ],
    [
      46,
      4,
      3,
      0,
      3,
      0,
      0
    ],
    [
      47,
      1,
      0,
      0,
      0,
      0,
      0
    ]
  ],
  "batches": [
    {
      "range": [
        6,
        6
      ],
      "classes": 10797,
      "high": 14,
      "c0": 0,
      "uniqueMasks": 9085,
      "directMasks": 8427,
      "recursiveMasks": 658,
      "checks": 1650416,
      "calls": 3203,
      "checksum": "a78e594338d2a19642c323821577018"
    },
    {
      "range": [
        7,
        11
      ],
      "classes": 46137,
      "high": 3,
      "c0": 2269,
      "uniqueMasks": 39231,
      "directMasks": 35627,
      "recursiveMasks": 3604,
      "checks": 8161869,
      "calls": 11238,
      "checksum": "f1b0a316efcc610c24cfcef6aef3a8d6"
    },
    {
      "range": [
        12,
        20
      ],
      "classes": 49478,
      "high": 0,
      "c0": 3232,
      "uniqueMasks": 42942,
      "directMasks": 39295,
      "recursiveMasks": 3647,
      "checks": 9538550,
      "calls": 13466,
      "checksum": "60301e3b085d9b4af791d0d368437437"
    },
    {
      "range": [
        21,
        47
      ],
      "classes": 23432,
      "high": 0,
      "c0": 2057,
      "uniqueMasks": 19456,
      "directMasks": 17687,
      "recursiveMasks": 1769,
      "checks": 3909040,
      "calls": 5748,
      "checksum": "19d621aa2cffa745dc9b2ef930600c1b"
    }
  ],
  "totals": {
    "total": 148995,
    "admissible": 129861,
    "high": 17,
    "direct": 117683,
    "recursive": 12161,
    "survive": 0,
    "classes": 129844,
    "c0": 7558,
    "uniqueMasks": 110714,
    "checks": 23259875,
    "calls": 33655
  },
  "cumulative": {
    "coverage": 1127301,
    "classes": 947268,
    "totalTuples": 2349060
  }
}
```
All 129844 exact-five classes with first zero index 5 excluded by coarse necessary capacity. Full first-index-5 coverage C(45,4)=148995. Cumulative first indices 0–5: 1127301/2349060 tuples, 947268 exact-five classes excluded including inherited refined exclusions. Mother bound 1<=K6<=2 unchanged. Next prefix [6,7,8]. Remaining first indices, <=4 zero-endpoint weak signs, remaining single mixed strict bundles and internal nonlinear observations remain open according to the inherited frontier. Independent review and Activity association pending.

## Reproduction
Unchanged pinned R347 source extracted from its single JS block, with only its final invocation replaced. The code includes the unused refined solver for continuation. Actual run batch [5,6] was executed separately, not recomputed; remaining three run invocations executed together. Reproduction below replays the four executed batches if desired.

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

const batches=[run(P,E,N,5,6,6),run(P,E,N,5,7,11),run(P,E,N,5,12,20),run(P,E,N,5,21,47)];
console.log(JSON.stringify(batches,null,2));
const targets=batches.flatMap(x=>x.survivors);
if(targets.length) console.log(JSON.stringify(refine(P,E,N,targets),null,2));
```
