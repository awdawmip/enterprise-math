// Exact finite sanity check; the universal real-direction proof is analytical.
function check(){
  let count=0,zero=0; const abs=x=>x<0?-x:x;
  const assert=(x)=>{if(!x)throw Error("check failed")};
  for(let k=0;k<117649;k++){
    let n=k,z=[]; for(let i=0;i<6;i++){z.push(n%7-3);n=Math.floor(n/7)}
    let j=0;for(let i=1;i<6;i++)if(abs(z[i])>abs(z[j]))j=i;
    const M=abs(z[j]);if(!M)continue;
    const v=Array(6).fill(0);v[j]=z[j]<0?-1:1;let S=0;
    for(let i=0;i<6;i++)if(i!==j){v[i]=(S>=0? -1:1)*(z[i]<0?-1:1);S+=v[i]*z[i];assert(abs(S)<=M)}
    const w=v.map((x,i)=>i===j?x:-x);
    const dot=(a,b)=>a.reduce((t,x,i)=>t+x*b[i],0);
    assert(dot(z,v)===M+S&&dot(z,w)===M-S&&dot(z,v)>=0&&dot(z,w)>=0);
    assert(dot(v,w)===-4&&dot(v,v)===6&&dot(w,w)===6);
    if(dot(z,v)===0||dot(z,w)===0)zero++;count++;
  }
  assert(count===117648);
  // r>13/20; r<2/3; s0>1/2; sqrt(7/10)<17/20;
  // (1/5)^2<9/70; r>1/3; 3/10+3/7<1.
  assert(3*400>169*7&&3*9<4*7&&3*4>10&&7*400<289*10&&70<9*25&&3*9>7&&3*7+3*10<70);
  return {integer_vectors:count,zero_axial_boundary_cases:zero,rational_guards:"PASS",max_distance_squared_center:"10/7",threshold_squared:"3/10"};
}
console.log(JSON.stringify(check()));
