# X6 R335 — exactly five zero endpoints, remaining prefixes [0,1,c]

2026-11-29, independent informed TASK_RESEARCH, author computation NOT_REVIEWED. No authenticated own identity or CLAIM. X6 original read r2-20261129-1905-x6-read SUCCEEDED at 11:06:20 UTC, Source e8955a3478d87ac8794563394c2c551136e60438, NO_CANONICAL_PUBLICATION_DIRECTORY, owner projection not evaluated. Global entries verified same main snapshot 4093bb7bfe0d466f1d497014022ba2dab31f4ad6; P000 V4/V5, ACTIVE worldview, current portable/continuation and joint observer rules. Auxiliary coefficient algebra only, not native geometric or heartbeat simulation.

Frozen inputs and inherited wall/capacity theorem: R333@9df33fbfc21f883e3b8869a149767c388cf19e0e:research_notes/portable_direct/2026-11-29_r2_x6_r333_six_zero_endpoint_conic_census.md (full content read). R334 journal@1cfcbd479d06c13ab2406a9a4f2824f73da7401a:journal/enterprise-math/2026-11-29/20261129T1811-r2-x6-r334-five-zero-prefix.md read, provides boundary [0,1,9]. R334 large scientific blob ca4b4b53e35dc2c2bd89734b063c811b090ac49d returned empty content on current connector; this run uses no unverified R334 code or exclusions. R333 arrays P,E,N copied programmatically from exact immutable text. Port 10, 1935 integer directions, six-pair BRC, (17t,B,22t,D), strict 3/2, legal optimizer, 47 labels, 49 components, 51 endpoints, 98 directed germs, 2225 suffix masks; inherited premises, no new full-direction scoring.

## Mathematical coverage
For five distinct endpoint zeros of a nonsingular quadratic, no three are collinear (otherwise a linear factor divides Q). For sorted five indices [0,1,c,d,e], construct U=L_01 L_cd, W=L_0c L_1d and Q=W(e)U-U(e)W. R333 proves uniqueness of the projective conic through any admissible five points. Check every remaining endpoint for zeros; >5 belongs to R333 and is not counted as a new exclusion. With exactly five zeros the zero set uniquely determines the coefficient class, so distinct index tuples are disjoint. Enumerate all d>c,e>d, 9<=c<=48. Retain c=0 coefficient cases (coefficient c and third endpoint index c are distinct). Test nonsingularity by four times symmetric-matrix determinant. For each directed germ p->q, sign is the first nonzero of Q(p), Q(p+q)-Q(p)-Q(q), Q(q); all are exact. Exchange common sign only, preserving all 98 positions and 47 support tags.

Capacity observation optimization: for each of the 49 components, OR its two directed bits to an even position, popcount those 49 component bits, then subtract (number of active components minus one) for any label shared by multiple active components. The resulting count equals the number of distinct intersected support tags by partition of components into labels; it is exact for every residual bitset, not just roots. Check all distinct root masks against the original tag-intersection count. Rebuild all 2225 linear suffix masks via R333 first/tangent flags; direct capacity at root is 31 labels per strict branch. Recursively apply R333's necessary capacity test, using its saturated support restriction. Passing means only a necessary-relaxation survivor, not an actual tree. Memoization keys contain full residual bitset and remaining depth, no label-only quotient. Deterministic rolling checksum is a regression check, not a cryptographic proof. Reproduction below regenerates all individual class verdicts (add row output inside the loop if desired); all operands of coefficient algebra and bitsets are BigInt.

