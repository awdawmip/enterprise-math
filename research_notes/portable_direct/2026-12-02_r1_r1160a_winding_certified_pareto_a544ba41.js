/* Exact external rational-turn model; not native BRC. Frozen source: 2b0567d947a66e94b15f18153e5211fc5601f9e9. */
function runAll(){
 const gcd=(a,b)=>{while(b){let c=a%b;a=b;b=c}return a};
 const Q=1n<<64n,ceil=(x,y)=>(x+y-1n)/y,abs=x=>x<0n?-x:x;
 const bit=x=>x.toString(2).length;
 function oct(x,y){for(let j=0;j<4;j++){if(x>0n&&y>=0n)return 2*j+(y>=x?1:0);[x,y]=[y,-x]}throw Error("zero")}
 function step(q,x,y,dir){let diff=(oct(x,y)-((q%8+8)%8)+8)%8;if(diff===0)return q;if(dir===1&&diff===1)return q+1;if(dir===-1&&diff===7)return q-1;throw Error("octant jump")}
 function lnpart(n,d){let lo=Q*n/d,hi=ceil(Q*n,d),n2=n*n,d2=d*d,L=0n,U=0n;for(let i=0;i<24;i++){let k=BigInt(2*i+1);L+=2n*lo/k;U+=ceil(2n*hi,k);lo=lo*n2/d2;hi=ceil(hi*n2,d2)}return [L,U+1n]}
 // 2*Q*(1/3)^49/(49*(1-1/9))<1: equivalent 18Q<392*3^49.
 if(!(18n*Q<392n*3n**49n))throw Error("tail bound");
 const L2=lnpart(1n,3n);
 function invlog(a,b){let j=bit(b)-bit(a),a2=a<<BigInt(j);if(a2>b){a2>>=1n;j--}let [l,u]=lnpart(b-a2,b+a2);l+=BigInt(j)*L2[0];u+=BigInt(j)*L2[1];if(l<=0n)throw Error("log lower");return [Q*Q/u,ceil(Q*Q,l)]}
 function direct(u,v,c1,c2){let x=1n,y=0n,q=0;for(let [a,c] of [[u,c1],[v,c2]]){let s=c<0?-1:1;for(let j=0;j<Math.abs(c);j++){let yy=BigInt(s)*a.a;[x,y]=[x*a.b-y*yy,x*yy+y*a.b];q=step(q,x,y,s)}}if(x!==0n&&y!==0n&&abs(x)!==abs(y))throw Error("kernel non-boundary");return q}
 function census(H){
  let t0=Date.now(),N=2n*BigInt(H)**2n,B=Math.floor(Math.SQRT2*H);while(BigInt(B+1)**2n<=N)B++;while(BigInt(B)**2n>N)B--;
  let pp=new Uint8Array(B+1);for(let a=2;a*a<=B;a++)for(let n=a*a;n<=B;n*=a){pp[n]=1;if(n>B/a)break}
  let phi=new Uint32Array(H+1);for(let i=0;i<=H;i++)phi[i]=i;for(let p=2;p<=H;p++)if(phi[p]===p)for(let j=p;j<=H;j+=p)phi[j]-=phi[j]/p;
  let complement=0;for(let n=3;n<=H;n+=2)complement+=phi[n]/2;
  const buckets=[new Map(),new Map()];let cross=0,feasible=0,principal=0,oracle=0,parityChecks=0;const winding={};
  function offer(u,v,c1,c2,J){
   let [l1,h1]=invlog(u.a,u.b),[l2,h2]=invlog(v.a,v.b),l=l1+l2,h=h1+h2,bits=bit(u.b)+bit(v.b);
   let p={a:u.a.toString()+"/"+u.b.toString(),b:v.a.toString()+"/"+v.b.toString(),c:[c1,c2],J,bits,l,h};
   for(let i=0;i<2;i++){if(i===1&&J!==1)continue;let arr=buckets[i].get(bits)||[];if(arr.some(x=>(x.a===p.a&&x.b===p.b)||(x.a===p.b&&x.b===p.a)))continue;if(arr.some(x=>x.h<l))continue;arr=arr.filter(x=>!(h<x.l));arr.push(p);buckets[i].set(bits,arr)}
  }
  offer({a:1n,b:2n},{a:1n,b:3n},1,1,1);offer({a:1n,b:3n},{a:1n,b:7n},2,1,1);
  for(let b=2;b*b+1<=B;b++)for(let a=1;a<b&&a*a+b*b<=B;a++){
   let M=a*a+b*b;if((M&1)===0||gcd(a,b)!==1||pp[M])continue;
   let x=1n,y=0n,n=1n,k=0,q=0,atoms=[],A=BigInt(a),C=BigInt(b),m=BigInt(M);
   while(n*m<=N){n*=m;k++;[x,y]=[x*C-y*A,x*A+y*C];q=step(q,x,y,1);if(x*x+y*y!==n||x===0n||y===0n||abs(x)===abs(y))throw Error("root invariant");
    for(let e=0;e<=1;e++){let X=e?x-y:x,Y=e?x+y:y,aq=q+e;if((aq%8)!==oct(X,Y))throw Error("ramified octant");let U=abs(X),V=abs(Y);if(U===V||U===0n||V===0n)throw Error("fold boundary");let aa=U<V?U:V,bb=U<V?V:U;if(bb>BigInt(H))continue;let sign=aq%2?-1:1,j=aq%2?aq+1-e:e-aq;atoms.push({a:aa,b:bb,t:sign*k,j,k,e})}
   }
   for(let i=0;i<atoms.length;i++)for(let j=i+1;j<atoms.length;j++){let u=atoms[i],v=atoms[j];if(u.k===v.k)continue;cross++;let d=gcd(u.k,v.k),c1=v.t/d,c2=-u.t/d,J=c1*u.j+c2*v.j;
    if((Math.abs(J)%2===1)!==(((v.k/d)*u.e+(u.k/d)*v.e)%2===1))throw Error("parity mismatch");parityChecks++;
    if(J%2===0)continue;feasible++;if(H<=1100){if(direct(u,v,c1,c2)!==J)throw Error("direct lift mismatch");oracle++}
    let z=(J%8+8)%8,lambda=z>4?z-8:z;let targetJ=lambda*J;if(targetJ%8!==1&&((targetJ%8+8)%8)!==1)throw Error("endpoint");
    winding[targetJ]=(winding[targetJ]||0)+1;if(targetJ===1)principal++;if((targetJ===1)!==(Math.abs(J)===1))throw Error("principal equivalence");
    offer(u,v,lambda*c1,lambda*c2,targetJ);
   }
  }
  function frontier(m){let result=[],best=null,amb=[];for(let bits of [...m.keys()].sort((a,b)=>a-b)){let a=m.get(bits);if(a.length!==1)amb.push({bits,candidates:a.length});for(let p of a){if(best&&best.h<p.l)continue;if(best&&!(p.h<best.l)){amb.push({bits,crossBucket:true});continue}result.push(p);best=p}}return {ambiguities:amb,points:result.map(p=>({...p,l:p.l.toString(),h:p.h.toString()}))}}
  return {H,B,complement,cross,feasible,principal,allEndpoint:complement+feasible,allPrincipal:complement+principal,oracle,parityChecks,winding,endpoint:frontier(buckets[0]),principalFrontier:frontier(buckets[1]),ms:Date.now()-t0}
 }
 return [30,100,300,1000,1100,10000,100000,1000000].map(census);
}
// invoke runAll(); returns JSON-compatible exact results
