function run(){
const pow=(x,n)=>x**BigInt(n);
const cases=[
 {name:"sublinear",beta:2,gamma:1,w:1,c:1},
 {name:"linear-cheap",beta:1,gamma:1,w:1,c:1},
 {name:"linear-dear",beta:1,gamma:1,w:1,c:10},
 {name:"superlinear",beta:1,gamma:2,w:1,c:1}
];
function value(T,B,P,beta,mem,endpoint=false){
 const r=2,k=Math.max(0,T-1-r*B),n=B+1;
 if(k===0)return [1n,1n];
 const K=16n*pow(BigInt(P),beta),G=K-(endpoint?0n:1n),H=K/2n,E=8n*K;
 if(mem && k<=2*n){
  const D=Math.max(0,k-n);
  return [pow(G,k-D)*pow(7n*G+H,D),pow(K,k-D)*pow(E,D)];
 }
 function series(x,y,l){
  for(let i=0;i<l;i++) [x,y]=[7n*G*x+H*y,G*x+7n*H*y];
  return x+y;
 }
 if(!mem)return [series(1n,1n,k),2n*pow(E,k)];
 const l=Math.floor(k/n),j=k%n;
 return [pow(series(1n,0n,l),n-j)*pow(series(1n,0n,l+1),j),pow(E,k)];
}
let comparisons=0;
function pass(T,B,P,beta,mem,endpoint=false){
 comparisons++;
 let [x,y]=value(T,B,P,beta,mem,endpoint);
 return endpoint? (T-1-2*B<=0||2n*x>y) : 2n*x>=y;
}
function minP(T,B,beta,mem){
 const k=Math.max(0,T-1-2*B),D=Math.max(0,k-B-1);
 if(mem?D>10:k>3)return null;
 if(!pass(T,B,1,beta,mem,true))return null;
 let lo=1,hi=1;
 while(!pass(T,B,hi,beta,mem))hi*=2;
 while(lo<hi){const m=Math.floor((lo+hi)/2);if(pass(T,B,m,beta,mem))hi=m;else lo=m+1;}
 if(!pass(T,B,lo,beta,mem)||(lo>1&&pass(T,B,lo-1,beta,mem)))throw Error("boundary");
 return lo;
}
function optimize(T,s,mem,brute){
 let best=Infinity,witness=[];
 let n=Math.ceil((T-1)/2),base=s.w*n+s.c;
 function add(B,P){const cost=s.w*B+s.c*P**s.gamma;
  if(cost<best){best=cost;witness=[];}if(cost===best)witness.push({B,P,k:Math.max(0,T-1-2*B),D:Math.max(0,T-2-3*B)});}
 for(let B=0;B<=n;B++){
  if(brute){for(let P=1;s.w*B+s.c*P**s.gamma<=base;P++){if(pass(T,B,P,s.beta,mem)){add(B,P);break;}}}
  else {const P=minP(T,B,s.beta,mem);if(P!==null)add(B,P);}
 }
 return {cost:best,witness};
}
let finite=0;for(let T=1;T<=36;T++)for(const s of cases)for(const mem of [false,true]){
 const a=optimize(T,s,mem,false),b=optimize(T,s,mem,true);
 if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({T,s,mem,a,b}));finite++;
}
let rows=[];for(let T of [100,1000,2000])for(const s of cases){
 let a=optimize(T,s,true,false),b=optimize(T,s,false,false);
 rows.push({T,name:s.name,one:a,zero:b});
}
let periodic=[];for(let T of [100,101,1000,1001,2000,2001]){
 const s=cases[3],a=optimize(T,s,true,false),b=optimize(T,s,false,false);
 let n=Math.ceil((T-1)/2);
 periodic.push({T,slack:2*n-(T-1),oneCorrection:a.cost-n,zeroCorrection:b.cost-n,one:a.witness,zero:b.witness});
}
let K=[];
for(let p=1;p<=4;p++){
 let d=16n*BigInt(p),g=d-1n,k=0;
 while(2n*pow(g,k+1)>=pow(d,k+1))k++;
 K.push(k);
}
if(K.join(",")!=="10,21,32,44")throw Error("K");
if(!pass(3,0,1,1,false)||pass(4,0,1,1,false)||!pass(4,0,1,1,false,true)||pass(5,0,1,1,false,true))throw Error("zero-memory boundary");
for(let T=94;T<=130;T++){
 const s=cases[3],a=optimize(T,s,true,false),b=optimize(T,s,false,false),n=Math.ceil((T-1)/2);
 if(a.cost!==n-7||b.cost!==n)throw Error("eventual exact offset");
}
return {finite,comparisons,rows,periodic,K,offsetHorizonChecks:37};
}
return run();
