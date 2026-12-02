// Exact finite colored-shell isomorphism certificate; return JSON when executed as a function body.
// Frozen FCC/HCP adjacency from C6 checker; no continuum or native-BRC execution.
const dirs=[];for(let k=0;k<3;k++)for(let a of [-1,1])for(let b of [-1,1]){let v=[0,0,0],j=[0,1,2].filter(x=>x!==k);v[j[0]]=a;v[j[1]]=b;dirs.push(v)}
const tri=[[1,0],[-1,0],[0,1],[0,-1],[1,-1],[-1,1]];
const fcc=p=>dirs.map(d=>p.map((x,i)=>x+d[i]));
const hcp=([i,j,k])=>[...tri.map(([a,b])=>[i+a,j+b,k]),...[-1,1].flatMap(d=>(k%2===0?[[0,0],[-1,0],[0,-1]]:[[0,0],[1,0],[0,1]]).map(([a,b])=>[i+a,j+b,k+d]))];
const key=p=>p.join(","),pt=k=>k.split(",").map(Number),pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
const assert=(x,msg)=>{if(!x)throw Error(msg)};
function ball(fn,a,R){let ds=new Map([[key(a),0]]),q=[a];for(let i=0;i<q.length;i++){let p=q[i],d=ds.get(key(p));if(d===R)continue;for(let v of fn(p))if(!ds.has(key(v))){ds.set(key(v),d+1);q.push(v)}}return ds}
function connected(fn,sites){if(!sites.size)return true;let q=[sites.values().next().value],seen=new Set(q);for(let i=0;i<q.length;i++)for(let k of fn(pt(q[i])).map(key))if(sites.has(k)&&!seen.has(k)){seen.add(k);q.push(k)}return seen.size===sites.size}
function templ(fn,U,kind){let sets=U.map(v=>new Set(fn(v).map(key))),hidden=new Set(U.map(key)),V=[...new Set(sets.flatMap(s=>[...s]))].filter(v=>!hidden.has(v)).sort(),adj=V.map(v=>new Set(fn(pt(v)).map(key).map(k=>V.indexOf(k)).filter(i=>i>=0))),mask=V.map(v=>sets.reduce((s,a,i)=>s+(a.has(v)?1<<i:0),0)),col=mask.map(pop);
let D=col.reduce((s,c)=>s+c,0);assert(D===({edge:22,pair:24,triangle:30})[kind],"boundary");
assert(connected(fn,new Set(V)),"shell connectivity");
for(let i=0;i<V.length;i++)for(let j of adj[i])assert(adj[j].has(i),"symmetry");
let cavity=new Set([...hidden,...V]),C=new Set([...cavity].flatMap(k=>fn(pt(k)).map(key)).filter(k=>!cavity.has(k)));
let realized=connected(fn,cavity)&&connected(fn,C)&&[...cavity].every(k=>fn(pt(k)).some(p=>C.has(key(p)))===!hidden.has(k));
return {U,V,adj,mask,col,kind,realized,occupied:C.size}}
function sig(t){return t.col.map((c,i)=>[c,t.adj[i].size,[...t.adj[i]].map(j=>t.col[j]).sort().join("")].join(":")).sort().join("|")}
function isos(a,b){let n=a.V.length;if(n!==b.V.length||a.U.length!==b.U.length||sig(a)!==sig(b))return {count:0,bad:0};let ca=a.col.map(String),cb=b.col.map(String);for(let i=0;i<n;i++){const sig=(t,c)=>c.map((v,j)=>v+"|"+[...t.adj[j]].map(k=>c[k]).sort().join(","));let sa=sig(a,ca),sb=sig(b,cb),keys=[...new Set([...sa,...sb])].sort();let na=sa.map(x=>keys.indexOf(x)),nb=sb.map(x=>keys.indexOf(x));if(na.slice().sort((a,b)=>a-b).join(",")!==nb.slice().sort((a,b)=>a-b).join(","))return {count:0,bad:0};let stable=new Set([...na,...nb]).size===new Set([...ca,...cb]).size;ca=na;cb=nb;if(stable)break}
let opts=ca.map(c=>cb.map((v,i)=>v===c?i:-1).filter(i=>i>=0)),f=Array(n).fill(-1),count=0,bad=0;let perms=a.U.length===2?[[0,1],[1,0]]:[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function visit(O){if(!O.length){count++;if(!perms.some(p=>a.mask.every((x,i)=>p.reduce((s,j,k)=>s+(x>>k&1?1<<j:0),0)===b.mask[f[i]])))bad++;return}let k=0;for(let i=1;i<O.length;i++)if(O[i][1].length<O[k][1].length)k=i;let [v,choices]=O[k];for(let w of choices){f[v]=w;let next=O.filter((_,i)=>i!==k).map(([u,ls])=>[u,ls.filter(s=>s!==w&&a.adj[v].has(u)===b.adj[w].has(s))]);if(next.every(x=>x[1].length))visit(next);f[v]=-1}}
visit(opts.map((ls,i)=>[i,ls]));return {count,bad}}
let all=[];for(let [world,fn,roots] of [["FCC",fcc,[[0,0,0]]],["HCP",hcp,[[0,0,0],[0,0,1]]]])for(let a of roots){
let N=fn(a),S=new Set(N.map(key));assert(S.size===12&&connected(fn,S),"root shell");
for(let [b,d] of ball(fn,a,3))if(d>=1)all.push({...templ(fn,[a,pt(b)],d===1?"edge":"pair"),world,d});
for(let i=0;i<N.length;i++)for(let j=i+1;j<N.length;j++)if(fn(N[i]).map(key).includes(key(N[j])))all.push({...templ(fn,[a,N[i],N[j]],"triangle"),world,d:1})}
let classes=[],stats={};for(let t of all){let tag=t.world+"/"+t.kind,st=stats[tag]??={templates:0,classes:0,maps:0,bad:0,realized:0,dist:{}};st.templates++;st.dist[t.d]=(st.dist[t.d]||0)+1;st.realized+=+t.realized;let found=false;for(let c of classes){if(c.rep.world!==t.world||c.rep.kind!==t.kind)continue;let r=isos(t,c.rep);if(!r.count)continue;found=true;c.n++;c.maps+=r.count;c.bad+=r.bad;st.maps+=r.count;st.bad+=r.bad;assert(!r.bad,"incidence not preserved");break}if(!found){let r=isos(t,t);assert(r.count>0&&!r.bad,"self incidence");classes.push({rep:t,n:1,maps:r.count,bad:r.bad});st.classes++;st.maps+=r.count;st.bad+=r.bad}}
return {stats,classes:classes.map(c=>({world:c.rep.world,kind:c.rep.kind,rep:c.rep.U,n:c.n,maps:c.maps,bad:c.bad,colors:[1,2,3].map(k=>c.rep.col.filter(x=>x===k).length),edges:c.rep.adj.reduce((s,x)=>s+x.size,0)/2,exampleOccupied:c.rep.realized?c.rep.occupied:null}))};
