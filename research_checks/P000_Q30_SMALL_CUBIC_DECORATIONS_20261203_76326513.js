// Exact abstract Q30 finite census; not native BRC arithmetic.
function check(){
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),assert=(x,m)=>{if(!x)throw Error(m)};
function perms(n){let out=[],a=[];function rec(mask){if(a.length===n){out.push(a.slice());return}for(let i=0;i<n;i++)if(!(mask>>i&1)){a.push(i);rec(mask|1<<i);a.pop()}}rec(0);return out}
function graphKey(a,p){let x=0n,k=0n;for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++,k++)if(a[p[i]]>>p[j]&1)x|=1n<<k;return x}
function conn(a){let mask=1,q=[0];for(let i=0;i<q.length;i++)for(let j=0;j<a.length;j++)if((a[q[i]]>>j&1)&&!(mask>>j&1)){mask|=1<<j;q.push(j)}return q.length===a.length}
function isoActions(a,b){let n=a.length,ans=[],p=Array(n).fill(-1);function rec(i,mask){if(i===n){ans.push(p.slice());return}for(let j=0;j<n;j++)if(!(mask>>j&1)){let ok=true;for(let k=0;k<i;k++)if((a[i]>>k&1)!==(b[j]>>p[k]&1)){ok=false;break}if(ok){p[i]=j;rec(i+1,mask|1<<j)}}}rec(0,0);return ans}
let cores=[],coreRows=[];
for(let n of [4,6,8]){
let a=Array(n).fill(0),rem=Array(n).fill(3),found=[],lab=0;
function rec(i){while(i<n&&rem[i]===0)i++;if(i===n){if(!conn(a))return;lab++;if(!found.some(b=>isoActions(a,b).length))found.push(a.slice());return}
let cand=[];for(let j=i+1;j<n;j++)if(rem[j]>0)cand.push(j);let d=rem[i];if(cand.length<d)return;
function choose(k,need,sel){if(!need){rem[i]=0;for(let j of sel){rem[j]--;a[i]|=1<<j;a[j]|=1<<i}rec(i+1);for(let j of sel){rem[j]++;a[i]^=1<<j;a[j]^=1<<i}rem[i]=d;return}for(let l=k;l<=cand.length-need;l++){sel.push(cand[l]);choose(l+1,need-1,sel);sel.pop()}}
choose(0,d,[])}
rec(0);assert(found.length==={4:1,6:2,8:5}[n],"core count");coreRows.push({n,labeled:lab,cores:found.length});cores.push(...found)}
function cycles(a){let n=a.length,cs=[];for(let s=0;s<n;s++){let path=[s];function dfs(v,mask){for(let w=0;w<n;w++)if(a[v]>>w&1){if(w===s){if(path.length>=3&&path[1]<v)cs.push(path.slice())}else if(w>s&&!(mask>>w&1)){path.push(w);dfs(w,mask|1<<w);path.pop()}}}dfs(s,1<<s)}return cs}
function key(a,p,full=false){let legend=[...new Set(p)].sort(),m=new Map(legend.map((v,i)=>[v,i])),c=p.map(v=>m.get(v)),dag=[legend];for(let t=0;t<a.length;t++){let sig=a.map((ns,i)=>c[i]+":"+ns.map(j=>c[j]).sort((a,b)=>a-b).join(",")),next=[...new Set(sig)].sort(),map=new Map(next.map((v,i)=>[v,i])),d=sig.map(v=>map.get(v));dag.push(next);let stable=next.length===legend.length;c=d;legend=next;if(stable&&!full)break}return JSON.stringify([dag,c.slice().sort((a,b)=>a-b)])}
let rows=[],maps={},hits=[],count=0;
for(let ci=0;ci<cores.length;ci++){let a=cores[ci],n=a.length,ed=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(a[i]>>j&1)ed.push([i,j]);let e=ed.length,pow=Array.from({length:e},(_,i)=>3**i),idx=(u,v)=>ed.findIndex(x=>x[0]===Math.min(u,v)&&x[1]===Math.max(u,v)),acts=isoActions(a,a).map(p=>ed.map(([u,v])=>idx(p[u],p[v]))),cs=cycles(a).map(vs=>({vs,es:vs.map((v,i)=>idx(v,vs[(i+1)%vs.length]))}));let vis=new Uint8Array(3**e),rep=0,checked=0,dups=0,burn=0,byN={};for(let ac of acts){let seen=new Set(),c=0;for(let i=0;i<e;i++)if(!seen.has(i)){c++;let j=i;while(!seen.has(j)){seen.add(j);j=ac[j]}}burn+=3**c}
function build(d){let N=n+d.reduce((s,v)=>s+(v===2?4:v),0),adj=Array.from({length:N},()=>[]),p=Array.from({length:N},()=>Array(N+1).fill(0)),mid=Array(e).fill(-1),next=n;function add(u,v){adj[u].push(v);adj[v].push(u)}for(let i=0;i<e;i++){let [u,v]=ed[i];if(!d[i])add(u,v);else{let x=next++;mid[i]=x;add(u,x);add(v,x);if(d[i]===2){let g=next;next+=3;add(x,g);add(g,g+1);add(g+1,g+2);add(g+2,g);for(let j=0;j<3;j++)p[g+j][3]=1}}}for(let c of cs){let len=c.es.length+c.es.filter(i=>d[i]>0).length;for(let v of c.vs)p[v][len]++;for(let i of c.es)if(mid[i]>=0)p[mid[i]][len]++}assert(next===N,"build");return {adj,p:p.map(v=>v.flatMap((x,i)=>x?[i,x]:[]).join(","))}}
for(let z=0;z<vis.length;z++){if(vis[z])continue;let d=pow.map(p=>Math.floor(z/p)%3);for(let ac of acts){let zz=0;for(let i=0;i<e;i++)zz+=d[i]*pow[ac[i]];vis[zz]=1}rep++;let N=n+d.reduce((s,v)=>s+(v===2?4:v),0);if(N>27)continue;checked++;byN[N]=(byN[N]||0)+1;let {adj,p}=build(d),k=key(adj,p),mp=maps[N]||=new Map();if(mp.has(k)){dups++;hits.push({N,first:mp.get(k),second:{ci,z,d,ed}})}else mp.set(k,{ci,z})}
assert(vis.every(x=>x===1)&&rep*acts.length===burn,"orbit check");count+=checked;rows.push({ci,n,ed,aut:acts.length,cycles:cs.length,orbits:rep,checked,dups,byN})}
return {coreRows,rows,count,hits,distinct:Object.fromEntries(Object.entries(maps).map(([n,m])=>[n,m.size]))}
}
if(typeof module!=='undefined'&&typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(check(),null,2));
