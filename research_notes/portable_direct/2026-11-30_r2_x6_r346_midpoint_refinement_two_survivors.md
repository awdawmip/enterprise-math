# X6 R346 — exact midpoint refinement of the two R345 survivors

Author-checked auxiliary observer computation, NOT_REVIEWED. Same unclaimed informed TASK_RESEARCH and frozen X6 carrier as R345 1dad75b957aa77d9e96358cf441815758bf8159f:research_notes/portable_direct/2026-11-30_r2_x6_r345_first4_prefix5_to7_survivors.md. Native owner projection not evaluated; no shared state mutation. Reuse the refinement lemma and arrangement enumeration of R236 at 3a842ca01e1b3fdc71edbd124ea7b591dbe0db32:research_notes/portable_direct/2026-11-26_r2_x6_r236_midpoint_refinement_arbitrary_factor.md (blob 37785b23ec46f9549e15e33cf610351ccc8f4257), now evaluating general quadratic roots directly rather than multiplying two linear masks.

For each component with independent positive endpoint rays p,q insert m=p+q, retaining four directed germs p->m,m->p,m->q,q->m; scaling by positive gcd does not change any eventual sign. Every refined germ lies within the original component; first and last recover the old two directed germs exactly for every linear query and every quadratic via the first nonzero Taylor coefficient. The exact quadratic mask uses Q(p), Q(p+q)-Q(p)-Q(q), Q(q) in order (when the first is zero), so no numerical threshold is involved. Count the same 47 support labels over all 196 germ identities. Every actual pure-linear suffix must satisfy the inherited necessary recursion on this refined carrier; the saturation rule and depth 5 unchanged. The R236 bank enumerates the sign cells and faces by exact cross-product flags; support normals also explicitly included. A false result is an exclusion; a true one is not a tree witness. Both coarse projections independently matched R345 masks. Every refined bank mask and union passed exact old-count crosscheck. This is not a native dynamics calculation.

Actual output:
```json
{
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
        5,
        10,
        19,
        21
      ],
      "q": [
        "0",
        "407",
        "317",
        "22385",
        "-23260",
        "-374"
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
        5,
        10,
        21,
        32
      ],
      "q": [
        "0",
        "5698",
        "15481",
        "1130572",
        "-1142822",
        "-16279"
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
```

Reproduce with R345 frozen P,E,N and survivor array; exact JS implementation:
```js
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
```

Next: Both R345 survivors excluded; prefixes [4,5]–[4,7] now closed. Resume untouched [4,8] onward. Mother bound 1<=K6<=2 unchanged. Activity association and independent review pending.
