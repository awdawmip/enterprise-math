function replay(){
 const bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k},sub=function*(x){for(let y=x;;y=(y-1)&x){yield y;if(!y)break}},check=(b,m)=>{if(!b)throw Error(m)};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const out={seed:20261128,models:350,states:0,rejected:0,originalSubsets:0,residualSubsets:0,profileOptions:0,profileCoordinates:0,localStrictChecks:0,supermodChecks:0,matchingCalls:0,matchingSearchEdges:0,separatorSizes:[0,0,0],nontrivialDecompositions:0,localCandidates:0,unseparatedCandidates:0,strictFeasible:0,negativeExample:null,mismatches:0};
 for(const {n,m,c,N,M,A} of models){
 const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
 for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
 for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}out.originalSubsets++}
 function partition(S,active,R,F){
  let groups=bits((N-1)^S).map(i=>1<<i);
  for(const j of bits(active)){let v=A[j].e&~S;if(!v)continue;let hit=groups.filter(g=>g&v);if(hit.length>1){let u=hit.reduce((a,b)=>a|b,0);groups=groups.filter(g=>!(g&u));groups.push(u)}}
  const blocks=groups.map(g=>({g,R:0,F:0}));blocks.push({g:0,R:0,F:0});
  for(const j of bits(active)){let v=A[j].e&~S,k=v?blocks.findIndex(b=>(b.g&v)===v):blocks.length-1;check(k>=0,"partition");if(R&(1<<j))blocks[k].R|=1<<j;else blocks[k].F|=1<<j}return blocks;
 }
 function deficiency(g,z,T,minus=-1){
  out.matchingCalls++;let eligible=bits(z).filter(j=>(A[j].e&~(T|g))===0),load=Array.from({length:n},()=>[]),matched=0;
  function aug(j,seen){for(const p of bits(A[j].e&g)){out.matchingSearchEdges++;if(seen[p])continue;seen[p]=true;if(load[p].length<c[p]-(p===minus?1:0)){load[p].push(j);return true}for(let k=0;k<load[p].length;k++)if(aug(load[p][k],seen)){load[p][k]=j;return true}}return false}
  for(const j of eligible)if(aug(j,Array(n).fill(false)))matched++;return eligible.length-matched;
 }
 function verify(R,F){
  out.states++;let S=0,B=null,best=Infinity;
  for(let s=0;s<N;s++)if(pc(s)<=2){const b=partition(s,R|F,R,F);const cost=b.reduce((v,x)=>v+(1<<pc(x.F)),0)*(1<<pc(s));if(cost<best||(cost===best&&s<S)){best=cost;S=s;B=b}}
  const Ts=[...sub(S)].filter(Boolean);out.separatorSizes[pc(S)]++;if(B.filter(b=>b.F).length>=2)out.nontrivialDecompositions++;
  out.unseparatedCandidates+=1<<pc(F);
  const profiles=B.map(({g,R:rr,F:ff})=>{
   const map=new Map();
   for(const x of sub(ff)){out.profileOptions++;out.localCandidates++;const z=rr|x;
    if(!g){const d=Ts.map(t=>pc(z&L[t]));map.set(x,{strict:true,d});continue}
    const strict=bits(g).every(p=>deficiency(g,z,0,p)===0);
    let refStrict=true;for(const u of sub(g))if(u&&pc(z&L[u])>=cap[u])refStrict=false;
    check(strict===refStrict,"local strict");out.localStrictChecks++;
    const d=Ts.map(t=>{const v=deficiency(g,z,t);let ref=0;for(const u of sub(g))ref=Math.max(ref,pc(z&L[t|u])-cap[u]);check(v===ref,"profile");out.profileCoordinates++;return v});
    const D=new Map([[0,deficiency(g,z,0)],...Ts.map((t,i)=>[t,d[i]])]);
    for(const t of sub(S))for(const q of sub(S)){check(D.get(t)+D.get(q)<=D.get(t|q)+D.get(t&q),"supermod");out.supermodChecks++}
    map.set(x,{strict,d});
   }return map
  });
  for(const x of sub(F)){
   out.residualSubsets++;const rows=B.map((b,i)=>profiles[i].get(x&b.F));const legal=rows.every(r=>r.strict)&&Ts.every((t,i)=>rows.reduce((s,r)=>s+r.d[i],0)<=cap[t]-1);
   check(legal===!!ok[R|x],"global equivalence");if(legal)out.strictFeasible++;
  }
 }
 verify(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2]){out.rejected++;continue}verify(R,F)}
 }
 const c=[1,1,1,1], A=[{e:7},{e:7},{e:11},{e:11}], S=3;
 const ds=[7,11].map((e,i)=>[1,2,3].map(T=>((e&3)&~T)?0:Math.max(0,2-c[2+i])));
 check(ds[0][0]+ds[1][0]===0&&ds[0][1]+ds[1][1]===0&&ds[0][2]+ds[1][2]>c[0]+c[1]-1,"joint boundary failure");
 out.negativeExample={capacities:c,supports:A.map(x=>x.e),boundary:S,profiles:ds,fullCutSlack:0};
 return out;
}
console.log(JSON.stringify(replay(),null,2));
