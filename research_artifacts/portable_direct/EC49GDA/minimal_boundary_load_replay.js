function replay(){
 const bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k},sub=function*(x){for(let y=x;;y=(y-1)&x){yield y;if(!y)break}},check=(b,m)=>{if(!b)throw Error(m)};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats=()=>({states:0,residualSubsets:0,strictFeasible:0,options:0,localStrictChecks:0,localRejected:0,profileChecks:0,matchingCalls:0,compositionCandidates:0,feasibleVectors:0,maxVectorsPerOption:0,scenarioChecks:0,convolutionPairs:0,separatorSizes:[0,0,0,0,0],mismatches:0});
 const out={seed:20261128,models:350,originalSubsets:0,rejected:0,frozen:stats(),supplemental:stats(),indispensable:{witnesses:0,cutChecks:0},simultaneousReserveCounterexample:null};
 for(let it=0;it<models.length;it++){
 const {n,m,c,N,M,A}=models[it],cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M),base=m+1;
 for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
 for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}out.originalSubsets++}
 function partition(S,R,F){
  let groups=bits((N-1)^S).map(i=>1<<i);
  for(const j of bits(R|F)){let v=A[j].e&~S;if(!v)continue;let hit=groups.filter(g=>g&v);if(hit.length>1){let u=hit.reduce((a,b)=>a|b,0);groups=groups.filter(g=>!(g&u));groups.push(u)}}
  const blocks=groups.map(g=>({g,R:0,F:0}));blocks.push({g:0,R:0,F:0});
  for(const j of bits(R|F)){let v=A[j].e&~S,k=v?blocks.findIndex(b=>(b.g&v)===v):blocks.length-1;check(k>=0,"partition");if(R&(1<<j))blocks[k].R|=1<<j;else blocks[k].F|=1<<j}return blocks;
 }
 function verify(R,F,o,forced=null){
  o.states++;let S=0,B=null,best=Infinity;
  if(forced!==null){S=forced;B=partition(S,R,F)}else for(let s=0;s<N;s++)if(pc(s)<=2){const b=partition(s,R,F),cost=b.reduce((v,x)=>v+(1<<pc(x.F)),0)*(1<<pc(s));if(cost<best||(cost===best&&s<S)){best=cost;S=s;B=b}}
  const ports=bits(S),k=ports.length,pow=ports.map((_,i)=>base**i),Ts=[...sub(S)];o.separatorSizes[k]++;
  const decode=(v,i)=>Math.floor(v/pow[i])%base;
  function match(z,cc){
   o.matchingCalls++;const load=Array.from({length:n},()=>[]);let matched=0;
   function aug(j,seen){for(const p of bits(A[j].e)){if(seen[p]||!cc[p])continue;seen[p]=true;if(load[p].length<cc[p]){load[p].push(j);return true}for(let i=0;i<load[p].length;i++)if(aug(load[p][i],seen)){load[p][i]=j;return true}}return false}
   for(const j of bits(z))if(aug(j,Array(n).fill(false)))matched++;return matched;
  }
  const rows=B.map(({g,R:rr,F:ff})=>{
   const map=new Map(),inside=c.map((v,p)=>g&(1<<p)?v:0);
   for(const x of sub(ff)){o.options++;const z=rr|x,count=pc(z),interiorOnly=z&L[g];
    const strict=bits(g).every(p=>{const cc=inside.slice();cc[p]--;return match(interiorOnly,cc)===pc(interiorOnly)});
    let refStrict=true;for(const u of sub(g))if(u&&pc(z&L[u])>=cap[u])refStrict=false;
    check(strict===refStrict,"local strict");o.localStrictChecks++;
    if(!strict){o.localRejected++;map.set(x,{strict:false,vectors:[]});continue}
    const d=count-match(z,inside),vectors=[],v=Array(k).fill(0);
    function enumerate(i,left,code){
     if(i===k){if(left)return;o.compositionCandidates++;const cc=inside.slice();for(let j=0;j<k;j++)cc[ports[j]]=v[j];if(match(z,cc)===count)vectors.push(code);return}
     for(let a=0;a<=left;a++){v[i]=a;enumerate(i+1,left-a,code+a*pow[i])}
    }
    if(k===0){check(d===0,"no-boundary deficiency");vectors.push(0)}else enumerate(0,d,0);
    check(vectors.length>0,"minimum loads exist: "+it+" "+z);
    o.feasibleVectors+=vectors.length;o.maxVectorsPerOption=Math.max(o.maxVectorsPerOption,vectors.length);
    for(const t of Ts){let ref=0;for(const u of sub(g))ref=Math.max(ref,pc(z&L[t|u])-cap[u]);let mv=Infinity;for(const code of vectors){let sum=0;for(let j=0;j<k;j++)if(t&(1<<ports[j]))sum+=decode(code,j);mv=Math.min(mv,sum)}check(mv===ref,"profile reconstruction");o.profileChecks++}
    map.set(x,{strict,vectors});
   }return map;
  });
  for(const x of sub(F)){
   o.residualSubsets++;const opts=B.map((b,i)=>rows[i].get(x&b.F));let legal=opts.every(r=>r.strict);
   if(legal&&k){let loads=new Set([0]);
    for(const r of opts){const next=new Set();for(const a of loads)for(const b of r.vectors){o.convolutionPairs++;let fit=true;for(let j=0;j<k;j++)if(decode(a,j)+decode(b,j)>c[ports[j]]){fit=false;break}if(fit)next.add(a+b)}loads=next;if(!loads.size)break}
    for(let t=0;t<k;t++){o.scenarioChecks++;let pass=false;for(const a of loads)if(decode(a,t)<c[ports[t]]){pass=true;break}if(!pass)legal=false}
   }
   check(legal===!!ok[R|x],"global equivalence at model "+it+" mask "+x);if(legal)o.strictFeasible++;
  }
 }
 verify(0,M-1,out.frozen);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2]){out.rejected++;continue}verify(R,F,out.frozen)}
 if(it<24&&n>=3)verify(0,M-1,out.supplemental,(1<<Math.min(4,n))-1);
 }
 for(let k=1;k<=8;k++)for(let T=1;T<(1<<k);T++){out.indispensable.witnesses++;for(let U=1;U<(1<<k);U++){const count=(U&T)===T?pc(T):0;check((count>=pc(U))===(T===U),"indispensable cut");out.indispensable.cutChecks++}}
 const loads=[[1,0],[0,1]];check([0,1].every(t=>loads.some(v=>v[t]===0))&&!loads.some(v=>v.every(a=>a===0)),"reserve witness");
 out.simultaneousReserveCounterexample={capacities:[1,1],supports:[3],minimalLoads:loads};
 return out;
}
console.log(JSON.stringify(replay(),null,2));
