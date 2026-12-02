// Exact regressions for the inherited EXTERNAL integer-lattice counting model.
// Closed balls only; the analytic theorem uses open balls. Not native BRC.
function check() {
  const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b){let c=a%b;a=b;b=c;}return a;};
  const mod=(a,p)=>((a%p)+p)%p;
  const mu=d=>{let m=1;for(let q=2;q*q<=d;q++)if(d%q===0){d/=q;m=-m;if(d%q===0)return 0;}return d>1?-m:m;};
  let assertions=0, rectangleCases=0, rankTwoRectangles=0;
  const assert=(x,s)=>{assertions++;if(!x)throw Error(s);};
  for(const p of [3,5,7,11,13,17,19,23,29,31,37,41,43])
    for(let K=1;K<=Math.min(8,p-1);K++)
      for(let H=1;H<=Math.min(8,p-1);H++)
        for(let t=1;t<p;t++){
          let M=0,w=null,ind=false;
          for(let u=-K;u<=K;u++)for(let v=-H;v<=H;v++)if(mod(v-t*u,p)===0){
            M++;if(u||v){if(!w)w=[u,v];else if(w[0]*v-w[1]*u!==0)ind=true;}
          }
          rectangleCases++;
          if(ind){rankTwoRectangles++;assert(2*K*H>=p,"rank 2 determinant");assert(M*p<=18*K*H,"rectangle bound");}
          else if(2*K*H<p)assert(!ind,"small rectangle rank");
        }
  const rows=[];
  for(const [p,H] of [[13,4],[17,5],[19,5],[31,6]]){
    const inv=Array(p).fill(0);
    for(let i=1;i<p;i++)for(let j=1;j<p;j++)if(i*j%p===1){inv[i]=j;break;}
    const line=Array.from({length:H+1},()=>new Map()),ray=Array.from({length:H+1},()=>new Map()),prim=new Map();
    const v=Array(6).fill(0);
    let N=0,all=0;
    const add=(m,k)=>m.set(k,(m.get(k)||0)+1);
    function visit(i,remaining){
      if(i<6){for(let z=-Math.floor(Math.sqrt(remaining));z*z<=remaining;z++){v[i]=z;visit(i+1,remaining-z*z);}return;}
      const first=v.findIndex(x=>x!==0);if(first<0)return;
      all++;const g=v.reduce((a,b)=>gcd(a,b),0),s=v[first]>0?1:-1;
      const r=v.map(x=>s*x/g).join(",");
      let key=0;for(const x of v)key=key*p+mod(x*inv[mod(v[first],p)],p);
      for(let d=1;d<=g;d++)if(g%d===0){add(line[d],key);add(ray[d],r);}
      if(g===1){N++;add(prim,key);}
    }
    visit(0,H*H);
    const dot=(a,b)=>{let z=0;for(const [k,v] of a)z+=v*(b.get(k)||0);return z;};
    const E=dot(prim,prim);
    let mob=0,Q11=0;
    for(let d=1;d<=H;d++)for(let e=1;e<=H;e++){
      let Q=dot(line[d],line[e])-dot(ray[d],ray[e]);
      assert(Number.isSafeInteger(Q)&&Q>=0,"nonparallel count");
      if(d===1&&e===1)Q11=Q;
      assert(BigInt(Q)*BigInt(d*e*p)**6n<=BigInt(p-1)*BigInt(18*H*H)**6n,"global Q bound");
      mob+=mu(d)*mu(e)*Q;
    }
    assert(E-2*N===mob,"double Mobius nonparallel equality");
    assert(N%2===0&&(E-2*N)%8===0,"sign pair factor");
    rows.push({p,H,all,N,L:prim.size,E,primitiveNonparallel:E-2*N,Q11,mobius:mob});
  }
  return {assertions,rectangleCases,rankTwoRectangles,rows};
}
