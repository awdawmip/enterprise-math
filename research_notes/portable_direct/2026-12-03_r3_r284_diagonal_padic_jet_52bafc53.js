// R284 PORTABLE continuation; author ChatGPT, no native BRC execution or formal review.
// Load after the unchanged upstream checker at
// 5d76cd3319d0e3d19069b2b122eccda05d84a548:research_notes/portable_direct/2026-12-02_r2_r284_prime_power_lift_afb9d2f9.js
// V8: new Function(upstreamText + "\n" + thisText + ";return r284JetReport();")()
function poleJet(d,h,type,p,r){
 const P=BigInt(p),M=P**BigInt(r),a=BigInt(type+1),b=BigInt(2*d+2-h);
 const {mod,inv}=arithmetic(M);
 if(r>=p)throw Error("interpolation factorial must be a unit");
 const get=t=>lift(d,mod((P*BigInt(t)-b)*inv(a)),type,h,p,r);
 const vals=Array.from({length:r},(_,i)=>get(i)),coeff=Array(r).fill(0n);
 let dif=vals.slice(),poly=[1n],fact=1n;
 for(let k=0;k<r;k++){
  if(k){fact=mod(fact*BigInt(k));let next=Array(poly.length+1).fill(0n);
   for(let j=0;j<poly.length;j++){next[j]=mod(next[j]-BigInt(k-1)*poly[j]);next[j+1]=mod(next[j+1]+poly[j]);}poly=next;}
  const delta=mod(dif[0]*inv(fact));
  for(let j=0;j<poly.length;j++)coeff[j]=mod(coeff[j]+delta*poly[j]);
  dif=dif.slice(1).map((x,i)=>mod(x-dif[i]));
 }
 for(let j=0;j<r;j++)if(coeff[j]%P**BigInt(j)!==0n)throw Error("jet divisibility");
 return {coeff,evalAt:t=>coeff.reduceRight((v,c)=>mod(v*BigInt(t)+c),0n),get};
}
function scanJet(){
 const stats={points:0,eligible:[0,0],zeroLead:[0,0],classes:0,constantZero:0,classesByKind:{},labelsByKind:{},checks:0,nonzeroP3:0,zeroP3:0,rows:[]},classes=new Map();
 for(let d=4;d<=35;d++)for(let q=Math.ceil(4*d*d/5);q<=Math.floor(4*d*d/3);q++){
  stats.points++;
  for(let h=3;h<d;h++)for(let type=0;type<2;type++){
   let x=(type+1)*q+2*d+2-h;
   for(let [p,e] of factors(x)){
    if(p<=(type===0?3*d+1:2*d+3))continue;
    const key=[d,type,h,p].join(":");let c=classes.get(key);
    if(c===undefined){let lead=tail(d,q,type,h,p);if(lead===null)c={eligible:false};else if(lead!==0n)c={eligible:true,zero:false};else{
      let j=poleJet(d,h,type,p,4),P=BigInt(p);
      if(j.coeff[0]%P!==0n)throw Error("lead");
      let cz=j.coeff[0]%(P*P)===0n&&j.coeff[1]%(P*P)===0n;
      c={eligible:true,zero:true,cz,j};
      if(cz){stats.constantZero++;let [A,B,C]=j.coeff.slice(0,3).map(v=>v/(P*P)%P);
       let roots=[];for(let t=0;t<p;t++)if((A+B*BigInt(t)+C*BigInt(t)*BigInt(t))%P===0n)roots.push(t);
       let kind=C!==0n?(roots.length===2?"quadratic_two_simple":roots.length===1?"quadratic_double":"quadratic_no_root"):B!==0n?"linear_simple":A!==0n?"constant_nonzero":"identically_zero";
       c.kind=kind;c.roots=roots;c.row={d,type,h,p,abc:[A,B,C].map(String),kind,roots,labels:[],singularNext:[]};
       for(let t of roots){let der=(B+2n*C*BigInt(t))%P;if(der===0n){let v=j.evalAt(t);if(v%P**3n!==0n)throw Error("root");c.row.singularNext.push({t,FdivP3:String(v/P**3n%P)});}}
       stats.rows.push(c.row);stats.classesByKind[kind]=(stats.classesByKind[kind]||0)+1;
      }stats.classes++;
    }classes.set(key,c);}
    if(!c.eligible)continue;stats.eligible[type]++;if(!c.zero)continue;stats.zeroLead[type]++;
    if(!c.cz)continue;
    let t=x/p,got=lift(d,q,type,h,p,4);if(c.j.evalAt(t)!==got)throw Error("jet mismatch "+key);stats.checks++;
    let predicted=c.roots.includes(t%p);if(predicted!==(got%BigInt(p)**3n===0n))throw Error("quadratic mismatch");
    stats.labelsByKind[c.kind]=(stats.labelsByKind[c.kind]||0)+1;
    if(predicted)stats.zeroP3++;else stats.nonzeroP3++;
    c.row.labels.push({q,t,e,v:got.toString(),p3zero:predicted});
   }
  }
 }return stats;
}
function components(d0,h,type,p,r,t){
 const d=BigInt(d0),P=BigInt(p),M=P**BigInt(r),{mod,inv}=arithmetic(M),a=BigInt(type+1),b=BigInt(2*d0+2-h);
 const q=mod((P*BigInt(t)-b)*inv(a)),u=q+d,m=2n*q+d,x=a*q+b,j=d0-h;
 function pre(n,singular){let arr=[singular?mod(x):1n],unscaled=1n;for(let k=0;k<d0;k++){let i=BigInt(k),num=n-i,den=n+i+3n;if(singular&&k===j-1){if(den!==x)throw Error("wrong pole");arr.push(mod(unscaled*num));}else{let step=mod(num*inv(den));arr.push(mod(arr.at(-1)*step));if(singular&&k<j-1)unscaled=mod(unscaled*step);}}return arr;}
 let U=pre(u,type===0),Vv=pre(m,type===1),V=0n,Q=0n,A=0n,den=inv(2n*u*(2n*u+1n));
 for(let k=0;k<=d0;k++){let l=d0-k,K=BigInt(k),L=BigInt(l),av=mod((K+1n)*(L+1n)*U[k]*Vv[l]),bv=l?mod((K+1n)*L*U[k]*Vv[l-1]):0n;V=mod(V+av);Q=mod(Q+bv);A=mod(A+(u-K)*(u+K+2n)*den*(av+bv));}
 let E=mod((type===1?x:1n)*U[d0]*q*(2n*d+3n)*(m+2n)*inv(2n*(2n*u+1n)*(4n*m+2n))),W=mod(A+E),Z=mod(q*A+Q+V);
 let F=mod(3n*q*(4n*q+3n*d+1n)**2n*W*Q-32n*(3n*q+d+1n)*Z*Z);
 if(F!==lift(d0,q,type,h,p,r))throw Error("component crosscheck");
 return {q,u,m,x:mod(x),W,Q,Z,A,V,E,F,L:mod(12n*q*W*Q),B:mod(32n*(3n*q+d+1n))};
}
function diagExact(d0){
 const d=BigInt(d0),h=(d+3n)/2n,j=Number(d-h),g=(a,b)=>{while(b)[a,b]=[b,a%b];return a<0n?-a:a};
 const R=(a,b=1n)=>{if(b===0n)throw Error("zero denom");if(b<0n){a=-a;b=-b}let z=g(a,b);return [a/z,b/z];};
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),neg=a=>R(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),divr=(a,b)=>R(a[0]*b[1],a[1]*b[0]),I=R;
 let q=R(-3n*d-1n,4n),u=add(q,I(d)),m=add(mul(I(2n),q),I(d));
 let U=[I(1n)],M=[I(0n)],pre=I(1n);
 for(let k=0;k<d0;k++){let i=BigInt(k);
 U.push(mul(U[k],divr(sub(u,I(i)),add(u,I(i+3n)))));
 let num=sub(m,I(i)),den=add(m,I(i+3n));
 if(k===j-1){if(den[0]!==0n)throw Error("pole");M.push(mul(pre,num));}
 else{let step=divr(num,den);M.push(mul(M[k],step));if(k<j-1)pre=mul(pre,step);}
 }
 let V=I(0n),Q=I(0n),A=I(0n),den=mul(mul(I(2n),u),add(mul(I(2n),u),I(1n)));
 for(let k=0;k<=d0;k++){let l=d0-k,K=BigInt(k),L=BigInt(l),av=mul(I((K+1n)*(L+1n)),mul(U[k],M[l])),bv=l?mul(I((K+1n)*L),mul(U[k],M[l-1])):I(0n);
 V=add(V,av);Q=add(Q,bv);let v=divr(mul(sub(u,I(K)),add(u,I(K+2n))),den);A=add(A,mul(v,add(av,bv)));
 }
 let Z=add(mul(q,A),add(Q,V)),L=mul(I(12n),mul(q,mul(A,Q))),B=mul(I(32n),add(mul(I(3n),q),I(d+1n)));return {Z,L,B,A,Q,V};
}
function vnum(a,p){if(a===0n)return Infinity;let v=0;while(a%p===0n){a/=p;v++}return v;}
function powmod(a,e,p){let v=1n;a=(a%p+p)%p;while(e){if(e&1n)v=v*a%p;a=a*a%p;e>>=1n;}return v;}
function diagonalCheck(scan){
 let rows=[];
 for(const row of scan.rows.filter(r=>r.type===1&&2*r.h===r.d+3)){
 let {d,h,p}=row,P=BigInt(p),{mod,inv}=arithmetic(P),a=components(d,h,1,p,4,0),b=components(d,h,1,p,4,1),f=diagExact(d);
 const red=(v,r)=>{let M=P**BigInt(r),{mod,inv}=arithmetic(M);return mod(v[0]*inv(v[1]));};
 for(let key of ["Z","L","B","A","Q","V"])if(red(f[key],4)!==a[key])throw Error("exact pole crosscheck "+[d,p,key]);
 const k=vnum(f.Z[0],P)-vnum(f.Z[1],P),z1=mod((b.Z-a.Z)/P),z=mod(a.Z/P),l=mod(a.L),bb=mod(a.B);
 if(!l||!bb||!Number.isFinite(k)||k<1)throw Error("nonunit diagonal class");
 const ratio=mod(l*inv(bb)),leg=powmod(ratio,(P-1n)/2n,P),kind=leg===1n?"square":"nonsquare";
 const abc=[mod(-bb*z*z),mod(-2n*bb*z*z1),mod(l-bb*z1*z1)];
 if(JSON.stringify(abc.map(String))!==JSON.stringify(row.abc))throw Error("diagonal polynomial mismatch");
 if(a.Z%P!==0n||a.F%(P*P)!==0n)throw Error("class");
 // Normalize at depth k=v_p(Z(0)); check every t mod p against full recurrence mod p^(2k+1).
 const c=mod(f.Z[0]/P**BigInt(k)*inv(f.Z[1])),roots=[],sqrt=[];
 for(let t=0;t<p;t++){
  let T=BigInt(t),want=mod(l*T*T-bb*(c+z1*T)**2n);
  const got=components(d,h,1,p,2*k+1,P**BigInt(k-1)*T).F;
  if(got%P**BigInt(2*k)!==0n||got/P**BigInt(2*k)%P!==want)throw Error("depth-normalized mismatch");
  if(want===0n)roots.push(t);if(mod(T*T)===ratio)sqrt.push(t);
 }
 rows.push({d,h,p,Z0:f.Z.map(String),vZ0:k,z1:String(z1),L:String(l),B:String(bb),ratio:String(ratio),kind,abc:abc.map(String),normalizedConstant:String(c),depthRoots:roots,sqrt,depthChecks:p});
 }return rows;
}
function r284JetReport(){
 const scan=scanJet(),diagonal=diagonalCheck(scan);
 if(scan.points!==7957||scan.constantZero!==15||scan.checks!==37||scan.zeroP3!==0||diagonal.length!==13)throw Error("coverage mismatch");
 return {scan,diagonal,depthChecks:diagonal.reduce((s,r)=>s+r.depthChecks,0)};
}
