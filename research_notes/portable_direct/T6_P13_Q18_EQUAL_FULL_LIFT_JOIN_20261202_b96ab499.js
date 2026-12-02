/* Exact auxiliary arithmetic; frozen p13 Q18(9,9) model. ChatGPT portable author b96ab499; not formal review. */
function solve(){
 const t0=Date.now(),p=13,Q=9,B=810,w=Array.from({length:12},(_,i)=>13*(i+1)-1),M=[13,169,2197,28561,371293];
 const check=(b,s)=>{if(!b)throw Error(s)};
 function inv(a,m){let x=0,y=1,b=m;while(a){let k=Math.floor(b/a);[a,b]=[b%a,a];[x,y]=[y,x-k*y]}check(b===1,"unit");return (x%m+m)%m}
 function power(a,j,m){let z=1;while(j--)z=z*a%m;return z}
 const R=w.map((_,i)=>M.map((m,j)=>power(inv(i+1,13*m),j+2,13*m)));
 const atoms=[];for(let q=1;q<=Q;q++)for(let i=0;i<12;i++){const v=M.map((m,j)=>{const x=(power(inv(13*q+i+1,13*m),j+2,13*m)-R[i][j]+13*m)%(13*m);check(x%13===0,"D integral");return x/13});atoms.push({q,i,v})}
 const dp=Array(Q+1).fill(0);dp[0]=1;for(const a of atoms)for(let j=a.q;j<=Q;j++)dp[j]+=dp[j-a.q];const N=dp[Q];check(N===1669720,"profile count");
 const lanes=M.map(m=>m<65536?new Uint16Array(N):new Uint32Array(N)),masks=new Uint16Array(N),countsA=new Uint32Array(N),countsB=new Uint32Array(N),sizes=new Uint32Array(4096);
 let n=0;const v=[0,0,0,0,0],track=[];
 function gen(start,q,mask,c0,c1,emit){if(!q){emit(mask,c0,c1,track,v);return}for(let k=start;k<atoms.length;k++){const a=atoms[k];if(a.q>q)break;for(let j=0;j<5;j++){v[j]+=a.v[j];if(v[j]>=M[j])v[j]-=M[j]}track.push(k);gen(k,q-a.q,mask|(1<<a.i),c0+(a.i<6?2**(4*a.i):0),c1+(a.i>=6?2**(4*(a.i-6)):0),emit);track.pop();for(let j=0;j<5;j++){v[j]-=a.v[j];if(v[j]<0)v[j]+=M[j]}}}
 gen(0,Q,0,0,0,(mask,c0,c1,tr,s)=>{for(let j=0;j<5;j++)lanes[j][n]=s[j];masks[n]=mask;countsA[n]=c0;countsB[n]=c1;sizes[mask]++;n++});check(n===N,"generation coverage");
 const offsets=new Uint32Array(4097);for(let i=0;i<4096;i++)offsets[i+1]=offsets[i]+sizes[i];const at=offsets.slice(),ids=new Uint32Array(N);
 for(let k=0;k<N;k++)ids[at[masks[k]]++]=k;
 const sorted=lanes.map(x=>{const a=new x.constructor(N);for(let k=0;k<N;k++)a[k]=x[ids[k]];return a});
 const [a0,a1,a2,a3,a4]=sorted;
 const lo=new Uint32Array(N),hi=new Uint32Array(N),hash=new Uint32Array(1<<22),filter=new Uint32Array(1<<20);
 const hashKey=(x,y)=>{let h=(Math.imul(x^(x>>>16),0x85ebca6b)^Math.imul(y,0xc2b2ae35))>>>0;return (h^(h>>>16))&((1<<22)-1)};
 const fast=(x,y)=>(Math.imul(x,0x9e3779b1)+y)&((1<<25)-1);
 let dup=0,filterBits=0;
 for(let k=0;k<N;k++){
   const x=a2[k]*M[4]+a4[k],y=a3[k]*M[0]*M[1]+a1[k]*M[0]+a0[k];lo[k]=x;hi[k]=y;
   let h=hashKey(x,y);while(hash[h]){const i=hash[h]-1;if(lo[i]===x&&hi[i]===y){dup++;break}h=(h+1)&((1<<22)-1)}if(!hash[h])hash[h]=k+1;
   const f=fast(a3[k],a4[k]),bit=1<<(f&31);if(!(filter[f>>>5]&bit))filterBits++;filter[f>>>5]|=bit;
 }
 check(dup===0,"D not injective");
 const cost=new Uint16Array(4096);for(let m=1;m<4096;m++){let b=m&-m,i=31-Math.clz32(b);cost[m]=cost[m^b]+w[i]}
 const base=[0,7,8,9,10,11].map(k=>w.map((_,i)=>power(i+1,k,13)));
 const half=o=>{const out=[];for(let a=0;a<13;a++)for(let b=0;b<13;b++)for(let c=0;c<13;c++)out.push(w.map((_,i)=>(a*base[o][i]+b*base[o+1][i]+c*base[o+2][i])%13));return out};
 const L=half(0),H=half(3),d=Array(12),z=Array(12),tail=Array(13);
 const stats={polynomials:0,canonicalNonzeroWithinCombinedCost:0,wordsWithLifts:0,nonzeroResidueLifts:0,zeroResidueNonzeroLifts:0,profileProbes:0,filterHits:0,exactHits:0,budgetHits:0,overBudgetHits:0,bySupport:{},examples:[]};
 const activeMasks=[];for(let m=1;m<4096;m++)if(sizes[m])activeMasks.push(m);
 let hsup=0,haveWord=0;
 function join(P,N,pm,nm,zero){
    if(zero){const first=z.find(x=>x!==0);if(!first||first<0)return;stats.zeroResidueNonzeroLifts++}else stats.nonzeroResidueLifts++;
    haveWord++;
    const slack=B-Math.max(P,N);let ca=0,cb=0;
    for(const m of activeMasks){if(cost[m&~pm]<=slack)ca+=sizes[m];if(cost[m&~nm]<=slack)cb+=sizes[m]}
    const orient=ca<=cb?1:-1,signMask=orient===1?pm:nm,dd=z.map(x=>orient*x);
    const K=M.map((m,j)=>{let x=dd.reduce((s,a,i)=>s+a*R[i][j],0)%(13*m);if(x<0)x+=13*m;check(x%13===0,"K integral");return x/13});
    const [k0,k1,k2,k3,k4]=K;
    const row=stats.bySupport[hsup]??={lifts:0,probes:0,filterHits:0,exactHits:0,budgetHits:0};row.lifts++;
    for(const m of activeMasks){
       if(cost[m&~signMask]>slack)continue;
       const end=offsets[m+1];stats.profileProbes+=end-offsets[m];row.probes+=end-offsets[m];
       for(let k=offsets[m];k<end;k++){
          let s3=a3[k]+k3;if(s3>=M[3])s3-=M[3];
          let s4=a4[k]+k4;if(s4>=M[4])s4-=M[4];
          const f=fast(s3,s4);if(!(filter[f>>>5]&(1<<(f&31))))continue;
          stats.filterHits++;row.filterHits++;
          let s0=a0[k]+k0;if(s0>=M[0])s0-=M[0];
          let s1=a1[k]+k1;if(s1>=M[1])s1-=M[1];
          let s2=a2[k]+k2;if(s2>=M[2])s2-=M[2];
          const x=s2*M[4]+s4,y=s3*M[0]*M[1]+s1*M[0]+s0;
          let hh=hashKey(x,y),b;while(hash[hh]){const u=hash[hh]-1;if(lo[u]===x&&hi[u]===y){b=u;break}hh=(hh+1)&((1<<22)-1)}
          if(b===undefined)continue;stats.exactHits++;row.exactHits++;
          const ia=ids[k],ib=ids[b];let common=0;const c=[];
          for(let i=0;i<12;i++){const shift=(i%6)*4,la=((i<6?countsA[ia]:countsB[ia])>>>shift)&15,lb=((i<6?countsA[ib]:countsB[ib])>>>shift)&15;const v=Math.max(0,la-Math.max(dd[i],0),lb-Math.max(-dd[i],0));c.push(v);common+=w[i]*v}
          if(common<=slack){stats.budgetHits++;row.budgetHits++;if(stats.examples.length<100)stats.examples.push({d:dd,ia,ib,common,c,slack})}else stats.overBudgetHits++;
       }
    }
 }
 function dfs(i,P,N,pm,nm,zero){
    if(P>B||N>B||P+N+tail[i]>2*B)return;
    if(i===12){join(P,N,pm,nm,zero);return}
    const a=d[i],low=Math.ceil((-Math.floor((B-N)/w[i])-a)/13),high=Math.floor((Math.floor((B-P)/w[i])-a)/13);
    for(let k=low;k<=high;k++){const b=a+13*k;z[i]=b;dfs(i+1,P+Math.max(b,0)*w[i],N+Math.max(-b,0)*w[i],pm|(b>0?1<<i:0),nm|(b<0?1<<i:0),zero)}
 }
 for(const l of L)for(const r of H){stats.polynomials++;let total=0,first=0;hsup=0;for(let i=0;i<12;i++){let a=l[i]+r[i];if(a>=13)a-=13;d[i]=a;if(a){if(!first)first=a;hsup++}total+=Math.min(a,13-a)*w[i]}if(first>6||total>2*B)continue;if(first)stats.canonicalNonzeroWithinCombinedCost++;tail[12]=0;for(let i=11;i>=0;i--)tail[i]=tail[i+1]+Math.min(d[i],13-d[i])*w[i];haveWord=0;dfs(0,0,0,0,0,!first);if(first&&haveWord)stats.wordsWithLifts++}
 check(stats.polynomials===4826809&&stats.nonzeroResidueLifts===8257&&stats.zeroResidueNonzeroLifts===54,"lift census");
 if(stats.examples.length){const wanted=new Set(stats.examples.flatMap(e=>[e.ia,e.ib])),profiles={};let i=0;gen(0,Q,0,0,0,(m,a,b,tr)=>{if(wanted.has(i))profiles[i]=tr.map(k=>[atoms[k].q,atoms[k].i+1]);i++});for(const e of stats.examples){e.A=profiles[e.ia];e.B=profiles[e.ib]}}
 return {positiveProfiles:N,dp:dp.slice(),duplicateD:dup,filterBits,stats,elapsedMs:Date.now()-t0};
}
// Run solve() in V8; observed output:
// {"positiveProfiles":1669720,"dp":[1,12,90,520,2535,10908,42614,153960,521235,1669720],"duplicateD":0,"filterBits":1628175,"stats":{"polynomials":4826809,"canonicalNonzeroWithinCombinedCost":9185,"wordsWithLifts":2876,"nonzeroResidueLifts":8257,"zeroResidueNonzeroLifts":54,"profileProbes":556324765,"filterHits":26976879,"exactHits":0,"budgetHits":0,"overBudgetHits":0,"bySupport":{"0":{"lifts":54,"probes":11597105,"filterHits":557428,"exactHits":0,"budgetHits":0},"7":{"lifts":2363,"probes":207036451,"filterHits":10036376,"exactHits":0,"budgetHits":0},"8":{"lifts":1914,"probes":115327862,"filterHits":5580584,"exactHits":0,"budgetHits":0},"9":{"lifts":2366,"probes":138928792,"filterHits":6763555,"exactHits":0,"budgetHits":0},"10":{"lifts":1290,"probes":64414008,"filterHits":3121694,"exactHits":0,"budgetHits":0},"11":{"lifts":308,"probes":18060812,"filterHits":869553,"exactHits":0,"budgetHits":0},"12":{"lifts":16,"probes":959735,"filterHits":47689,"exactHits":0,"budgetHits":0}},"examples":[]},"elapsedMs":187769}
