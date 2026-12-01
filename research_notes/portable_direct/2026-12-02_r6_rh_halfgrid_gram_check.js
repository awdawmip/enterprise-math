// R6 anchored half-grid Gram: exact integer checks of rational min kernel,
// two-endpoint replacement, Pythagoras, and diagonal phase counterexample.
// No trigonometric approximation and no native BRC execution.
function verify(){
 const X=[1n,2n,4n,5n], W=3n, L=12n;
 const abs=x=>x<0n?-x:x;
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const tail=(atoms,k)=>atoms.reduce((s,[x,b])=>s+(x>BigInt(k)?b:0n),0n);
 const gram=a=>a.reduce((s,[x,b])=>s+a.reduce((z,[y,c])=>z+b*c*(x<y?x:y),0n),0n);
 const sq=a=>a.reduce((s,b)=>s+b*b,0n);
 let tested=0, sharp=0, ratioChecks=0;
 for(let p=0;p<625;p++){
  let k=p, b=[];for(let j=0;j<4;j++){b.push(BigInt(k%5-2));k=Math.floor(k/5);}
  const a=X.map((x,i)=>[x,W*b[i]]);
  const coarse=[];
  let cap=0n;
  for(const [l,r] of [[0n,3n],[3n,6n]]){
   let s=0n,t=0n,V=0n;
   for(let i=0;i<4;i++)if(X[i]>l&&X[i]<r){
    s+=b[i]*(r-X[i]);t+=b[i]*(X[i]-l);V+=W*abs(b[i]);
   }
   coarse.push([l,s],[r,t]);cap+=(r-l)*V*V;
  }
  const u=Array.from({length:6},(_,i)=>tail(a,i));
  const v=Array.from({length:6},(_,i)=>tail(coarse,i));
  const d=u.map((x,i)=>x-v[i]);
  assert(gram(a)===sq(u),'fine Gram');
  assert(gram(coarse)===sq(v),'coarse Gram');
  assert(d.slice(0,3).reduce((s,x)=>s+x,0n)===0n,'cell mean left');
  assert(d.slice(3).reduce((s,x)=>s+x,0n)===0n,'cell mean right');
  assert(sq(u)===sq(v)+sq(d),'Pythagoras');
  assert(4n*sq(d)<=cap,'variance bound');
  if(cap>0n&&4n*sq(d)===cap)sharp++;
  tested++;
 }
 // min-kernel energy for equal magnitude, opposite phase at x=1/3,
 // y=(m+1)/(3m); scaled by 3m, both b=1 or b=-1.
 for(let m=2n;m<=10001n;m++){
  const x=m,y=m+1n;
  const plus=gram([[x,1n],[y,1n]]);
  const minus=gram([[x,1n],[y,-1n]]);
  assert(minus===1n&&plus===4n*m+1n,'ratio identity');
  ratioChecks++;
 }
 // sharp cell bound: one jump at midpoint of width 2, b=1;
 // scale b by 2 to keep endpoint masses integral.
 const a=[[1n,2n]],v=[[0n,1n],[2n,1n]];
 const d=[tail(a,0)-tail(v,0),tail(a,1)-tail(v,1)];
 assert(4n*sq(d)===2n*4n,'sharp variance constant');
 return {status:"EXACT_PASS",grid_denominator:Number(L),weight_vectors:tested,gram_checks:2*tested,cell_mean_checks:2*tested,pythagoras_checks:tested,variance_checks:tested,nontrivial_equalities_on_grid:sharp,phase_ratio_checks:ratioChecks,sharp_constant_witness:true};
}

// Executed in V8; result: {"status":"EXACT_PASS","grid_denominator":12,"weight_vectors":625,"gram_checks":1250,"cell_mean_checks":1250,"pythagoras_checks":625,"variance_checks":625,"nontrivial_equalities_on_grid":0,"phase_ratio_checks":10000,"sharp_constant_witness":true}
