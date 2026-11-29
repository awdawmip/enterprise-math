# X6 R342 — exactly five zero endpoints, prefixes [2,3] through [2,8]

Independent informed TASK_RESEARCH; author checked, NOT_REVIEWED; Researcher-ID and CLAIM unconfirmed. Native request r2-20261129T2310-x6-read SUCCEEDED at 2026-11-29T15:10:53.817197Z, Source e33cea2d7a7d3c6b0486fd40e24bb1fbba02a37b: NO_CANONICAL_PUBLICATION_DIRECTORY, native owner view not evaluated. No shared-state mutation. Global entries verified main@8c12489d82fb23baa2c3f9c0296d633444335d25. P000 V4/V5, ACTIVE worldview, applicable portable protocol read. Auxiliary coefficient-algebra calculation on the frozen conditional observer, not a native dynamical or arithmetic experiment.

## Statement and coverage

Continue R341 at a3de9e80cc98b2e56d31d23dd76e3fb4395b8c3d:research_notes/portable_direct/2026-11-29_r2_x6_r341_five_zero_first1_closure.md (blob 7e07c2706dde6f96a7787a1f7e86f0dcc93c88ce). The scientific inputs P,E,N and the solver below are copied verbatim from its reproducibility block, changing only the final invocation. R333's five-point pencil theorem ensures every nonsingular conic with exactly five endpoint zeros determines a unique sorted zero tuple and is represented by its primitive coefficient vector up to sign. A tuple with any collinear triple cannot be the zeros of a nonsingular conic; tuples with more than five zeros belong to R333. Enumerate all 2<j<c<d<e<=50 with 3<=j<=8. The count is sum_{j=3}^8 binom(50-j,3). The germ polynomial at an endpoint has first nonzero coefficient among Q(p), Q(p+q)-Q(p)-Q(q), Q(q) (the first two nonzero-order cases follow by expanding Q((1-h)p+h q)). No zero germ is possible for a nonsingular conic on an independent endpoint pair. The exact sign mask retains all 98 directed identities; both signs tested symmetrically. Apply the inherited R335/R341 capacity recursion, including the saturated-support bank and 47 labels. A failure of the necessary condition excludes the root in this frozen observation model; no broader native or internal-node claim is made. All 74024 exactly-five-zero coefficient classes in this range are excluded. The batches are disjoint by zero tuple; mask counts summed across batches need not be globally distinct.

## Actual outputs

```json
{
  "batches": [
    {
      "stats": [
        {
          "prefix": [
            2,
            3
          ],
          "total": 16215,
          "admissible": 14671,
          "high": 12,
          "direct": 13346,
          "recursive": 1313,
          "survive": 0
        }
      ],
      "classes": 14659,
      "high": 12,
      "c0": 627,
      "uniqueMasks": 12542,
      "maskStatus": {
        "direct": 11434,
        "recursive": 1108
      },
      "checks": 2796410,
      "calls": 4663,
      "bank": 2225,
      "rays": 1028,
      "exactMaskChecks": 12542,
      "checksum": "e75181346db1f1bd747c585154612014",
      "survivors": []
    },
    {
      "stats": [
        {
          "prefix": [
            2,
            4
          ],
          "total": 15180,
          "admissible": 12976,
          "high": 4,
          "direct": 12126,
          "recursive": 846,
          "survive": 0
        },
        {
          "prefix": [
            2,
            5
          ],
          "total": 14190,
          "admissible": 13206,
          "high": 0,
          "direct": 11992,
          "recursive": 1214,
          "survive": 0
        },
        {
          "prefix": [
            2,
            6
          ],
          "total": 13244,
          "admissible": 12076,
          "high": 22,
          "direct": 10666,
          "recursive": 1388,
          "survive": 0
        },
        {
          "prefix": [
            2,
            7
          ],
          "total": 12341,
          "admissible": 10725,
          "high": 19,
          "direct": 9645,
          "recursive": 1061,
          "survive": 0
        },
        {
          "prefix": [
            2,
            8
          ],
          "total": 11480,
          "admissible": 10442,
          "high": 15,
          "direct": 9649,
          "recursive": 778,
          "survive": 0
        }
      ],
      "classes": 59365,
      "high": 60,
      "c0": 3057,
      "uniqueMasks": 50178,
      "maskStatus": {
        "direct": 46028,
        "recursive": 4150
      },
      "checks": 10540899,
      "calls": 15947,
      "bank": 2225,
      "rays": 1028,
      "exactMaskChecks": 50178,
      "checksum": "4838241def085e13b4c4ed29e0651e72",
      "survivors": []
    }
  ],
  "totals": {
    "total": 82650,
    "admissible": 74096,
    "high": 72,
    "direct": 67424,
    "recursive": 6600,
    "survive": 0,
    "classes": 74024,
    "c0": 3684,
    "checks": 13337309,
    "calls": 20610,
    "uniqueMasks": 62720,
    "exactMaskChecks": 62720
  }
}
```

## Reproduce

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


console.log(JSON.stringify([run(P,E,N,2,3,3),run(P,E,N,2,4,8)],null,2));
```

Next: [2,9,10] onward. Do not replay first indices 0 and 1 or [2,3]..[2,8]. Mother bound 1<=K6<=2 unchanged; independent review and Activity association pending.
