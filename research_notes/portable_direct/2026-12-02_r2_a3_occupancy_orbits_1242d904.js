// A3 signed-S4 shell orbit/occupancy certificate; exact integer/BigInt arithmetic.
// Run as function body in JS, returning the result below. No external I/O.
const G=[];function perm(a,b=[]){if(!a.length)G.push(b);else a.forEach((v,i)=>perm(a.filter((_,j)=>i!==j),[...b,v]))}perm([0,1,2,3]);
const key=p=>p.join(""),ix=new Map(G.map((p,i)=>[key(p),i])),e=ix.get("0123"),h=ix.get("1023"),c4=ix.get("1230"),c3=ix.get("1203");
const mul=(a,b)=>ix.get(key(G[a].map((_,i)=>G[a][G[b][i]]))),sign=G.map(p=>(p.flatMap((v,i)=>p.slice(i+1).filter(w=>v>w)).length%2?-1:1)),act=(g,x)=>{let y=[];G[g].forEach((v,i)=>y[v]=sign[g]*x[i]);return y};
function group(gs){let a=new Set([e]);for(let v of a)for(let g of gs)a.add(mul(g,v));return [...a]}
const Ls=[[e],group([h]),group([c4]),group([c3])];
function cosets(L){let seen=new Set(),reps=[],lookup=new Map();for(let g=0;g<24;g++)if(!seen.has(g)){let j=reps.length;reps.push(g);for(let l of L){let a=mul(g,l);seen.add(a);lookup.set(a,j)}}return {reps,lookup}}
const C=Ls.map(cosets);
function histogram(n,step){let seen=new Set(),out={};for(let i=0;i<n;i++)if(!seen.has(i)){let a=new Set([i]);for(let x of a)for(let y of step(x))a.add(y);for(let x of a)seen.add(x);out[a.size]=(out[a.size]||0)+1}return out}
function pred(k,gens){let weights=[(16*(k*k-1)-8*Number(k%3===0))/24,1,1,Number(k%3===0)],out={};if(!weights.every(Number.isSafeInteger))throw Error("multiplicity");C.forEach(({reps,lookup},i)=>{let a=histogram(reps.length,j=>gens.map(g=>lookup.get(mul(g,reps[j]))));for(let [l,v] of Object.entries(a))if(weights[i])out[l]=(out[l]||0)+v*weights[i]});return out}
function shell(k){let p=[];for(let a=-k;a<=k;a++)for(let b=-k;b<=k;b++)for(let c=-k;c<=k;c++){let d=-a-b-c;if(Math.max(Math.abs(a),Math.abs(b),Math.abs(c),Math.abs(d))===k)p.push([a,b,c,d])}return p}
function coeff(a,m){let p=Array(m+1).fill(0n);p[0]=1n;for(let [l,c] of Object.entries(a)){l=Number(l);for(let i=0;i<c;i++)for(let j=m;j>=l;j--)p[j]+=p[j-l]}return p[m]}
function choose(n,m){let a=1n;for(let i=1;i<=m;i++)a=a*BigInt(n-i+1)/BigInt(i);return a}
let checks=0,orbitchecks=0,ex=[],subsetChecks=0;
for(let k=1;k<=12;k++){let s=shell(k),lookup=new Map(s.map((x,i)=>[x.join(","),i])),maps=G.map((_,g)=>s.map(x=>lookup.get(act(g,x).join(","))));for(let d=0;d<24;d++){let hd=mul(h,d);for(let gens of [[d],[hd],[d,h]]){let a=pred(k,gens),b=histogram(s.length,i=>gens.map(g=>maps[g][i]));if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({k,gens,a,b}));checks++;orbitchecks+=s.length}
if(k<=3&&d===ix.get("0213")){let m=Math.floor(s.length/2);ex.push({k,n:s.length,m,D:pred(k,[d]),hD:pred(k,[hd]),joint:pred(k,[d,h]),pass:(coeff(pred(k,[d]),m)+coeff(pred(k,[hd]),m)-coeff(pred(k,[d,h]),m)).toString(),total:choose(s.length,m).toString()})}
if(k===1&&d===ix.get("0213")){let counts=Array(19).fill(0n);for(let mask=0;mask<1<<18;mask++){let m=0,imD=0,imHD=0;for(let i=0;i<18;i++)if(mask&(1<<i)){m++;imD|=1<<maps[d][i];imHD|=1<<maps[hd][i]}if(imD===mask||imHD===mask)counts[m]++;subsetChecks++}for(let m=0;m<=18;m++)if(counts[m]!==coeff(pred(k,[d]),m)+coeff(pred(k,[hd]),m)-coeff(pred(k,[d,h]),m))throw Error("subset count")}
}}
return {checks,orbitchecks,subsetChecks,examples:ex};
