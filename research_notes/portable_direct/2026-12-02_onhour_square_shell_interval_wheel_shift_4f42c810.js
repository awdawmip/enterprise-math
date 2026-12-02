/* Independent V8 exact certificate; not native benchmark. */
function checkScreen() {
  const mods=[4096,3465,221,12673], all=Array.from({length:100},(_,i)=>i+1).filter(m=>[0,1,3,5,7].includes(m%8));
  const pairs=m=>{let n=0;for(let i=1;i*i<=m;i++)if(m%i===0)n++;return n};
  const order=[1,...all.filter(m=>m!==1).sort((a,b)=>pairs(b%2?b:b/4)-pairs(a%2?a:a/4)||a-b)];
  const tables=mods.map(m=>{let a=new Uint8Array(m);for(let i=0;i<m;i++)a[i*i%m]=1;return a});
  const isqrt=n=>{if(n<2n)return n;let j=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let k=(j+n/j)>>1n;if(k>=j)return j;j=k}};
  const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let c=a%b;a=b;b=c}return a};
  const hit=(N,a,g)=>{let b=isqrt(g);return b*b===g&&[a-b,a+b].some(x=>{let d=gcd(x,N);return d>1n&&d<N})};
  const rep=(m,a)=>{let q=m;while(q%4===0&&a%2n===0n){q/=4;a/=2n}return q%4===2||q%8===4?null:q};
  const ks=["probes","predictorMul","reconstructMul","corrections","rootCandidates","ambiguous","repTests","filterLookups","filterModulo","smallMul","gapRoots","fullGap","rejectBeforeFullGap","setupDiv","setupModulo"];
  const zero=()=>Object.fromEntries(ks.map(k=>[k,0]));
  const add=(a,b)=>{for(let k of ks)a[k]+=b[k]};
  const ck=(x,s)=>{if(!x)throw Error(s)};
  const constants={};for(let bits of [31,32]){let B=BigInt(Math.floor((bits+8)/2)+1),S=1n<<B;constants[bits]={B,S,T:Object.fromEntries(all.map(m=>[m,isqrt(BigInt(m)*S*S)]))}}
  function baseEval(N,j,r,m,T,S,B) {let c=zero();c.probes++;let f=j,v=r;if(m!==1){let d=((T-S)*j)>>B;c.predictorMul++;c.reconstructMul+=2;f=j+d;v=r+BigInt(m-1)*N-d*(2n*j+d);while(v>=2n*f+1n){v-=2n*f+1n;f++;c.corrections++}ck(c.corrections<=11,"native bound")}
    let a=v===0n?f:f+1n,g=v===0n?0n:2n*f+1n-v;ck(f*f+v===BigInt(m)*N&&v>=0n&&v<=2n*f,"base reconstruction");c.fullGap++;
    c.repTests++;if(rep(m,a)!==m)return{h:false,c,a,g};
    for(let i=0;i<mods.length;i++){c.filterLookups++;if(i)c.filterModulo++;if(!tables[i][Number(i?g%BigInt(mods[i]):g&4095n)])return{h:false,c,a,g}}
    c.gapRoots++;return {h:hit(N,a,g),c,a,g};
  }
  function screen(N,j,r,m,T,S,B,A,nres) {if(m===1){let b=baseEval(N,j,r,m,T,S,B);return b}
    const c=zero();c.probes++;const D=1n<<(2n*B),P=A*T;c.predictorMul++;let f=P>>(2n*B);
    // For nonsquare N, P/D is strictly below sqrt(mN), which is strictly below P/D+1/20.
    const amin=f+1n,amax=amin+((P&(D-1n))>(19n*D)/20n?1n:0n);
    ck(amax===amin||amax===amin+1n,"interval cardinality");
    if(amax!==amin)c.ambiguous++;
    let pass=[];
    for(let a=amin;a<=amax;a++){c.rootCandidates++;c.repTests++;if(rep(m,a)!==m)continue;let ok=true;
      for(let i=0;i<mods.length;i++){let L=mods[i],u=Number(i?a%BigInt(L):a&4095n);c.filterLookups++;if(i)c.filterModulo++;c.smallMul+=2;
        let z=((u*u-(m%L)*nres[i])%L+L)%L;if(!tables[i][z]){ok=false;break}}
      if(ok)pass.push(a)
    }
    if(!pass.length){c.rejectBeforeFullGap++;return{h:false,c,amin,amax}}
    c.fullGap++;c.reconstructMul+=2;let g=BigInt(m)*N-f*f;ck(g>=0n,"lower bound");if(g>=2n*f+1n){g-=2n*f+1n;f++;c.corrections++}
    ck(g<=2n*f&&f*f+g===BigInt(m)*N,"screen reconstruction");
    let a=g===0n?f:f+1n;ck(a>=amin&&a<=amax,"screen interval");if(!pass.includes(a))return {h:false,c,amin,amax};
    g=g===0n?0n:2n*f+1n-g;c.gapRoots++;return {h:hit(N,a,g),c,amin,amax};
  }
  let sieve=new Uint8Array(90001),pr=[];for(let p=2;p<sieve.length;p++)if(!sieve[p]){pr.push(p);for(let k=p*p;k<sieve.length;k+=p)sieve[k]=1}
  let state=20261202>>>0,rand=()=>state=(Math.imul(state,1664525)+1013904223)>>>0,used=new Set(),rows=[],checked=0;
  for(let [cohort,pi,qi] of [["near",[46000,50000],[50001,54000]],["wide",[27000,56000],[38000,80000]]]){
    let pa=pr.filter(p=>p>=pi[0]&&p<=pi[1]),qa=pr.filter(p=>p>=qi[0]&&p<=qi[1]),n=0;
    while(n<192){let p=pa[rand()%pa.length],q=qa[rand()%qa.length],N=BigInt(p)*BigInt(q),bits=N.toString(2).length;if(p===q||bits<31||bits>32||used.has(String(N)))continue;used.add(String(N));n++;
      const j=isqrt(N),r=N-j*j,{B,S,T}=constants[bits],A=j*S+r*S/(2n*j+1n),nr=mods.map(m=>Number(N%BigInt(m)));ck(r>0n,"nonsquare");
      const E={},F={};let rawB=zero(),rawS=zero(),stB=zero(),stS=zero();rawS.setupDiv++;rawS.setupModulo+=mods.length-1;stS.setupDiv++;stS.setupModulo+=mods.length-1;
      for(let m of all){let b=baseEval(N,j,r,m,T[m],S,B),s=screen(N,j,r,m,T[m],S,B,A,nr);ck(b.h===s.h,"hit mismatch");if(m!==1)ck(b.a>=s.amin&&b.a<=s.amax,"ceil interval misses truth");checked++;E[m]=b;F[m]=s;add(rawB,b.c);add(rawS,s.c)}
      let hitM=null;for(let m of order){add(stB,E[m].c);add(stS,F[m].c);if(E[m].h){hitM=m;break}}
      rows.push({cohort,N:String(N),hitM,rawB,rawS,stB,stS});
    }
  }
  const summary={};for(let group of ["near","wide","all"]){let rr=rows.filter(x=>group==="all"||x.cohort===group),t={n:rr.length,hits:rr.filter(x=>x.hitM!==null).length};for(let k of ["rawB","rawS","stB","stS"]){t[k]=zero();for(let r of rr)add(t[k],r[k])}summary[group]=t}
  return{summary,checked,rows};
}
const result=checkScreen();
if(typeof console!=='undefined') console.log(JSON.stringify(result,null,2));
