/* OAI142 binary-chain Jacobi scalar and exceptional auxiliary-prime check. Exact bounded integer arithmetic; BigInt for field-order exponents. Verification domain encoded below. */
const test = function(){
  const prime=n=>{if(n<2)return false;for(let i=2;i*i<=n;i++)if(n%i===0)return false;return true};
  const mp=(a,e,m)=>{let r=1;a%=m;while(e){if(e%2)r=r*a%m;a=a*a%m;e=Math.floor(e/2)}return r};
  const mod=(a,m)=>(a%m+m)%m;
  let stats={oddCases:0,quadraticCases:0,relaxedOddCases:0,relaxedQuadraticCases:0,originalOddCases:0,originalQuadraticCases:0,extensionCases:0,splitCases:0,divH:0,s1Cases:0,sHigherCases:0,coefficientAssertions:0,chainProductAssertions:0,orderAssertions:0,quadraticAssertions:0,valuationAssertions:0,sequentialDistinctVectors:0,chainDistinctVectors:0,byQ:{},examples:[],tablePairs:0,tablePrimeNeeded:0,tablePrimeOmitted:0};
  let qs=[2,3,5,7,11,13,17,19,31];
  for(const q of qs)for(let p=q+1;p<=997;p++)if(prime(p)){stats.tablePairs++;let need=q===2?p%4===1:mp(p,q-1,q*q)===1;if(need)stats.tablePrimeNeeded++;else stats.tablePrimeOmitted++;}
  for(const q of qs)for(let ell=q+1;ell<=401;ell+=q){if(!prime(ell)||ell===2)continue;let h=(ell-1)/q;
    for(let p=q+1;p<=97;p++){if(!prime(p)||p===ell)continue;const g=mp(p,h,ell);if(g===1)continue;
      if(q===2){let c=mod(ell%4===1?ell:-ell,p),t=p-1,s=0;while(t%2===0){s++;t/=2}const w=mp(c,t,p);if(mp(c,(p-1)/2,p)!==p-1||mp(w,2**(s-1),p)!==p-1||mp(w,2**s,p)!==1)throw Error("quadratic");stats.quadraticCases++;stats.quadraticAssertions+=3;if(ell%24===1)stats.originalQuadraticCases++;else stats.relaxedQuadraticCases++;continue}
      let d=1;while(mp(p,d,q)!==1)d++;let inv=1;while(d*inv%q!==1)inv++;
      let Q=BigInt(p)**BigInt(d), qb=BigInt(q), t=Q-1n,s=0;while(t%qb===0n){s++;t/=qb}
      if((s>1)!==(mp(p,q-1,q*q)===1))throw Error("valuation shortcut");stats.valuationAssertions++;
      let dict=new Map(),lab=new Array(ell).fill(-1);for(let i=0,z=1;i<q;i++,z=z*g%ell)dict.set(z,i);
      for(let a=1;a<ell;a++){const i=dict.get(mp(a,h,ell));if(i===undefined)throw Error("label");lab[a]=i}
      let hist=Array.from({length:q},()=>Array(q).fill(0));for(let a=2;a<ell;a++)hist[lab[a]][lab[mod(1-a,ell)]]++;
      const red=v=>v.slice(0,q-1).map(x=>mod(x-v[q-1],p)),one=()=>[1,...Array(q-2).fill(0)],eq=(a,b)=>a.every((x,i)=>x===b[i]);
      const mul=(a,b)=>{const c=Array(q).fill(0);for(let i=0;i<q-1;i++)for(let j=0;j<q-1;j++)c[(i+j)%q]+=a[i]*b[j];return red(c)};
      const power=(a,e)=>{let r=one();while(e){if(e&1n)r=mul(r,a);e>>=1n;if(e)a=mul(a,a)}return r};
      const jvec=(a,b)=>{let v=Array(q).fill(0);for(let x=0;x<q;x++)for(let y=0;y<q;y++)v[mod(-inv*(a*x+b*y),q)]+=hist[x][y];return v};
      const direct=(a,b)=>{let v=Array(q).fill(0);for(let x=2;x<ell;x++)v[mod(-inv*(a*lab[x]+b*lab[mod(1-x,ell)]),q)]++;return v};
      const sigma=(v,a)=>{let w=Array(q).fill(0);for(let k=0;k<q;k++)w[k*a%q]=v[k];return w};
      let cOld=one();for(let a=1;a<=q-2;a++){const v=jvec(a,1),w=direct(a,1);if(!eq(v,w))throw Error("histogram");stats.coefficientAssertions+=q;cOld=mul(cOld,red(v))}
      cOld=cOld.map(x=>mod(x*ell,p));
      let C=one(),a=1,seen=new Set([1]),base=jvec(1,1),bits=(q-1).toString(2);
      for(let k=1;k<bits.length;k++){let v=sigma(base,a);if(!eq(v,direct(a,a)))throw Error("sigma doubling");stats.coefficientAssertions+=q;C=mul(mul(C,C),red(v));a*=2;if(bits[k]==="1"){seen.add(a);v=jvec(a,1);if(!eq(v,direct(a,1)))throw Error("add-one");stats.coefficientAssertions+=q;C=mul(C,red(v));a++;}}
      if(a!==q-1)throw Error("chain exponent");const c=C.map(x=>mod(x*ell,p));if(!eq(c,cOld))throw Error("chain product");stats.chainProductAssertions++;
      const z=red(Array.from({length:q},(_,i)=>i===1?1:0)),w=power(c,t);
      if(!eq(power(c,(Q-1n)/qb),z)||!eq(power(w,qb**BigInt(s-1)),z)||!eq(power(w,qb**BigInt(s)),one()))throw Error("primary");stats.orderAssertions+=3;
      if(s===1&&!eq(w,z))throw Error("s=1 output");if(s===1){stats.s1Cases++;stats.orderAssertions++;}else stats.sHigherCases++;
      stats.oddCases++;if(ell%(12*q)===1)stats.originalOddCases++;else stats.relaxedOddCases++;
      if(d>1)stats.extensionCases++;else stats.splitCases++;if(h%p===0)stats.divH++;
      stats.sequentialDistinctVectors+=(q-1)/2;stats.chainDistinctVectors+=seen.size;
      const row=stats.byQ[q]??={cases:0,mirrorVectors:(q-1)/2,chainVectors:seen.size,higher:0};row.cases++;if(s>1)row.higher++;
      if(s>1&&stats.examples.length<8)stats.examples.push({p,q,ell,d,s,omega:w});
    }
  }
  return stats;
};
console.log(JSON.stringify(test(),null,2));
