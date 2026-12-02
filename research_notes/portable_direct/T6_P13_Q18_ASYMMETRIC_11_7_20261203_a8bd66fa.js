/* Exact auxiliary integer calculation. Q18(5,13) frozen local model; author check, not independent review. */
function solve(QA=5,QB=13,limitMs=90000){
const t0=Date.now(),BA=2331-169*QA,BB=2331-169*QB,w=Array.from({length:12},(_,i)=>13*(i+1)-1),M=[13,169,2197,28561,371293];
const assert=(x,s)=>{if(!x)throw Error(s)};
function inv(a,m){let x=0,y=1,b=m;while(a){let k=Math.floor(b/a);[a,b]=[b%a,a];[x,y]=[y,x-k*y]}assert(b===1,"unit");return (x%m+m)%m}
function power(a,j,m){let z=1;while(j--)z=z*a%m;return z}
const R=w.map((_,i)=>M.map((m,j)=>power(inv(i+1,13*m),j+2,13*m)));
function roster(Q,B){
 const atoms=[];for(let q=1;q<=Q;q++)for(let i=0;i<12;i++){const v=M.map((m,j)=>{const x=(power(inv(13*q+i+1,13*m),j+2,13*m)-R[i][j]+13*m)%(13*m);assert(x%13===0,"integral D");return x/13});atoms.push({q,i,v})}
 const dp=Array.from({length:Q+1},()=>new Float64Array(B+1));dp[0][0]=1;for(const a of atoms)for(let q=a.q;q<=Q;q++)for(let b=w[a.i];b<=B;b++)dp[q][b]+=dp[q-a.q][b-w[a.i]];
 const N=dp[Q].reduce((a,b)=>a+b,0),lanes=M.map(m=>m<65536?new Uint16Array(N):new Uint32Array(N)),ca=new Uint32Array(N),cb=new Uint32Array(N),masks=new Uint16Array(N),sizes=new Uint32Array(4096),hist=new Float64Array(B+1),track=[],v=[0,0,0,0,0];let n=0;
 function gen(start,q,b,mask,c0,c1){if(!q){for(let j=0;j<5;j++)lanes[j][n]=v[j];masks[n]=mask;ca[n]=c0;cb[n]=c1;sizes[mask]++;hist[B-b]++;n++;return}
 for(let k=start;k<atoms.length;k++){const a=atoms[k];if(a.q>q)break;if(w[a.i]>b)continue;for(let j=0;j<5;j++){v[j]+=a.v[j];if(v[j]>=M[j])v[j]-=M[j]}gen(k,q-a.q,b-w[a.i],mask|(1<<a.i),c0+(a.i<6?2**(4*a.i):0),c1+(a.i>=6?2**(4*(a.i-6)):0));for(let j=0;j<5;j++){v[j]-=a.v[j];if(v[j]<0)v[j]+=M[j]}}}
 gen(0,Q,B,0,0,0);assert(n===N&&hist.every((x,i)=>x===dp[Q][i]),"roster histogram");
 const offsets=new Uint32Array(4097);for(let i=0;i<4096;i++)offsets[i+1]=offsets[i]+sizes[i];const at=offsets.slice(),ids=new Uint32Array(N);for(let k=0;k<N;k++)ids[at[masks[k]]++]=k;
 return {N,lanes,ca,cb,masks,sizes,offsets,ids};
}
const A=roster(QA,BA),B=roster(QB,BB);
const [a0,a1,a2,a3,a4]=A.lanes,[b0,b1,b2,b3,b4]=B.lanes;
const hsize=2**Math.ceil(Math.log2(A.N*2+1)),lo=new Uint32Array(A.N),hi=new Uint32Array(A.N),ht=new Uint32Array(hsize),filter=new Uint32Array(1<<20);
const hashKey=(x,y)=>{let h=(Math.imul(x^(x>>>16),0x85ebca6b)^Math.imul(y,0xc2b2ae35))>>>0;return (h^(h>>>16))&(hsize-1)};
const fast=(x,y)=>(Math.imul(x,0x9e3779b1)+y)&((1<<25)-1);
let dup=0;
for(let k=0;k<A.N;k++){let x=a2[k]*M[4]+a4[k],y=a3[k]*M[0]*M[1]+a1[k]*M[0]+a0[k];lo[k]=x;hi[k]=y;let h=hashKey(x,y);while(ht[h]){let i=ht[h]-1;if(lo[i]===x&&hi[i]===y)dup++;h=(h+1)&(hsize-1)}ht[h]=k+1;let f=fast(a3[k],a4[k]);filter[f>>>5]|=1<<(f&31)}
const cost=new Uint16Array(4096);for(let m=1;m<4096;m++){let b=m&-m,i=31-Math.clz32(b);cost[m]=cost[m^b]+w[i]}
const bm=[];for(let i=0;i<4096;i++)if(B.sizes[i])bm.push(i);
const base=[0,7,8,9,10,11].map(k=>w.map((_,i)=>power(i+1,k,13)));
const half=o=>{const out=[];for(let a=0;a<13;a++)for(let b=0;b<13;b++)for(let c=0;c<13;c++)out.push(w.map((_,i)=>(a*base[o][i]+b*base[o+1][i]+c*base[o+2][i])%13));return out};
const L=half(0),H=half(3),d=Array(12),z=Array(12),tail=Array(13);
const stats={polynomials:0,withinCombinedCost:0,lifts:0,zeroLifts:0,maskProbes:0,profileProbes:0,filterHits:0,exactHits:0,budgetHits:0,examples:[],complete:true,bySupport:{}};
let hsup=0;
function join(P,N,nm){
 stats.lifts++;if(hsup===0)stats.zeroLifts++;const slack=Math.min(BA-P,BB-N);
 const K=M.map((m,j)=>{let x=z.reduce((s,a,i)=>s+a*R[i][j],0)%(13*m);if(x<0)x+=13*m;assert(x%13===0,"K integral");return (m-x/13)%m});
 const [k0,k1,k2,k3,k4]=K;const row=stats.bySupport[hsup]??={lifts:0,probes:0,exactHits:0,budgetHits:0};row.lifts++;
 for(const mask of bm){stats.maskProbes++;if(cost[mask&~nm]>slack)continue;const end=B.offsets[mask+1];stats.profileProbes+=end-B.offsets[mask];row.probes+=end-B.offsets[mask];
 for(let ii=B.offsets[mask];ii<end;ii++){const ib=B.ids[ii];let s3=b3[ib]+k3;if(s3>=M[3])s3-=M[3];let s4=b4[ib]+k4;if(s4>=M[4])s4-=M[4];const f=fast(s3,s4);if(!(filter[f>>>5]&(1<<(f&31))))continue;stats.filterHits++;
 let s0=b0[ib]+k0;if(s0>=M[0])s0-=M[0];let s1=b1[ib]+k1;if(s1>=M[1])s1-=M[1];let s2=b2[ib]+k2;if(s2>=M[2])s2-=M[2];let x=s2*M[4]+s4,y=s3*M[0]*M[1]+s1*M[0]+s0;let h=hashKey(x,y);
 while(ht[h]){let ia=ht[h]-1;if(lo[ia]===x&&hi[ia]===y){stats.exactHits++;row.exactHits++;let common=0,countsA=[],countsB=[],c=[];for(let i=0;i<12;i++){let shift=(i%6)*4,la=((i<6?A.ca[ia]:A.cb[ia])>>>shift)&15,lb=((i<6?B.ca[ib]:B.cb[ib])>>>shift)&15;let v=Math.max(0,la-Math.max(z[i],0),lb-Math.max(-z[i],0));common+=w[i]*v;countsA.push(la);countsB.push(lb);c.push(v)}if(common<=slack){stats.budgetHits++;row.budgetHits++;if(stats.examples.length<30)stats.examples.push({d:z.slice(),ia,ib,countsA,countsB,c,common,slack})}}h=(h+1)&(hsize-1)}
 }}
}
function dfs(i,P,N,nm){if(P>BA||N>BB||P+N+tail[i]>BA+BB)return;if(i===12){join(P,N,nm);return}const a=d[i],low=Math.ceil((-Math.floor((BB-N)/w[i])-a)/13),high=Math.floor((Math.floor((BA-P)/w[i])-a)/13);for(let k=low;k<=high;k++){const b=a+13*k;z[i]=b;dfs(i+1,P+Math.max(b,0)*w[i],N+Math.max(-b,0)*w[i],nm|(b<0?1<<i:0))}}
outer:for(const l of L)for(const r of H){if((stats.polynomials&4095)===0&&Date.now()-t0>limitMs){stats.complete=false;break outer}stats.polynomials++;let total=0;hsup=0;for(let i=0;i<12;i++){let a=l[i]+r[i];if(a>=13)a-=13;d[i]=a;if(a)hsup++;total+=Math.min(a,13-a)*w[i]}if(total>BA+BB)continue;stats.withinCombinedCost++;tail[12]=0;for(let i=11;i>=0;i--)tail[i]=tail[i+1]+Math.min(d[i],13-d[i])*w[i];dfs(0,0,0,0)}
return {QA,QB,BA,BB,profilesA:A.N,profilesB:B.N,duplicateKeysA:dup,supportMasksB:bm.length,stats,elapsedMs:Date.now()-t0}
}

// Execute solve(11,7,110000); actual output:
// {"QA":11,"QB":7,"BA":472,"BB":1148,"profilesA":2127910,"profilesB":153960,"duplicateKeysA":0,"supportMasksB":3301,"stats":{"polynomials":4826809,"withinCombinedCost":18371,"lifts":10217,"zeroLifts":100,"maskProbes":33726317,"profileProbes":200161438,"filterHits":12292790,"exactHits":0,"budgetHits":0,"examples":[],"complete":true,"bySupport":{"0":{"lifts":100,"probes":3096391,"exactHits":0,"budgetHits":0},"7":{"lifts":3070,"probes":51506413,"exactHits":0,"budgetHits":0},"8":{"lifts":2303,"probes":38186360,"exactHits":0,"budgetHits":0},"9":{"lifts":2854,"probes":57102203,"exactHits":0,"budgetHits":0},"10":{"lifts":1407,"probes":33166238,"exactHits":0,"budgetHits":0},"11":{"lifts":457,"probes":15268088,"exactHits":0,"budgetHits":0},"12":{"lifts":26,"probes":1835745,"exactHits":0,"budgetHits":0}}},"elapsedMs":83430}
