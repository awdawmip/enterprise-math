function replay(){
 const check=(b,m)=>{if(!b)throw Error(m)},sum=a=>a.reduce((x,y)=>x+y,0),count=x=>{let n=0;for(;x;x&=x-1)n++;return n},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a}, key=(a,q)=>a.join(",")+"|"+q;
 const fit=(a,b)=>a.every((v,i)=>v<=b[i]), plus=(a,b)=>a.map((v,i)=>v+b[i]), zero=b=>b.map(()=>0);
 function dp(blocks,b,score,stats){
  let D=new Map([[key(zero(b),0n),{a:zero(b),q:0n,p:0n,s:0n,w:0n}]]);
  for(const H of blocks){
   let N=new Map();
   for(const x of D.values())for(const y of H){
    if(stats)stats.transitions++;
    const a=plus(x.a,y.a);if(!fit(a,b))continue;
    const q=x.q+score(y),s=x.s+y.s,p=x.p+y.p,k=key(a,q),old=N.get(k);
    if(!old||s>old.s||(s===old.s&&p>old.p))N.set(k,{a,q,p,s,w:x.w|y.w});
   }
   D=N;if(stats)stats.peak=Math.max(stats.peak,D.size);
  }
  return D;
 }
 function query(D,t){
  let z=null;
  for(const x of D.values())if(x.s>=t&&(!z||x.q>z.q||(x.q===z.q&&x.p>z.p)))z=x;
  return z;
 }
 function scaled(blocks,b,t,num,den,stats){
  if(!blocks.length)return t<=0n?{a:zero(b),q:0n,p:0n,s:0n,w:0n}:null;
  // For each block, one exact max-saving DP on all other blocks.
  const filtered=blocks.map((H,i)=>{
   let other=dp(blocks.filter((_,j)=>j!==i),b,()=>0n,stats);
   return H.filter(y=>[...other.values()].some(x=>fit(plus(x.a,y.a),b)&&x.s+y.s>=t));
  });
  if(filtered.some(H=>!H.length))return null;
  let P=0n;for(const H of filtered)for(const x of H)if(x.p>P)P=x.p;
  const L=BigInt(blocks.length);
  const score=P===0n?()=>0n:x=>x.p*den*L/(num*P);
  return query(dp(filtered,b,score,stats),t);
 }
 const obj=(x,A)=>{let p=0n,s=0n;for(const i of bits(x)){p+=BigInt(A[i].p);s+=BigInt(A[i].s)}return{p,s,w:BigInt(x)}};
 function options(F,rows,A,h){
  // All rows are exact; remove h largest nonredundant rows. Local blocks
  // are the incidence components of the remaining rows.
  const R=[...rows].sort((x,y)=>count(y[0])-count(x[0])||x[0]-y[0]),K=R.slice(0,h),J=R.slice(h),b=K.map(x=>x[1]);
  let parent=new Map(bits(F).map(i=>[i,i]));
  function root(i){while(parent.get(i)!==i)i=parent.get(i);return i}
  for(const [m] of J){const I=bits(m);for(const i of I.slice(1))parent.set(root(i),root(I[0]))}
  const groups=new Map();for(const i of bits(F)){let k=root(i);groups.set(k,(groups.get(k)||0)|(1<<i))}
  let blocks=[];
  for(const H of groups.values()){
   const Q=[];for(let x=H;;x=(x-1)&H){if(J.every(([m,c])=>count(x&m)<=c))Q.push({...obj(x,A),a:K.map(([m])=>count(x&m))});if(!x)break}
   blocks.push(Q);
  }
  return {blocks,b};
 }
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const out={seed:20261128,models:350,states:0,rejected:0,originalSubsets:0,referenceSubsets:0,exactQueries:0,scaledQueries:0,scaledFeasible:0,scaledInfeasible:0,scaledOptimal:0,witnessChecks:0,separatorDimensions:[0,0,0,0],exactStats:{transitions:0,peak:0},scaledStats:{transitions:0,peak:0},worst:{p:"1",opt:"1"},large:[],mismatches:0};
 function audit(z,ref,t,R,F,ok,A,num,den){
  check(!!z===!!ref,"feasibility mismatch");
  if(!z)return;
  const w=Number(z.w),y=obj(w,A);check((w&F)===w&&ok[R|w]&&y.p===z.p&&y.s===z.s&&z.s>=t,"witness");
  check(z.p<=ref.p&&z.p*den>=ref.p*(den-num),"approximation");
  out.witnessChecks++;
 }
 for(const {n,m,c,N,M,A} of models){
  let cap=new Int16Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
  for(let u=1;u<N;u++){cap[u]=sum(bits(u).map(p=>c[p]));for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
  for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(count(z&L[u])>=cap[u]){ok[z]=0;break}out.originalSubsets++}
  function verify(R,F){
   out.states++;let rm=new Map();for(let u=1;u<N;u++){let x=L[u]&F,b=cap[u]-1-count(R&L[u]);if(x&&b<count(x)&&(!rm.has(x)||rm.get(x)>b))rm.set(x,b)}
   const h=out.states%4,{blocks,b}=options(F,[...rm],A,h);
   out.separatorDimensions[b.length]++;
   const D=dp(blocks,b,x=>x.p,out.exactStats),ref=[];
   for(let x=F;;x=(x-1)&F){out.referenceSubsets++;if(ok[R|x])ref.push(obj(x,A));if(!x)break}
   const mx=bits(F).reduce((s,i)=>s+A[i].s,0);
   function reference(t){let best=null;for(const x of ref)if(x.s>=t&&(!best||x.p>best.p))best=x;return best}
   for(let t=0;t<=mx+1;t++){let T=BigInt(t),r=reference(T),z=query(D,T);audit(z,r,T,R,F,ok,A,0n,1n);out.exactQueries++}
   const tests=[Math.floor(mx/2),mx+1];
   for(let t of tests){
    const T=BigInt(t),r=reference(T),z=scaled(blocks,b,T,1n,4n,out.scaledStats);
    audit(z,r,T,R,F,ok,A,1n,4n);out.scaledQueries++;
    if(!z){out.scaledInfeasible++;continue}
    out.scaledFeasible++;if(z.p===r.p)out.scaledOptimal++;
    if(r.p>0n&&z.p*BigInt(out.worst.opt)<r.p*BigInt(out.worst.p))out.worst={p:String(z.p),opt:String(r.p)};
   }
  }
  verify(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2]){out.rejected++;continue}verify(R,F)}
 }
 // Fully completed pair choices dominate incomplete or connector choices
 // in the analytic connected family, so its exact option representation has no separator.
 for(const n of [12,30,60]){
  const H=Array.from({length:n},(_,i)=>{let v=2n<<BigInt(i);return[{a:[],p:v,s:0n,w:1n<<BigInt(2*i)},{a:[],p:0n,s:v,w:1n<<BigInt(2*i+1)}]});
  const T=(2n<<BigInt(n))-2n,t=T/3n+1n,opt=T-2n*((t+1n)/2n),stats={transitions:0,peak:0};
  const z=scaled(H,[],t,1n,10n,stats);
  check(z&&z.s>=t&&z.p+z.s===T&&z.p<=opt&&10n*z.p>=9n*opt,"large analytic approximation");
  out.large.push({n,fullFront:String(1n<<BigInt(n)),threshold:String(t),opt:String(opt),p:String(z.p),s:String(z.s),...stats});
 }
 // A global maximum may not extend to the requested saving threshold.
 const H=[[{a:[],p:1000000n,s:0n,w:1n},{a:[],p:0n,s:2n,w:2n}],[{a:[],p:1n,s:0n,w:4n},{a:[],p:0n,s:1n,w:8n}]];
 const z=scaled(H,[],2n,1n,4n,null),bad=query(dp(H,[],x=>x.p*8n/1000000n,null),2n);
 check(z.p===1n&&bad.p===0n,"infeasible maximum counterexample");
 out.naiveScaleCounterexample={correct:String(z.p),naive:String(bad.p)};
 return out;
}
console.log(JSON.stringify(replay(),null,2));