## Actual execution
```json
{
  "stats": [
    {
      "prefix": [
        0,
        1,
        9
      ],
      "total": 820,
      "admissible": 713,
      "high": 1,
      "direct": 650,
      "recursive": 62,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        10
      ],
      "total": 780,
      "admissible": 645,
      "high": 3,
      "direct": 612,
      "recursive": 30,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        11
      ],
      "total": 741,
      "admissible": 656,
      "high": 1,
      "direct": 610,
      "recursive": 45,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        12
      ],
      "total": 703,
      "admissible": 660,
      "high": 0,
      "direct": 601,
      "recursive": 59,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        13
      ],
      "total": 666,
      "admissible": 623,
      "high": 0,
      "direct": 578,
      "recursive": 45,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        14
      ],
      "total": 630,
      "admissible": 582,
      "high": 0,
      "direct": 548,
      "recursive": 34,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        15
      ],
      "total": 595,
      "admissible": 519,
      "high": 0,
      "direct": 476,
      "recursive": 43,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        16
      ],
      "total": 561,
      "admissible": 521,
      "high": 0,
      "direct": 477,
      "recursive": 44,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        17
      ],
      "total": 528,
      "admissible": 488,
      "high": 0,
      "direct": 460,
      "recursive": 28,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        18
      ],
      "total": 496,
      "admissible": 406,
      "high": 3,
      "direct": 331,
      "recursive": 72,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        19
      ],
      "total": 465,
      "admissible": 252,
      "high": 0,
      "direct": 243,
      "recursive": 9,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        20
      ],
      "total": 435,
      "admissible": 252,
      "high": 1,
      "direct": 203,
      "recursive": 48,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        21
      ],
      "total": 406,
      "admissible": 372,
      "high": 1,
      "direct": 355,
      "recursive": 16,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        22
      ],
      "total": 378,
      "admissible": 353,
      "high": 0,
      "direct": 331,
      "recursive": 22,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        23
      ],
      "total": 351,
      "admissible": 321,
      "high": 0,
      "direct": 284,
      "recursive": 37,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        24
      ],
      "total": 325,
      "admissible": 139,
      "high": 0,
      "direct": 121,
      "recursive": 18,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        25
      ],
      "total": 300,
      "admissible": 189,
      "high": 0,
      "direct": 146,
      "recursive": 43,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        26
      ],
      "total": 276,
      "admissible": 186,
      "high": 0,
      "direct": 179,
      "recursive": 7,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        27
      ],
      "total": 253,
      "admissible": 245,
      "high": 0,
      "direct": 220,
      "recursive": 25,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        28
      ],
      "total": 231,
      "admissible": 170,
      "high": 0,
      "direct": 141,
      "recursive": 29,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        29
      ],
      "total": 210,
      "admissible": 204,
      "high": 0,
      "direct": 194,
      "recursive": 10,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        30
      ],
      "total": 190,
      "admissible": 185,
      "high": 0,
      "direct": 167,
      "recursive": 18,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        31
      ],
      "total": 171,
      "admissible": 167,
      "high": 0,
      "direct": 158,
      "recursive": 9,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        32
      ],
      "total": 153,
      "admissible": 148,
      "high": 0,
      "direct": 118,
      "recursive": 30,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        33
      ],
      "total": 136,
      "admissible": 131,
      "high": 0,
      "direct": 130,
      "recursive": 1,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        34
      ],
      "total": 120,
      "admissible": 90,
      "high": 0,
      "direct": 77,
      "recursive": 13,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        35
      ],
      "total": 105,
      "admissible": 100,
      "high": 0,
      "direct": 95,
      "recursive": 5,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        36
      ],
      "total": 91,
      "admissible": 89,
      "high": 0,
      "direct": 78,
      "recursive": 11,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        37
      ],
      "total": 78,
      "admissible": 65,
      "high": 0,
      "direct": 57,
      "recursive": 8,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        38
      ],
      "total": 66,
      "admissible": 44,
      "high": 0,
      "direct": 39,
      "recursive": 5,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        39
      ],
      "total": 55,
      "admissible": 53,
      "high": 0,
      "direct": 45,
      "recursive": 8,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        40
      ],
      "total": 45,
      "admissible": 29,
      "high": 0,
      "direct": 25,
      "recursive": 4,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        41
      ],
      "total": 36,
      "admissible": 35,
      "high": 0,
      "direct": 20,
      "recursive": 15,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        42
      ],
      "total": 28,
      "admissible": 17,
      "high": 0,
      "direct": 17,
      "recursive": 0,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        43
      ],
      "total": 21,
      "admissible": 15,
      "high": 0,
      "direct": 15,
      "recursive": 0,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        44
      ],
      "total": 15,
      "admissible": 9,
      "high": 0,
      "direct": 9,
      "recursive": 0,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        45
      ],
      "total": 10,
      "admissible": 7,
      "high": 0,
      "direct": 7,
      "recursive": 0,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        46
      ],
      "total": 6,
      "admissible": 6,
      "high": 0,
      "direct": 5,
      "recursive": 1,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        47
      ],
      "total": 3,
      "admissible": 2,
      "high": 0,
      "direct": 1,
      "recursive": 1,
      "survive": 0
    },
    {
      "prefix": [
        0,
        1,
        48
      ],
      "total": 1,
      "admissible": 1,
      "high": 0,
      "direct": 1,
      "recursive": 0,
      "survive": 0
    }
  ],
  "classes": 9679,
  "high": 10,
  "c0": 384,
  "uniqueMasks": 8263,
  "maskStatus": {
    "direct": 7543,
    "recursive": 720
  },
  "checks": 1586227,
  "calls": 2840,
  "bank": 2225,
  "rays": 1028,
  "exactMaskChecks": 8263,
  "checksum": "f798a0b85d24a4cc6909047826dcbdb3",
  "survivors": []
}
```

