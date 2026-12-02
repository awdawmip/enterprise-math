(function(){
// POWER portable exact lag/run support checker. All scientific arithmetic BigInt.
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
function floor(a,m){if(m<=0n)throw Error("denominator");let q=a/m;return a%m<0n?q-1n:q;}
const ceil=(a,m)=>-floor(-a,m);
let fsCalls=0,fsSteps=0,edgeCalls=0;
function fs(n,m,A,B){
 if(n<0n||m<=0n)throw Error("floor sum domain");
 fsCalls++;let ans=0n;
 for(;;){fsSteps++;let a=floor(A,m),b=floor(B,m);ans+=a*n*(n-1n)/2n+b*n;A-=a*m;B-=b*m;
  let y=A*n+B;if(y<m)return ans;let nn=y/m,bb=y%m;[n,m,A,B]=[nn,A,m,bb];
 }
}
// Count integer points in moving interval [ (L+Ai)/N, (U+Ci)/N ].
// Here C>=A. Truncate prefix where interval is empty.
function intervalMass(n,N,A,L,C,U){
 if(n<=0n)return 0n;if(C<A)throw Error("slope ordering");
 let j=0n;if(U<L){if(C===A)return 0n;j=ceil(L-U,C-A);if(j>=n)return 0n;}
 return fs(n-j,N,C,U+C*j)-fs(n-j,N,A,L+A*j-1n);
}
function shortLen(N,M,Q,H,l,u){
 let d=u-l;if(d<0n||M<=0n||Q<=0n||H<0n)throw Error("domain");
 return d===0n?H:min(H,max(0n,ceil(ceil(N,d)-Q,M)));
}
function support(N,M,Q,H,l,u){
 let h=shortLen(N,M,Q,H,l,u);
 return intervalMass(h,N,l*M,l*Q,u*M,u*Q)+(H-h);
}
function at(N,q,l,u){return floor(u*q,N)>=ceil(l*q,N)?1n:0n;}
function lag(N,M,Q,H,l,u,g){
 if(g<0n)throw Error("lag");if(g>=H)return 0n;if(g===0n)return support(N,M,Q,H,l,u);
 let h=shortLen(N,M,Q,H,l,u),n=max(0n,h-g),end=H-g,ans=0n,A=l*M,C=u*M;
 // Unique x at both short positions. Their integer difference is one of floor/ceil(A*g/N).
 let lo=floor(A*g,N),hi=ceil(A*g,N);
 for(let d=lo;d<=hi;d++){
  let L=l*Q+max(0n,A*g-N*d),U=u*Q+min(0n,C*g-N*d);
  ans+=intervalMass(n,N,A,L,C,U);
 }
 // i short, i+g long.
 let b=min(h,end);if(b>n)ans+=support(N,M,Q+M*n,b-n,l,u);
 // both long.
 if(end>h)ans+=end-h;
 return ans;
}
function edges(N,M,Q,H,l,u){
 edgeCalls++;if(H<=1n)return 0n;
 let s=support(N,M,Q,H,l,u),j=lag(N,M,Q,H,l,u,1n);
 return 2n*(s-j)-at(N,Q,l,u)-at(N,Q+M*(H-1n),l,u);
}
function runs(N,M,Q,H,l,u){
 if(H===0n)return [];
 let changes=[];
 function rec(a,b,c){if(!c)return;if(b-a===1n){if(c!==1n)throw Error("bad edge count");changes.push(a);return;}
  let m=(a+b)/2n,cl=edges(N,M,Q+M*a,m-a+1n,l,u);if(cl>c)throw Error("edge partition");
  rec(a,m,cl);rec(m,b,c-cl);
 }
 rec(0n,H-1n,edges(N,M,Q,H,l,u));let s=at(N,Q,l,u),p=0n,out=[];
 for(let e of changes){if(s)out.push([p,e]);p=e+1n;s=1n-s;}if(s)out.push([p,H-1n]);return out;
}
function intersect(a,b){let i=0,j=0,c=[];while(i<a.length&&j<b.length){let L=max(a[i][0],b[j][0]),U=min(a[i][1],b[j][1]);if(L<=U)c.push([L,U]);if(a[i][1]<b[j][1])i++;else j++;}return c;}
const js=x=>JSON.stringify(x,(_,v)=>typeof v==="bigint"?v.toString():v);
function eq(a,b,label){if(js(a)!==js(b))throw Error(label+" "+js(a)+" != "+js(b));}
function directRuns(a){let r=[],s=null;for(let i=0;i<a.length;i++){if(a[i]&&s===null)s=i;if(!a[i]&&s!==null){r.push([BigInt(s),BigInt(i-1)]);s=null;}}if(s!==null)r.push([BigInt(s),BigInt(a.length-1)]);return r;}
function verify(){
 let cases=0,lagCases=0,runCases=0,edgeCases=0,jointCases=0;
 for(let N=1n;N<=19n;N++)for(let M=1n;M<=4n;M++)for(let Q=1n;Q<=7n;Q+=2n)for(let l=-5n;l<=5n;l+=2n)for(let d=0n;d<=6n;d+=2n){
  let H=13n,u=l+d,A=[];for(let i=0n;i<H;i++)A.push(at(N,Q+M*i,l,u));
  eq(support(N,M,Q,H,l,u),A.reduce((a,b)=>a+b,0n),"support");cases++;
  for(let g=0n;g<=H+1n;g++){let s=0n;for(let i=0n;i+g<H;i++)s+=A[Number(i)]*A[Number(i+g)];
   eq(lag(N,M,Q,H,l,u,g),s,"lag");lagCases++;}
  let r=runs(N,M,Q,H,l,u);eq(r,directRuns(A),"runs");runCases++;
  let e=0n;for(let i=1;i<A.length;i++)if(A[i]!==A[i-1])e++;
  eq(edges(N,M,Q,H,l,u),e,"edges");edgeCases++;
  let l2=2n-l,u2=l2+(d+1n)%7n,B=[];for(let i=0n;i<H;i++)B.push(at(N,Q+M*i,l2,u2));
  eq(intersect(r,runs(N,M,Q,H,l2,u2)),directRuns(A.map((v,i)=>v*B[i])),"joint");jointCases++;
 }
 let N=(1n<<127n)-1n,Q=ceil(N,3n),U=ceil(2n*N,3n)-1n,H=U-Q+1n;
 let A=runs(N,1n,Q,H,1n,2n),B=runs(N,1n,Q,H,2n,3n),I=intersect(A,B);
 eq(A,[[ceil(N,2n)-Q,H-1n]],"large A");eq(B,[[0n,floor(N,2n)-Q]],"large B");eq(I,[],"large joint");
 const a=support(N,1n,Q,H,1n,2n),b=support(N,1n,Q,H,2n,3n);
 return {cases,lagCases,runCases,edgeCases,jointCases,fsCalls,fsSteps,edgeCalls,large:{N,Q,U,H,a,b,A,B,I},failures:0};
}
return verify();
})()
