function replay(){
 const bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k},sub=function*(x){for(let y=x;;y=(y-1)&x){yield y;if(!y)break}},ck=(b,m)=>{if(!b)throw Error(m)};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats=()=>({states:0,subsets:0,strictFeasible:0,options:0,localRejected:0,localMatchCalls:0,profileChecks:0,profileMoves:0,repairQueries:0,repairMoves:0,initialExcess:0,ordinaryInfeasible:0,ordinaryCutCertificates:0,strictCutCertificates:0,reverseScans:0,boundaryReserveChecks:0,normalizationChecks:0,mismatches:0});
 const out={seed:20261128,models:350,originalSubsets:0,rejected:0,frozen:stats(),supplemental:stats(),bottleneck:null};
 for(let it=0;it<models.length;it++){
 const {n,m,c,N,M,A}=models[it],cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
 const sup=A.map(a=>bits(a.e));
 for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
 for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}out.originalSubsets++}
 function partition(S,R,F){
  let groups=bits((N-1)^S).map(i=>1<<i);
  for(const j of bits(R|F)){let v=A[j].e&~S;if(!v)continue;let hit=groups.filter(g=>g&v);if(hit.length>1){let u=hit.reduce((a,b)=>a|b,0);groups=groups.filter(g=>!(g&u));groups.push(u)}}
  const blocks=groups.map(g=>({g,R:0,F:0}));blocks.push({g:0,R:0,F:0});
  for(const j of bits(R|F)){let v=A[j].e&~S,k=v?blocks.findIndex(b=>(b.g&v)===v):blocks.length-1;ck(k>=0,"partition");if(R&(1<<j))blocks[k].R|=1<<j;else blocks[k].F|=1<<j}return blocks;
 }
 function match(z,cc,o,prior=[]){
  o.localMatchCalls++;const load=Array.from({length:n},()=>[]),as=new Int32Array(m).fill(-1);
  function aug(j,seen){for(const p of sup[j]){if(seen[p]||!cc[p])continue;seen[p]=true;if(load[p].length<cc[p]){load[p].push(j);return true}for(let i=0;i<load[p].length;i++)if(aug(load[p][i],seen)){load[p][i]=j;return true}}return false}
  for(const j of [...prior,...bits(z).filter(j=>!prior.includes(j))])aug(j,Array(n).fill(false));
  for(let p=0;p<n;p++)for(const j of load[p])as[j]=p;
  return as;
 }
 function graph(as){
  const adj=Array.from({length:n},()=>[]),rev=Array.from({length:n},()=>[]),load=new Int32Array(n);
  for(let j=0;j<m;j++){let p=as[j];if(p<0)continue;load[p]++;for(const q of sup[j])if(q!==p){adj[p].push([q,j]);rev[q].push(p)}}
  return {adj,rev,load};
 }
 function path(adj,roots,target){
  const prev=new Int32Array(n).fill(-2),lab=new Int32Array(n).fill(-1),q=[];
  for(const p of roots){prev[p]=-1;q.push(p)}
  for(let h=0;h<q.length;h++){const p=q[h];if(target(p)){const moves=[];for(let v=p;prev[v]>=0;v=prev[v])moves.push([lab[v],v]);return {moves,seen:0}}for(const [v,j] of adj[p])if(prev[v]===-2){prev[v]=p;lab[v]=j;q.push(v)}}
  return {moves:null,seen:q.reduce((a,p)=>a|(1<<p),0)};
 }
 function reverse(g,ports,cc,o){
  let seen=0,q=[];for(const p of ports)if(g.load[p]<cc[p]){q.push(p);seen|=1<<p}
  for(let h=0;h<q.length;h++)for(const p of g.rev[q[h]]){o.reverseScans++;if(!(seen&(1<<p))){seen|=1<<p;q.push(p)}}
  return seen;
 }
 function verify(R,F,o,forced=null){
  o.states++;let S=0,B=null,best=Infinity;
  if(forced!==null){S=forced;B=partition(S,R,F)}else for(let s=0;s<N;s++)if(pc(s)<=2){const b=partition(s,R,F),cost=b.reduce((v,x)=>v+(1<<pc(x.F)),0)*(1<<pc(s));if(cost<best||(cost===best&&s<S)){best=cost;S=s;B=b}}
  const ports=bits(S);
  const rows=B.map(({g,R:rr,F:ff})=>{
   const map=new Map(),inside=c.map((v,p)=>g&(1<<p)?v:0),ip=bits(g);
   for(const x of sub(ff)){o.options++;const z=rr|x,pure=z&L[g],pa=match(pure,inside,o),pg=graph(pa);
    let strict=bits(pure).every(j=>pa[j]>=0)&&((reverse(pg,ip,inside,o)&g)===g);
    let refStrict=true;for(const u of sub(g))if(u&&pc(z&L[u])>=cap[u])refStrict=false;
    ck(strict===refStrict,"local strict");
    if(!strict){o.localRejected++;map.set(x,null);continue}
    const as=match(z,inside,o,bits(pure));for(const j of bits(z))if(as[j]<0){const p=sup[j].find(p=>S&(1<<p));ck(p!==undefined,"unmatched pure");as[j]=p}
    const base=graph(as),D=ports.reduce((a,p)=>a+base.load[p],0);let refD=0;for(const u of sub(g))refD=Math.max(refD,pc(z&L[S|u])-cap[u]);ck(D===refD,"minimum normalization");o.normalizationChecks++;
    for(const T of sub(S)){
     let a=as.slice(),gg=graph(a),moves=0;
     while(true){let r=path(gg.adj,bits(T),p=>!!(S&~T&(1<<p)));if(!r.moves){ck((r.seen&S)===T,"terminal closure");const U=r.seen;ck(bits(U&g).every(p=>gg.load[p]===c[p]),"interior slack reachable");let loadT=bits(T).reduce((s,p)=>s+gg.load[p],0),ref=0;for(const u of sub(g))ref=Math.max(ref,pc(z&L[T|u])-cap[u]);ck(loadT===ref&&pc(z&L[U])-cap[U&g]===ref,"profile");break}
      ck(r.moves.length>0,"zero path");for(const [j,p] of r.moves)a[j]=p;gg=graph(a);moves++;ck(moves<=D,"profile bound");
     }o.profileMoves+=moves;o.profileChecks++;
    }
    map.set(x,as);
   }return map;
  });
  for(const x of sub(F)){
   o.subsets++;const opts=B.map((b,i)=>rows[i].get(x&b.F));let legal=opts.every(r=>r!==null);
   if(legal){o.repairQueries++;const as=new Int32Array(m).fill(-1);for(const a of opts)for(let j=0;j<m;j++)if(a[j]>=0){ck(as[j]<0,"overlap");as[j]=a[j]}
    let gg=graph(as),excess=ports.reduce((s,p)=>s+Math.max(0,gg.load[p]-c[p]),0);o.initialExcess+=excess;let moves=0;
    while(true){const roots=ports.filter(p=>gg.load[p]>c[p]);if(!roots.length)break;
     const r=path(gg.adj,roots,p=>!!(S&(1<<p))&&gg.load[p]<c[p]);
     if(!r.moves){let U=r.seen;ck(pc((R|x)&L[U])>cap[U],"ordinary Hall cut");o.ordinaryInfeasible++;o.ordinaryCutCertificates++;legal=false;break}
     for(const [j,p] of r.moves)as[j]=p;gg=graph(as);moves++;ck(moves<=excess,"repair bound");
    }o.repairMoves+=moves;
    if(legal){ck(bits(R|x).every(j=>as[j]>=0&&sup[j].includes(as[j]))&&bits(N-1).every(p=>gg.load[p]<=c[p]),"allocation");
     const seen=reverse(gg,bits(N-1),c,o);legal=seen===N-1;
     for(const p of ports){o.boundaryReserveChecks++;let ref=true;for(let u=1;u<N;u++)if((u&(1<<p))&&pc((R|x)&L[u])>=cap[u]){ref=false;break}ck(ref===!!(seen&(1<<p)),"reserve")}
     if(!legal){const U=(N-1)^seen;ck(pc((R|x)&L[U])===cap[U],"strict Hall cut");o.strictCutCertificates++}
    }
   }
   ck(legal===!!ok[R|x],"global equivalence model "+it+" subset "+x);if(legal)o.strictFeasible++;
  }
 }
 verify(0,M-1,out.frozen);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2]){out.rejected++;continue}verify(R,F,out.frozen)}
 if(it<24&&n>=3)verify(0,M-1,out.supplemental,(1<<Math.min(4,n))-1);
 }
 // Two {p,x} labels and one {x,q}, interior capacity 1. Max boundary transfer to q is 1.
 let attainable=new Set();for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let d=0;d<2;d++){let x=a+b+(1-d);if(x<=1&&x===1)attainable.add(d)}
 ck(attainable.size===2&&Math.max(...attainable)===1,"bottleneck");
 out.bottleneck={interiorCapacity:1,minimalBoundaryTotal:2,initial:[2,0],maxTransfer:1};
 return out;
}
console.log(JSON.stringify(replay(),null,2));
