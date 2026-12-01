// A3 sparse-probe coherence: exact finite checks, no dependencies.
function run(){
 const eq=(a,b)=>a.every((x,i)=>x===b[i]);
 function assert(ok,m){if(!ok)throw Error(m);}
 function perms(xs){if(!xs.length)return [[]];return xs.flatMap((x,i)=>perms(xs.filter((_,j)=>i!==j)).map(y=>[x,...y]));}
 const G=perms([0,1,2,3]), e=G.findIndex(p=>eq(p,[0,1,2,3])),h=G.findIndex(p=>eq(p,[1,0,2,3])),g=G.findIndex(p=>eq(p,[0,2,1,3]));
 const sign=p=>{let a=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)a+=+(p[i]>p[j]);return a%2?-1:1;};
 const mul=(i,j)=>G.findIndex(p=>eq(p,G[j].map(k=>G[i][k])));
 const inv=i=>G.findIndex((_,j)=>mul(i,j)===e);
 const act=(i,x)=>{let y=Array(4);for(let j=0;j<4;j++)y[G[i][j]]=sign(G[i])*x[j];return y;};
 const rad=x=>Math.max(...x.map(Math.abs));
 const shell=k=>{let out=[];for(let a=-k;a<=k;a++)for(let b=-k;b<=k;b++)for(let c=-k;c<=k;c++){let x=[a,b,c,-a-b-c];if(rad(x)===k)out.push(x);}return out;};
 const type=i=>{let p=G[i],seen=new Set(),c=[];for(let j=0;j<4;j++)if(!seen.has(j)){let k=j,n=0;do{seen.add(k);k=p[k];n++;}while(k!==j);c.push(n);}return c.sort().join("");};
 const F=(k,i)=>BigInt(i===e?16*k*k+2:type(i)==="13"?(k%3===0?2:0):2);
 const both=(k,i)=>BigInt(i===e||i===h?2:0);
 let shells=Array.from({length:9},(_,k)=>k?shell(k):[[0,0,0]]),fixedChecks=0,pointChecks=0;
 for(let k=1;k<=8;k++){assert(shells[k].length===16*k*k+2,"shell count");
 for(let i=0;i<24;i++){let f0=0,f1=0,f01=0;for(let x of shells[k]){let y=act(i,x),a=eq(y,x),b=eq(y,act(h,x));f0+=+a;f1+=+b;f01+=+(a&&b);pointChecks++;}
 assert(BigInt(f0)===F(k,i)&&BigInt(f1)===F(k,mul(h,i))&&BigInt(f01)===both(k,i),"fixed sets");
 fixedChecks++;}}
 // Direct comparison of the two point-state paths, not just group multiplication.
 const memo=new Map();let statePointChecks=0;
 function maskHistogram(k,a,b){let key=[k,a,b].join(",");if(memo.has(key))return memo.get(key);
 let counts=[0n,0n,0n,0n];for(let x of shells[k]){let y=act(a,x),z=act(b,x);let m=(eq(y,z)?1:0)|(eq(act(h,y),z)?2:0);counts[m]++;statePointChecks++;}
 memo.set(key,counts);return counts;}
 const prod=xs=>xs.reduce((p,x)=>p*x,1n);
 function compare(A,B){let hist=[0n,0n,0n,1n],D=[];
 for(let k=1;k<=A.length;k++){let c=maskHistogram(k,A[k-1],B[k-1]),v=[0n,0n,0n,0n];for(let i=0;i<4;i++)for(let j=0;j<4;j++)v[i&j]+=hist[i]*c[j];hist=v;D.push(mul(B[k-1],inv(A[k-1])));}
 let pass=hist[1]+hist[2]+hist[3],total=hist.reduce((x,y)=>x+y,0n);
 let formula=prod(D.map((x,i)=>F(i+1,x)))+prod(D.map((x,i)=>F(i+1,mul(h,x))))-prod(D.map((x,i)=>both(i+1,x)));
 assert(pass===formula,"exact pass count");
 assert((pass===total)===(D.every(x=>x===e)||D.every(x=>x===h)),"universal sparse probe criterion");
 return {pass:pass.toString(),total:total.toString(),hist:hist.map(String)};}
 let prefixCases=0;
 for(let n=1;n<=4;n++)for(let d=1;d<=n;d++)for(let gm=0;gm<24;gm++)for(let gp=0;gp<24;gp++){let q=n-d+1,A=[],B=[];for(let k=1;k<=n;k++){A.push(k>q?gp:e);B.push(k>=q?gm:e);}compare(A,B);prefixCases++;}
 let generalProfileCases=0;
 for(let a=0;a<24;a++)for(let b=0;b<24;b++)for(let c=0;c<24;c++){compare([e,e,e],[a,b,c]);generalProfileCases++;}
 const regression=compare([e,g],[g,g]);assert(regression.pass==="132"&&regression.total==="1188","frozen population");
 assert(eq(act(g,[1,-1,0,0]),[-1,0,1,0]),"frozen witness");
 const synchronization=compare([e,h],[h,h]);assert(synchronization.pass==="164"&&synchronization.total==="1188","synchronization");
 const marker=[1,0,-1,0];assert(!eq(act(h,marker),marker),"single marker distinguishes H");
 return {status:"PASS",fixedChecks,pointChecks,prefixCases,generalProfileCases,statePointChecks,regression,synchronization,domain:"1..8 shells for fixed sets; n<=4 all prefix depth/aligner pairs; all 24^3 three-shell relative profiles",arithmetic:"exact integer point operations and BigInt counts; masks intersect globally"};}

// Actual code-mode result:
// {"status":"PASS","fixedChecks":192,"pointChecks":78720,"prefixCases":5760,"generalProfileCases":13824,"statePointChecks":271152,"regression":{"pass":"132","total":"1188","hist":["1056","132","0","0"]},"synchronization":{"pass":"164","total":"1188","hist":["1024","128","32","4"]},"domain":"1..8 shells for fixed sets; n<=4 all prefix depth/aligner pairs; all 24^3 three-shell relative profiles","arithmetic":"exact integer point operations and BigInt counts; masks intersect globally"}
