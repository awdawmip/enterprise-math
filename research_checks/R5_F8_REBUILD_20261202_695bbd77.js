function rebuild(){
const W=[336,184,18,169,64,84,299,126,52,16,-420,-483,-144,-221,-80],K=[-432,0,0,0,0,-108,0,0,0,0,540,0,0,0,0],U=[3,8,9,10,15,17,25,27],INF=1e9;
function ok(c,m){if(!c)throw Error(m)}
const pools={3:new Set(),12:new Set(),15:new Set()};
for(let mask=1;mask<32768;mask++){let n=0,k=0;for(let i=0;i<15;i++)if(mask>>i&1){n+=W[i];k+=K[i]}if(n>=3&&k%36===0&&pools[k/36])pools[k/36].add(n)}
ok([3,12,15].map(q=>pools[q].size).join()==="538,298,229","pools");
const freq=new Map();for(let q of [3,12,15])for(let n of pools[q]){let v=n*(60/q);freq.set(v,(freq.get(v)||0)+1)}
const x=[0];for(let v of [...freq.keys()].sort((a,b)=>a-b))x.push(x.at(-1)+freq.get(v));
const cuts=x.flatMap((v,i)=>x[i+1]-v===3?[i]:[]);
ok(x.length===954&&x.at(-1)===1065&&cuts.length===28,"frozen events");
function close(mask){let active=new Set(U.flatMap((u,i)=>mask>>i&1?[cuts[u]]:[])),shift=0;return x.map((v,j)=>{let z=v-shift;if(active.has(j))shift++;return z})}
function kernel(z){let pred=z.map(()=>[]),init=z.map(()=>INF),suf=init.slice();for(let j=0;j<z.length;j++){if(z[j]-z[0]<=2){init[j]=0;for(let t=0;t<j;t++)init[j]+=z[j]-z[t]}
for(let i=j-1;i>=0&&z[j]-z[i]<=7;i--){let c=0,valid=true;for(let t=i+1;t<j;t++){let d=Math.min(z[t]-z[i],z[j]-z[t]);if(d>2){valid=false;break}c+=d}if(valid)pred[j].push([i,c,0])}
if(z.at(-1)-z[j]<=2){suf[j]=0;for(let t=j+1;t<z.length;t++)suf[j]+=z[t]-z[j]}}
return {pred,init,suf}}
const base=kernel(x),full=kernel(close(255)),same=(a,b)=>a.join()===b.join();
ok(same(base.init,full.init)&&same(base.suf,full.suf),"boundaries");
const req=new Map();for(let b=0;b<8;b++){let one=kernel(close(1<<b)),n=0;ok(same(base.init,one.init)&&same(base.suf,one.suf),"one boundaries");for(let j=0;j<x.length;j++)for(let [i,c] of one.pred[j]){let old=base.pred[j].find(e=>e[0]===i);if(old){ok(old[1]===c,"cost")}else{let key=i+":"+j;ok(!req.has(key)&&full.pred[j].some(e=>e[0]===i&&e[1]===c),"arc");req.set(key,1<<b);n++}}ok(n===2,"two switch arcs")}
ok(base.pred.flat().length===4383&&full.pred.flat().length===4399&&req.size===16,"arc count");
for(let j=0;j<x.length;j++)for(let e of full.pred[j]){e[2]=req.get(e[0]+":"+j)||0;ok(e[2]||base.pred[j].some(a=>a[0]===e[0]&&a[1]===e[1]),"full arc")}
let d=full.init.slice(),pol=d.map(v=>v<INF?new Map([[0,1n]]):new Map()),counts=[],per={},additions=0;
for(let k=1;k<=314;k++){if(k>1){let nd=d.map(()=>INF),np=d.map(()=>new Map());for(let j=0;j<x.length;j++)for(let [i,c] of full.pred[j])if(d[i]<INF)nd[j]=Math.min(nd[j],d[i]+c);
for(let j=0;j<x.length;j++)if(nd[j]<INF)for(let [i,c,r] of full.pred[j])if(d[i]+c===nd[j])for(let [m,v] of pol[i]){let a=m|r;np[j].set(a,(np[j].get(a)||0n)+v);additions++}d=nd;pol=np}
if(k<214)continue;let best=INF,a=new Map();for(let j=0;j<x.length;j++)if(full.suf[j]<INF&&d[j]<INF){let c=d[j]+full.suf[j];if(c<best){best=c;a=new Map()}if(c===best)for(let [m,n] of pol[j])a.set(m,(a.get(m)||0n)+n)}
let y=Array.from({length:256},(_,i)=>a.get(i)||0n),support=0;for(let m of a.keys())support|=m;
for(let b=0;b<8;b++)for(let h=0;h<256;h++)if(h>>b&1)y[h]+=y[h^(1<<b)];
const supp=U.filter((_,i)=>support>>i&1);ok(supp.join()===(k<=221?"3,8,9,10,27":k===222?"27":k<=291?"25,27":k===292?"":"15,17"),"support "+k);
per[k]={cost:best,support:supp,cohort_positive_count:a.size,exact_cohorts:Object.fromEntries([...a].map(([m,n])=>[m,n.toString()])),N_none:y[0].toString(),N_all:y[255].toString()};
counts.push([k,...y]);}
return {counts,per,additions}
}
function sha256(s){
const K=[],H=[];for(let n=2;K.length<64;n++){let p=true;for(let d=2;d*d<=n;d++)if(n%d===0){p=false;break}if(!p)continue;if(H.length<8)H.push((Math.sqrt(n)*4294967296)|0);K.push((Math.cbrt(n)*4294967296)|0)}
const b=Array.from(s,c=>c.charCodeAt(0));if(b.some(v=>v>127))throw Error("ASCII only");let bits=b.length*8;b.push(128);while(b.length%64!==56)b.push(0);for(let j=7;j>=0;j--)b.push(Math.floor(bits/256**j)&255);
const ro=(x,n)=>(x>>>n)|(x<<(32-n)),w=new Int32Array(64);
for(let i=0;i<b.length;i+=64){for(let j=0;j<16;j++)w[j]=(b[i+4*j]<<24)|(b[i+4*j+1]<<16)|(b[i+4*j+2]<<8)|b[i+4*j+3];for(let j=16;j<64;j++){let x=w[j-15],y=w[j-2];w[j]=(w[j-16]+(ro(x,7)^ro(x,18)^(x>>>3))+w[j-7]+(ro(y,17)^ro(y,19)^(y>>>10)))|0}
let [a,c,d,e,f,g,h,k]=H;for(let j=0;j<64;j++){let t1=(k+(ro(f,6)^ro(f,11)^ro(f,25))+((f&g)^(~f&h))+K[j]+w[j])|0,t2=((ro(a,2)^ro(a,13)^ro(a,22))+((a&c)^(a&d)^(c&d)))|0;[a,c,d,e,f,g,h,k]=[(t1+t2)|0,a,c,d,(e+t1)|0,f,g,h]}for(let j=0;j<8;j++)H[j]=(H[j]+[a,c,d,e,f,g,h,k][j])|0}
return H.map(v=>(v>>>0).toString(16).padStart(8,"0")).join("")
}
function canonical(x){if(typeof x==="bigint")return x.toString();if(Array.isArray(x))return "["+x.map(canonical).join(",")+"]";if(x!==null&&typeof x==="object")return "{"+Object.keys(x).sort().map(k=>JSON.stringify(k)+":"+canonical(x[k])).join(",")+"}";return JSON.stringify(x)}
const TAU=58182461585441404127941754879n;
function windows(xs,rev=false){let masks=new Set();for(let x of new Set(xs)){let s=0n;for(let j=0;j<xs.length;j++)if(rev?xs[j]<=x&&xs[j]>=x-TAU:xs[j]>=x&&xs[j]<=x+TAU)s|=1n<<BigInt(j);masks.add(s)}let a=[...masks];return a.filter(s=>!a.some(t=>s!==t&&(s&t)===s)).sort((a,b)=>a<b?-1:a>b?1:0)}
function verify(){
const t=Date.now(),z=rebuild();const perHash=sha256(canonical(z.per)),centerHash=sha256(canonical(z.counts));
if(sha256("abc")!=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")throw Error("sha");
if(perHash!=="9cc63ca013a1652219245c42c554cd2bb23b87ee19b54a8cf9b1477b6dd2bd49"||centerHash!=="98597812f7c6616acc3294bdc55273ad13f2604f43dabb057aaab9fb41e8cdf8")throw Error("pinned digest "+perHash+" "+centerHash);
const supports=z.counts.map(([k,...xs])=>[k,...windows(xs)]);for(let [k,...xs] of z.counts)if(canonical(windows(xs,true))!==canonical(supports[k-214].slice(1)))throw Error("endpoint "+k);
const supportHash=sha256(canonical(supports));if(supportHash!=="129035e1b332bf61556bf5007010ba1fa41a63588df5be77b23a402a398f5c2e")throw Error("support "+supportHash);
const H17=[18,24,82,34,17,0,1,2,3,144,208,255,50,66,4,5,6];
const expected=[[214,256,1568,1616,2048,12431,16384,32768,65536],[215,2,32,256,1536,2048,12509,16384,32768,65536],[216,2,32,80,256,2048,13965,16384,32768,65536],[223,512,3072,8196,119291],[296,8,1559,6144,123360]];
for(let [k,...m] of expected)if(canonical(windows(H17.map(h=>z.counts[k-214][h+1])))!==canonical(m))throw Error("H17 "+k);
const keep=[];for(let [k,...m] of supports)if(!keep.some(j=>supports[j-214].slice(1).every(s=>m.some(t=>(s&t)===s))))keep.push(k);
if(keep.join()!=="214,215,216,217,223,295,296")throw Error("keepers");
return {counts:z.counts,supports,keep,metrics:{perHash,centerHash,supportHash,cohortAdditions:z.additions,elapsed_ms:Date.now()-t}}
}

// Executable entry point: console.log(verify().metrics);