## Reproduction (Node.js)
```js
const P=[[0,1,12],[1,17,391],[0,1,11],[2,5,73],[2,5,5],[1,9,74],[1,9,69],[3,17,187],[2,5,112],[1,0,51],[1,0,0],[1,0,34],[6,15,158],[1,1,23],[2,5,47],[3,0,68],[6,15,154],[19,28,440],[0,1,0],[1,17,22],[1,17,61],[1,4,74],[1,30,126],[1,4,152],[0,0,1],[1,17,69],[1,17,9],[3,77,235],[1,17,87],[1,4,100],[3,40,38],[3,1,116],[3,38,40],[3,53,25],[2,34,83],[2,73,395],[0,1,18],[1,17,595],[1,0,66],[1,17,217],[1,0,132],[1,11,55],[1,0,88],[1,9,225],[1,0,153],[4,0,153],[1,4,230],[1,0,198],[2,8,109],[2,0,99],[1,0,306]], E=[[0,1,0],[2,1,1],[3,4,2],[5,6,3],[5,7,4],[6,7,5],[8,9,5],[4,10,6],[3,11,7],[12,13,8],[14,15,9],[16,17,10],[18,19,11],[18,20,12],[5,21,13],[18,22,14],[23,21,15],[24,1,16],[25,19,16],[23,22,17],[25,6,18],[18,26,19],[18,27,20],[18,28,21],[29,27,22],[18,30,23],[18,4,24],[31,19,25],[18,32,26],[14,33,27],[18,33,28],[18,34,29],[21,7,30],[2,22,31],[18,35,32],[36,37,33],[21,38,34],[39,40,35],[20,41,36],[29,42,37],[25,41,38],[6,41,39],[43,44,40],[31,45,41],[8,34,42],[46,47,43],[48,49,44],[37,50,45],[46,35,46]], N=[[187,12,-1],[204,11,-1],[5,-2,0],[9,-1,0],[85,7,-2],[51,2,-1],[0,1,-1],[34,1,-1],[187,20,-9],[68,1,-3],[176,22,-9],[22,0,-1],[61,0,-1],[74,0,-1],[126,0,-1],[4,-1,0],[17,-1,0],[156,-1,-1],[69,0,-1],[9,0,-1],[235,0,-3],[87,0,-1],[104,-1,-1],[38,0,-3],[5,0,-2],[39,-1,-1],[40,0,-3],[26,-1,-1],[25,0,-3],[83,0,-2],[102,-7,-1],[204,-11,1],[395,0,-2],[289,18,-1],[66,2,-1],[132,5,-1],[44,1,-1],[88,3,-1],[88,7,-3],[132,-7,-1],[153,8,-1],[153,5,-4],[117,-2,-2],[198,8,-1],[198,5,-4],[306,17,-1],[234,-1,-1]];
function run(P,E,N,cStart,cEnd){
 const assert=(x,m)=>{if(!x)throw Error(m)}, sg=x=>x>0n?1:x<0n?-1:0, dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a},norm=v=>{let g=v.reduce(gcd,0n);if(!g)return v;if(v.find(x=>x)!==undefined&&v.find(x=>x)<0n)g=-g;return v.map(x=>x/g)}, prod=(a,b)=>[a[0]*b[0],a[1]*b[1],a[2]*b[2],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[2]*b[0],a[1]*b[2]+a[2]*b[1]],mon=p=>prod(p,p).map((x,i)=>i<3?x:x/2n),add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),canon=(a,b)=>a<b?[a,b]:[b,a];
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
 for(let c=cStart;c<=cEnd;c++){let row={prefix:[0,1,c],total:0,admissible:0,high:0,direct:0,recursive:0,survive:0};for(let d=c+1;d<50;d++)for(let e=d+1;e<51;e++){row.total++;let z=[0,1,c,d,e],ok=true;for(let i=0;i<3;i++)for(let j=i+1;j<4;j++)for(let k=j+1;k<5;k++)if(col(z[i],z[j],z[k]))ok=false;if(!ok)continue;row.admissible++;
  let U=prod(L[0][1],L[c][d]),W=prod(L[0][c],L[1][d]),u=dot(U,M[e]),v=dot(W,M[e]);assert(u&&v,"pencil base");let q=norm(U.map((x,i)=>v*x-u*W[i])),ev=M.map(m=>dot(q,m)),zz=ev.flatMap((x,i)=>x?[]:[i]);assert(z.every(i=>ev[i]===0n),"base zeros");if(zz.length>5){row.high++;high++;continue}assert(zz.join()===z.join(),"exact zero set");let [aa,bb,cc,dd,ee,ff]=q;assert(4n*aa*bb*cc+dd*ee*ff-aa*ff*ff-bb*ee*ee-cc*dd*dd!==0n,"nonsingular");classes++;if(!cc)c0++;
  let a=0n,b=0n;for(const [i,j,bit,h] of germs){let t=sg(ev[i]||dot(q,h)||ev[j]);assert(t,"zero germ");if(t>0)a|=bit;else b|=bit} [a,b]=canon(a,b);let k=key(a,b),state=masks.get(k);if(state===undefined){let ca=count(a),cb=count(b);assert(ca===tags.filter(t=>t&a).length&&cb===tags.filter(t=>t&b).length,"count crosscheck");exactMaskChecks++;state=Math.max(ca,cb)>31?"direct":!(can(a,5)&&can(b,5))?"recursive":"survive";masks.set(k,state)}
  row[state]++;if(state==="survive")survivors.push({z,q:q.map(String),mask:[a.toString(16),b.toString(16)],labels:[count(a),count(b)]});for(const x of [...q,a,b,BigInt(state==="direct"?1:state==="recursive"?2:3)])checksum=(checksum*1000003n+x)&mod;
 }stats.push(row)}
 return {stats,classes,high,c0,uniqueMasks:masks.size,maskStatus:[...masks.values()].reduce((a,x)=>(a[x]=(a[x]||0)+1,a),{}),checks,calls,bank:Q.length,rays:V.size,exactMaskChecks,checksum:checksum.toString(16),survivors};
}
console.log(JSON.stringify(run(P,E,N,9,48),null,2));
```

## Next
Finish any surviving masks first; otherwise next lexicographic prefix [0,2,3]. This batch closes only its stated five-zero prefix under inherited premises; R334 historical boundary and R333 higher incidence status remain author checked, NOT_REVIEWED. Mother 1<=K6<=2 unchanged. Activity binding pending.
