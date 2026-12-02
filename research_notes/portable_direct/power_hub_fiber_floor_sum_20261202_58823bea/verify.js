// Exact external integer arithmetic; standalone V8 function body.
const ck=(ok,msg)=>{if(!ok)throw Error(msg||"assertion failed")};
const min=(a,b)=>a<b?a:b, max=(a,b)=>a>b?a:b;
function fd(a,m){ck(m>0n);let q=a/m;return a%m<0n?q-1n:q;}
function cd(a,m){return -fd(-a,m)}
function mod(a,m){return a-m*fd(a,m)}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a}
function inv(a,m){let [r,s,u,v]=[m,mod(a,m),0n,1n];while(s){let q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}ck(r===1n);return mod(u,m)}
let calls=0,euclid=0;
function floorSum(n,m,a,b){
 ck(n>=0n&&m>0n);calls++;let ans=0n;
 for(;;){
  euclid++;
  let qa=fd(a,m),qb=fd(b,m);
  ans+=qa*n*(n-1n)/2n+qb*n;
  a-=qa*m;b-=qb*m;
  let y=a*n+b;
  if(y<m)return ans;
  n=y/m;b=y%m;[m,a]=[a,m];
 }
}
function fiber(N,a,M,l,u,t){
 let q=a+M*t;ck(q>0n&&u>=l);
 return fd(u*q,N)-fd(l*q-1n,N);
}
function support(N,a,M,l,u,t0,n){
 ck(N>0n&&M>0n&&u>=l&&n>=0n);
 if(!n)return 0n;
 let q0=a+M*t0;ck(q0>0n);
 let d=u-l;
 let small=d===0n?n:min(n,max(0n,cd(cd(N,d)-q0,M)));
 return floorSum(small,N,u*M,u*q0)-floorSum(small,N,l*M,l*q0-1n)+(n-small);
}
function enumerate(N,a,M,l,u,t0,n){
 let result=[];
 function walk(t,h,c){
  if(c===0n)return;
  if(c===h){for(let j=0n;j<h;j++)result.push(t+j);return}
  ck(h>1n);let z=h/2n, left=support(N,a,M,l,u,t,z);
  ck(left<=c&&c-left<=h-z);
  walk(t,z,left);walk(t+z,h-z,c-left);
 }
 walk(t0,n,support(N,a,M,l,u,t0,n));return result;
}
let fs=0,sc=0,select=0,joint=0,real=0;
for(let m=1n;m<=19n;m++)for(let a=-23n;a<=23n;a+=3n)for(let b=-21n;b<=21n;b+=3n)for(let n=0n;n<=13n;n+=2n){
 let ref=0n;for(let i=0n;i<n;i++)ref+=fd(a*i+b,m);
 ck(floorSum(n,m,a,b)===ref,"floor sum");fs++;
}
for(let N=2n;N<=23n;N++)for(let M=1n;M<=6n;M++)for(let q0=1n;q0<=7n;q0+=2n)for(let l=-5n;l<=6n;l+=2n)for(let d=0n;d<=8n;d+=2n){
 let t0=-2n,a=q0-M*t0,n=13n,u=l+d,got=[],bruteCount=0n;
 for(let i=0n;i<n;i++){
  let t=t0+i,q=a+M*t;
  let brute=0n;for(let x=cd(l*q,N);x<=fd(u*q,N);x++)brute++;
  ck(brute===fiber(N,a,M,l,u,t));
  if(brute>0n){got.push(t);bruteCount++;}
 }
 ck(support(N,a,M,l,u,t0,n)===bruteCount,"support");sc++;
 ck(enumerate(N,a,M,l,u,t0,n).join(",")===got.join(","),"rank enumeration");select++;
 let l2=1n-l,u2=l2+2n;let pairs=got.filter(t=>fiber(N,a,M,l2,u2,t)>0n);
 let other=enumerate(N,a,M,l2,u2,t0,n);let chosen=got.length<=other.length?got:other;
 let filtered=chosen.filter(t=>fiber(N,a,M,l,u,t)>0n&&fiber(N,a,M,l2,u2,t)>0n);
 ck(filtered.join(",")===pairs.join(","),"joint");joint++;
}
// Structured synthetic star with exact linked prime factors. Not a native R85/R87 run.
function model(p,q,pj,qj,M,L,U,rad){
 let N=p*q, a=mod(q,M), t0=cd(L-a,M), n=max(0n,fd(U-a,M)-t0+1n);
 let specs=pj.map((p2,j)=>{
   let Nj=p2*qj[j],g=p2-p, w=M,Q=qj[j],zlo=cd(-rad,w),zhi=fd(rad,w);
   ck(gcd(g*w,N)===1n);
   let c0=mod((Q*g-Nj)*inv(g*w,N),N);
   let t=(q-a)/M;ck(fiber(N,a,M,c0+zlo,c0+zhi,t)>0n,"true factor lost");
   ck(mod(q*c0,N)===0n);real++;
   return {Nj,g,w,Q,zlo,zhi,l:c0+zlo,u:c0+zhi};
 });
 let ss=specs.map(s=>support(N,a,M,s.l,s.u,t0,n));
 let j=ss.reduce((best,c,i)=>c<ss[best]?i:best,0);
 let candidates=enumerate(N,a,M,specs[j].l,specs[j].u,t0,n).filter(t=>specs.every(s=>fiber(N,a,M,s.l,s.u,t)>0n));
 let ref=[];for(let t=t0;t<t0+n;t++)if(specs.every(s=>fiber(N,a,M,s.l,s.u,t)>0n))ref.push(t);
 ck(candidates.join(",")===ref.join(","));
 let factors=candidates.map(t=>a+M*t).filter(v=>v>1n&&v<N&&N%v===0n&&specs.every(s=>{let p2=N/v+s.g;return p2>1n&&s.Nj%p2===0n&&abs(s.Nj/p2-s.Q)<=rad&&mod(s.Nj/p2-s.Q,s.w)===0n}));
 ck(factors.includes(q),"true factor validation");
 return {N:N.toString(),hubCount:n.toString(),individualSupport:ss.map(String),jointCount:String(candidates.length),factors:factors.map(String),hubWindow:[String(L),String(U)],wheel:String(M),radius:String(rad)};
}
function abs(x){return x<0n?-x:x}
let examples=[
 model(101n,107n,[103n,109n],[113n,127n],5n,50n,180n,10n),
 model(1009n,1013n,[1019n,1021n],[1031n,1033n],7n,500n,1500n,14n),
 model(10007n,10009n,[10037n,10039n],[10061n,10067n],11n,5000n,15000n,22n)
];
// 256-bit arithmetic: count of equality constraint q divisible by N/gcd(l,N).
let N=(1n<<127n)-1n,a=13n,M=17n,l=3n,t0=0n,n=1n<<128n;
let root=mod(-a*inv(M,N),N);
let expected=root<n?1n+(n-1n-root)/N:0n;
ck(support(N,a,M,l,l,t0,n)===expected,"large equality count");
return {floorSumCases:fs,supportCases:sc,enumerationCases:select,jointCases:joint,trueFactorCoordinateChecks:real,largeEqualityCount:expected.toString(),examples,floorSumCalls:calls,euclideanLoopIterations:euclid};
