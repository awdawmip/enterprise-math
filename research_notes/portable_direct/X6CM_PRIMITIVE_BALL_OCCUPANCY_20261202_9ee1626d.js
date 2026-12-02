/* Frozen external cyclotomic counting regression; integer ball Q<=H^2. No typed native BRC simulation. */
function verify(){
 const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
 const rows=[]; let assertions=0;
 const check=(v,m)=>{assertions++;if(!v)throw Error(m)};
 for(const [p,H] of [[3,1],[13,4],[17,5],[19,5],[31,6],[59,8]]){
  const h2=H*H, D=h2+1, inv=new Array(p).fill(0);
  for(let a=1;a<p;a++)for(let b=1;b<p;b++)if(a*b%p===1){inv[a]=b;break}
  const mod=a=>((a%p)+p)%p;
  const mu=[0,1];for(let d=2;d<=Math.max(6,H);d++){let s=0;for(let k=1;k<d;k++)if(d%k===0)s+=mu[k];mu[d]=-s}
  const P=new Map(),S=new Map(), x=new Array(6).fill(0);
  let N=0,Ns=0;
  function walk(k,q,g){
   if(k===6){if(!g)return; if(g!==1&&gcd(g,6)!==1)return;
    let a=x.find(z=>z!==0), c=inv[mod(a)], key=0;
    for(let j=0;j<6;j++)key=key*p+mod(x[j]*c);
    check(Number.isSafeInteger(key),"key");
    if(gcd(g,6)===1){Ns++;S.set(key,(S.get(key)||0)+1)}
    if(g===1){N++;P.set(key,(P.get(key)||0)+1)}
    return;
   }
   for(let i=-H;i<=H;i++){let q2=q+i*i;if(q2>h2)continue;x[k]=i;walk(k+1,q2,gcd(g,i))}
  }
  walk(0,0,0);
  let E=0,Es=0;
  for(let n of P.values()){check(n%2===0,"sign pairs");E+=n*n}
  for(let n of S.values())Es+=n*n;
  let Et=0,Est=0,short=0,exceptional=0,wide=0,positive=0,dpCalls=0;
  for(let t=1;t<p;t++){
   const cache=new Map();
   function F(d,e){
    const key=d+","+e;if(cache.has(key))return cache.get(key);dpCalls++;
    const pairs=[];
    for(let u=-H;u<=H;u++){if(u%d!==0)continue;let v=mod(t*u);if(2*v>p)v-=p;if(Math.abs(v)<=H&&v%e===0)pairs.push([u*u,v*v])}
    let a=new Float64Array(D*D);a[0]=1;
    for(let k=0;k<6;k++){
     const b=new Float64Array(D*D);
     for(let q=0;q<D;q++)for(let r=0;r<D;r++){const c=a[q*D+r];if(!c)continue;
      for(let [u,v] of pairs)if(q+u<D&&r+v<D)b[(q+u)*D+r+v]+=c;
     }a=b;
    }
    let count=0;for(let c of a)count+=c;check(Number.isSafeInteger(count),"DP integer");count--;cache.set(key,count);return count;
   }
   let C=0,Cs=0;
   for(let d=1;d<=H;d++)if(mu[d])for(let e=1;e<=H;e++)if(mu[e])C+=mu[d]*mu[e]*F(d,e);
   for(let d of [1,2,3,6])for(let e of [1,2,3,6])Cs+=mu[d]*mu[e]*F(d,e);
   check(Number.isSafeInteger(C)&&C>=0&&Cs>=C,"pair counts");
   Et+=C;Est+=Cs;
   if(t===1||t===p-1){check(C===N&&Cs===Ns,"signed diagonal");continue}
   let lam=Infinity,w=null,L=Math.floor(Math.sqrt(p));
   for(let c=-L;c<=L;c++)for(let d=-L;d<=L;d++)if((c||d)&&mod(d-t*c)===0){
    let n=Math.max(Math.abs(c),Math.abs(d));if(n<lam){lam=n;w=[c,d]}
   }
   check(w!==null&&lam*lam<=p&&gcd(...w)===1,"primitive shortest vector");
   if(lam**3<p)exceptional++;
   if(2*lam*H<p){short++;check(C===0,"short slope offdiag");}
   else if(H*H>=p){wide++;let M=0;for(let u=-H;u<=H;u++){let v=mod(t*u);if(2*v>p)v-=p;if(Math.abs(v)<=H)M++}check(M*p<=21*H*H,"signed box bound");check(C<=M**6,"box product");}
   if(C>0)positive++;
  }
  check(E===Et&&Es===Est,"DP versus direct projective energy");
  check(P.size>=N/2-(E-2*N)/8,"Bonferroni bound");
  check(P.size*E>=N*N,"Cauchy bound");
  rows.push({p,H,primitive:N,sifted_2_3:Ns,occupied_lines:P.size,energy:E,offdiag:E-2*N,dp_energy:Et,sifted_energy:Es,dp_sifted_energy:Est,short,exceptional,wide,positive,dpCalls});
 }
 const n=5n*7n**3n,d=2352n*22n**3n;
 check(30000n*(4n*n*d-n*n)>8n*d*d,"rigorous lower delta with pi<22/7");
 return {rows,assertions,failures:0};
}
console.log(JSON.stringify(verify(),null,2));
