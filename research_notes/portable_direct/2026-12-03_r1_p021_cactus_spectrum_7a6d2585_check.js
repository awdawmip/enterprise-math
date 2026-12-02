// P021 exact integer bounded synthetic verification; run in code mode with new Function(content)().

function assert(x,m){if(!x)throw Error(m)}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){const t=a%b;a=b;b=t}return a}
function spectrumKey(a){return [...new Set(a)].sort((x,y)=>x-y).join(",")}
function hist(a){let m=new Map();for(const x of a)m.set(x,(m.get(x)||0)+1);return [...m].sort((a,b)=>a[0]-b[0]).map(x=>x.join(":")).join(",")}
function makeCycles(n,m,L,U){
 const N=n+m, K=n*m,root=Array.from({length:N},(_,i)=>i),adj=Array.from({length:N},()=>[]),chords=[];
 function find(x){while(root[x]!==x)x=root[x];return x}
 for(let k=0;k<K;k++)if(U[k]>L[k]){
  const u=Math.floor(k/m),v=n+k%m,a=find(u),b=find(v);
  if(a!==b){root[a]=b;adj[u].push([v,k,1]);adj[v].push([u,k,-1])}else chords.push(k);
 }
 const cycles=chords.map(k=>{
  const u=Math.floor(k/m),v=n+k%m, c=Array(K).fill(0);c[k]=1;
  function dfs(x,prev){if(x===u)return true;for(const [y,e,sgn] of adj[x])if(y!==prev&&dfs(y,x)){c[e]=sgn;return true}return false}
  assert(dfs(v,-1),"no tree return");return c;
 });
 const cactus=Array.from({length:K},(_,k)=>cycles.filter(c=>c[k]!==0).length).every(x=>x<=1);
 return {cycles,chords,cactus};
}
function margin(n,m,b){let r=Array(n).fill(0),c=Array(m).fill(0);b.forEach((v,k)=>{r[Math.floor(k/m)]+=v;c[k%m]+=v});return r.join(",")+"|"+c.join(",")}
function allMatrices(L,U,visit){let b=L.slice();function rec(k){if(k===b.length){visit(b.slice());return}for(b[k]=L[k];b[k]<=U[k];b[k]++)rec(k+1)}rec(0)}
function reconstructed(B,L,U,cyc){
 let b=B.slice(),out=[];
 function rec(i){if(i===cyc.chords.length){if(b.every((x,k)=>x>=L[k]&&x<=U[k]))out.push(b.slice());return}
  const k=cyc.chords[i],c=cyc.cycles[i];for(let t=L[k]-B[k];t<=U[k]-B[k];t++){for(let e=0;e<b.length;e++)b[e]+=t*c[e];rec(i+1);for(let e=0;e<b.length;e++)b[e]-=t*c[e]}
 }
 rec(0);return out
}
function cactusSpectrum(B,L,U,cycles,w){
 const base=B.reduce((s,x,k)=>s+x*w[k],0);let lo=base,terms=[],zeroFactor=1;
 for(const c of cycles){let a=-Infinity,b=Infinity,z=0;
  c.forEach((x,k)=>{if(x===1){a=Math.max(a,L[k]-B[k]);b=Math.min(b,U[k]-B[k])}if(x===-1){a=Math.max(a,B[k]-U[k]);b=Math.min(b,B[k]-L[k])}z+=x*w[k]});
  assert(Number.isFinite(a)&&Number.isFinite(b)&&a<=0&&b>=0,"interval");
  lo+=Math.min(a*z,b*z);if(z===0)zeroFactor*=b-a+1;else if(b>a)terms.push([Math.abs(z),b-a]);
 }
 terms.sort((a,b)=>a[0]-b[0]);let S=0,G=0,g=0,vals=Array(zeroFactor).fill(lo);
 for(const [d,M] of terms){G=Math.max(G,d-S);g=gcd(g,d);S+=d*M;let next=[];for(const x of vals)for(let t=0;t<=M;t++)next.push(x+d*t);vals=next}
 function witness(target){if(target<lo||target>lo+S||g===0)return target===lo;if(G!==g||(target-lo)%g!==0)return null;let x=target-lo,s=S;for(let i=terms.length-1;i>=0;i--){let [d,M]=terms[i];s-=d*M;let t=Math.max(0,Math.ceil((x-s)/d));if(t>M)return false;x-=t*d;if(x<0||x>s)return false}return x===0}
 return {vals,lo,hi:lo+S,g,G,witness,terms};
}
function checkCase(n,m,L,U,out,profiles){
 const cy=makeCycles(n,m,L,U),groups=new Map();allMatrices(L,U,b=>{let k=margin(n,m,b);if(!groups.has(k))groups.set(k,[]);groups.get(k).push(b);out.matrices++});out.supports++;if(cy.cactus)out.cactusSupports++;
 for(const bs of groups.values()){out.groups++;let B=bs[0],rec=reconstructed(B,L,U,cy);assert(rec.length===bs.length&&new Set(rec.map(b=>b.join(","))).size===bs.length&&rec.every(b=>margin(n,m,b)===margin(n,m,B)),"rank reconstruction");out.rankChecks++;
 if(!cy.cactus)continue;out.cactusGroups++;
 for(const [l,r] of profiles){let w=Array.from({length:n*m},(_,k)=>l[Math.floor(k/m)]*r[k%m]),a=bs.map(b=>b.reduce((s,x,k)=>s+x*w[k],0)),z=cactusSpectrum(B,L,U,cy.cycles,w);assert(hist(a)===hist(z.vals),"histogram");let v=[...new Set(a)].sort((x,y)=>x-y),G=0,g=0;for(let i=1;i<v.length;i++){G=Math.max(G,v[i]-v[i-1]);g=gcd(g,v[i]-v[i-1])}assert(z.lo===v[0]&&z.hi===v[v.length-1]&&z.G===G&&z.g===g,"gap/gcd/endpoints");out.spectrumChecks++;if(g&&G>g)out.holey++;if(g&&G===g){out.gapless++;for(let x=z.lo;x<=z.hi;x+=g){assert(z.witness(x)===true,"greedy witness");out.witnessChecks++}}}
 }
}
function run(){
 const out={supports:0,cactusSupports:0,matrices:0,groups:0,rankChecks:0,cactusGroups:0,spectrumChecks:0,holey:0,gapless:0,witnessChecks:0,subsetSumChecks:0};
 const prof=(n,m)=>[[Array.from({length:n},(_,i)=>i+1),Array.from({length:m},(_,j)=>j+1)],[Array.from({length:n},(_,i)=>i*i),Array.from({length:m},(_,j)=>2*j+1)],[Array.from({length:n},(_,i)=>(3*i+2)%5),Array.from({length:m},(_,j)=>(j*j+3)%7)],[Array(n).fill(2),Array(m).fill(3)]];
 for(const [n,m,cap] of [[2,2,2],[2,3,2],[3,3,1]]){
  let K=n*m,U=Array(K).fill(0),L=Array(K).fill(0);function rec(k){if(k===K){checkCase(n,m,L,U,out,prof(n,m));return}for(U[k]=0;U[k]<=cap;U[k]++)rec(k+1)}rec(0)
 }
 // Nonzero lower bounds and two 4-cycles sharing a row vertex.
 const n=3,m=4,K=n*m,mask=[1,1,1,1,1,1,0,0,0,0,1,1]; 
 for(let t=0;t<32;t++){let L=mask.map((x,k)=>x*((t+k*3)%4===0?1:0)),U=L.map((x,k)=>x+mask[k]*(1+(t+k)%2));checkCase(n,m,L,U,out,prof(n,m))}
 // Exhaust all small subset-sum encodings: independent 2x2 positive blocks.
 for(let k=1;k<=5;k++){let w=Array(k).fill(1);function rec(i){if(i<k){for(w[i]=1;w[i]<=5;w[i]++)rec(i+1);return}let n=2*k,m=n,L=Array(n*m).fill(0),U=L.slice(),B=L.slice(),l=[],r=[];for(let j=0;j<k;j++){let a=2*j,b=a+1;l.push(1,2);r.push(1,1+w[j]);for(let x of [a,b])for(let y of [a,b])U[x*m+y]=1;B[a*m+b]=B[b*m+a]=1}let cy=makeCycles(n,m,L,U),z=cactusSpectrum(B,L,U,cy.cycles,Array.from({length:n*m},(_,i)=>l[Math.floor(i/m)]*r[i%m])),base=w.reduce((s,x)=>s+3+x,0),a=[];for(let b=0;b<2**k;b++){let x=base;for(let j=0;j<k;j++)if((b>>j)&1)x+=w[j];a.push(x)}assert(cy.cactus&&hist(a)===hist(z.vals),"subset sum reduction");out.subsetSumChecks++}rec(0)}
 return out
}
return run();
