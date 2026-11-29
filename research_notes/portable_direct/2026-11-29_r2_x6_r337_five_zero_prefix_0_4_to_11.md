# X6 R337 — exact five-zero conics, prefixes [0,4] through [0,11]

2026-11-29; independent informed TASK_RESEARCH, author calculation NOT_REVIEWED. Own execution identity and CLAIM unconfirmed. Native exact-topic query r2-20261129-2111-x6-read SUCCEEDED, observed 2026-11-29T13:12:04.749355Z at Source d1e89c97c09b7afeffbc10a86f8ed14032fbdd53: NO_CANONICAL_PUBLICATION_DIRECTORY; native owner projection not evaluated. No shared task mutation. Current global entry pair checked at immutable main d288292f2256e9da4aba51fb26abec0e879892b0; P000 V4 projection metadata matches canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source V5 and ACTIVE worldview read. Auxiliary exact coefficient algebra on frozen conditional observer, not native geometry or temporal dynamics.

## Scope and proof

Continue R336@981aa9001d11a08b283310034ba27c582c3885da:research_notes/portable_direct/2026-11-29_r2_x6_r336_five_zero_prefix_0_2_3.md (blob c6279fad03f04f59e909c5824fa6a80f3be10927). Freeze its P,E,N arrays, sign convention, suffix bank and inherited necessary-capacity recursion, including saturated support restriction. Port 10, 1935 unoriented integer directions, six-pair BRC, weights (17t,B,22t,D), strict 3/2, legal optimizer. No re-run of completed [0,1], [0,2], [0,3] prefixes. For every sorted five-element subset [0,j,c,d,e] with 4<=j<=11 and j<c<d<e<=50, discard collinear triples (a nonsingular conic cannot contain three distinct collinear projective points). R333/R336 four-point pencil U=L_0j L_cd, W=L_0c L_jd, Q=W(e)U-U(e)W determines the unique projective coefficient vector. Both pencil evaluations nonzero by no-three-collinear condition. Exact zero set checked over all 51 points; additional zero points delegated to R333 rather than counted as fresh. Distinct exact five-zero subsets cannot yield the same projective conic. Nonsingularity checked by determinant; c=0 included. Evaluate all 98 directed germs by first nonzero coefficient in the exact quadratic expansion; keep full mask identities, 47 tags, and 2225 suffix masks. Check root tag count using both R335 optimized bitset count and direct intersection for every distinct root mask. Both sign branches must satisfy the inherited necessary condition, so global sign exchange is safe. Recursion keyed by the entire residual bitset and depth; no capacity-only substitution. Necessary-condition survivors would not by themselves be actual tree witnesses.

Two independently executed batches with identical frozen source and code except final call parameters [0,4,7] and [0,8,11]. The mask counts are separately deduplicated within each batch; no claim of global cross-batch uniqueness. Counts of coefficient classes sum without overlap by exact five-zero set. All arithmetic affecting coefficients, signs and masks uses exact BigInt. Index and bounded count arithmetic uses Number.

## Executed results

```json
{
  "batches": [
    {
      "stats": [
        {
          "prefix": [
            0,
            4
          ],
          "total": 15180,
          "admissible": 14164,
          "high": 0,
          "direct": 13472,
          "recursive": 692,
          "survive": 0
        },
        {
          "prefix": [
            0,
            5
          ],
          "total": 14190,
          "admissible": 13418,
          "high": 4,
          "direct": 12389,
          "recursive": 1025,
          "survive": 0
        },
        {
          "prefix": [
            0,
            6
          ],
          "total": 13244,
          "admissible": 12282,
          "high": 8,
          "direct": 11139,
          "recursive": 1135,
          "survive": 0
        },
        {
          "prefix": [
            0,
            7
          ],
          "total": 12341,
          "admissible": 11670,
          "high": 1,
          "direct": 10975,
          "recursive": 694,
          "survive": 0
        }
      ],
      "classes": 51521,
      "high": 13,
      "c0": 2632,
      "uniqueMasks": 43717,
      "maskStatus": {
        "direct": 40903,
        "recursive": 2814
      },
      "checks": 7061135,
      "calls": 10309,
      "bank": 2225,
      "rays": 1028,
      "exactMaskChecks": 43717,
      "checksum": "8fdc5ef03107d4bf14635143d0cf621c",
      "survivors": []
    },
    {
      "stats": [
        {
          "prefix": [
            0,
            8
          ],
          "total": 11480,
          "admissible": 9841,
          "high": 14,
          "direct": 9256,
          "recursive": 571,
          "survive": 0
        },
        {
          "prefix": [
            0,
            9
          ],
          "total": 10660,
          "admissible": 8298,
          "high": 8,
          "direct": 7647,
          "recursive": 643,
          "survive": 0
        },
        {
          "prefix": [
            0,
            10
          ],
          "total": 9880,
          "admissible": 7856,
          "high": 10,
          "direct": 7581,
          "recursive": 265,
          "survive": 0
        },
        {
          "prefix": [
            0,
            11
          ],
          "total": 9139,
          "admissible": 7489,
          "high": 7,
          "direct": 7003,
          "recursive": 479,
          "survive": 0
        }
      ],
      "classes": 33445,
      "high": 39,
      "c0": 1421,
      "uniqueMasks": 28723,
      "maskStatus": {
        "direct": 27056,
        "recursive": 1667
      },
      "checks": 3946522,
      "calls": 6224,
      "bank": 2225,
      "rays": 1028,
      "exactMaskChecks": 28723,
      "checksum": "b0cf8648816d308611cb5585105d71dd",
      "survivors": []
    }
  ],
  "totals": {
    "total": 96114,
    "admissible": 85018,
    "high": 52,
    "direct": 79462,
    "recursive": 5504,
    "survive": 0
  }
}
```

Total newly excluded coefficient classes 84966; high-zero tuples 52 delegated to R333; no necessary-condition survivors if both arrays above are empty. This is conditional on the inherited suffix-bank completeness and capacity lemmas, not an independent review. No claim for other prefixes, <=4 zeros or an internal nonlinear observation; mother bound 1<=K6<=2 unchanged.

## Reproduce (Node.js)

The following is the unchanged R336 source with only final calls modified. The two calls deliberately use fresh memo tables.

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
console.log(JSON.stringify([run(P,E,N,0,4,7),run(P,E,N,0,8,11)],null,2));
```

Next: [0,12,13] onward, unless a higher verified frontier appears. Independent review and Activity association pending.
