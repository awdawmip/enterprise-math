// Exact finite metadata tests only: labeled allocation keys, no scientific state or BRC kernel execution.
function check(){
 const pop=x=>{let n=0;while(x){x&=x-1;n++;}return n;};
 const C=(n,k)=>{if(k<0||k>n)return 0;let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;if(!Number.isSafeInteger(r))throw Error("unsafe count");return r;};
 const assert=(x,msg)=>{if(!x)throw Error(msg);};
 const sub=(u)=>{let a=[];for(let s=u;;s=(s-1)&u){a.push(s);if(!s)return a;}};
 let domains=0,fibers=0,jointDomains=0,jointPatterns=0,stageCases=0;
 for(let n=0;n<=8;n++){
  let full=(1<<n)-1, fees=Array.from({length:n},(_,i)=>(7*i+3)%11);
  const cost=a=>fees.reduce((s,f,i)=>s+((a>>i)&1)*f,0);
  for(let k=0;k<=Math.min(4,n);k++)for(let u=0;u<=full;u++){
   const aList=sub(full).filter(a=>pop(a)===k), omitted=full^u,m=pop(omitted);let sum=0;
   for(let p of sub(u)){
    const actual=aList.filter(a=>(a&u)===p), d=k-pop(p), expected=C(m,d);
    assert(actual.length===expected,"fiber multiplicity");
    if(expected){
     let keys=fees.map((f,i)=>({f,i})).filter(x=>omitted&(1<<x.i)).sort((x,y)=>x.f-y.f||x.i-y.i);
     let lo=p,hi=p;for(let j=0;j<d;j++){lo|=1<<keys[j].i;hi|=1<<keys[keys.length-1-j].i;}
     assert(actual.includes(lo)&&actual.includes(hi),"witness");
     assert(cost(lo)===Math.min(...actual.map(cost))&&cost(hi)===Math.max(...actual.map(cost)),"fee extrema");
    }
    sum+=expected;fibers++;
   }
   assert(sum===C(n,k),"Vandermonde");domains++;
  }
 }
 for(let n=0;n<=5;n++){
  let full=(1<<n)-1;
  for(let k=0;k<=Math.min(4,n);k++){
   const A=sub(full).filter(a=>pop(a)===k);
   for(let u=0;u<=full;u++)for(let v=0;v<=full;v++){
    const m=n-pop(u|v);
    for(let p of sub(u))for(let q of sub(v)){
     const actual=A.filter(a=>(a&u)===p&&(a&v)===q).length;
     const expected=((p^q)&u&v)?0:C(m,k-pop(p|q));
     assert(actual===expected,"joint multiplicity");jointPatterns++;
    }
    jointDomains++;
   }
  }
 }
 const stage=(a,b,m,k)=>{let lo=Math.max(0,k-m), A=0,B=0,L=0;for(let i=0;i<=Math.min(a,k);i++)A+=C(a,i);for(let j=0;j<=Math.min(b,k);j++)B+=C(b,j);
 for(let i=0;i<=Math.min(a,k);i++)for(let j=0;j<=Math.min(b,k);j++)if(i+j>=lo&&i+j<=k)L+=C(a,i)*C(b,j);
 return {a,b,m,k,raw:C(a+b+m,k),P:A+B,J:A+L,Q:L,total:2*A+B+2*L};};
 for(let a=0;a<=5;a++)for(let b=0;b<=5;b++)for(let m=0;m<=5;m++)for(let k=0;k<=Math.min(4,a+b+m);k++){
  const st=stage(a,b,m,k);let L=0;for(let x=0;x<(1<<a);x++)for(let y=0;y<(1<<b);y++){let d=k-pop(x)-pop(y);if(d>=0&&d<=m)L++;}
  assert(L===st.Q,"stage fold count");stageCases++;
 }
 return {domains,fibers,jointDomains,jointPatterns,stageCases,examples:[4,6,7,8].map(a=>stage(a,a,24-2*a,4)),status:"PASS"};
}

// Actual V8 execution summary:
// {"domains":2529,"fibers":49147,"jointDomains":6713,"jointPatterns":331228,"stageCases":1045,"examples":[{"a":4,"b":4,"m":16,"k":4,"raw":10626,"P":32,"J":179,"Q":163,"total":374},{"a":6,"b":6,"m":12,"k":4,"raw":10626,"P":114,"J":851,"Q":794,"total":1759},{"a":7,"b":7,"m":10,"k":4,"raw":10626,"P":198,"J":1570,"Q":1471,"total":3239},{"a":8,"b":8,"m":8,"k":4,"raw":10626,"P":326,"J":2680,"Q":2517,"total":5523}],"status":"PASS"}
