# X6 R336 — five-zero conics with first two zero indices [0,2] or [0,3]

2026-11-29; independent informed TASK_RESEARCH, author calculation NOT_REVIEWED. No verified own execution identity or CLAIM. Current native task lookup r2-20261129-2008-x6-read SUCCEEDED, observed 12:09:14 UTC, Source bd34ff65a1d39a3c90fd5909e7667775b8ba0b6e; NO_CANONICAL_PUBLICATION_DIRECTORY, native owner projection not evaluated. Global entry verified main@6eff3024fb1d2b8b684bdba2029846d43dd05642; P000 V4/V5 and ACTIVE worldview. Auxiliary coefficient algebra on frozen conditional observer, not native geometry or time dynamics.

## Scope and proof
Reuse R335@65c0edd008e5c5ec12ef7c964a2e86d5892b9338:research_notes/portable_direct/2026-11-29_r2_x6_r335_five_zero_prefix_0_1_9_to_48.md, blob 8944c2f14ec1f7d74e6fc4cc1ee6218c3921279d, full read, including frozen P,E,N (original R333@9df33fbfc21f883e3b8869a149767c388cf19e0e). R335 closes [0,1]; no replay. Port 10, 1935 unoriented integer directions, six-pair BRC, weights (17t,B,22t,D), strict 3/2, legal optimizer. Inherit R333/R335 complete linear suffix masks and necessary capacity recursion (including saturated support restriction), no new proof of those premises. Complete sorted five-zero tuples [0,j,c,d,e], j=2,3, c>j,d>c,e>d, last index <=50. Five zeros of a nonsingular conic have no collinear triple; unique projective Q via U=L_0j L_cd, W=L_0c L_jd, Q=W(e)U-U(e)W. Nonzero U(e),W(e) follow no three collinear. Each tuple determines a unique conic; if additional zeros occur, delegate to R333 rather than count duplicate exclusions. Check exact determinant, all zero endpoints, and all directed germ signs by first nonzero of Q(p), Q(p+q)-Q(p)-Q(q), Q(q). Retain c=0 coefficient classes. Preserve all 98 bits, 47 support labels, 2225 suffix masks; exchange root sign globally only, because both strict branches are checked. Memo keys keep entire residual and depth. Capacity counting by R335 pair OR and duplicate support correction checked against direct tag intersection at every distinct root. The run is exact BigInt except bounded index and count arithmetic. No surviving necessary masks implies exclusion under inherited conditions; any surviving masks would remain necessary-relaxation survivors, not actual tree witnesses. No assertion about other prefixes, <=4 zero endpoints, or internal nonlinear observation. Mother bound 1<=K6<=2 unchanged.

## Actual executed result
```json
{
  "stats": [
    {
      "prefix": [
        0,
        2
      ],
      "total": 17296,
      "admissible": 13461,
      "high": 44,
      "direct": 12173,
      "recursive": 1244,
      "survive": 0
    },
    {
      "prefix": [
        0,
        3
      ],
      "total": 16215,
      "admissible": 13934,
      "high": 20,
      "direct": 12864,
      "recursive": 1050,
      "survive": 0
    }
  ],
  "classes": 27331,
  "high": 64,
  "c0": 596,
  "uniqueMasks": 23509,
  "maskStatus": {
    "direct": 21671,
    "recursive": 1838
  },
  "checks": 5719242,
  "calls": 8579,
  "bank": 2225,
  "rays": 1028,
  "exactMaskChecks": 23509,
  "checksum": "a039e0b79e260d1145f429c595f3b7ba",
  "survivors": []
}
```

## Reproduce (Node.js)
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
console.log(JSON.stringify(run(P,E,N,0,2,3),null,2));
```

Next: continue [0,4,5] (then remaining fixed first-two prefixes); independent review and Activity association pending.
