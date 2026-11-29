# X6 R347 — first-zero-index 4 closure and exact residual-mask reuse

Independent informed TASK_RESEARCH, author-checked, NOT_REVIEWED. Original native read r2-20261130-0214-x6-read SUCCEEDED, observed 2026-11-29T18:15:24.519378Z, Source 3a353cecd05f337d81df3ecacb609b3f607b6e78: NO_CANONICAL_PUBLICATION_DIRECTORY, native owner view not evaluated; researcher identity and CLAIM unconfirmed. No shared state mutation. Global entry blobs matched immutable main@968b368c3fdeda0ff5906fdf97c104ae9d687b4e. P000 V4/V5 and applicable worldview and joint/residual preservation, research continuation/portable rules read. Auxiliary exact coefficient algebra on frozen X6 observer, not native dynamics.

## Scope, proof and new equivalence
Continue R345/R346: 1dad75b957aa77d9e96358cf441815758bf8159f:research_notes/portable_direct/2026-11-30_r2_x6_r345_first4_prefix5_to7_survivors.md and 07f073e792e843a821da739b2eff72df1e64ca7f:research_notes/portable_direct/2026-11-30_r2_x6_r346_midpoint_refinement_two_survivors.md. Reuse exact R344 (bfd238a664a21be31eaefc63dc13d96f056b95bb:research_notes/portable_direct/2026-11-30_r2_x6_r344_first3_closure.md) inputs and pencil construction. For each sorted [4,j,c,d,e] with j=8..47, reject collinear triples, construct Q=W(e)U-U(e)W, check all 51 endpoint evaluations and nonzero determinant. Higher incidence belongs to R333. Exact-five zero sets uniquely identify coefficient classes. Inherit same 98 directed germs, 47 joint support labels, 2225 linear masks, depth 5 suffix necessary recursion and saturation rule. R346 midpoint refinement is applied only to the two new passes, retaining all 196 directed germs and 47 labels; no relaxation change. All coarse masks were crosschecked against direct label counting. Actual refined computation crosschecked all bank counts and coarse projections.

Residual-mask equivalence lemma (for this fixed necessary suffix model): If two root quadratics induce identical unordered pairs of full directed-germ residual bitsets (including identical complement), they have the same suffix feasibility in the fixed linear bank at any depth. Proof: at depth zero count/capacity depends only on residual bits; at depth d the admissible bank selection (including saturation) depends only on the residual and its count, and successor residuals are exactly intersections with the same bank bitsets. Inductively all child states and truth values coincide. Swapping sign branches does not change joint feasibility. This is equality of the complete observation state used by this recursion, not merely equality of label counts, polynomial equality, or an assertion about unobserved interior points.

The two new passes have exactly the same complete coarse AND refined masks as the two R345/R346 historical candidates, respectively, despite different coefficient vectors and zero endpoints. This is a new concrete reuse class. The same exclusion evidence thus transfers at the exact R346 observer scope. Additionally actually reran the refined solver for these new coefficients: both excluded, with 157310 checks and 26 calls, matching the old result. Future coarse matches alone do not justify exclusion: confirm the refined full masks before reusing R346.

## Actual executed outputs
Four runs used immutable R344 code with only terminal invocation changed, plus one R346 refinement run on the two new survivors. Rows [j,total,admissible,high,direct,recursive,survive]. Each row's total equals C(50-j,3); admissible=high+direct+recursive+survive; batch unique masks not globally deduplicated. Rolling checksums not cryptographic.

