// Exact management-metadata check only; no scientific BRC-state operation.
function check(){
const pc=x=>{let s=0;while(x){x&=x-1;s++}return s};
const C=(n,r)=>{if(r<0||r>n)return 0n;let a=1n;for(let i=1;i<=r;i++)a=a*BigInt(n-i+1)/BigInt(i);return a};
const cmp=(x,y)=>pc(x)-pc(y)||x-y, id=a=>a.join(","), canon=a=>a.slice().sort(cmp);
const conv=(a,b,k)=>{const c=Array(k+1).fill(0n);for(let i=0;i<=k;i++)for(let j=0;j+i<=k;j++)c[i+j]+=a[i]*b[j];return c};
function G(n,w,t,k){
 let a=Array.from({length:t+1},()=>Array(k+1).fill(0n));a[0][0]=1n;
 for(let i=0;i<=Math.min(w,n);i++){
  const c=Number(C(n,i)),b=Array.from({length:t+1},()=>Array(k+1).fill(0n));
  for(let j=0;j<=t;j++)for(let s=0;s<=k;s++)if(a[j][s])
   for(let q=0;q+j<=t&&s+q*i<=k;q++)b[j+q][s+q*i]+=a[j][s]*C(c+q-1,q);
  a=b;
 }return a;
}
function formulas(t,n,m,k){
 const l=Math.max(0,k-t*m),h=Math.min(k,t*n),H=[];
 let A=0n;
 for(let i=Math.max(0,l-(t-1)*n);i<=Math.min(n,h);i++)A+=C(n,i);
 const gs=Array.from({length:Math.min(n,h)+1},(_,w)=>G(n,w,t,h));
 for(let j=1;j<=t;j++){let hj=0n;
  for(let w=0;w<gs.length;w++)for(let s=0;s<=h;s++)if(s+(t-j)*w<=h&&s+(t-j)*n>=l)
   hj+=gs[w][j][s]-(w?gs[w-1][j][s]:0n);
  H.push(hj);
 }return {A,H,gate:A+H.reduce((a,b)=>a+b,0n)+H[t-1]};
}
function fiber(t,n,m,k,p){
 const d=k-p.reduce((a,b)=>a+pc(b),0),groups=new Map();let mult=1n,remain=t;
 for(const x of p)groups.set(x,(groups.get(x)||0)+1);
 let a=Array(d+1).fill(0n);a[0]=1n;
 for(const r of groups.values()){a=conv(a,G(m,m,r,d)[r],d);mult*=C(remain,r);remain-=r}
 return {labeled:mult*C(t*m,d),orbit:a[d]};
}
const fee=(b,i)=>1+(b+1)*(i+2)+((b^i)%5);
function minCost(t,n,m,k,p){
 const non=p.filter(x=>x!==0),b=non.length,d=k-p.reduce((a,x)=>a+pc(x),0),N=1<<b,dp=Array(N).fill(null);dp[0]={c:0,a:[]};
 for(let j=0;j<t;j++){const nx=dp.slice();for(let s=0;s<N;s++)if(dp[s])for(let i=0;i<b;i++)if(!(s>>i&1)){
 let cost=0;for(let q=0;q<n;q++)if(non[i]>>q&1)cost+=fee(j,q);const u=s|(1<<i),c=dp[s].c+cost;
 if(!nx[u]||c<nx[u].c)nx[u]={c,a:[...dp[s].a,[i,j]]}}
 for(let s=0;s<N;s++)dp[s]=nx[s]}
 const masks=Array(t).fill(0);for(const [i,j] of dp[N-1].a)masks[j]=non[i];
 const om=[];for(let j=0;j<t;j++)for(let i=n;i<n+m;i++)om.push([fee(j,i),j,i]);om.sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]);
 let c=dp[N-1].c;for(const [f,j,i] of om.slice(0,d)){masks[j]|=1<<i;c+=f}
 return {c,masks};
}
function traverse(t,n,m,k){
 const l=Math.max(0,k-t*m),h=Math.min(k,t*n),lo=Math.max(0,l-(t-1)*n),hi=Math.min(n,h),buckets=Array.from({length:n+1},()=>[]);
 for(let p=0;p<1<<n;p++)if(lo<=pc(p)&&pc(p)<=hi)buckets[pc(p)].push(p);
 const pref=Array.from({length:t},()=>new Set());let seeks=0;
 function rec(a,s,w,last){
  const r=t-a.length;if(!r)return;
  const min=Math.max(w,l-s-(r-1)*n,0),max=Math.min(n,Math.floor((h-s)/r));
  for(let u=min;u<=max;u++){seeks++;for(const p of buckets[u]){
   if(a.length&&u===w&&p<last)continue;
   const b=[...a,p];pref[a.length].add(id(b));rec(b,s+u,u,p);
  }}
 }rec([],0,0,0);return {pref,seeks};
}
let domains=0,allocations=0,fullOrbits=0,fibers=0,checks=0,prefixes=0,witnesses=0,bucketSeeks=0;
const eq=(a,b,msg)=>{checks++;if(a!==b)throw Error(msg+": "+a+" != "+b)};
for(let t=1;t<=4;t++)for(let n=0;n<=3;n++)for(let m=0;m<=3;m++)for(let k=0;k<=Math.min(4,t*(n+m));k++){
 domains++;const w=n+m,am=(1<<n)-1,mask=Array(t).fill(0),tally=new Map(),full=new Set();
 function visit(start,need,cost){
 if(!need){allocations++;const p=canon(mask.map(x=>x&am)),key=id(p),fo=id(canon(mask));let z=tally.get(key);
 if(!z){z={p,labeled:0n,orbits:new Set(),min:Infinity};tally.set(key,z)}
 z.labeled++;z.orbits.add(fo);z.min=Math.min(z.min,cost);full.add(fo);return}
 for(let i=start;i<=t*w-need;i++){const b=Math.floor(i/w),j=i%w;mask[b]|=1<<j;visit(i+1,need-1,cost+fee(b,j));mask[b]^=1<<j}
 }
 visit(0,k,0);fullOrbits+=full.size;
 const pref=Array.from({length:t},()=>new Set()),profiles=new Set();let sl=0n,so=0n;
 for(const z of tally.values()){fibers++;const f=fiber(t,n,m,k,z.p);eq(f.labeled,z.labeled,"labeled fiber");eq(f.orbit,BigInt(z.orbits.size),"orbit fiber");const opt=minCost(t,n,m,k,z.p);eq(opt.c,z.min,"asymmetric fee min");
 eq(opt.masks.reduce((a,b)=>a+pc(b),0),k,"witness cardinality");eq(id(canon(opt.masks.map(x=>x&am))),id(z.p),"witness projection");eq(z.orbits.has(id(canon(opt.masks))),true,"witness full orbit");let wc=0;for(let j=0;j<t;j++)for(let q=0;q<w;q++)if(opt.masks[j]>>q&1)wc+=fee(j,q);eq(wc,opt.c,"witness paid cost");witnesses++;
 sl+=f.labeled;so+=f.orbit;
 for(let j=1;j<=t;j++){pref[j-1].add(id(z.p.slice(0,j)));profiles.add(z.p[j-1])}}
 const f=formulas(t,n,m,k),v=traverse(t,n,m,k);eq(f.A,BigInt(profiles.size),"profiles");let local=0;
 for(let j=0;j<t;j++){prefixes+=pref[j].size;local+=pref[j].size;eq(f.H[j],BigInt(pref[j].size),"prefix count");eq(v.pref[j].size,pref[j].size,"generated size");for(const p of pref[j])eq(v.pref[j].has(p),true,"generated prefix")}
 eq(v.seeks<=local,true,"seek bound");bucketSeeks+=v.seeks;
 eq(sl,C(t*w,k),"full labeled");eq(so,BigInt(full.size),"full orbits");eq(f.gate,BigInt(profiles.size+pref.reduce((a,s)=>a+s.size,0)+tally.size),"stage gate");
 }
 const table=[];for(let n=4;n<=10;n++){const f=formulas(2,n,12-n,4),A=Number(f.A),B=Number(f.H[0]),H=Number(f.H[1]);table.push({n,A,B,H,old:2*A+2*H,new:Number(f.gate)})}
 const saturation=[];for(const t of [4,8,16,32]){const f=formulas(t,4,8,4);saturation.push({t,H:Number(f.H[t-1]),prefixGate:Number(f.gate),labeled:String(C(12*t,4))})}
 return {domains,allocations,fullOrbits,fibers,checks,prefixes,witnesses,bucketSeeks,table,saturation};
}
// Execute check() in an isolated JS runtime; returns JSON-compatible counts.
