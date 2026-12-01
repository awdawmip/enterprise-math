function verify(){
  const mod=(x,n)=>((x%n)+n)%n, add=(a,b)=>[a[0]+b[0],a[1]+b[1]], sc=(a,n)=>[a[0]*n,a[1]*n], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1]], conj=a=>[a[0]-a[1],-a[1]], pow=(a,n)=>{let r=[1,0];for(let i=0;i<n;i++)r=mul(r,a);return r}, mp=(a,n,p)=>{let r=1;while(n){if(n%2)r=r*a%p;a=a*a%p;n=Math.floor(n/2)}return r}, Z=[[1,0],[0,1],[-1,1],[-1,0],[0,-1],[1,-1]];
  const stats={scalar_cases:0,scalar_coefficient_comparisons:0,direct_gauss_terms:0,overlap_nonzero:0,principal_zero_extension_cases:0,unit_phase_witnesses:0,rational_identities:0};
  const ok=(p,msg)=>{if(!p)throw Error(msg)};
  for(const [pi,q,ts] of [[[1,3],7,[0,1,3,4,6]],[[4,3],13,[0,1,3]],[[-2,3],19,[0,1]]]){
    const w=mod(-pi[0]*mp(pi[1],q-2,q),q), z=mod(1+w,q), logs=Array.from({length:6},(_,i)=>mp(z,i,q));
    ok(new Set(logs).size===6,"bad sextic root");
    const ch=v=>{v=mod(v,q);return v===0?null:logs.indexOf(mp(v,(q-1)/6,q))};
    const div=(a,k)=>{let u=mul(a,conj(pow(pi,k))),n=q**k;return u.every(x=>x%n===0)?u.map(x=>x/n):null};
    const arr=t=>new Float64Array(2*q**t);
    const put=(a,e,k,c=1)=>{let m=a.length/2,i=2*mod(e,m),v=Z[mod(k,6)];a[i]+=c*v[0];a[i+1]+=c*v[1]};
    const direct=(t,k,j,unit=1)=>{let a=arr(t),pt=pow(pi,t),h=sc(pow(pi,j),unit),ct=conj(pt),n=q**t;
      for(let d=0;d<q**k;d++){let cd=k===0?0:ch(d);if(cd===null)continue;let f=div(add(h,sc(pt,-d)),k);if(!f)continue;
        if(t===0){put(a,0,k*cd);continue;}
        let coeff=mod(mul(f,ct)[1],n);
        for(let v=0;v<n;v++){let cv=ch(v);if(cv===null)continue;put(a,coeff*v,k*cd+t*cv);stats.direct_gauss_terms++}
      }return a};
    const lift=(t,r,j)=>{let a=[];if(j<0)return a;const n=q**t,scale=q**(t-1);
      if(mod(r,6)===0){let c=(j>=t?n:0)-(j>=t-1?scale:0);if(c)a.push([0,0,c]);}
      else if(j===t-1){let b=conj(pi)[1];for(let v=1;v<q;v++)a.push([mod(b*v,q)*scale,r*ch(v),scale]);}
      return a};
    const expected=(t,k,j)=>{let a=arr(t);
      if(t===0){if(k===0||j===0)put(a,0,0);return a;}
      if(k===0){for(let [e,r,c] of lift(t,t,j))put(a,e,r,c);}
      if(k===1&&j>=1){for(let [e,r,c] of lift(t,t-1,j-1))for(let v=1;v<q;v++)put(a,e+mod(conj(pi)[1]*v,q)*q**(t-1),r+ch(v)-ch(-1),c);}
      return a};
    const canon=(a,t)=>{if(t===0)return Array.from(a);let block=2*q**(t-1),last=(q-1)*block;return Array.from(a.slice(0,last), (x,i)=>x-a[last+i%block])};
    const equal=(a,b,t,msg)=>{let x=canon(a,t),y=canon(b,t);ok(x.length===y.length,msg);for(let i=0;i<x.length;i++){ok(x[i]===y[i],msg+" at "+i);stats.scalar_coefficient_comparisons++}};
    for(const t of ts)for(const k of (t===6?[0,1]:[0,1,2]))for(let j=0;j<=t+2;j++){
      let a=direct(t,k,j), b=expected(t,k,j);
      equal(a,b,t,JSON.stringify({q,t,k,j}));stats.scalar_cases++;
      if(t===4&&((k===0&&j===3)||(k===1&&j===4))){ok(canon(a,t).some(x=>x!==0),"overlap should survive");stats.overlap_nonzero++}
      if(t===6&&k===0&&j>=5){ok(canon(a,t)[0]===(j===5?-(q**(t-1)):q**t-q**(t-1)),"principal extension mismatch");stats.principal_zero_extension_cases++}
    }
    if(q===7){const a=direct(1,0,0,1),b=direct(1,0,0,-1);equal(a,Float64Array.from(b,x=>-x),1,"unit phase");ok(canon(a,1).some(x=>x!==0),"unit witness zero");stats.unit_phase_witnesses++}
  }
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let r=a%b;a=b;b=r}return a};
  const rat=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
  const A=(x,y)=>rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]), N=x=>rat(-x[0],x[1]), S=(x,y)=>A(x,N(y)), M=(x,y)=>rat(x[0]*y[0],x[1]*y[1]), D=(x,y)=>rat(x[0]*y[1],x[1]*y[0]), one=rat(1),zero=rat(0),sq=x=>M(x,x), eq=(x,y,label)=>{ok(x[0]===y[0]&&x[1]===y[1],label);stats.rational_identities++};
  for(const Q of [7,13,19,31,43])for(const d of [rat(1,2),rat(-1,2),rat(1,3),rat(-1,3),rat(1,Q),rat(-1,Q)])for(const R of [zero,rat(1,3),rat(-1,3),rat(1,Q),rat(-1,Q)]){
    let h=rat(1,Q), mh=S(one,h), md=S(one,d), mr=S(one,R), X=A(md,M(h,S(d,R)));
    let pstar=D(A(D(S(M(R,mh),M(M(d,h),mh)),mh),A(N(d),M(h,R))),mr);
    let p=A(D(A(one,h),mh),pstar), H=D(M(p,sq(mh)),md);
    let hp=D(M(S(one,sq(h)),X),M(md,mr));eq(H,hp,"principal H");
    let E=S(M(S(one,M(d,h)),D(X,md)),one);
    let T=S(M(mh,sq(d)),M(S(one,M(h,d)),R));eq(E,D(M(h,T),md),"Euler residual");
    let B=S(D(pstar,M(d,p)),h);
    eq(A(B,one),D(N(M(mh,T)),M(d,X)),"compensation exact residual");
    let tail=D(A(M(mh,M(R,S(one,M(h,d)))),M(sq(d),S(X,sq(mh)))),M(d,X));
    eq(A(A(B,one),d),tail,"compensation first-order removal");
  }
  return stats;
}
console.log(JSON.stringify(verify(),null,2));
