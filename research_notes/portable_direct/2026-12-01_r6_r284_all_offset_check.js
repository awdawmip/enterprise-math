// R284NH successor: exact all-offset modular tail certificates. No floating arithmetic in residues.
function factors(n){let a=[];for(let p=2;p*p<=n;p+=p===2?1:2){if(n%p===0){let e=0;while(n%p===0){n/=p;e++}a.push([p,e])}}if(n>1)a.push([n,1]);return a}
function arithmetic(p){p=BigInt(p);const mod=x=>(x%p+p)%p;function inv(x){let a=mod(x),b=p,s=1n,t=0n;while(b){let z=a/b;[a,b]=[b,a-z*b];[s,t]=[t,s-z*t]}if(a!==1n)throw Error("nonunit "+x+" mod "+p);return mod(s)};return {p,mod,inv}}
function older(d0,q0){
 const d=BigInt(d0),q=BigInt(q0);
 if(factors(q0+2*d0+2).some(([p])=>p>3*d0+1&&p!==6*d0+7)||factors(q0+d0+1).some(([p])=>p>2*d0+3))return true;
 for(let t=0;t<4;t++){let x=[q0+2*d0+1,q0+2*d0,2*q0+2*d0+1,2*q0+2*d0][t];for(let [p0] of factors(x)){if(t<2?(p0<=3*d0+1||(t===1&&p0===6*d0-1)):p0<=2*d0+3)continue;const {mod,inv}=arithmetic(p0);function poly(co){return co.reduce((a,c)=>mod(a*d+BigInt(c)),0n)}let P;
 if(t===0)P=mod(d*d*poly([1350,46125,-14442,-53890,-454,17781,4554])*inv(2n*(3n*d-1n)**2n));
 if(t===1)P=mod(2n*(5n*d-1n)*poly([810,23787,-196056,579513,-775044,382794,66068,-60672,2432,2304,-256])*inv((3n*d-4n)**2n*(6n*d-1n)));
 if(t===2)P=mod(9n*d*d*(2n*d+1n)**2n*(2n*d+3n)**2n*(4n*d+1n)*inv(4n));
 if(t===3)P=mod(2n*(d-1n)**2n*(2n*d-1n)*poly([64,-61,13,61,-29,0,16]));if(P)return true;}}return false}
