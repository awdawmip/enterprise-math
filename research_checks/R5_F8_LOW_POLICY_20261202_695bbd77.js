function buildLowCertificate(f=8,B=3664){
const F=f+1, groups=[[1,2,8],[3,9],[6,12],[7,13],[0,4,5,10,11,14,15]];
const g214=[[2,8],[3,9],[6,12],[7,13],...[0,1,4,5,10,11,14,15].map(i=>[i])];
const g215=[[1,2],...Array.from({length:16},(_,i)=>i).filter(i=>i!==1&&i!==2).map(i=>[i])];
const g216=Array.from({length:16},(_,i)=>[i]);
const actions=[g214,g215,g216].map((g,j)=>({k:214+j,masks:g.map(a=>a.reduce((m,i)=>m|(1<<i),0))}));
const cheapest=Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>g214.some(a=>a.includes(i)&&a.includes(j))?215:214));
const memo=new Map(),policy=new Map();let nodes=0,hits=0,shortcut=0,cut=0;
function canon(e){let a=e.slice();let pairs=groups.slice(1,4).map(g=>g.map(i=>e[i]).sort((a,b)=>a-b)).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);for(let j=0;j<3;j++)for(let k=0;k<2;k++)a[groups[j+1][k]]=pairs[j][k];let s=groups[4].map(i=>e[i]).sort((a,b)=>a-b);groups[4].forEach((i,k)=>a[i]=s[k]);return a}
function bounds(e){let live=0,m1=F,m2=F,lb=0,sep=[true,true,true];for(let i=0;i<16;i++)if(e[i]<F){live|=1<<i;if(e[i]<m1){m2=m1;m1=e[i]}else if(e[i]<m2)m2=e[i];for(let j=0;j<i;j++)if(e[j]<F){let c=cheapest[i][j];lb=Math.max(lb,c*(2*f+1-e[i]-e[j]));if(c===215)sep[0]=false;if(i===2&&j===1)sep[1]=false}}
let k=sep[0]?214:sep[1]?215:216,t=m2===F?0:2*f+1-m1-m2;return {live,lb,ub:k*t,k,t}}
function key(e,b){return e.join("")+":"+b}
function solve(e,b){e=canon(e);let {live,lb,ub,k,t}=bounds(e);if(ub===0)return true;if(b>=ub){shortcut++;return true}if(b<lb){cut++;return false}let id=key(e,b);if(memo.has(id)){hits++;return memo.get(id)}nodes++;
for(let {k,masks} of actions){if(k>b||masks.some(s=>(s&live)===live))continue;let children=[],seen=new Set();for(let s of masks){let x=canon(e.map((v,i)=>v===F||s>>i&1?v:v+1)),id=x.join("");if(seen.has(id))continue;seen.add(id);children.push({x,...bounds(x)})}children.sort((a,b)=>b.lb-a.lb||b.ub-a.ub);
if(children.every(c=>solve(c.x,b-k))){memo.set(id,true);policy.set(id,k);return true}}
memo.set(id,false);return false}
if(!solve(Array(16).fill(0),B))throw Error("no policy");
const witness={},seen=new Set();let leaves=0,edges=0;
function collect(e,b){e=canon(e);let id=key(e,b);if(seen.has(id))return;seen.add(id);let v=bounds(e);if(v.ub===0){leaves++;return}if(b>=v.ub){witness[id]={repeat:v.k,times:v.t};leaves++;return}
let k=policy.get(id);if(!k)throw Error("missing policy");witness[id]={ask:k};for(let s of actions.find(x=>x.k===k).masks){edges++;collect(e.map((v,i)=>v===F||s>>i&1?v:v+1),b-k)}}
collect(Array(16).fill(0),B);
return {f,B,witness,metrics:{nodes,hits,shortcut,cut,reachable:seen.size,leaves,edges,entries:Object.keys(witness).length}}
}
function verifyLowCertificate(cert, fullSupports){
const f=cert.f,F=f+1,B=cert.B,part={};
const maximal=a=>[...new Set(a.filter(Boolean))].filter(s=>!a.some(t=>s!==t&&(s&t)===s)).sort((a,b)=>a-b);
for(let k of [214,215,216]){let fam=fullSupports[k-214].slice(1);let a=maximal(fam.map(s=>Number(s&65535n))),b=maximal(fam.map(s=>Number((s>>128n)&65535n)));if(a.join()!==b.join())throw Error("two b partitions differ");part[k]=a;for(let i=0;i<16;i++)if(a.filter(s=>s>>i&1).length!==1)throw Error("not partition")}
const expected={214:[260,520,4160,8320,1,2,16,32,1024,2048,16384,32768],215:[6,...Array.from({length:16},(_,i)=>i).filter(i=>i!==1&&i!==2).map(i=>1<<i)],216:Array.from({length:16},(_,i)=>1<<i)};
for(let k of [214,215,216])if(part[k].join()!==expected[k].sort((a,b)=>a-b).join())throw Error("partition "+k);
const permute=(s,p)=>p.reduce((t,i,j)=>t|((s>>j&1)<<i),0);
const generators=[];function swap(a,b){let p=Array.from({length:16},(_,i)=>i);p[a]=b;p[b]=a;return p}
for(let [a,b] of [[3,9],[6,12],[7,13],[0,4],[4,5],[5,10],[10,11],[11,14],[14,15]])generators.push(swap(a,b));
for(let [a,b,c,d] of [[3,9,6,12],[6,12,7,13]]){let p=swap(a,c);p[b]=d;p[d]=b;generators.push(p)}
for(let p of generators)for(let k of [214,215,216])if(part[k].map(s=>permute(s,p)).sort((a,b)=>a-b).join()!==part[k].join())throw Error("symmetry");
function canon(e){let out=e.slice(),pairs=[[3,9],[6,12],[7,13]],single=[0,4,5,10,11,14,15];let pp=pairs.map(([i,j])=>[Math.min(e[i],e[j]),Math.max(e[i],e[j])]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);pairs.forEach(([i,j],k)=>{out[i]=pp[k][0];out[j]=pp[k][1]});let ss=single.map(i=>e[i]).sort((a,b)=>a-b);single.forEach((i,j)=>out[i]=ss[j]);return out}
const seen=new Set();let terminals=0,repeats=0,branches=0,maxCost=0;
function check(e,b){if(b<0)throw Error("negative budget");e=canon(e);let id=e.join("")+":"+b;if(seen.has(id))return;seen.add(id);let live=e.flatMap((v,i)=>v<=f?[i]:[]);if(live.length<=1){terminals++;maxCost=Math.max(maxCost,B-b);return}let row=cert.witness[id];if(!row)throw Error("missing "+id);
if(row.repeat!==undefined){let {repeat:k,times:t}=row;if(!part[k]||!Number.isInteger(t)||t<1||k*t>b)throw Error("bad repeat");for(let x=0;x<live.length;x++)for(let y=x+1;y<live.length;y++){let i=live[x],j=live[y];if(part[k].some(s=>(s>>i&1)&&(s>>j&1))||e[i]+e[j]+t<2*f+1)throw Error("repeat pair fail")}repeats++;maxCost=Math.max(maxCost,B-b+k*t);return}
let k=row.ask;if(!part[k]||k>b)throw Error("bad ask");for(let s of part[k]){branches++;check(e.map((v,i)=>Math.min(F,v+(s>>i&1?0:1))),b-k)}}
check(Array(16).fill(0),B);
for(let k of [223,296]){let masks=fullSupports[k-214].slice(1);if(masks.length!==4)throw Error("high four classes");let p=(h)=>k===223?h>>6:(h>>4)&3;let expect=Array(4).fill(0n);for(let h=0;h<256;h++)expect[p(h)]|=1n<<BigInt(h);if(!expect.every(s=>masks.includes(s)))throw Error("high factor")}
let highWorst=-1,highCases=0;
for(let e1=0;e1<=8;e1++)for(let e2=0;e2<=8-e1;e2++){let r=8-e1-e2,lo=r===8?B:216*(2*r+1);let total=296*(9+e1)+223*(9-e1+e2)+lo;if(total>8335)throw Error("high glue");highWorst=Math.max(highWorst,total);highCases++}
return {verified:true,canonicalStates:seen.size,terminals,repeats,branches,maxLowCost:maxCost,highCases,highWorst}
}
// Load the pinned rebuild checker and call verifyLowCertificate(cert, verify().supports).