```json
{
  "rows": [
    [
      8,
      11480,
      8060,
      6,
      7508,
      546,
      0
    ],
    [
      9,
      10660,
      8201,
      0,
      7533,
      668,
      0
    ],
    [
      10,
      9880,
      7761,
      0,
      7083,
      676,
      2
    ],
    [
      11,
      9139,
      7396,
      0,
      6732,
      664,
      0
    ],
    [
      12,
      8436,
      6378,
      0,
      6176,
      202,
      0
    ],
    [
      13,
      7770,
      7321,
      0,
      6851,
      470,
      0
    ],
    [
      14,
      7140,
      5606,
      0,
      5457,
      149,
      0
    ],
    [
      15,
      6545,
      5379,
      0,
      4641,
      738,
      0
    ],
    [
      16,
      5984,
      5318,
      0,
      5176,
      142,
      0
    ],
    [
      17,
      5456,
      5251,
      0,
      5075,
      176,
      0
    ],
    [
      18,
      4960,
      4726,
      0,
      3740,
      986,
      0
    ],
    [
      19,
      4495,
      3675,
      0,
      3466,
      209,
      0
    ],
    [
      20,
      4060,
      3422,
      0,
      2952,
      470,
      0
    ],
    [
      21,
      3654,
      3243,
      0,
      2991,
      252,
      0
    ],
    [
      22,
      3276,
      3082,
      0,
      2770,
      312,
      0
    ],
    [
      23,
      2925,
      2627,
      0,
      2492,
      135,
      0
    ],
    [
      24,
      2600,
      1638,
      0,
      1608,
      30,
      0
    ],
    [
      25,
      2300,
      2021,
      0,
      1706,
      315,
      0
    ],
    [
      26,
      2024,
      1771,
      1,
      1654,
      116,
      0
    ],
    [
      27,
      1771,
      1681,
      0,
      1574,
      107,
      0
    ],
    [
      28,
      1540,
      1417,
      0,
      1253,
      164,
      0
    ],
    [
      29,
      1330,
      1228,
      0,
      1210,
      18,
      0
    ],
    [
      30,
      1140,
      1059,
      0,
      981,
      78,
      0
    ],
    [
      31,
      969,
      906,
      0,
      875,
      31,
      0
    ],
    [
      32,
      816,
      738,
      0,
      678,
      60,
      0
    ],
    [
      33,
      680,
      604,
      0,
      595,
      9,
      0
    ],
    [
      34,
      560,
      486,
      0,
      460,
      26,
      0
    ],
    [
      35,
      455,
      362,
      0,
      317,
      45,
      0
    ],
    [
      36,
      364,
      307,
      0,
      297,
      10,
      0
    ],
    [
      37,
      286,
      229,
      0,
      214,
      15,
      0
    ],
    [
      38,
      220,
      79,
      0,
      76,
      3,
      0
    ],
    [
      39,
      165,
      121,
      0,
      97,
      24,
      0
    ],
    [
      40,
      120,
      40,
      0,
      40,
      0,
      0
    ],
    [
      41,
      84,
      64,
      0,
      61,
      3,
      0
    ],
    [
      42,
      56,
      16,
      0,
      16,
      0,
      0
    ],
    [
      43,
      35,
      25,
      0,
      24,
      1,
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
        8,
        10
      ],
      "classes": 24016,
      "high": 6,
      "c0": 571,
      "uniqueMasks": 21305,
      "directMasks": 19677,
      "recursiveMasks": 1626,
      "surviveMasks": 2,
      "checks": 4949424,
      "calls": 7178,
      "checksum": "10b041170aeefd0a849c419adf970778"
    },
    {
      "range": [
        11,
        16
      ],
      "classes": 37398,
      "high": 0,
      "c0": 1032,
      "uniqueMasks": 32929,
      "directMasks": 30963,
      "recursiveMasks": 1966,
      "surviveMasks": 0,
      "checks": 5205113,
      "calls": 7502,
      "checksum": "70cb7cf187b3faf759c4397530d60cc7"
    },
    {
      "range": [
        17,
        25
      ],
      "classes": 29685,
      "high": 0,
      "c0": 3607,
      "uniqueMasks": 26088,
      "directMasks": 23702,
      "recursiveMasks": 2386,
      "surviveMasks": 0,
      "checks": 7569249,
      "calls": 11161,
      "checksum": "d404f9d7a30aaa9097c751b009099d74"
    },
    {
      "range": [
        26,
        47
      ],
      "classes": 11142,
      "high": 1,
      "c0": 0,
      "uniqueMasks": 9967,
      "directMasks": 9374,
      "recursiveMasks": 593,
      "surviveMasks": 0,
      "checks": 1572818,
      "calls": 2588,
      "checksum": "a7e2476a00b96add674c4f3bac9f248f"
    }
  ],
  "totals": {
    "total": 123410,
    "admissible": 102248,
    "high": 7,
    "direct": 94389,
    "recursive": 7850,
    "survive": 2,
    "classes": 102241,
    "c0": 5210,
    "uniqueMasks": 90289,
    "checks": 19296604,
    "calls": 28429
  },
  "targets": [
    {
      "z": [
        4,
        10,
        19,
        21,
        27
      ],
      "q": [
        "0",
        "129506",
        "60251",
        "4063316",
        "-4256866",
        "-112337"
      ],
      "mask": [
        "33cf330384c0033038fffff0",
        "3cc30ccfc7b3ffccfc700000f"
      ],
      "labels": [
        24,
        27
      ]
    },
    {
      "z": [
        4,
        10,
        21,
        27,
        32
      ],
      "q": [
        "0",
        "23465",
        "33428",
        "2397350",
        "-2425000",
        "-45833"
      ],
      "mask": [
        "33cf330384c003303afffff0",
        "3cc30ccfc7b3ffccfc500000f"
      ],
      "labels": [
        25,
        27
      ]
    }
  ],
  "refined": {
    "points": 99,
    "germs": 196,
    "rays": 4296,
    "signPatterns": 17731,
    "linearPartitions": 13064,
    "bank": 13064,
    "checks": 157310,
    "calls": 26,
    "results": [
      {
        "z": [
          4,
          10,
          19,
          21,
          27
        ],
        "q": [
          "0",
          "129506",
          "60251",
          "4063316",
          "-4256866",
          "-112337"
        ],
        "mask": [
          "f0ff0ff0f0f000fe070f000000f0f000fe0ffffffffff00",
          "ff0f00f00f0f0fff01f8f0ffffff0f0fff01f0000000000ff"
        ],
        "labels": [
          24,
          27
        ],
        "state": "excluded",
        "checks": 104933,
        "calls": 19
      },
      {
        "z": [
          4,
          10,
          21,
          27,
          32
        ],
        "q": [
          "0",
          "23465",
          "33428",
          "2397350",
          "-2425000",
          "-45833"
        ],
        "mask": [
          "f0ff0ff0f0f000fe070f000000f0f000feeffffffffff00",
          "ff0f00f00f0f0fff01f8f0ffffff0f0fff0110000000000ff"
        ],
        "labels": [
          25,
          27
        ],
        "state": "excluded",
        "checks": 157310,
        "calls": 26
      }
    ]
  }
}
```

All 102241 exact-five coefficient classes in the new prefixes excluded, including 2 refined exclusions. R345-R346 previously covered 39775 tuples and 36694 classes. This completes all C(46,4)=163185 tuples with first zero index 4, 138935 exact-five classes excluded. Cumulative R334-R347 coverage 978306/2349060; cumulative exact-five classes excluded 817424. Mother bound 1<=K6<=2 unchanged. Next prefix [5,6,7]. Independent review and Activity association pending.

## Reproduction
Exact inherited R344 and R346 code, with new terminal invocation. The two survivor records above are the actual output of run(P,E,N,4,8,10); the refinement invocation used those records directly. No earlier prefix re-computation required.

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

const batches=[run(P,E,N,4,8,10),run(P,E,N,4,11,16),run(P,E,N,4,17,25),run(P,E,N,4,26,47)];
console.log(JSON.stringify(batches,null,2));
console.log(JSON.stringify(refine(P,E,N,batches.flatMap(x=>x.survivors)),null,2));
```
