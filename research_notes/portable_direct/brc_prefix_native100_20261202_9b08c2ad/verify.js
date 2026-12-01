/* Source-aligned independent V8 port; NOT an imported Python/native execution. */
const config = {
  "M": 100,
  "seed": 20261202,
  "count": 192,
  "learned": [
    1,
    48,
    96,
    8,
    15,
    80,
    21,
    16,
    56,
    45,
    35,
    3,
    72,
    7,
    99,
    88,
    40,
    55,
    9,
    24
  ],
  "kernels": [
    1,
    13,
    14,
    3,
    15,
    2,
    5,
    6,
    30,
    22,
    105,
    33,
    7
  ],
  "moduli": [
    4096,
    3465,
    221,
    12673
  ]
};
const experiment = function experiment(config) {
  const {M,seed,count,learned,kernels,moduli}=config;
  const keys=["probes","jumpMul","corrections","representativeHalvings","filterLookups","filterModulo","gapRoots","rootCalls","rootDivisions","gcdCalls","gcdModulo","factorDivisions","assertMul","baseMul","gapSquareMul"];
  const zero=()=>Object.fromEntries(keys.map(k=>[k,0]));
  const add=(a,b)=>{for(const k of keys)a[k]+=b[k];return a};
  const check=(x,s)=>{if(!x)throw Error(s)};
  const bits=x=>x.toString(2).length;
  const root=(n,c)=>{c.rootCalls++;if(n<2n)return n;let x=1n<<BigInt(Math.ceil(bits(n)/2));while(true){c.rootDivisions++;const y=(x+n/x)>>1n;if(y>=x)return x;x=y}};
  const gc=(a,b,c)=>{c.gcdCalls++;while(b){c.gcdModulo++;const r=a%b;a=b;b=r}return a};
  const feasible=m=>[0,1,3,5,7].includes(m%8);
  const all=Array.from({length:M},(_,i)=>i+1).filter(feasible);
  const countPairs=m=>{let z=0;for(let i=1;i*i<=m;i++)if(m%i===0)z++;return z};
  const score=m=>m%2?countPairs(m):countPairs(m/4);
  const structural=[1,...all.filter(m=>m!==1).sort((a,b)=>score(b)-score(a)||a-b)];
  const kernel=m=>{let d=1,r=m;for(let p=2;p*p<=r;p=p===2?3:p+2){let e=0;while(r%p===0){r/=p;e++}if(e%2)d*=p}return d*r};
  const P=learned.filter(m=>m<=M&&feasible(m)), K=all.filter(m=>kernels.includes(kernel(m)));
  const order=p=>[...new Set([...p,...structural])];
  const batches=()=>{const streams=[structural,P],pos=[0,0],seen=new Set(),out=[];while(true){let advanced=false;for(let i=0;i<2;i++){let picked=0;while(pos[i]<streams[i].length&&picked<4){const m=streams[i][pos[i]++];if(seen.has(m))continue;seen.add(m);out.push(m);picked++;advanced=true}}if(pos[1]>=P.length||!advanced)break}return [...out,...structural.filter(m=>!seen.has(m))]};
  const orders={structural,learned20:order(P),kernel13:order(K),roundrobin4:batches()};
  for(const a of Object.values(orders))check(a.length===all.length&&new Set(a).size===all.length&&a.every(m=>all.includes(m)),"order coverage");
  const tables=moduli.map(m=>{const t=new Uint8Array(Math.ceil(m/8));for(let x=0;x<=Math.floor(m/2);x++){const r=x*x%m;t[r>>3]|=1<<(r&7)}return t});
  const filter=(v,c)=>{for(let i=0;i<moduli.length;i++){c.filterLookups++;if(i)c.filterModulo++;const r=Number(i?v%BigInt(moduli[i]):v&4095n);if(!(tables[i][r>>3]&(1<<(r&7))))return false}return true};
  const C={};const setup=zero();for(const nbits of [31,32]){const B=BigInt(Math.floor((nbits+8)/2)+1),S=1n<<B;C[nbits]={B,constants:Object.fromEntries(all.filter(m=>m!==1).map(m=>[m,root(BigInt(m)<<(2n*B),setup)-S]))}}
  const representative=(m,a,c)=>{while(m%4===0&&a%2n===0n){m/=4;a/=2n;c.representativeHalvings++}return m%4===2||m%8===4?null:m};
  const base=n=>{const c=zero(),j=root(n,c);c.baseMul++;return{j,r:n-j*j,c}};
  function evaluate(n,b,m){
    const c=zero();c.probes++;let j=b.j,r=b.r;
    if(m!==1){const {B,constants}=C[bits(n)];const d=(constants[m]*j)>>B;c.jumpMul+=3;r=r+BigInt(m-1)*n-d*(2n*j+d);j+=d;check(r>=0n,"predictor overshoot");while(r>=2n*j+1n){r-=2n*j+1n;j++;c.corrections++;check(c.corrections<=11,"native correction cap")}}
    c.assertMul+=2;check(j*j+r===BigInt(m)*n&&r>=0n&&r<=2n*j,"BRC reconstruction");
    const a=r===0n?j:j+1n,v=r===0n?0n:2n*j+1n-r;
    if(representative(m,a,c)!==m)return{c,hit:false,skip:true};
    if(!filter(v,c))return{c,hit:false};
    c.gapRoots++;const s=root(v,c);c.gapSquareMul++;if(s*s!==v)return{c,hit:false};
    for(const u of [a-s,a+s]){const g=gc(u,n,c);if(g>1n&&g<n){c.factorDivisions++;check(n%g===0n,"factor validation");return{c,hit:true,factor:String(g)}}}
    return{c,hit:false};
  }
  // Independent full exact-root witness check, not included in operational counters.
  function reference(n,m){const c=zero(),x=BigInt(m)*n,j=root(x,c),a=j*j===x?j:j+1n,v=a*a-x,s=root(v,c);if(s*s!==v)return false;return [a-s,a+s].some(u=>{const g=gc(u,n,c);return g>1n&&g<n})}
  const sieve=new Uint8Array(90001);const primes=[];for(let p=2;p<sieve.length;p++)if(!sieve[p]){primes.push(p);for(let k=p*p;k<sieve.length;k+=p)sieve[k]=1}
  const range=(a,b)=>primes.filter(p=>a<=p&&p<=b);
  let state=seed>>>0;const random=()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state};
  const used=new Set(),rows=[];let assertions=0,skippedWitnesses=0,maxCorrection=0;
  const cohorts=[["near",[46000,50000],[50001,54000]],["wide",[27000,56000],[38000,80000]]];
  for(const [cohort,pr,qr] of cohorts){const pa=range(...pr),qa=range(...qr);let taken=0;while(taken<count){const p=pa[random()%pa.length],q=qa[random()%qa.length],N=BigInt(p)*BigInt(q);if(p===q||bits(N)<31||bits(N)>32||used.has(String(N)))continue;used.add(String(N));taken++;
      const b=base(N), evals=new Map(),raw=new Map();
      for(const m of all){const e=evaluate(N,b,m),truth=reference(N,m);evals.set(m,e);raw.set(m,truth);maxCorrection=Math.max(maxCorrection,e.c.corrections);if(e.skip&&truth)skippedWitnesses++;if(!e.skip){check(e.hit===truth,"direct witness/reference mismatch");assertions++}if(e.hit){check(e.factor===String(p)||e.factor===String(q),"factor mismatch");assertions++}}
      const rawHit=[...raw.values()].some(Boolean),covered=[...evals.values()].some(e=>e.hit);check(rawHit===covered,"dynamic reduction changed coverage");assertions++;
      const metrics={};
      for(const [name,ord] of Object.entries(orders)){const c=add(zero(),b.c),visited=[];let hit=false,hitM=null;for(const m of ord){const e=evals.get(m);add(c,e.c);visited.push(m);if(e.hit){hit=true;hitM=m;break}}check(hit===covered,"complete order coverage");assertions++;metrics[name]={hit,hitM,c,visited}}
      // Exact moved-prefix miss identity for each prefix, including complete no-hit.
      for(const [name,prefix] of [["learned20",P],["kernel13",K]]){if(prefix.some(m=>evals.get(m).hit))continue;const bset=new Set(metrics.structural.visited);const extra=prefix.filter(m=>!bset.has(m)),expected=zero();for(const m of extra)add(expected,evals.get(m).c);for(const k of keys){check(metrics[name].c[k]-metrics.structural.c[k]===expected[k],"miss cost identity");assertions++}}
      rows.push({cohort,N:String(N),p,q,bits:bits(N),rawHit,learnedPrefixHit:P.some(m=>evals.get(m).hit),kernelPrefixHit:K.some(m=>evals.get(m).hit),metrics:Object.fromEntries(Object.entries(metrics).map(([k,v])=>[k,{hit:v.hit,hitM:v.hitM,c:v.c}]))});
  }}
  const summarize=(rows,name)=>{const r=rows.map(x=>x.metrics[name]);const totals=zero();for(const x of r)add(totals,x.c);const probes=r.map(x=>x.c.probes).sort((a,b)=>a-b);return{hits:r.filter(x=>x.hit).length,totals,meanProbes:totals.probes/r.length,p90:probes[Math.ceil(.9*r.length)-1],max:probes.at(-1)}};
  const groups={};for(const g of ["near","wide","all"]){const a=rows.filter(x=>g==="all"||x.cohort===g);groups[g]={count:a.length,learnedPrefixHits:a.filter(x=>x.learnedPrefixHit).length,kernelPrefixHits:a.filter(x=>x.kernelPrefixHit).length,orders:Object.fromEntries(Object.keys(orders).map(k=>[k,summarize(a,k)]))}}
  return{config,keys,static:{representatives:all.length,learned:P,kernel:K,orders,tableBytes:tables.reduce((a,t)=>a+t.length,0),setup,constantCount:Object.values(C).reduce((s,v)=>s+Object.keys(v.constants).length,0)},assertions,skippedWitnesses,maxCorrection,groups,rows};
};
const result = experiment(config);
if (typeof console !== 'undefined') console.log(JSON.stringify(result,null,2));
