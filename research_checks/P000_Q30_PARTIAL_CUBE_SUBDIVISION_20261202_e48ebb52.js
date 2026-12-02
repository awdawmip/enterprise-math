// Q30 frozen abstract graph observer. No native BRC/physics execution.
// Independent extension of P000_Q30_CUBE_MATCHING_COLLISION_20261202.js
// (a5be755ac00ff7a37159848d0b7f94c448189fab).
function runCheck(){
const ok=(x,m)=>{if(!x)throw Error(m)},eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const edge=[];for(let x=0;x<8;x++)for(let j=0;j<3;j++){let y=x^(1<<j);if(x<y)edge.push([x,y]);}
edge.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
const idx=(x,y)=>edge.findIndex(e=>e[0]===Math.min(x,y)&&e[1]===Math.max(x,y));
const pow=Array.from({length:12},(_,i)=>3**i),acts=[];
for(const perm of [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]])for(let flip=0;flip<8;flip++){const v=x=>flip^perm.reduce((s,j,k)=>s|(((x>>k)&1)<<j),0);acts.push(edge.map(([x,y])=>idx(v(x),v(y))));}
ok(new Set(acts.map(a=>a.join(','))).size===48,'cube group');
let burnside=0;for(let ac of acts){let visited=new Set(),k=0;for(let i=0;i<12;i++)if(!visited.has(i)){k++;let j=i;while(!visited.has(j)){visited.add(j);j=ac[j];}}burnside+=3**k;}
const base=Array.from({length:8},()=>[]);edge.forEach(([u,v],i)=>{base[u].push([v,i]);base[v].push([u,i]);});
const cycles=[];for(let s=0;s<8;s++){let vs=[s],es=[];function dfs(v,seen){for(let [w,i] of base[v]){if(w===s){if(vs.length>=3&&vs[1]<v)cycles.push({vs:vs.slice(),es:[...es,i]});}else if(w>s&&!(seen>>w&1)){vs.push(w);es.push(i);dfs(w,seen|1<<w);vs.pop();es.pop();}}}dfs(s,1<<s);}
ok(cycles.length===28,'cube cycles');
const digits=m=>pow.map(q=>Math.floor(m/q)%3);
const size=(d,L)=>8+d.reduce((s,x)=>s+(x===2?1+L:x),0);
function build(d,L=3){let n=size(d,L),a=Array.from({length:n},()=>[]),p=Array.from({length:n},()=>Array(n+1).fill(0)),mid=Array(12).fill(-1),next=8;function add(u,v){a[u].push(v);a[v].push(u);}
edge.forEach(([u,v],i)=>{if(d[i]===0)add(u,v);else{let m=next++;mid[i]=m;add(u,m);add(m,v);if(d[i]===2){let g=next;next+=L;add(m,g);for(let j=0;j<L;j++){add(g+j,g+(j+1)%L);p[g+j][L]=1;}}}});
for(let C of cycles){let len=C.es.length+C.es.filter(i=>d[i]>0).length;for(let v of C.vs)p[v][len]++;for(let i of C.es)if(mid[i]>=0)p[mid[i]][len]++;}
ok(next===n,'size');return {a,p};}
function directProfiles(a){let n=a.length,p=Array.from({length:n},()=>Array(n+1).fill(0)),count=0;for(let s=0;s<n;s++){let used=Array(n).fill(false),path=[s];used[s]=true;function dfs(v){for(let w of a[v]){if(w===s){if(path.length>=3&&path[1]<v){count++;for(let x of path)p[x][path.length]++;}}else if(w>s&&!used[w]){used[w]=true;path.push(w);dfs(w);path.pop();used[w]=false;}}}dfs(s);}return {p,count};}
// Canonical exact semantic DAG, using JSON lexicographic order consistently;
// ordering of IDs differs from Python tuple ordering, but both uniquely encode
// the same nested signatures. Early stopping is lossless: at first stable
// partition, every next class has one predecessor and vice versa, so all
// future legends and multiplicities are determined by this key.
function packet(a,p,full=false){let legend=[...new Set(p.map(x=>JSON.stringify(x)))].sort(),c=p.map(x=>legend.indexOf(JSON.stringify(x))),dag=[legend],stable=null;
for(let r=1;r<=a.length;r++){let sig=a.map((ns,i)=>JSON.stringify([c[i],ns.map(j=>c[j]).sort((x,y)=>x-y)])),next=[...new Set(sig)].sort(),d=sig.map(x=>next.indexOf(x));dag.push(next);if(stable===null&&next.length===legend.length){stable=r-1;if(!full)return {key:JSON.stringify([dag,d.slice().sort((x,y)=>x-y)]),stable,classes:next.length};}c=d;legend=next;}ok(stable!==null,'stable');return {key:JSON.stringify([dag,c.slice().sort((x,y)=>x-y)]),stable,classes:legend.length};}
function components(a){let seen=new Set(),sizes=[];for(let s=0;s<a.length;s++)if(!seen.has(s)){let q=[s];seen.add(s);for(let i=0;i<q.length;i++)for(let w of a[q[i]])if(!seen.has(w)){seen.add(w);q.push(w);}sizes.push(q.length);}return sizes.sort((a,b)=>a-b);}
function complement(d){let a=Array.from({length:8},()=>[]);edge.forEach(([u,v],i)=>{if(d[i]!==2){a[u].push(v);a[v].push(u);}});return components(a);}
let seen=new Uint8Array(3**12),rows={},maps={},hits=[],orbits=0,checked=0;
for(let m=0;m<seen.length;m++){if(seen[m])continue;let d=digits(m),n=size(d,3);for(let ac of acts){let k=0;for(let i=0;i<12;i++)k+=d[i]*pow[ac[i]];seen[k]=1;}orbits++;if(n>=32)continue;checked++;let r=rows[n]||={orbits:0,collisions:0};r.orbits++;let {a,p}=build(d),key=packet(a,p).key,mp=maps[n]||=new Map();if(mp.has(key)){r.collisions++;hits.push({n,old:mp.get(key),new:m,d1:digits(mp.get(key)),d2:d});}else mp.set(key,m);}
ok(seen.every(x=>x===1),'all 3^12 labels covered');
ok(burnside/48===orbits&&orbits===12111,'Burnside orbit count');
ok(checked===8738,'bounded representative count');
ok(eq(hits.map(h=>[h.n,h.old,h.new]),[[28,84774,103722],[30,91578,110526]]),'collision list');
let directWitnesses=[];for(let h of hits){let a=build(h.d1),b=build(h.d2),pa=directProfiles(a.a),pb=directProfiles(b.a);
ok(eq(a.p,pa.p)&&eq(b.p,pb.p),'direct witness profiles');
ok(packet(a.a,pa.p,true).key===packet(b.a,pb.p,true).key,'full n-round packet');
for(let g of [a,b])ok(eq(components(g.a),[g.a.length])&&g.a.every(ns=>ns.length===2||ns.length===3),'domain');
ok(eq(complement(h.d1),[4,4])&&eq(complement(h.d2),[8]),'nonisom complement');
directWitnesses.push({n:h.n,cyclesA:pa.count,cyclesB:pb.count,stable:packet(a.a,pa.p,true).stable,classes:packet(a.a,pa.p,true).classes});}
let family=[];for(let L=3;L<=8;L++){let a=build(digits(84774),L),b=build(digits(103722),L),pa=directProfiles(a.a),pb=directProfiles(b.a);
ok(eq(pa.p,a.p)&&eq(pb.p,b.p),'direct family profiles');let ka=packet(a.a,pa.p,true),kb=packet(b.a,pb.p,true);
ok(ka.key===kb.key,'full family packet');family.push({L,n:a.a.length,cycles:pa.count,stable:ka.stable,classes:ka.classes});}
const sparse=p=>p.flatMap((x,i)=>x?[[i,x]]:[]);
let w=build(digits(84774));
return {edge,cycles:cycles.length,burnsideSum:burnside,labels:seen.length,orbits,checked,rows,hits,directWitnesses,family,witnessProfiles:{original:sparse(w.p[0]),midpoint:sparse(w.p[8])}};
}
if(typeof module!=='undefined'&&typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(runCheck(),null,2));
