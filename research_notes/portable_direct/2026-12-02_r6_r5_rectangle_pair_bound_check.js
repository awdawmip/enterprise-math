/* R5 split-band rectangle and same-component pair-bound checks.
 * All inputs here synthetic except declared R5 dimensions and prices.
 * No frozen 256x101 center table or threshold-8335 decision is asserted.
 */
'use strict';
function rectangleDP(f,a,b){
 const memo=new Map();
 function V(r,g,h){
  if(r<0)return 0;
  g=Math.min(g,r+1);h=Math.min(h,r+1);
  if(g>r&&h>r)return 0;
  if(g>r)return b*(2*r-h+1);
  if(h>r)return a*(2*r-g+1);
  const k=[r,g,h].join(',');if(memo.has(k))return memo.get(k);
  const x=a+Math.max(V(r,g+1,h),g?V(r-1,g-1,h):V(r,1,h));
  const y=b+Math.max(V(r,g,h+1),h?V(r-1,g,h-1):V(r,g,1));
  const z=Math.min(x,y);memo.set(k,z);return z;
 }
 return {V,memo};
}
function rectangleFormula(f,a,b){
 const lo=Math.min(a,b),hi=Math.max(a,b);
 return Math.max(hi*(f+1)+lo*(2*f+1),hi*(2*f+1)+lo);
}
function assert(ok,msg){if(!ok)throw Error(msg)}
function run(){
 let formulaCases=0,recursiveStates=0;
 for(let a=1;a<=20;a++)for(let b=1;b<=20;b++){
  const d=rectangleDP(12,a,b);
  for(let f=0;f<=12;f++){assert(d.V(f,0,0)===rectangleFormula(f,a,b),'rectangle formula');formulaCases++}
  recursiveStates+=d.memo.size;
 }
 // Same-component pair-bound dominance, arbitrary symmetric least separation
 // cost tables (not a claim every arbitrary table is physically realized).
 let seed=0xabc4127;
 function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
 let samples=0,alivePairs=0,mixedPairs=0;
 for(let t=0;t<5000;t++){
  const F=9, f=8,n=16,m=8;
  const A=Array.from({length:n},()=>rand(10)),B=Array.from({length:m},()=>rand(10));
  const mat=A.map(a=>B.map(b=>Math.min(F,a+b)));
  const R=mat.map(a=>Math.min(...a)),C=B.map((_,j)=>Math.min(...mat.map(a=>a[j])));
  function costs(k){let v=Array.from({length:k},()=>Array(k).fill(Infinity));for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)v[i][j]=v[j][i]=rand(7)===0?Infinity:214+rand(101);return v}
  const L=costs(n),H=costs(m);
  let small=0,full=0;
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(R[i]<F&&R[j]<F)small=Math.max(small,L[i][j]*(2*f+1-R[i]-R[j]));
  for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)if(C[i]<F&&C[j]<F)small=Math.max(small,H[i][j]*(2*f+1-C[i]-C[j]));
  const live=[];for(let i=0;i<n;i++)for(let j=0;j<m;j++)if(mat[i][j]<F)live.push([i,j,mat[i][j]]);
  for(let i=0;i<live.length;i++)for(let j=i+1;j<live.length;j++){
   const [u,v,e]=live[i],[x,y,d]=live[j];
   full=Math.max(full,Math.min(L[u][x],H[v][y])*(2*f+1-e-d));alivePairs++;mixedPairs+=Number(u!==x&&v!==y);
  }
  assert(small===full,'same-component reduction');
  samples++;
 }
 return {formulaCases,recursiveStates,samples,alivePairs,mixedPairs,
  example:{f:8,a:214,b:222,value:rectangleFormula(8,214,222)},pass:true};
}
