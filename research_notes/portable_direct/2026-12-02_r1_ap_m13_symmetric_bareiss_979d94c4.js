// Independent m=12 extension of a9c07b405a4f461d47463327c11b121b030bb271; preserve original pivoted determinant for zero-pivot fallback.
// Exact row-denominator-scaled cofactor interpolation and Mobius positivity.
// No floating-point arithmetic enters the certificate. Run: node this_file.js
function certificate(m) {
  const n=m-1,b=m*m,z=2*m-1,N=2*n*n;
  const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a};
  const assert=(x,msg)=>{if(!x)throw Error(msg)};
  const div=(a,b)=>{assert(b!==0n && a%b===0n,"nonexact division");return a/b};
  const prod=a=>a.reduce((x,y)=>x*y,1n);
  const fact=k=>prod(Array.from({length:k},(_,i)=>BigInt(i+1)));
  const D=Array(z).fill(1n),w=[1n];
  for(let i=1;i<=n;i++)w.push(div(-w[i-1]*BigInt(m-i),BigInt(i)));
  for(let i=0;i<m;i++)for(let j=0;j<m;j++)for(let s=0;s<=n;s++){
    let k=BigInt(i+1+m*j+b*s);D[i]=D[i]/gcd(D[i],k)*k;
    if(j<n)D[m+j]=D[m+j]/gcd(D[m+j],k)*k;
  }
  const layers=Array.from({length:n+1},()=>Array.from({length:z},()=>Array(z).fill(0n)));
  for(let i=0;i<m;i++)for(let j=0;j<m;j++)for(let s=0;s<=n;s++){
    let k=BigInt(i+1+m*j+b*s),c=w[s]*w[i]*w[j],a=D[i]/k*c;
    layers[s][i][i]+=a;
    if(j<n){let q=D[m+j]/k*c;layers[s][m+j][m+j]+=q;layers[s][i][m+j]-=a;layers[s][m+j][i]-=q}
  }
  function evaldetOriginal(t,den=1n){
    const pow=Array.from({length:n+1},(_,s)=>t**BigInt(s)*den**BigInt(n-s));
    const L=Array.from({length:z},(_,i)=>Array.from({length:z},(_,j)=>layers.reduce((v,layer,s)=>v+pow[s]*layer[i][j],0n)));
    let prev=1n,sign=1n;
    for(let k=0;k<z-1;k++){
      let p=k;while(p<z&&L[p][k]===0n)p++;
      if(p===z)return 0n;
      if(p!==k){[L[p],L[k]]=[L[k],L[p]];sign=-sign}
      let a=L[k][k];
      for(let i=k+1;i<z;i++){
        for(let j=k+1;j<z;j++)L[i][j]=div(a*L[i][j]-L[i][k]*L[k][j],prev);
        L[i][k]=0n
      }
      prev=a
    }
    return sign*L[z-1][z-1]
  }

// Symmetric row-scaled Bareiss: R_ij/D_i = R_ji/D_j holds for all
// surviving rows after fraction-free Schur updates with no row swaps.
// If a diagonal pivot vanishes, use the inherited pivoted full checker.
function evaldet(t,den=1n){
    const pow=Array.from({length:n+1},(_,s)=>t**BigInt(s)*den**BigInt(n-s));
    const L=Array.from({length:z},(_,i)=>Array.from({length:z},(_,j)=>j<i?0n:layers.reduce((v,layer,s)=>v+pow[s]*layer[i][j],0n)));
    let prev=1n;
    for(let k=0;k<z-1;k++){
      const a=L[k][k];if(a===0n)return evaldetOriginal(t,den);
      for(let i=k+1;i<z;i++){
        const u=L[k][i]===0n?0n:div(L[k][i]*D[i],D[k]);
        for(let j=i;j<z;j++){
          const v=a*L[i][j]-u*L[k][j];
          L[i][j]=v===0n?0n:div(v,prev);
        }
      }
      prev=a;
    }
    return L[z-1][z-1];
  }

  // Prior exact vanishing order n justifies integer-polynomial division by t^n.
  // N is an a priori degree bound AFTER division; no assumed top-degree cancellation.
  let vals=Array.from({length:N+1},(_,i)=>{let t=BigInt(i+1);return div(evaldet(t),t**BigInt(n))});
  let delta=[],f=1n;
  for(let k=0;k<=N;k++){
    if(k)f*=BigInt(k);delta.push(div(vals[0],f));
    vals=vals.slice(1).map((x,i)=>x-vals[i])
  }
  let q=[delta[N]];
  for(let k=N-1;k>=0;k--){
    let p=Array(q.length+1).fill(0n);
    for(let j=0;j<q.length;j++){p[j]-=BigInt(k+1)*q[j];p[j+1]+=q[j]}
    p[0]+=delta[k];q=p
  }
  while(q.length>1&&q.at(-1)===0n)q.pop();
  const d=q.length-1;
  assert(d===2*n*n-n,"degree");
  // Independent check at t=1/2, scaled by den^(n*z).
  assert(evaldetOriginal(1n,2n)===q.reduce((v,a,k)=>v+a*2n**BigInt(n*z-n-k),0n),"half-point");
  // Endpoint formula proved by Cauchy-Binet and divided differences.
  function endpoint(s,r){
    let num=prod(D)*BigInt(n)**BigInt(n)*BigInt(b)**BigInt(2*n)*BigInt(m)**BigInt(n*n)*BigInt(m*(2*b*r+m*m+1)/2);
    let den=1n;
    for(let j=0;j<m;j++){
      num*=w[j]*w[j]*fact(n)**2n;
      for(let i=1;i<=m;i++)den*=BigInt(m*j+b*s+i)*BigInt(m*j+b*r+i)
    }
    return div(num,den)
  }
  assert(q[0]===endpoint(0,1),"constant endpoint");
  assert(q[d]===(-1n)**BigInt(n)*endpoint(n,n-1),"infinite endpoint");
  let bh=Array(d+1).fill(0n);
  for(let k=0;k<=d;k++){
    let C=1n;
    for(let j=0;j<=d-k;j++){
      bh[k+j]+=q[k]*C;
      if(j<d-k)C=div(C*BigInt(d-k-j),BigInt(j+1))
    }
  }
  const nonpositive=bh.flatMap((x,i)=>x<=0n?[i]:[]);
  assert(bh[d]===evaldetOriginal(1n),"t=1 endpoint");
  let minimum=bh.reduce((a,b)=>a<b?a:b);
  const p=1000000007n;
  return {m,integer_grid_points:N+1,tau_degree:n+d,forced_order:n,mobius_degree:d,positive_coefficients:bh.length-nonpositive.length,nonpositive_indices:nonpositive,half_point:true,constant_endpoint:true,infinite_endpoint:true,at_one:true,row_scale_digits:D.map(x=>x.toString().length),minimum_scaled_coefficient:minimum.toString(),coefficient_residues_mod_1000000007:bh.map(x=>Number(x%p))};
}



const result=[13].map(certificate);
console.log(JSON.stringify(result,null,2));
