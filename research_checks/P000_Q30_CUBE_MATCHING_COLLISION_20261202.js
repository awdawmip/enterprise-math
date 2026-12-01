// Exact independent Q30 marked-cube witness and subclass enumeration.
// Run in any JS environment, or new Function(source+';return runCheck();')().
function runCheck(){
  const ok=(x,m)=>{if(!x)throw Error(m)}, eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const edge=[];for(let x=0;x<8;x++)for(let j=0;j<3;j++){let y=x^(1<<j);if(x<y)edge.push([x,y]);}
  edge.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
  const idx=(x,y)=>edge.findIndex(e=>e[0]===Math.min(x,y)&&e[1]===Math.max(x,y));
  const pop=x=>{let n=0;for(;x;x>>=1)n+=x&1;return n};
  function graph(mask,L){let a=Array.from({length:20+pop(mask)*L},()=>[]);function add(x,y){a[x].push(y);a[y].push(x)}
    let next=20;for(let i=0;i<12;i++){let [x,y]=edge[i];add(x,8+i);add(y,8+i);if(mask>>i&1){add(8+i,next);for(let j=0;j<L;j++)add(next+j,next+(j+1)%L);next+=L;}}
    return a;}
  function profiles(a){let n=a.length,p=Array.from({length:n},()=>Array(n+1).fill(0)),cycles=0;
    for(let s=0;s<n;s++){let used=Array(n).fill(false),path=[s];used[s]=true;
      function dfs(v){for(let w of a[v]){if(w===s){if(path.length>=3&&path[1]<v){cycles++;for(let x of path)p[x][path.length]++;}}else if(w>s&&!used[w]){used[w]=true;path.push(w);dfs(w);path.pop();used[w]=false;}}}dfs(s);}
    return {p,cycles};}
  function packet(a,p){let legend=Array.from(new Set(p.map(x=>JSON.stringify(x)))).sort(),c=p.map(x=>legend.indexOf(JSON.stringify(x))),dag=[legend],t=null;
    for(let r=1;r<=a.length;r++){let sig=a.map((ns,i)=>JSON.stringify([c[i],ns.map(j=>c[j]).sort((x,y)=>x-y)])),next=Array.from(new Set(sig)).sort(),d=sig.map(x=>next.indexOf(x));if(t===null&&next.length===legend.length)t=r-1;c=d;legend=next;dag.push(next);}
    return {key:JSON.stringify([dag,c.slice().sort((x,y)=>x-y)]),stable:t,classes:legend.length};}
  function components(a){let seen=new Set(),sizes=[];for(let s=0;s<a.length;s++)if(!seen.has(s)){let q=[s];seen.add(s);for(let i=0;i<q.length;i++)for(let w of a[q[i]])if(!seen.has(w)){seen.add(w);q.push(w)}sizes.push(q.length)}return sizes.sort((x,y)=>x-y);}
  function residual(mask){let a=Array.from({length:8},()=>[]);edge.forEach(([x,y],i)=>{if(!(mask>>i&1)){a[x].push(y);a[y].push(x)}});return components(a);}
  let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],acts=[];
  for(let perm of perms)for(let flip=0;flip<8;flip++){let v=x=>flip^perm.reduce((s,j,k)=>s|(((x>>k)&1)<<j),0);acts.push(edge.map(([x,y])=>idx(v(x),v(y))));}
  ok(new Set(acts.map(x=>x.join(','))).size===48,'48 cube automorphisms');
  function canon(m){return Math.min(...acts.map(a=>a.reduce((s,j,i)=>s|(((m>>i)&1)<<j),0)));}
  const sparse=p=>p.flatMap((x,i)=>x?[[i,x]]:[]);
  const base=profiles(graph(0,3));
  ok(base.cycles===28,'base cycle count');ok(eq(sparse(base.p[0]),[[8,3],[12,12],[16,6]]),'original profile');ok(eq(sparse(base.p[8]),[[8,2],[12,8],[16,4]]),'midpoint profile');
  let rows=Array.from({length:13},(_,k)=>({k,n:20+3*k,orbits:0,packets:0,collisions:[]})),maps=rows.map(()=>new Map());
  let direct=0;
  for(let m=0;m<4096;m++)if(canon(m)===m){let k=pop(m),a=graph(m,3),d=profiles(a);ok(eq(components(a),[a.length])&&a.every(x=>x.length===2||x.length===3),'domain');ok(d.cycles===28+k,'cycle count');for(let x=0;x<a.length;x++){let expected=x<20?sparse(base.p[x]):[[3,1]];ok(eq(sparse(d.p[x]),expected),'direct profile '+m+' '+x);}direct++;
    let p=packet(a,d.p),r=rows[k],f=maps[k];r.orbits++;if(f.has(p.key))r.collisions.push({masks:[f.get(p.key),m],stable:p.stable,classes:p.classes});else f.set(p.key,m);}
  rows.forEach((r,k)=>r.packets=maps[k].size);
  let A=212,B=449;ok(canon(A)!==canon(B),'distinct marked orbits');ok(eq(residual(A),[4,4])&&eq(residual(B),[8]),'matching complement certificate');
  for(let m of [A,B]){let d=Array(8).fill(0);edge.forEach(([x,y],i)=>{if(m>>i&1){d[x]++;d[y]++;}});ok(d.every(x=>x===1),'perfect matching');}
  let family=[];for(let L=3;L<=10;L++){let a=graph(A,L),b=graph(B,L),pa=packet(a,profiles(a).p),pb=packet(b,profiles(b).p);ok(pa.key===pb.key,'exact packet equality L='+L);ok(a.every(x=>x.length===2||x.length===3)&&eq(components(a),[a.length]),'family domain');family.push({L,n:a.length,stable:pa.stable,classes:pa.classes});}
  ok(rows.reduce((s,r)=>s+r.orbits,0)===144,'orbit count');ok(rows.reduce((s,r)=>s+r.packets,0)===141,'packet count');
  return {domain:'all 4096 cube edge subsets, L=3, modulo full cube automorphism group',edge,baseCycles:base.cycles,directProfilesChecked:direct,rows,matchingWitness:{A:edge.filter((_,i)=>A>>i&1),B:edge.filter((_,i)=>B>>i&1),complementA:residual(A),complementB:residual(B)},family};
}
if(typeof module!=='undefined'&&typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(runCheck(),null,2));
