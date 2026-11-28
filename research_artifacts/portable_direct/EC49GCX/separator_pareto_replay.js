function replay(){
const ck=(b,m,d)=>{if(!b)throw Error(m+" "+JSON.stringify(d))},sum=a=>a.reduce((s,x)=>s+x,0),sub=(a,b)=>(a&b)===a,ports=(a,n)=>Array.from({length:n},(_,p)=>p).filter(p=>a&(1<<p)),inside=(e,U)=>e.every(p=>U[p]),eq=(a,b)=>a&&b&&a.length===b.length&&a.every((x,i)=>x===b[i]);
let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
const mk=()=>({calls:0,aug:0,scans:0,edges:0,nodes:0});
const stats={seed,models:350,originalSubsets:0,states:0,minorStates:0,rejectedMinor:0,baseline:mk(),allocation:mk(),bounded:mk(),index:{builds:0,nodes:0,edges:0,dfsScans:0,predScans:0,intersectSteps:0,markScans:0,passes:0,queryRoots:0,queryMarkTests:0,witnessScans:0},cacheHits:0,cacheTests:0,cacheExactCutDifferences:0,rollbackUnits:0,activeClasses:0,blockedClasses:0,rootOracleChecks:0,persistentChecks:0,allocationChecks:0,rankChecks:0,partitionChecks:0,exchangeChecks:0,productChecks:0,large:[]};
function flow(V,edges,src,t,stat,limit=Infinity,rollback=false){
 let g=Array.from({length:V},()=>[]),refs=[];
 for(let [u,v,c] of edges){let a={v,c,rev:g[v].length},b={v:u,c:0,rev:g[u].length};g[u].push(a);g[v].push(b);refs.push(a)}
 stat.calls++;stat.edges+=edges.length;stat.nodes+=V;
 let F=0,reach=null,last=null;
 while(F<limit){
 let prev=Array(V).fill(-1),pi=Array(V).fill(-1),q=[src];prev[src]=src;
 for(let i=0;i<q.length&&prev[t]<0;i++){let u=q[i];for(let j=0;j<g[u].length;j++){let a=g[u][j];stat.scans++;if(a.c>0&&prev[a.v]<0){prev[a.v]=u;pi[a.v]=j;q.push(a.v)}}}
 if(prev[t]<0){reach=prev.map(x=>x>=0);break}
 let d=limit-F,path=[];for(let v=t;v!==src;v=prev[v]){let u=prev[v],a=g[u][pi[v]];d=Math.min(d,a.c);path.push(a)}
 ck(Number.isSafeInteger(d)&&d>0,"augment",d);
 for(let a of path){a.c-=d;g[a.v][a.rev].c+=d}F+=d;last=path;stat.aug++;
 }
 if(reach)ck(sum(edges.map(([u,v,c])=>reach[u]&&!reach[v]?c:0))===F,"mincut",{F});
 if(rollback){ck(F>=1&&last,"reserve",{F});for(let a of last){a.c++;g[a.v][a.rev].c--}stats.rollbackUnits++}
 let f=edges.map((e,i)=>e[2]-refs[i].c),bal=Array(V).fill(0),net=F-(rollback?1:0);
 for(let i=0;i<edges.length;i++){let [u,v,c]=edges[i],z=f[i];ck(Number.isSafeInteger(z)&&z>=0&&z<=c,"flow cap",{i,z,c});bal[u]-=z;bal[v]+=z}
 ck(bal[src]===-net&&bal[t]===net&&bal.every((z,i)=>i===src||i===t||z===0),"conservation",{bal,net});
 return{F,reach,f};
}
function ordinary(c,E,v,i=null){
 let n=c.length,k=E.length,src=n+k,t=src+1,M=1+sum(c),ed=[],slots=[];
 for(let j=0;j<k;j++)if(v[j]){ed.push([src,n+j,v[j]]);for(let p of E[j]){slots.push([j,p,ed.length]);ed.push([n+j,p,M])}}
 for(let p=0;p<n;p++)ed.push([p,t,c[p]]);
 if(i!==null)for(let p of E[i])ed.push([src,p,M]);
 let r=flow(t+1,ed,src,t,i===null?stats.allocation:stats.baseline);
 if(i!==null)return{lambda:r.F-sum(v),U:r.reach.slice(0,n)};
 ck(r.F===sum(v),"initial allocation",{v});let A=E.map(()=>c.map(()=>0));for(let [j,p,id] of slots)A[j][p]=r.f[id];return A;
}
function credit(c,E,v,U){return sum(c.filter((_,p)=>U[p]))-sum(v.filter((_,j)=>inside(E[j],U)))}
function checkA(c,E,v,A){ck(A.every((row,j)=>sum(row)===v[j]&&row.every((x,p)=>Number.isSafeInteger(x)&&x>=0&&(!x||E[j].includes(p))))&&c.every((x,p)=>sum(A.map(row=>row[p]))<=x),"allocation",{c,E,v,A});stats.allocationChecks++}
function quotient(c,E,v,A){
 const n=c.length,M=1+sum(c),ed=[],cancel=[],add=[];let next=n;
 for(let j=0;j<E.length;j++)if(v[j]){let u=next++;for(let p of E[j]){if(A[j][p]){cancel.push([j,p,ed.length]);ed.push([p,u,A[j][p]])}add.push([j,p,ed.length]);ed.push([u,p,M])}}
 for(let p=0;p<n;p++){let z=c[p]-sum(A.map(row=>row[p]));if(z)ed.push([p,next,z])}
 return{n,M,ed,cancel,add,t:next,V:next+1};
}
function bounded(c,E,v,A,i,m){
 let G=quotient(c,E,v,A),{n,M,ed,cancel,add,t,V}=G,src=V,inject=[];
 for(let p of E[i]){inject.push([i,p,ed.length]);ed.push([src,p,M])}
 let r=flow(V+1,ed,src,t,stats.bounded,m+1,true);
 for(let [j,p,id] of cancel)A[j][p]-=r.f[id];for(let [j,p,id] of add)A[j][p]+=r.f[id];for(let [j,p,id] of inject)A[j][p]+=r.f[id];
 return{a:r.F-1,U:r.reach?r.reach.slice(0,n):null};
}
// GCT reverse CHK dominators + single bridge scan, adapted to compact positive-row quotient.
// No independent per-edge deletion audit here: exact full root-cut oracle and labeled exchanges below.
function index(G){
 const {V,t,ed}=G,d=stats.index,adj=Array.from({length:V},()=>[]),rev=Array.from({length:V},()=>[]);
 ed.forEach(([u,v],i)=>{adj[u].push([v,i]);rev[v].push(u)});
 d.builds++;d.nodes+=V;d.edges+=ed.length;
 let seen=Array(V).fill(false),post=[],stack=[[t,0]];seen[t]=true;
 while(stack.length){let x=stack[stack.length-1],u=x[0];if(x[1]===rev[u].length){post.push(u);stack.pop();continue}let v=rev[u][x[1]++];d.dfsScans++;if(!seen[v]){seen[v]=true;stack.push([v,0])}}
 ck(post.length===V,"sink reachability",{V,post});
 let order=post.reverse(),pos=Array(V),par=Array(V).fill(-1);order.forEach((v,i)=>pos[v]=i);par[t]=t;
 function intersect(a,b){while(a!==b){if(pos[a]>pos[b])a=par[a];else b=par[b];d.intersectSteps++}return a}
 let changed=true;while(changed){changed=false;d.passes++;for(let v of order.slice(1)){let p=-1;for(let [u] of adj[v]){d.predScans++;if(par[u]<0)continue;p=p<0?u:intersect(p,u)}ck(p>=0,"predecessor");if(par[v]!==p){par[v]=p;changed=true}}}
 let child=Array.from({length:V},()=>[]),tin=Array(V),tout=Array(V),orderT=[t],clock=1;tin[t]=0;
 for(let v of order.slice(1))child[par[v]].push(v);
 stack=[[t,0]];while(stack.length){let x=stack[stack.length-1],u=x[0];if(x[1]===child[u].length){tout[u]=clock;stack.pop();continue}let v=child[u][x[1]++];tin[v]=clock++;orderT.push(v);stack.push([v,0])}
 let anc=(a,b)=>tin[a]<=tin[b]&&tin[b]<tout[a],count=Array(V).fill(0),sole=Array(V).fill(-1);
 for(let [id,[u,v,c]] of ed.entries()){d.markScans++;if(u!==t&&!anc(u,v)){count[u]++;sole[u]=id}}
 let mark=Array(V).fill(-1),near=Array(V).fill(-1);for(let u of orderT){if(u!==t&&count[u]===1&&ed[sole[u]][2]===1)mark[u]=sole[u];near[u]=mark[u]>=0?u:u===t?-1:near[par[u]]}
 return{adj,par,tin,anc,mark,near};
}
function tightQuery(G,I,E){
 const d=stats.index;d.queryRoots++;let lo=E[0],hi=E[0];for(let p of E){if(I.tin[p]<I.tin[lo])lo=p;if(I.tin[p]>I.tin[hi])hi=p}
 let b=I.near[lo];while(b>=0){d.queryMarkTests++;if(I.anc(b,hi))break;b=I.near[I.par[b]]}
 ck(b>=0,"deferred root lacks unit bridge",{E});let seen=Array(G.V).fill(false),q=[];for(let p of E)if(!seen[p]){seen[p]=true;q.push(p)}
 for(let i=0;i<q.length;i++)for(let [v,id] of I.adj[q[i]]){d.witnessScans++;if(id!==I.mark[b]&&!seen[v]){seen[v]=true;q.push(v)}}
 ck(!seen[G.t]&&sum(G.ed.map(([u,v,c])=>seen[u]&&!seen[v]?c:0))===1,"tight witness",{E});
 return seen.slice(0,G.n);
}

/* GCV: induced unit-bridge region SCC condensation, port-mask closure, interned root queries.
   The old GCU tightQuery is retained only as an audit/baseline, except singleton groups. */
stats.closure={groups:0,multiGroups:0,singletonQueries:0,queries:0,vertexTests:0,bridgeTests:0,rootVisits:0,buildScans:0,dfsScans:0,dagScans:0,dagArcs:0,components:0,maskOR:0,signatureHits:0,distinctMasks:0,materializedPorts:0,singletonScans:0,cutChecks:0};
stats.exchangeIntern={oldClassTests:0,newClassTests:0,supportReads:0,uniqueCuts:0,cutQueries:0,emptyNeighborGroups:0,unions:0,maskMaterializations:0};
function chosenBridge(I,E){
 let d=stats.closure,lo=E[0],hi=E[0];
 for(let p of E){d.rootVisits++;if(I.tin[p]<I.tin[lo])lo=p;if(I.tin[p]>I.tin[hi])hi=p}
 let b=I.near[lo];while(b>=0){d.bridgeTests++;if(I.anc(b,hi))return b;b=I.near[I.par[b]]}
 throw Error("no bridge");
}
function closureIndex(G,I,b){
 let d=stats.closure,vs=[],inD=Array(G.V).fill(false),out=Array.from({length:G.V},()=>[]),rev=Array.from({length:G.V},()=>[]);
 for(let u=0;u<G.V;u++){d.vertexTests++;if(I.anc(b,u)){vs.push(u);inD[u]=true}}
 for(let u of vs)for(let [v,id] of I.adj[u]){d.buildScans++;if(id===I.mark[b])continue;ck(inD[v],"bridge domain outgoing",{u,v,b});out[u].push(v);rev[v].push(u)}
 let seen=Array(G.V).fill(false),post=[];
 for(let root of vs)if(!seen[root]){
   let st=[[root,0]];seen[root]=true;
   while(st.length){let a=st[st.length-1],u=a[0];if(a[1]===out[u].length){post.push(u);st.pop();continue}let v=out[u][a[1]++];d.dfsScans++;if(!seen[v]){seen[v]=true;st.push([v,0])}}
 }
 let comp=Array(G.V).fill(-1),masks=[],dag=[];
 for(let root of post.reverse())if(comp[root]<0){
   let j=masks.length,q=[root],mask=0n;comp[root]=j;
   for(let z=0;z<q.length;z++){let u=q[z];if(u<G.n)mask|=1n<<BigInt(u);for(let v of rev[u]){d.dfsScans++;if(comp[v]<0){comp[v]=j;q.push(v)}}}
   masks.push(mask);dag.push(new Set());
 }
 d.components+=masks.length;
 for(let u of vs)for(let v of out[u]){d.dagScans++;let a=comp[u],z=comp[v];if(a!==z){ck(a<z,"SCC topological order");dag[a].add(z)}}
 for(let j=masks.length-1;j>=0;j--)for(let z of dag[j]){d.dagArcs++;d.maskOR++;masks[j]|=masks[z]}
 return{comp,masks,cache:new Map(),intern:new Map()};
}
function batchTight(G,I,E,defer,audit=true){
 const d=stats.closure,groups=new Map(),answers=new Map();
 for(let {i} of defer){d.queries++;let b=chosenBridge(I,E[i]);if(!groups.has(b))groups.set(b,[]);groups.get(b).push(i)}
 for(let [b,ids] of groups){
  d.groups++;
  if(ids.length===1){let i=ids[0],before=stats.index.witnessScans,U=tightQuery(G,I,E[i]);d.singletonScans+=stats.index.witnessScans-before;d.singletonQueries++;answers.set(i,U);continue}
  d.multiGroups++;let C=closureIndex(G,I,b);
  for(let i of ids){
   const sig=[...new Set(E[i].map(p=>{d.rootVisits++;return C.comp[p]}))].sort((a,b)=>a-b);
   ck(sig.every(j=>j>=0),"root outside domain");
   const key=sig.join(",");let mask;
   if(C.cache.has(key)){d.signatureHits++;mask=C.cache.get(key)}else{mask=0n;for(let j of sig){d.maskOR++;mask|=C.masks[j]}C.cache.set(key,mask)}
   if(!C.intern.has(mask)){d.distinctMasks++;d.materializedPorts+=G.n;C.intern.set(mask,Array.from({length:G.n},(_,p)=>!!(mask&(1n<<BigInt(p)))))}
   let U=C.intern.get(mask);if(audit){let ref=tightQuery(G,I,E[i]);d.cutChecks++;ck(eq(U,ref),"SCC witness mismatch",{i,b,U,ref})}answers.set(i,U);
  }
 }
 return answers;
}


// GCW: component-only productive reachability. All GCV computations remain as
// reference/audit, not candidate execution. No port-closure bitsets are needed.
stats.direct={groups:0,roots:0,rootPorts:0,markTests:0,markSeedTests:0,activeMarks:0,reverseBuild:0,reverseScans:0,forwardScans:0,productiveVertices:0,visitedVertices:0,groupArraySlots:0,unions:0,emptyRoots:0,indexBuilds:0,indexDFS:0,indexPred:0,indexMarks:0,indexIntersect:0,auditNeighbors:0,auditRoots:0};
function productiveComponents(c,E,v,A,B,m,cuts,audit=true){
 const d=stats.direct,k=E.length,parent=m.map((_,j)=>j);
 const find=i=>{while(parent[i]!==i){parent[i]=parent[parent[i]];i=parent[i]}return i};
 const join=(i,j)=>{d.unions++;i=find(i);j=find(j);if(i!==j)parent[j]=i};
 if(!cuts.length)return m.map((x,i)=>x?[i]:null).filter(Boolean);
 const G=quotient(c,E,v,A), oldIndex=stats.index;
 stats.index=Object.fromEntries(Object.keys(oldIndex).map(x=>[x,0]));
 const I=index(G), ix=stats.index;
 d.indexBuilds+=ix.builds;d.indexDFS+=ix.dfsScans;d.indexPred+=ix.predScans;d.indexMarks+=ix.markScans;d.indexIntersect+=ix.intersectSteps;
 stats.index=oldIndex;
 const rev=Array.from({length:G.V},()=>[]),label=Array(G.V).fill(-1),marks=[];
 for(let [id,[u,w]] of G.ed.entries()){rev[w].push([u,id]);d.reverseBuild++}
 // Each positive row has a unique auxiliary vertex. Basis labels remain distinct
 // from prefix-only rows even when their support is reached.
 for(let [j,p,id] of G.add)if(B[j]&&label[G.ed[id][0]]<0){let u=G.ed[id][0];label[u]=j;marks.push(u)}
 const groups=new Map();
 for(let {i,U} of cuts){d.roots++;let lo=E[i][0],hi=lo;
  for(let p of E[i]){d.rootPorts++;if(I.tin[p]<I.tin[lo])lo=p;if(I.tin[p]>I.tin[hi])hi=p}
  let b=I.near[lo];while(b>=0){d.markTests++;if(I.anc(b,hi))break;b=I.near[I.par[b]]}
  ck(b>=0,"GCW unit bridge",{i});if(!groups.has(b))groups.set(b,[]);groups.get(b).push({i,U});
 }
 for(let [b,roots] of groups){
  d.groups++;const edge=I.mark[b],good=new Uint8Array(G.V),owner=new Int32Array(G.V);owner.fill(-1);d.groupArraySlots+=2*G.V;
  const rq=[];
  for(let u of marks){d.markSeedTests++;if(I.anc(b,u)){good[u]=1;rq.push(u);d.activeMarks++}}
  for(let q=0;q<rq.length;q++){let u=rq[q];for(let [p,id] of rev[u]){d.reverseScans++;if(id!==edge&&I.anc(b,p)&&!good[p]){good[p]=1;rq.push(p)}}}
  d.productiveVertices+=rq.length;
  for(let {i,U} of roots){
   // All selected auxiliary neighbors are reconstructed lazily for audit.
   // This full per-root BFS is not part of the proposed component computation.
   if(audit){const seen=new Uint8Array(G.V),aq=[];
   for(let p of E[i])if(!seen[p]){seen[p]=1;aq.push(p)}
   for(let q=0;q<aq.length;q++)for(let [w,id] of I.adj[aq[q]])if(id!==edge&&!seen[w]){seen[w]=1;aq.push(w)}
   ck(!seen[G.t]&&U.every((x,p)=>x===!!seen[p]),"GCW exact port observer",{i});
   for(let u of marks){ck(!!seen[u]===inside(E[label[u]],U),"GCW auxiliary exchange observer",{i,j:label[u]});d.auditNeighbors++}
   d.auditRoots++;}
   const q=[];let productive=false;
   function visit(u){if(!good[u])return;productive=true;if(owner[u]>=0){join(i,owner[u]);return}owner[u]=i;q.push(u);d.visitedVertices++}
   for(let p of E[i]){d.rootPorts++;visit(p)}
   for(let z=0;z<q.length;z++){let u=q[z];if(label[u]>=0)join(i,label[u]);for(let [w,id] of I.adj[u]){d.forwardScans++;if(id!==edge)visit(w)}}
   if(!productive)d.emptyRoots++;
  }
 }
 const out=new Map();for(let j=0;j<k;j++)if(m[j]){let p=find(j);if(!out.has(p))out.set(p,[]);out.get(p).push(j)}
 return [...out.values()];
}

function basis(c,E,S,m,oracle=null){
 let k=E.length,v=S.slice(),B=m.map(()=>0),cuts=[],defer=[],A=sum(S)?ordinary(c,E,S):E.map(()=>c.map(()=>0)),parent=m.map((_,i)=>i);
 checkA(c,E,v,A);
 const find=i=>{while(parent[i]!==i){parent[i]=parent[parent[i]];i=parent[i]}return i},join=(i,j)=>{i=find(i);j=find(j);if(i!==j)parent[j]=i};
 for(let i=0;i<k;i++)if(m[i]){
 stats.activeClasses++;let ref=ordinary(c,E,v,i);if(oracle){oracle(v,i,ref.U,ref.lambda);stats.rootOracleChecks++}
 let hit=null;for(let cut of cuts){stats.cacheTests++;if(inside(E[i],cut.U)){hit=cut.U;break}}
 let r;if(hit){stats.cacheHits++;if(!eq(hit,ref.U))stats.cacheExactCutDifferences++;defer.push({i,audit:ref.U});r={a:0,U:null}}else r=bounded(c,E,v,A,i,m[i]);
 let a=Math.min(m[i],ref.lambda-1);ck(r.a===a,"batch",{c,E,v,i,m,r,ref,hit});
 B[i]=a;v[i]+=a;checkA(c,E,v,A);
 if(a<m[i]){stats.blockedClasses++;if(!hit){ck(r.U&&eq(r.U,ref.U)&&credit(c,E,v,r.U)===1,"least blocked cut",{c,E,v,i,m,r,ref});cuts.push({i,U:r.U})}}
 else ck(!r.U,"full batch no cut",{i,r});
 for(let cut of cuts){ck(credit(c,E,v,cut.U)===1,"persistent",{cut,v});stats.persistentChecks++}
 }
 if(defer.length){let G=quotient(c,E,v,A),I=index(G);let answers=batchTight(G,I,E,defer);for(let {i,audit} of defer){let U=answers.get(i);ck(eq(U,audit)&&credit(c,E,v,U)===1,"deferred least cut persistence",{i,U,audit});cuts.push({i,U})}}
 // Equal exact port masks have equal basis-neighbor sets, even across bridge groups.
 let cutGroups=new Map(),keyCache=new WeakMap(),d=stats.exchangeIntern,selected=B.map((a,j)=>a?j:-1).filter(j=>j>=0);
 for(let {i,U} of cuts){d.cutQueries++;d.oldClassTests+=selected.length;let key=keyCache.get(U);if(key===undefined){key=U.map(x=>x?"1":"0").join("");keyCache.set(U,key);d.maskMaterializations++}if(!cutGroups.has(key))cutGroups.set(key,{U,roots:[]});cutGroups.get(key).roots.push(i)}
 for(let {U,roots} of cutGroups.values()){
  d.uniqueCuts++;let neighbors=[];
  for(let j of selected){d.newClassTests++;let good=true;for(let p of E[j]){d.supportReads++;if(!U[p]){good=false;break}}if(good)neighbors.push(j)}
  if(!neighbors.length){d.emptyNeighborGroups++;continue}
  let pivot=neighbors[0];for(let i of roots){join(i,pivot);d.unions++}for(let j of neighbors.slice(1)){join(j,pivot);d.unions++}
 }
 let groups=new Map();for(let i=0;i<k;i++)if(m[i]){let p=find(i);if(!groups.has(p))groups.set(p,[]);groups.get(p).push(i)}
 let direct=productiveComponents(c,E,v,A,B,m,cuts);
 const norm=g=>g.map(a=>a.slice().sort((x,y)=>x-y).join(",")).sort().join("|");
 ck(norm(direct)===norm([...groups.values()]),"GCW direct partition mismatch",{B,cuts,direct});
 return{B,cuts,groups:direct};
}

// GCX: component-only routes, exact cardinality-separator convolution.
// No reference root solves or per-root observer audits in timed candidate calls.
function fastBasis(c,E,S,m,mode){
 let k=E.length,v=S.slice(),B=m.map(()=>0),cuts=[],defer=[],A=sum(S)?ordinary(c,E,S):E.map(()=>c.map(()=>0));
 for(let i=0;i<k;i++)if(m[i]){
  let hit=cuts.find(x=>inside(E[i],x.U));
  if(hit){defer.push({i});continue}
  let z=bounded(c,E,v,A,i,m[i]);B[i]=z.a;v[i]+=z.a;
  if(z.a<m[i])cuts.push({i,U:z.U});
 }
 checkA(c,E,v,A);
 if(mode==="GCW")return {B,groups:productiveComponents(c,E,v,A,B,m,cuts.concat(defer),false)};
 if(defer.length){let G=quotient(c,E,v,A),I=index(G),q=batchTight(G,I,E,defer,false);for(let {i} of defer)cuts.push({i,U:q.get(i)})}
 let par=m.map((_,i)=>i),find=i=>{while(i!==par[i]){par[i]=par[par[i]];i=par[i]}return i},join=(i,j)=>{i=find(i);j=find(j);if(i!==j)par[j]=i};
 let distinct=new Map(),selected=B.map((b,i)=>b?i:-1).filter(i=>i>=0);
 for(let {i,U} of cuts){let key=U.map(Number).join("");if(!distinct.has(key))distinct.set(key,{U,ids:[]});distinct.get(key).ids.push(i)}
 for(let {U,ids} of distinct.values()){let J=selected.filter(j=>inside(E[j],U));if(J.length){for(let i of ids)join(i,J[0]);for(let j of J)join(j,J[0])}}
 let g=new Map();for(let i=0;i<k;i++)if(m[i]){let p=find(i);if(!g.has(p))g.set(p,[]);g.get(p).push(i)}
 return{B,groups:[...g.values()]};
}
const bm=i=>1n<<BigInt(i),count=x=>{let n=0;while(x){x&=x-1n;n++}return n},ids=x=>{let out=[];for(let i=0;x;x>>=1n,i++)if(x&1n)out.push(i);return out};
const poppair=(x,A)=>{let p=0,s=0;for(let i of ids(x)){p+=A[i].p;s+=A[i].s}return{p,s,w:x}};
function skyline(a){
 a.sort((x,y)=>y.s-x.s||y.p-x.p);let out=[],best=-Infinity;
 for(let x of a)if(x.p>best){out.push(x);best=x.p}
 return out;
}
const key=a=>JSON.stringify(a.map(x=>[x.p,x.s]));
function tracker(){return{candidates:0,convolution:0,peakPairBatch:0,peakRetained:0,uniform:0,separatorSplits:0,components:0}}
function restrict(rows,F){let M=new Map();for(let [J,b] of rows){let x=J&F;if(x&&b<count(x)){let z=M.get(x);if(z===undefined||b<z)M.set(x,b)}}return[...M]}
function valid(w,rows){return rows.every(([J,b])=>count(w&J)<=b)}
function enumerate(F,rows,A,st,withCount){
 let out=new Map();for(let x=F;;x=(x-1n)&F){st.candidates++;if(valid(x,rows)){let k=withCount?count(x):0;if(!out.has(k))out.set(k,[]);out.get(k).push(poppair(x,A))}if(!x)break}
 st.peakPairBatch=Math.max(st.peakPairBatch,...[...out.values()].map(x=>x.length));for(let [k,a] of out)out.set(k,skyline(a));
 st.peakRetained=Math.max(st.peakRetained,sum([...out.values()].map(a=>a.length)));return out;
}
function uniform(F,r,A,st){
 st.uniform++;let I=ids(F),R=I.filter(i=>A[i].p>0).sort((i,j)=>A[j].p-A[i].p),Q=I.filter(i=>A[i].s>0).sort((i,j)=>A[j].s-A[i].s);
 let pref=(L,v)=>{let a=[{z:0,w:0n}];for(let i of L){let x=a[a.length-1];a.push({z:x.z+A[i][v],w:x.w|bm(i)})}return a};
 let P=pref(R,"p"),S=pref(Q,"s"),out=[];
 for(let j=0;j<=Math.min(r,Q.length);j++){let i=Math.min(r-j,R.length);out.push({p:P[i].z,s:S[j].z,w:P[i].w|S[j].w});st.candidates++}
 st.peakPairBatch=Math.max(st.peakPairBatch,out.length);let a=skyline(out);st.peakRetained=Math.max(st.peakRetained,a.length);return a;
}
function separator(F,rows,r,A,st){
 let local=restrict(rows,F).filter(([J,b])=>J!==F);
 // The basis rank is a certified global cap; all original full-mask rows are implied.
 if(!local.length)return uniform(F,r,A,st);
 let par=new Map(ids(F).map(i=>[i,i])),find=i=>{while(i!==par.get(i)){par.set(i,par.get(par.get(i)));i=par.get(i)}return i};
 for(let [J] of local){let I=ids(J),a=find(I[0]);for(let j of I.slice(1))par.set(find(j),a)}
 let G=new Map();for(let i of ids(F)){let p=find(i);G.set(p,(G.get(p)||0n)|bm(i))}
 if(G.size===1)return enumerate(F,restrict(rows,F),A,st,false).get(0)||[];
 st.separatorSplits++;
 let dp=new Map([[0,[{p:0,s:0,w:0n}]]]);
 for(let H of G.values()){
  let q=enumerate(H,restrict(local,H),A,st,true),next=new Map();
  for(let [a,X] of dp)for(let [b,Y] of q)if(a+b<=r){
   if(!next.has(a+b))next.set(a+b,[]);let Z=next.get(a+b);
   for(let x of X)for(let y of Y){st.convolution++;Z.push({p:x.p+y.p,s:x.s+y.s,w:x.w|y.w})}
  }
  st.peakPairBatch=Math.max(st.peakPairBatch,sum([...next.values()].map(x=>x.length)));
  for(let [k,Z] of next)next.set(k,skyline(Z));
  st.peakRetained=Math.max(st.peakRetained,sum([...next.values()].map(x=>x.length)));dp=next;
 }
 return skyline([...dp.values()].flat());
}
function solve(groups,ranks,rows,A,st,sep){
 let front=[{p:0,s:0,w:0n}];st.components+=groups.length;
 for(let i=0;i<groups.length;i++){let F=groups[i],L=restrict(rows,F),Q=sep?separator(F,L,ranks[i],A,st):(enumerate(F,L,A,st,false).get(0)||[]),Z=[];
  for(let x of front)for(let y of Q){st.convolution++;Z.push({p:x.p+y.p,s:x.s+y.s,w:x.w|y.w})}
  st.peakPairBatch=Math.max(st.peakPairBatch,Z.length);front=skyline(Z);st.peakRetained=Math.max(st.peakRetained,front.length);
 }
 return front;
}
const out={models:350,states:0,originalSubsets:0,rejected:0,referenceSubsets:0,frontChecks:0,witnessChecks:0,partitionChecks:0,rankChecks:0,small:{GCV:tracker(),GCW:tracker(),directEnum:tracker(),ms:{rowBuild:0,GCVbasis:0,GCWbasis:0,GCVsep:0,GCWsep:0,directEnum:0,reference:0}},uniform:[],connectedExponential:[],mismatches:0};
// Exact frozen generator and residual sampling order from GCW/GCO.
const models=[];
for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
const now=()=>Date.now(),norm=g=>g.map(a=>a.slice().sort((x,y)=>x-y).join(",")).sort().join("|");
for(let {n,m,c,N,M,A} of models){
 let pop=new Uint8Array(M),cap=new Int16Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
 for(let z=1;z<M;z++)pop[z]=pop[z>>1]+(z&1);
 for(let u=1;u<N;u++){cap[u]=sum(ports(u,n).map(p=>c[p]));for(let j=0;j<m;j++)if(sub(A[j].e,u))L[u]|=1<<j}
 for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pop[z&L[u]]>=cap[u]){ok[z]=0;break}out.originalSubsets++}
 let cl=new Map();for(let j=0;j<m;j++)cl.set(A[j].e,(cl.get(A[j].e)||0)|(1<<j));
 let E=[...cl.keys()].map(x=>ports(x,n)),H=[...cl.values()],vec=z=>H.map(h=>pop[h&z]);
 function verify(R,F){
  out.states++;let S=vec(R),mm=vec(F),t=now(),rows=[];
  for(let u=1;u<N;u++){let x=L[u]&F,b=cap[u]-1-pop[R&L[u]];if(x&&b<pop[x])rows.push([BigInt(x),b])}
  rows=restrict(rows,BigInt(F));out.small.ms.rowBuild+=now()-t;
  t=now();let V=fastBasis(c,E,S,mm,"GCV");out.small.ms.GCVbasis+=now()-t;
  t=now();let W=fastBasis(c,E,S,mm,"GCW");out.small.ms.GCWbasis+=now()-t;
  ck(norm(V.groups)===norm(W.groups)&&eq(V.B,W.B),"candidate partition/rank",{R,F});out.partitionChecks++;
  let groupMasks=z=>z.groups.map(js=>BigInt(js.reduce((h,j)=>h|(H[j]&F),0))),ranks=z=>z.groups.map(js=>sum(js.map(j=>z.B[j])));
  let vg=groupMasks(V),wg=groupMasks(W);
  t=now();let vf=solve(vg,ranks(V),rows,A,out.small.GCV,true);out.small.ms.GCVsep+=now()-t;
  t=now();let wf=solve(wg,ranks(W),rows,A,out.small.GCW,true);out.small.ms.GCWsep+=now()-t;
  t=now();let bf=solve(vg,ranks(V),rows,A,out.small.directEnum,false);out.small.ms.directEnum+=now()-t;
  t=now();let cand=[],rank=0;for(let x=F;;x=(x-1)&F){out.referenceSubsets++;if(ok[R|x]){cand.push(poppair(BigInt(x),A));rank=Math.max(rank,pop[x])}if(!x)break}
  let ref=skyline(cand);out.small.ms.reference+=now()-t;
  ck(sum(V.B)===rank,"rank reference",{R,F});out.rankChecks++;
  for(let f of [vf,wf,bf]){ck(key(f)===key(ref),"front mismatch",{R,F,ref:key(ref),got:key(f)});out.frontChecks++;for(let x of f){let y=Number(x.w);ck((y&F)===y&&ok[R|y]&&poppair(x.w,A).p===x.p&&poppair(x.w,A).s===x.s,"witness",{R,F,y});out.witnessChecks++}}
 }
 verify(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2]){out.rejected++;continue}verify(R,F)}
}
// Analytic GCN uniform family: no exponential row enumeration; add declared
// two-type objective on existing support labels (new observer, not native data).
for(let d of [10,30,60,100]){
 let c=Array(d).fill(1),E=[];for(let i=0;i<d;i++)E.push(c.map((_,p)=>p).filter(p=>p!==i));for(let i=0;i<d;i++)E.push(c.map((_,p)=>p).filter(p=>p!==i&&p!==(i+1)%d));
 let k=E.length,F=(1n<<BigInt(k))-1n,A=E.map((_,i)=>({p:i<d?1+(i*17)%101:0,s:i>=d?1+(i*29)%103:0})),rows=[[F,d-1]],S=Array(k).fill(0),m=Array(k).fill(1);
 let t=now(),V=fastBasis(c,E,S,m,"GCV"),tv=now()-t;t=now();let W=fastBasis(c,E,S,m,"GCW"),tw=now()-t;
 ck(sum(V.B)===d-1&&sum(W.B)===d-1&&V.groups.length===1&&W.groups.length===1,"uniform basis",{d});
 let st=tracker();t=now();let f=solve([F],[d-1],rows,A,st,true),ts=now()-t;
 ck(f.length===d&&f.every(x=>count(x.w)===d-1&&valid(x.w,rows)&&poppair(x.w,A).p===x.p&&poppair(x.w,A).s===x.s),"uniform front",{d});
 // Independent objective DP by exact selection count; no dependence on sorted prefix theorem.
 let dp=Array.from({length:d},()=>[]);dp[0]=[{p:0,s:0,w:0n}];t=now();
 for(let i=0;i<k;i++)for(let j=Math.min(i+1,d-1);j>=1;j--)dp[j]=skyline(dp[j].concat(dp[j-1].map(x=>({p:x.p+A[i].p,s:x.s+A[i].s,w:x.w|bm(i)}))));
 let ref=skyline(dp.flat()),td=now()-t;ck(key(f)===key(ref),"uniform DP mismatch",{d});
 out.uniform.push({d,labels:k,front:f.length,candidates:st.candidates,GCVbasisMs:tv,GCWbasisMs:tw,uniformSolveMs:ts,referenceDPMs:td});
}
// Connected exponential strict-Hall family with singleton saving labels and fixed prefix.
for(let n of [5,8,10,12]){
 let c=Array(n).fill(2),E=c.map((_,i)=>[i]).concat([c.map((_,i)=>i)]),S=Array(n).fill(0).concat(n-1),m=Array(n).fill(2).concat(1),A=[];
 for(let i=0;i<n;i++){let z=2**(i+1);A.push({p:z,s:0},{p:0,s:z})}A.push({p:1,s:0});
 let F=(1n<<BigInt(2*n+1))-1n,rows=c.map((_,i)=>[bm(2*i)|bm(2*i+1),1]);rows.push([F,n]);
 let V=fastBasis(c,E,S,m,"GCV"),W=fastBasis(c,E,S,m,"GCW");ck(sum(V.B)===n&&sum(W.B)===n&&V.groups.length===1&&W.groups.length===1,"connected exponential basis",{n});
 let st=tracker(),t=now(),f=solve([F],[n],rows,A,st,true),ms=now()-t,T=2**(n+1)-2;
 ck(f.length===2**n&&f.every(x=>x.p+x.s===T&&valid(x.w,rows)&&count(x.w)===n&&poppair(x.w,A).p===x.p&&poppair(x.w,A).s===x.s),"exponential front",{n});
 // Independently enumerate every path-choice objective, exactly 2^n.
 let ref=[];for(let z=0;z<2**n;z++){let s=2*z;ref.push({p:T-s,s})}ck(key(f)===key(skyline(ref)),"exponential reference",{n});
 out.connectedExponential.push({n,labels:2*n+1,front:f.length,ms,...st});
}
return {...out,scope:"Exact auxiliary strict-Hall all-budget objective; frozen small generator and residual draws; analytic large families and explicitly added objective inputs. Wall times are one V8 run, millisecond clock, reference separate; peakPairBatch and peakRetained are logical record counts, not process RSS. No physical or native BRC calculation."};
}
if(typeof console!=="undefined")console.log(JSON.stringify(replay(),null,2));
