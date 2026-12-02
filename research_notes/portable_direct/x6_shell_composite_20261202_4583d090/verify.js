// Independent exact integer verification of static X6 shell/depth observer; no new native dynamics.
(()=>{
"use strict";
function ceilDiv(a,b){return (a+b-1n)/b;}
function divisors(m){let ds=[];for(let d=1n;d*d<=m;d++)if(m%d===0n){ds.push(d);if(d*d!==m)ds.push(m/d);}return ds;}
function threshold(m,ds=divisors(m)){
  let best=null,witness=null;
  for(const d of ds){
    const q=m/d;let k;
    if(d%2n===1n){if(q%2n===0n)continue;let v=ceilDiv(3n*d,q);if(v%2n===0n)v++;k=q*v;}
    else{const u=q%2n===0n?q:2n*q;k=u*ceilDiv(3n*d,u);}
    const H=ceilDiv(k+3n*d,6n);
    if(best===null||H<best){best=H;witness=[d,k];}
  }
  if(best===null)throw Error("no threshold");
  return {H:best,witness};
}
function observer(x,y,z){const a=Math.min(x,y,z);return [x-a,y-a,z-a];}
function verifyWitness(m,H,d,k){
  let S=-(k+3n*d)/2n, x=[-H,-H,-H],rem=S+3n*H;
  for(let i=0;i<3;i++){const add=rem<2n*H-d?rem:2n*H-d;x[i]+=add;rem-=add;}
  const y=x.map(a=>a+d),sum=v=>v.reduce((a,b)=>a+b,0n),norm=v=>v.reduce((a,b)=>a+b*b,0n);
  if(rem!==0n||x.some(a=>a< -H||a>H)||y.some(a=>a< -H||a>H)||sum(x)>0n||sum(y)>0n||(norm(y)-norm(x))%m!==0n||norm(y)===norm(x))throw Error("bad witness "+m);
}
let boxChecks=0,points=0,depthChecks=0,differencePairs=0,thresholdChecks=0,powerChecks=0,witnessChecks=0;const minima=[];
const ts=Array.from({length:513},(_,m)=>m?threshold(BigInt(m)):null);
for(let m=1;m<=512;m++){const {H,witness}=ts[m];verifyWitness(BigInt(m),H,...witness);witnessChecks++;}
for(let H=1;H<=16;H++){
  let groups=new Map(),depth=new Set();
  for(let x=-H;x<=H;x++)for(let y=-H;y<=H;y++)for(let z=-H;z<=H;z++){
    const r=observer(x,y,z),b=+(x+y+z>0),n=x*x+y*y+z*z,key=r.join(",")+":"+b,h=Math.min(x,y,z),k=key+":"+((h%(H+1)+H+1)%(H+1));points++;
    if(depth.has(k))throw Error("depth collision");depth.add(k);depthChecks++;
    if(!groups.has(key))groups.set(key,[]);groups.get(key).push(n);
  }
  let diffs=new Set();for(const g of groups.values())for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++){let d=Math.abs(g[i]-g[j]);if(d===0)throw Error("equal full shell with same sign");diffs.add(d);differencePairs++;}
  let min=null;for(let m=1;m<=512;m++){
    const collision=[...diffs].some(d=>d%m===0);
    if(collision!==(ts[m].H<=BigInt(H)))throw Error("threshold mismatch H="+H+" M="+m);
    boxChecks++;if(!collision&&min===null)min=m;
  }
  minima.push([H,min]);
}
function gcd(a,b){while(b){[a,b]=[b,a%b];}return a;}
for(let m=1;m<=512;m++){
  let dBest=Infinity;for(let d=1;d<=m*2;d++){let g=gcd(d,m);const q=m/g;if(d%2&&q%2===0)continue;let k=3*d;while(k%q!==0)k+=2;dBest=Math.min(dBest,Math.ceil((k+3*d)/6));if(d>dBest)break;}
  if(BigInt(dBest)!==ts[m].H)throw Error("divisor reduction mismatch "+m);thresholdChecks++;
}
const powers=[];
for(let w=1;w<=64;w++){
  const m=1n<<BigInt(w),ds=Array.from({length:w+1},(_,j)=>1n<<BigInt(j)),a=threshold(m,ds).H;let b;
  if(w<=2)b=2n;else if(w===3)b=3n;else if(w%2===0)b=ceilDiv(7n*(1n<<BigInt((w-4)/2)),3n);else b=ceilDiv(11n*(1n<<BigInt((w-5)/2)),3n);
  if(a!==b)throw Error("power threshold mismatch "+w);powerChecks++;if(w<=16)powers.push([w,String(a)]);
}
return {boxChecks,points,depthChecks,differencePairs,thresholdChecks,powerChecks,witnessChecks,minima,powers};
})()