function tail(d0,q0,type,h,p0){
 const d=BigInt(d0),q=BigInt(q0),u=q+d,m=2n*q+d,{p,mod,inv}=arithmetic(p0),n=type===0?u:m,other=type===0?m:u;
 if(p0<=(type===0?3*d0+1:2*d0+3))return null;
 if(mod(2n*u*(2n*u+1n)*(4n*m+2n))===0n)return null;
 for(let i=0;i<d0;i++)if(mod(other+BigInt(i)+3n)===0n)return null;
 const x=n+d+2n-BigInt(h);if(mod(x)!==0n)throw Error("x not divisible");
 let T=[1n],R=[1n];for(let t=0;t<h;t++){T.push(mod(T.at(-1)*(n-BigInt(d0-h+t))*inv(BigInt(t+1))));R.push(mod(R.at(-1)*(other-BigInt(t))*inv(other+BigInt(t)+3n)))}
 let V=0n,Q=0n,A=0n,E=0n;
 for(let t=0;t<=h;t++){
  let k=type===0?d0-h+t:t,l=d0-k,K=BigInt(k),L=BigInt(l);
  let a,b;if(type===0){a=mod((K+1n)*(L+1n)*T[t]*R[l]);b=l?mod((K+1n)*L*T[t]*R[l-1]):0n}
  else {a=mod((K+1n)*(L+1n)*R[k]*T[h-k]);b=k<h?mod((K+1n)*L*R[k]*T[h-k-1]):0n}
  const v=mod((u-K)*(u+K+2n)*inv(2n*u*(2n*u+1n)));
  V=mod(V+a);Q=mod(Q+b);A=mod(A+v*(a+b))
 }
 if(type===0)E=mod(T[h]*q*(2n*d+3n)*(m+2n)*inv(2n*(2n*u+1n)*(4n*m+2n)));
 let Z=mod(q*A+Q+V),P=mod(3n*q*(4n*q+3n*d+1n)**2n*(A+E)*Q-32n*(3n*q+d+1n)*Z*Z);return P
}
function full(d0,q0,type,h,p0,e){
 const d=BigInt(d0),q=BigInt(q0),u=q+d,m=2n*q+d,{p,mod,inv}=arithmetic(p0),x=(type===0?u:m)+d+2n-BigInt(h);
 function r(a,b=1n){if(a===0n)return [Infinity,0n];let v=0;while(a%p===0n){a/=p;v++}while(b%p===0n){b/=p;v--}return [v,mod(a*inv(b))]}
 function mul(a,b){return [a[0]+b[0],mod(a[1]*b[1])]}
 function pre(n){let a=[[0,1n]];for(let i=0n;i<d;i++)a.push(mul(a.at(-1),r(n-i,n+i+3n)));return a}
 let U=pre(u),M=pre(m),xu=r(x);if(xu[0]!==e)throw Error("bad e");
 function scaled(a){let v=a[0]+e;if(v<0)throw Error("negative scaled valuation");return v===0?mod(a[1]*xu[1]):0n}
 let A=0n,V=0n,Q=0n;
 for(let i=0;i<=d0;i++){let j=d0-i,ii=BigInt(i),jj=BigInt(j);
 let a=mul(mul(U[i],M[j]),r((ii+1n)*(jj+1n)));
 let b=j?mul(mul(U[i],M[j-1]),r((ii+1n)*jj)):[Infinity,0n];
 let v=r((u-ii)*(u+ii+2n),2n*u*(2n*u+1n));
 A=mod(A+scaled(mul(v,a))+scaled(mul(v,b)));V=mod(V+scaled(a));Q=mod(Q+scaled(b))}
 let E=scaled(mul(U[d0],r(q*(2n*d+3n)*(m+2n),2n*(2n*u+1n)*(4n*m+2n))));
 let Z=mod(q*A+Q+V),got=mod(3n*q*(4n*q+3n*d+1n)**2n*(A+E)*Q-32n*(3n*q+d+1n)*Z*Z);
 let base=scaled((type===0?U:M)[d0-h]);if(!base)throw Error("base nonunit");let P=tail(d0,q0,type,h,p0);if(P===null||got!==mod(P*base*base))throw Error("tail/full mismatch "+[d0,q0,type,h,p0,got,P,base]);return Number(got)
}
function run(){
 let stats={points:0,oldCovered:0,newCovered:0,union:0,oldMiss:[],newlyCovered:[],remaining:[],labels:[0,0],nonzero:[0,0],excluded:[0,0],zero:[0,0],fullChecks:0,byOffset:{},maxFirstOffset:0};
 for(let d=4;d<=35;d++)for(let q=Math.ceil(4*d*d/5);q<=Math.floor(4*d*d/3);q++){
  stats.points++;let old=older(d,q);if(old)stats.oldCovered++;else stats.oldMiss.push([d,q]);let w=[];
  for(let h=3;h<d;h++)for(let type=0;type<2;type++){let x=type===0?q+2*d+2-h:2*q+2*d+2-h;
   for(let [p,e] of factors(x)){if(p<=(type===0?3*d+1:2*d+3))continue;let P=tail(d,q,type,h,p);if(P===null){stats.excluded[type]++;continue}
    stats.labels[type]++;let key=type+":"+h;stats.byOffset[key]??=[0,0];stats.byOffset[key][0]++;
    if(P===0n){stats.zero[type]++;continue}
    stats.nonzero[type]++;stats.byOffset[key][1]++;w.push([type,h,p,e,Number(P)]);
   }
  }
  if(w.length)stats.newCovered++;if(old||w.length)stats.union++;
  if(!old){if(w.length){let [type,h,p,e,P]=w[0];let z=full(d,q,type,h,p,e);stats.fullChecks++;stats.newlyCovered.push([d,q,type,h,p,e,P,z,w.length]);stats.maxFirstOffset=Math.max(stats.maxFirstOffset,h)}else stats.remaining.push([d,q]);}
 }
 return stats
}

// Run in V8 with new Function(source + ';return run();')().
