// A3 signed-S4 bulk occupancy: exact order/residue and union cross-check.
const perms=[];
function build(a=[]){if(a.length===4){perms.push(a);return;}for(let i=0;i<4;i++)if(!a.includes(i))build([...a,i]);}build();
const key=a=>a.join(","), e=[0,1,2,3], h=[1,0,2,3], mul=(a,b)=>b.map(i=>a[i]);
function order(g){let u=e;for(let i=1;i<=4;i++){u=mul(g,u);if(key(u)===key(e))return i;}throw Error("order");}
function act(g,x){let inv=0,y=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(g[i]>g[j])inv++;for(let i=0;i<4;i++)y[g[i]]=inv%2?-x[i]:x[i];return y;}
function shell(k){let out=[];for(let a=-k;a<=k;a++)for(let b=-k;b<=k;b++)for(let c=-k;c<=k;c++){let d=-a-b-c;if(Math.max(Math.abs(a),Math.abs(b),Math.abs(c),Math.abs(d))===k)out.push([a,b,c,d]);}return out;}
function hist(pts,gens){let ix=new Map(pts.map((x,i)=>[key(x),i])), seen=new Set(), out={};for(let i=0;i<pts.length;i++){if(seen.has(i))continue;let q=[i];seen.add(i);for(let j=0;j<q.length;j++)for(let g of gens){let v=ix.get(key(act(g,pts[q[j]])));if(v===undefined)throw Error("not closed");if(!seen.has(v)){seen.add(v);q.push(v);}}out[q.length]=(out[q.length]||0)+1;}return out;}
function polys(hist,N){let a=Array(N+1).fill(0n);a[0]=1n;let used=0;for(const [s0,c] of Object.entries(hist)){let s=+s0;for(let i=0;i<c;i++){for(let j=used;j>=0;j--)a[j+s]+=a[j];used+=s;}}if(used!==N)throw Error("bad hist");return a;}
function choose(n,r){if(!Number.isInteger(r)||r<0||r>n)return 0n;r=Math.min(r,n-r);let v=1n;for(let i=1;i<=r;i++)v=v*BigInt(n-r+i)/BigInt(i);return v;}
function F(N,d,f,m){let v=0n;for(let j=0;j<=f;j++)v+=choose(f,j)*choose((N-f)/d,(m-j)/d);return v;}
function fixed(k,d){return d===3?(k%3===0?2:0):2;}
let pairs={},cycleChecks=0,coeffChecks=0,jointChecks=0,unionChecks=0,blindChecks=0,globalExample=null;
for(let D of perms){if(key(D)===key(e)||key(D)===key(h))continue;let a=order(D),b=order(mul(h,D)),k=[a,b].sort().join("-");pairs[k]=(pairs[k]||0)+1;}
for(let k=1;k<=6;k++){let pts=shell(k),N=pts.length;if(N!==16*k*k+2)throw Error("shell census");for(let D of perms){if(key(D)===key(e)||key(D)===key(h))continue;let E=mul(h,D),a=order(D),b=order(E),fa=fixed(k,a),fb=fixed(k,b),ha=hist(pts,[D]),hb=hist(pts,[E]),hj=hist(pts,[D,E]);for(let [x,d,f] of [[ha,a,fa],[hb,b,fb]]){if((x[1]||0)!==f||x[d]!==((N-f)/d)||Object.keys(x).some(v=>+v!==1&&+v!==d))throw Error("cycle "+k+":"+key(D));cycleChecks++;}
let pa=polys(ha,N),pb=polys(hb,N),pj=polys(hj,N);
if(a===2&&b===2){if(hj[2]!==3||hj[4]!==((N-6)/4)||Object.keys(hj).length!==2)throw Error("V4");jointChecks++;}
for(let m=0;m<=N;m++){if(pa[m]!==F(N,a,fa,m)||pb[m]!==F(N,b,fb,m))throw Error("coeff");coeffChecks+=2;let u=pa[m]+pb[m]-pj[m],lo=pa[m]>pb[m]?pa[m]:pb[m];if(u<lo||u>pa[m]+pb[m])throw Error("union");unionChecks++;let blind=([a,b].sort().join("-")==="3-4"&&k%3!==0&&(m%12===7||m%12===11));if((u===0n)!==blind)throw Error("blind "+[k,key(D),m,a,b]);blindChecks++;}
if(a===3&&b===4&&k===1&&!globalExample){globalExample={D:key(D),k1:1,m1:3,F_D:String(pa[3]),F_hD:String(pb[3]),F_intersection:String(pj[3])};}
if(globalExample&&key(D)===globalExample.D&&k===2){Object.assign(globalExample,{k2:2,m2:4,G_D:String(pa[4]),G_hD:String(pb[4]),G_intersection:String(pj[4])});}
}}
return {pairs,cycleChecks,coeffChecks,jointChecks,unionChecks,blindChecks,globalExample};