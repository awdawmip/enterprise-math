# R284LP — Candidate-conditioned paired unit-root obstruction and density bound for residual-compatible budgets

2026-11-29. Author derivation and exact author computation; NOT_REVIEWED. Auxiliary signed arithmetic, not a native spatial attribution. Researcher EM-DIRECT-0C386E / TASK_RESEARCH, own session MCP-8cd6c4fa26b9459d923ff73ba0082220, Activity RA-B82240E8488EF5A1DA5186C4. Own recovery r1-20261129-2300-recover-v1 confirms original registration SUCCEEDED and no RUN, no protected execution authorization. Owner read r1-20261129-2300-owner-leased-v1 SUCCEEDED, as_of 2026-11-29T15:00:20.520467Z, 550 tasks, empty LEASED filter, snapshot INV-8d0428e89d9dab04c55b5a4fc4e13688, Source 5007bb44da7102f848f9407bffaa5a7c60ac49b3; Source drift recorded, no live write authority inferred. Independent own unfinished informed line; no shared task/claim mutation. Global entry blobs verified same immutable snapshot d63a6647ffc0952ad713a0a874390fdb0e480aa7. P000 V4/V5, ACTIVE worldview, joint-observer, portable, residual and research-method rules consulted.

Frozen science: LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md; LI 4a5c8f8e286541b01380a3719673be4217723db4:research_notes/portable_direct/R284LI_ROUGH_FIBER_JACOBI_AND_TRANSPORT_20261129.md; LJ 076cf1bae13d18d33261cbb29ffa2528724c6efe:research_notes/portable_direct/R284LJ_CONSTANT_STATE_AFFINE_FIBER_TRANSPORT_20261129.md; LM 1b2707f5a73c46aed65cd413e775eff36b36f89f:research_notes/portable_direct/R284LM_UNIT_ROOT_COUNTS_AND_RECTANGULAR_HEIGHT_20261129.md; LO 40e6c8e27ea895b5ef2c37378aea558a8f6f4fce:research_notes/portable_direct/R284LO_EDGE_PRIME_FORMAL_FACTOR_AND_DISCRIMINANT_LIMIT_20261129.md. Underlying pins inherited unchanged, in particular LG 1d921fd873a2330ec382f4b2cf61ec9dde7e1377:research_notes/portable_direct/R284LG_UNBOUNDED_GAP_DOUBLE_FIBER_SIGN_20261129.md final sign theorem as previously scoped. No new review or global novelty assertion; do not rerun prior positive-budget bridge.

## 1. Uniform normalized affine reconstruction at all rough primes

For d=3m+2j, r=m+j, j>=2, let U=2m+j+1, M=m+1, g=j-1, Y=2d+2 and p>Y prime. Use the unit normalized formal coordinate t=X/X_actual. At fixed d this is the SAME t across all fibers by LI's unit transport; all the following observations retain their labels. In each of the four signed beta streams (L,K,h)=(U,M,g),(M,U,g),(U,M,g+1),(M,U,g+1), define f_h(a)=(-1)^a binom(2L,a) Beta(h+a,2K+1). Use LH/LJ's polynomial weights (L-a)(K+h+a), and optionally multiply by (U^2-t_a^2)/J, J=2(U-1)(2U-1), t_a=L-a in first stream or K+h+a in second. Include prefactor mu*(-1)^(h-1), mu=2 or 1. Let P be the truncated weighted sum a=0..L, F the full weighted sum a=0..2L. LJ's linear moments and LH's full-prefix endpoint yield formal boundary B=0 -> complete moment F; first stream boundary independent of X, second boundary proportional to X. Thus first stream contributes the constant P, second contributes F+t(P-F). This is exactly LO section 1's argument without using its edge-prime restriction: no reflection is needed for this assertion, and all factorial and moment denominators are <=Y. Endpoint E(t)=t E_actual by LJ. Recover Q,V,A,W,Z and S as before. This provides an independent O(d) field-arithmetic per-label coefficient reconstruction with factorial/inverse tables of length O(d), without finite-difference expansion; not a faster aggregate bit-complexity claim. The normalized mode does evaluate X_actual, unlike LI's prefix discriminant mode. All coefficients and actual evaluations are exact. BRC scope: preserves all four signed stream observers and original endpoint, and the entire labeled quadratic under the declared coordinate change; does not replace full branch state.

## 2. Common-prime paired exclusion

For two consecutive candidate budgets q,q+1 and n=q+r=(q+1)+(r-1), with both r,r-1 in I_d and p>Y dividing n, LD requires respectively S_{d,r}(1)=0 and S_{d,r-1}(1)=0. Let R_{r,p} be the set of unit roots of the formal normalized quadratic. Since t=1 is a unit, if BOTH unit-root sets are empty, this SINGLE shared prime excludes both endpoints, without evaluating S at t=1 as a logical premise. More generally any root of either endpoint must give a t in the labeled union at that prime; intersection would be an invalid replacement for the union if testing whether either endpoint can be a root. Distinct fibers are not declared redundant. Nonsquare discriminants for both suffice and are scale invariant; a unit-root count of zero can also result from linear or constant degeneracy. LO proves edge primes cannot yield zero-root witnesses when the polynomial is nonzero, so restrict paired witness search to nonedge primes. This is a paired arithmetic certificate, not an assertion of independence or a claim that every pair of candidates has a shared witness. The computed implementation normalizes using X_actual; the logical certificate can instead be produced by the coefficient-only LH/LJ route.

## 3. Uniform deterministic near-root density bound (conditional only on inherited LG nonzero threshold)

Use LD's integer carrier J_{d,r}=lcm(1,...,2d-r+2)^8 S_{d,r}; for all sufficiently large d, LG supplies S != 0 for every r in I_d, and LD gives log|J_{d,r}| <= C d with one absolute C. Write M_d=|I_d|=d/6+O(1). Let Q be ANY interval of L consecutive integer budgets within [4d^2/5,4d^2/3]. All rough parts (q+r)^(>Y) are either 1 or a single prime for large d, as q+r<Y^2; different r have disjoint prime labels for each q. Put
T(q)=sum_{r,p>Y:p|q+r} log p,
B(q)=sum_{r,p>Y:p|q+r, p|J_{d,r}} log p.
LD gives T(q)=M_d log d+O(d) uniformly. For a fixed r, all primes in B(q) divide the nonzero fixed integer J_{d,r}, so their total log weight is <=Cd. A prime p>Y occurs in an interval of L consecutive q values at most L/p+1 <=L/(Y+1)+1 times. Consequently
sum_{q in Q} B(q) <= C d M_d (L/(Y+1)+1).
For any fixed eps in (0,1], the number of q in Q with B(q)>=eps T(q) is O_eps((L+d)/log d), using T>=M_d log d/2 for all sufficiently large d. In particular all q surviving EVERY actual rough-fiber nonzero test satisfy B=T and their number is O((L+d)/log d). On windows L>=c d this is a vanishing relative fraction O(1/log d); on the full quadratic window it is O(d^2/log d). This is a deterministic density bound on the arithmetic sieve survivor set, with no independence assumption. It uses actual S nonzero heights, not merely the formal polynomial's primitivity. It does not prove the one or two specifically root-adjacent budgets lie outside the exceptional set. A stronger short-window or pointwise result remains the missing theorem. The average bad mass bound is a reusable obstruction to modeling the whole fiber family as unrestricted exceptional labels.

## 4. Exact candidate-conditioned computation

Read the 100 frozen LD signed rows 4901<=d<=5000, both q endpoints; no recomputation of signs or real-root location. Extract all rough prime labels on all fibers for all 200 candidates; each n is below Y^2 and rough part is verified prime by trial division. For d in [4901,4920,4956,4970,4990,5000], compute the entire labeled quadratic for BOTH endpoints, including edge, no stopping at a first exclusion. For every d search the first 48 shared coordinate positions (including index 0 which has only one endpoint) for a common nonedge zero-unit-root witness; in the six complete scans continue to full coverage (so a missing early witness can be found later). Exact arithmetic uses JS Number integer operations with every modular multiplication reduced, p<=26656185 and p^2<2^53; the few unmodded polynomial factors are bounded by O(d^2), with each multiply by a residue also below 2^53. BigInt used for reduced base-height and exact weighted product comparisons. Independent original derivative check at all actual zero labels and indicated zero-unit-root/first labels; not independent reviewer acceptance. Unit-root counts are from LM with all coefficients retained, including constant, linear and zero cases. For full sweeps, exact height D is |numerator(X0)|*denominator(X0) reduced, and compare P1^3 P2 > D^3, P1 > D using BigInt; these comparisons ignore zero-root labels, which already exclude the candidate. Numeric logs are descriptive only; the integer comparisons are exact. All prime labels can be reproduced from the frozen rows and exact code. The full output includes each candidate summary, every paired certificate and every actual zero witness; no finite range extension or claim of universal exclusion.

Summary: {"fullD":[4901,4920,4956,4970,4990,5000],"aggregate":{"rho":[3218,1,3233,0],"actualZero":0,"total":6452,"edge":0},"pairHits":100,"pairMax":41,"pairMiss":[],"fullLabels":6452,"earlyLabels":897,"directChecks":485}

## 5. Reproduction

Standalone JavaScript; no credentials, external packages or network. Input rows extracted from LD sign rows at the exact pin above.
```js
function compute(rows){
 const max=Math.max(...rows.map(([d,q])=>q+Math.floor(d/2)+1)), lim=Math.floor(Math.sqrt(max)),pr=[];
 let sieve=new Uint8Array(lim+1);for(let i=2;i<=lim;i++)if(!sieve[i]){pr.push(i);for(let k=i*i;k<=lim;k+=i)sieve[k]=1}
 function rough(n,Y){let z=n;for(const p of pr){if(p>Y||p*p>z)break;while(z%p===0)z/=p}if(z>Y){if(z>=Y*Y)throw Error("rough bound");for(const p of pr){if(p*p>z)break;if(z%p===0)throw Error("rough not prime")}return z}return 0}
 function obs(d,r,p){
  const m=d-2*r,j=3*r-d,U=2*m+j+1,M=m+1,g=j-1,Y=2*d+2;
  if(m<0||j<2||p<=Y||p*p>=2**53)throw Error("domain");
  const mod=x=>(x%p+p)%p, mul=(x,y)=>mod(x*y), sg=n=>n%2?-1:1;
  let f=new Float64Array(Y+1),fi=new Float64Array(Y+1),iv=new Float64Array(Y+1);f[0]=fi[0]=1;iv[1]=1;
  for(let i=1;i<=Y;i++){if(i>1)iv[i]=mod(-Math.floor(p/i)*iv[p%i]);f[i]=mul(f[i-1],i);fi[i]=mul(fi[i-1],iv[i]);}
  const pow=(x,k)=>{let z=1;while(k){if(k%2)z=mul(z,x);x=mul(x,x);k=Math.floor(k/2)}return z};
  const choose=(n,k)=>mul(mul(f[n],fi[k]),fi[n-k]),beta=(x,y)=>mul(mul(f[x-1],f[y-1]),fi[x+y-1]);
  const J=mul(iv[2*(U-1)],iv[2*U-1]),X=mul(mul(sg(M),choose(2*M,M)),beta(M+g,2*U+1));
  let V=[0,0],Q=[0,0],A=[0,0];
  const add=(a,b)=>[mod(a[0]+b[0]),mod(a[1]+b[1])],scale=(a,k)=>a.map(x=>mul(x,k));
  for(const first of [true,false])for(const h of [g,g+1]){
   const L=first?U:M,K=first?M:U,mu=first?2:1;let P=0,Pw=0,F=0,Fw=0;
   for(let a=0;a<= (first?L:2*L);a++){
    const z=L-a,w=K+h+a,t=first?z:w;
    const b=mul(mul(mul(mu*sg(h-1+a),choose(2*L,a)),beta(h+a,2*K+1)),mul(z,w));
    const bw=mul(b,mul(mod(U*U-t*t),J));
    F=mod(F+b);Fw=mod(Fw+bw);if(a<=L){P=mod(P+b);Pw=mod(Pw+bw)}
   }
   const aff=first?[P,0]:[F,mod(P-F)],aw=first?[Pw,0]:[Fw,mod(Pw-Fw)];
   if(h===g)Q=add(Q,aff);else V=add(V,aff);A=add(A,aw);
  }
  let E=mul(X,sg(j)*M);for(const a of [-r,2*d+3,m+2,iv[M+1],iv[2],iv[2*U-1],iv[4*m+2]])E=mul(E,a);
  const W=add(A,[0,E]),Z=add(add(V,Q),scale(A,-r)),alpha=mul(-3*r,mul(5*m+2*j+1,5*m+2*j+1)),bta=32*g;
  const quad=(a,b)=>[mul(a[0],b[0]),mod(mul(a[0],b[1])+mul(a[1],b[0])),mul(a[1],b[1])];
  const S=quad(W,Q).map((x,i)=>mod(mul(alpha,x)+mul(bta,quad(Z,Z)[i]))),[c,b,a]=S,D=mod(mul(b,b)-mul(4,mul(a,c))),chi=D===0?0:(pow(D,(p-1)/2)===1?1:-1);
  const rho=a!==0?1+chi-(c===0?1:0):b!==0?(c===0?0:1):c===0?p-1:0;
  const actual=mod(a+b+c);if(rho===0&&actual===0)throw Error("root count mismatch");
  // Independent direct derivative for every actual-zero witness and the first sampled witness per endpoint.
  function direct(){const u=U-1;function rr(v,der){let R=[1],D=[0];for(let i=0;i<d;i++){let h=iv[v+i+3],x=mul(v-i,h),dx=mul(der*(2*i+3),mul(h,h));R.push(mul(R[i],x));D.push(mod(mul(D[i],x)+mul(R[i],dx)))}return [R,D]}
    const [R,Rd]=rr(u,1),[N,Nd]=rr(m,2);let v=0,q=0,a=0;
    for(let k=0;k<=d;k++){let l=d-k,ad=mul((k+1)*(l+1),mod(mul(Rd[k],N[l])+mul(R[k],Nd[l]))),bd=l?mul((k+1)*l,mod(mul(Rd[k],N[l-1])+mul(R[k],Nd[l-1]))):0;v=mod(v+ad);q=mod(q+bd);a=mod(a+mul(mul((u-k)*(u+k+2),J),mod(ad+bd)))}
    const norm=mul(choose(2*u+2,u),choose(2*m+2,m));let e=Rd[d];for(const h of [-r,2*d+3,m+2,iv[2],iv[2*u+1],iv[4*m+2]])e=mul(e,h);
    const z=mod(v+q-mul(r,a));return {actual:mul(mul(norm,norm),mod(mul(alpha,mul(mod(a+e),q))+mul(bta,mul(z,z)))),components:[v,q,a,e].map(x=>mul(norm,x))};
  }
  return {rho,actual,chi,S,components:[mod(V[0]+V[1]),mod(Q[0]+Q[1]),mod(A[0]+A[1]),E],direct};
 }
 const fullSet=new Set([4901,4920,4956,4970,4990,5000]), summaries=[], pairs=[], zeros=[], checks=0;
 let crosschecks=0,fullLabels=0,earlyLabels=0;
 for(const [d,q] of rows){
  const lo=Math.ceil((d+2)/3),hi=Math.floor(d/2),Y=2*d+2;
  let stats=[0,1].map(k=>({d,q:q+k,total:0,edge:0,logMass:0,rho:[0,0,0,0],actualZero:0,logBad:0,logP1:0,logP2:0,logNonedge:0,weightedPass:null}));
  let pair=null; const full=fullSet.has(d);
  let exactP1=[1n,1n],exactP2=[1n,1n];
  const m0=d-2*lo,j0=3*lo-d,M0=m0+1,U0=2*m0+j0+1,x0=M0+j0-1,y0=2*U0+1;
  // Unreduced exact numerator/denominator give a valid same-sign rectangular height.
  let fac=[1n];for(let i=1;i<=x0+y0-1;i++)fac.push(fac[i-1]*BigInt(i));
  let hu=fac[2*M0]*fac[x0-1]*fac[y0-1],hv=fac[M0]**2n*fac[x0+y0-1];
  function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
  let z=gcd(hu,hv);hu/=z;hv/=z;const H=hu*hv; // exact reduced coordinate, not entropy estimate
  for(let n=q+lo;n<=q+hi+1;n++){
   let p=rough(n,Y);if(!p)continue;
   let vals=[];
   for(let k=0;k<2;k++){
    const r=n-q-k;if(r<lo||r>hi)continue;
    const st=stats[k];st.total++;st.logMass+=Math.log(p);if(p===Y+1)st.edge++;else st.logNonedge+=Math.log(p);
    if(!full&&(pair||n-q-lo>=48))continue;
    const o=obs(d,r,p);if(full)fullLabels++;else earlyLabels++;
    if(full){let index=o.rho>2?3:o.rho;st.rho[index]++;if(o.rho===1){st.logP1+=Math.log(p);exactP1[k]*=BigInt(p)}if(o.rho===2){st.logP2+=Math.log(p);exactP2[k]*=BigInt(p)}
     if(o.actual===0){st.actualZero++;st.logBad+=Math.log(p);zeros.push([d,q+k,r,p,o.S,o.rho])}
    }
    if(o.actual===0||(!pair&&o.rho===0)|| (full&&st.rho.reduce((a,b)=>a+b,0)===1)){
     const v=o.direct();if(v.actual!==o.actual||v.components.some((x,i)=>x!==o.components[i]))throw Error("direct mismatch "+[d,r,p]);crosschecks++;
    }
    vals[k]=o;
   }
   if(!pair&&p!==Y+1&&vals[0]&&vals[1]&&vals[0].rho===0&&vals[1].rho===0){pair={d,q,p,n,r0:n-q,r1:n-q-1,index:n-q-lo,coeff0:vals[0].S,coeff1:vals[1].S,chi:[vals[0].chi,vals[1].chi]}}
  }
  for(let k=0;k<2;k++)if(full){let s=stats[k];s.weightedPass=exactP1[k]**3n*exactP2[k]>H**3n;s.uniquePass=exactP1[k]>H;s.heightLog=(H.toString().length-1)*Math.log(10)+Math.log(Number(H.toString().slice(0,15))/1e14)}
  summaries.push(...stats);pairs.push(pair??{d,q,missing:true});
 }
 return {fullD:[...fullSet],summaries,pairs,zeros,crosschecks,fullLabels,earlyLabels};
}
const rows=[[4901,25608219],[4902,25618675],[4903,25629133],[4904,25639593],[4905,25650055],[4906,25660519],[4907,25670985],[4908,25681454],[4909,25691924],[4910,25702397],[4911,25712872],[4912,25723349],[4913,25733828],[4914,25744309],[4915,25754793],[4916,25765278],[4917,25775766],[4918,25786256],[4919,25796748],[4920,25807242],[4921,25817738],[4922,25828236],[4923,25838737],[4924,25849240],[4925,25859744],[4926,25870251],[4927,25880760],[4928,25891271],[4929,25901785],[4930,25912300],[4931,25922818],[4932,25933337],[4933,25943859],[4934,25954383],[4935,25964909],[4936,25975438],[4937,25985968],[4938,25996500],[4939,26007035],[4940,26017572],[4941,26028111],[4942,26038652],[4943,26049195],[4944,26059740],[4945,26070288],[4946,26080837],[4947,26091389],[4948,26101943],[4949,26112499],[4950,26123057],[4951,26133617],[4952,26144180],[4953,26154744],[4954,26165311],[4955,26175880],[4956,26186450],[4957,26197024],[4958,26207599],[4959,26218176],[4960,26228755],[4961,26239337],[4962,26249921],[4963,26260507],[4964,26271095],[4965,26281685],[4966,26292277],[4967,26302871],[4968,26313468],[4969,26324067],[4970,26334667],[4971,26345270],[4972,26355875],[4973,26366483],[4974,26377092],[4975,26387703],[4976,26398317],[4977,26408933],[4978,26419551],[4979,26430171],[4980,26440793],[4981,26451417],[4982,26462043],[4983,26472672],[4984,26483303],[4985,26493935],[4986,26504570],[4987,26515207],[4988,26525847],[4989,26536488],[4990,26547131],[4991,26557777],[4992,26568425],[4993,26579075],[4994,26589727],[4995,26600381],[4996,26611037],[4997,26621696],[4998,26632356],[4999,26643019],[5000,26653684]];
console.log(JSON.stringify(compute(rows)));
```

Exact run output (log quantities descriptive; integer witnesses and threshold flags exact):
```json
{
  "fullD": [
    4901,
    4920,
    4956,
    4970,
    4990,
    5000
  ],
  "summaries": [
    {
      "d": 4901,
      "q": 25608219,
      "total": 538,
      "edge": 0,
      "logMass": 6923.0026458929715,
      "rho": [
        269,
        0,
        269,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 3478.372594044374,
      "logNonedge": 6923.0026458929715,
      "weightedPass": false,
      "uniquePass": false,
      "heightLog": 3556.8062863256746
    },
    {
      "d": 4901,
      "q": 25608220,
      "total": 538,
      "edge": 0,
      "logMass": 6923.0026458929715,
      "rho": [
        275,
        0,
        263,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 3385.893840682512,
      "logNonedge": 6923.0026458929715,
      "weightedPass": false,
      "uniquePass": false,
      "heightLog": 3556.8062863256746
    },
    {
      "d": 4902,
      "q": 25618675,
      "total": 525,
      "edge": 0,
      "logMass": 6796.229830748283,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6796.229830748283,
      "weightedPass": null
    },
    {
      "d": 4902,
      "q": 25618676,
      "total": 525,
      "edge": 0,
      "logMass": 6791.43324598598,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6791.43324598598,
      "weightedPass": null
    },
    {
      "d": 4903,
      "q": 25629133,
      "total": 545,
      "edge": 0,
      "logMass": 7019.561012865241,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7019.561012865241,
      "weightedPass": null
    },
    {
      "d": 4903,
      "q": 25629134,
      "total": 546,
      "edge": 0,
      "logMass": 7033.065000741772,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7033.065000741772,
      "weightedPass": null
    },
    {
      "d": 4904,
      "q": 25639593,
      "total": 522,
      "edge": 0,
      "logMass": 6707.386915799066,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6707.386915799066,
      "weightedPass": null
    },
    {
      "d": 4904,
      "q": 25639594,
      "total": 523,
      "edge": 0,
      "logMass": 6718.319790598976,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6718.319790598976,
      "weightedPass": null
    },
    {
      "d": 4905,
      "q": 25650055,
      "total": 518,
      "edge": 0,
      "logMass": 6709.607480003662,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6709.607480003662,
      "weightedPass": null
    },
    {
      "d": 4905,
      "q": 25650056,
      "total": 519,
      "edge": 0,
      "logMass": 6719.292376128231,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6719.292376128231,
      "weightedPass": null
    },
    {
      "d": 4906,
      "q": 25660519,
      "total": 528,
      "edge": 0,
      "logMass": 6914.08845325745,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6914.08845325745,
      "weightedPass": null
    },
    {
      "d": 4906,
      "q": 25660520,
      "total": 528,
      "edge": 0,
      "logMass": 6918.671993821881,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6918.671993821881,
      "weightedPass": null
    },
    {
      "d": 4907,
      "q": 25670985,
      "total": 538,
      "edge": 0,
      "logMass": 6889.863575333716,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6889.863575333716,
      "weightedPass": null
    },
    {
      "d": 4907,
      "q": 25670986,
      "total": 537,
      "edge": 0,
      "logMass": 6877.345934425776,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6877.345934425776,
      "weightedPass": null
    },
    {
      "d": 4908,
      "q": 25681454,
      "total": 520,
      "edge": 0,
      "logMass": 6808.687734382674,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6808.687734382674,
      "weightedPass": null
    },
    {
      "d": 4908,
      "q": 25681455,
      "total": 519,
      "edge": 0,
      "logMass": 6793.572301136144,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6793.572301136144,
      "weightedPass": null
    },
    {
      "d": 4909,
      "q": 25691924,
      "total": 536,
      "edge": 0,
      "logMass": 6966.399914220838,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6966.399914220838,
      "weightedPass": null
    },
    {
      "d": 4909,
      "q": 25691925,
      "total": 535,
      "edge": 0,
      "logMass": 6949.338163247111,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6949.338163247111,
      "weightedPass": null
    },
    {
      "d": 4910,
      "q": 25702397,
      "total": 529,
      "edge": 0,
      "logMass": 6927.770474070301,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6927.770474070301,
      "weightedPass": null
    },
    {
      "d": 4910,
      "q": 25702398,
      "total": 528,
      "edge": 0,
      "logMass": 6914.263663590357,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6914.263663590357,
      "weightedPass": null
    },
    {
      "d": 4911,
      "q": 25712872,
      "total": 516,
      "edge": 0,
      "logMass": 6748.578126648995,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6748.578126648995,
      "weightedPass": null
    },
    {
      "d": 4911,
      "q": 25712873,
      "total": 515,
      "edge": 0,
      "logMass": 6733.818145760005,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6733.818145760005,
      "weightedPass": null
    },
    {
      "d": 4912,
      "q": 25723349,
      "total": 522,
      "edge": 0,
      "logMass": 6863.350691212502,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6863.350691212502,
      "weightedPass": null
    },
    {
      "d": 4912,
      "q": 25723350,
      "total": 522,
      "edge": 0,
      "logMass": 6863.350691212502,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6863.350691212502,
      "weightedPass": null
    },
    {
      "d": 4913,
      "q": 25733828,
      "total": 524,
      "edge": 0,
      "logMass": 6802.727045882013,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6802.727045882013,
      "weightedPass": null
    },
    {
      "d": 4913,
      "q": 25733829,
      "total": 524,
      "edge": 0,
      "logMass": 6799.524012447594,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6799.524012447594,
      "weightedPass": null
    },
    {
      "d": 4914,
      "q": 25744309,
      "total": 540,
      "edge": 0,
      "logMass": 6972.991295484737,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6972.991295484737,
      "weightedPass": null
    },
    {
      "d": 4914,
      "q": 25744310,
      "total": 540,
      "edge": 0,
      "logMass": 6972.991295484737,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6972.991295484737,
      "weightedPass": null
    },
    {
      "d": 4915,
      "q": 25754793,
      "total": 523,
      "edge": 0,
      "logMass": 6703.44732111892,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6703.44732111892,
      "weightedPass": null
    },
    {
      "d": 4915,
      "q": 25754794,
      "total": 523,
      "edge": 0,
      "logMass": 6701.375754552077,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6701.375754552077,
      "weightedPass": null
    },
    {
      "d": 4916,
      "q": 25765278,
      "total": 538,
      "edge": 0,
      "logMass": 6919.434235117747,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6919.434235117747,
      "weightedPass": null
    },
    {
      "d": 4916,
      "q": 25765279,
      "total": 538,
      "edge": 0,
      "logMass": 6919.434235117747,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6919.434235117747,
      "weightedPass": null
    },
    {
      "d": 4917,
      "q": 25775766,
      "total": 523,
      "edge": 0,
      "logMass": 6814.208240279224,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6814.208240279224,
      "weightedPass": null
    },
    {
      "d": 4917,
      "q": 25775767,
      "total": 523,
      "edge": 0,
      "logMass": 6812.117861477678,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6812.117861477678,
      "weightedPass": null
    },
    {
      "d": 4918,
      "q": 25786256,
      "total": 535,
      "edge": 1,
      "logMass": 6909.369858594184,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6900.175749235319,
      "weightedPass": null
    },
    {
      "d": 4918,
      "q": 25786257,
      "total": 536,
      "edge": 1,
      "logMass": 6925.049011822943,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6915.854902464078,
      "weightedPass": null
    },
    {
      "d": 4919,
      "q": 25796748,
      "total": 541,
      "edge": 0,
      "logMass": 6944.398376401355,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6944.398376401355,
      "weightedPass": null
    },
    {
      "d": 4919,
      "q": 25796749,
      "total": 540,
      "edge": 0,
      "logMass": 6932.144738150645,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6932.144738150645,
      "weightedPass": null
    },
    {
      "d": 4920,
      "q": 25807242,
      "total": 537,
      "edge": 0,
      "logMass": 6992.299738315357,
      "rho": [
        251,
        1,
        285,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 10.149526981327242,
      "logP2": 3731.1963298163278,
      "logNonedge": 6992.299738315357,
      "weightedPass": false,
      "uniquePass": false,
      "heightLog": 3579.137357889318
    },
    {
      "d": 4920,
      "q": 25807243,
      "total": 536,
      "edge": 0,
      "logMass": 6976.332121311067,
      "rho": [
        268,
        0,
        268,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 3489.6011930056297,
      "logNonedge": 6976.332121311067,
      "weightedPass": false,
      "uniquePass": false,
      "heightLog": 3579.137357889318
    },
    {
      "d": 4921,
      "q": 25817738,
      "total": 555,
      "edge": 0,
      "logMass": 7154.7436204720825,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7154.7436204720825,
      "weightedPass": null
    },
    {
      "d": 4921,
      "q": 25817739,
      "total": 556,
      "edge": 0,
      "logMass": 7164.329859816565,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7164.329859816565,
      "weightedPass": null
    },
    {
      "d": 4922,
      "q": 25828236,
      "total": 522,
      "edge": 0,
      "logMass": 6837.636054523261,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6837.636054523261,
      "weightedPass": null
    },
    {
      "d": 4922,
      "q": 25828237,
      "total": 523,
      "edge": 0,
      "logMass": 6854.009981530249,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6854.009981530249,
      "weightedPass": null
    },
    {
      "d": 4923,
      "q": 25838737,
      "total": 527,
      "edge": 0,
      "logMass": 6822.373875301107,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6822.373875301107,
      "weightedPass": null
    },
    {
      "d": 4923,
      "q": 25838738,
      "total": 527,
      "edge": 0,
      "logMass": 6825.537974622257,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6825.537974622257,
      "weightedPass": null
    },
    {
      "d": 4924,
      "q": 25849240,
      "total": 519,
      "edge": 0,
      "logMass": 6704.073746258402,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6704.073746258402,
      "weightedPass": null
    },
    {
      "d": 4924,
      "q": 25849241,
      "total": 519,
      "edge": 0,
      "logMass": 6704.766925197528,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6704.766925197528,
      "weightedPass": null
    },
    {
      "d": 4925,
      "q": 25859744,
      "total": 517,
      "edge": 0,
      "logMass": 6799.050788810657,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6799.050788810657,
      "weightedPass": null
    },
    {
      "d": 4925,
      "q": 25859745,
      "total": 517,
      "edge": 0,
      "logMass": 6797.104910368601,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6797.104910368601,
      "weightedPass": null
    },
    {
      "d": 4926,
      "q": 25870251,
      "total": 534,
      "edge": 0,
      "logMass": 6950.669885482402,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6950.669885482402,
      "weightedPass": null
    },
    {
      "d": 4926,
      "q": 25870252,
      "total": 534,
      "edge": 0,
      "logMass": 6947.355731210504,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6947.355731210504,
      "weightedPass": null
    },
    {
      "d": 4927,
      "q": 25880760,
      "total": 525,
      "edge": 0,
      "logMass": 6864.581712794187,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6864.581712794187,
      "weightedPass": null
    },
    {
      "d": 4927,
      "q": 25880761,
      "total": 526,
      "edge": 0,
      "logMass": 6879.571376847307,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6879.571376847307,
      "weightedPass": null
    },
    {
      "d": 4928,
      "q": 25891271,
      "total": 525,
      "edge": 0,
      "logMass": 6845.911405893537,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6845.911405893537,
      "weightedPass": null
    },
    {
      "d": 4928,
      "q": 25891272,
      "total": 526,
      "edge": 0,
      "logMass": 6858.503580723196,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6858.503580723196,
      "weightedPass": null
    },
    {
      "d": 4929,
      "q": 25901785,
      "total": 532,
      "edge": 0,
      "logMass": 6946.204633585641,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6946.204633585641,
      "weightedPass": null
    },
    {
      "d": 4929,
      "q": 25901786,
      "total": 531,
      "edge": 0,
      "logMass": 6929.134747673912,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6929.134747673912,
      "weightedPass": null
    },
    {
      "d": 4930,
      "q": 25912300,
      "total": 540,
      "edge": 0,
      "logMass": 7042.101574872529,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7042.101574872529,
      "weightedPass": null
    },
    {
      "d": 4930,
      "q": 25912301,
      "total": 540,
      "edge": 0,
      "logMass": 7040.696360305866,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7040.696360305866,
      "weightedPass": null
    },
    {
      "d": 4931,
      "q": 25922818,
      "total": 535,
      "edge": 0,
      "logMass": 6939.291530014526,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6939.291530014526,
      "weightedPass": null
    },
    {
      "d": 4931,
      "q": 25922819,
      "total": 534,
      "edge": 0,
      "logMass": 6929.02211545073,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6929.02211545073,
      "weightedPass": null
    },
    {
      "d": 4932,
      "q": 25933337,
      "total": 543,
      "edge": 0,
      "logMass": 7078.8668804792915,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7078.8668804792915,
      "weightedPass": null
    },
    {
      "d": 4932,
      "q": 25933338,
      "total": 543,
      "edge": 0,
      "logMass": 7081.6902732210465,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7081.6902732210465,
      "weightedPass": null
    },
    {
      "d": 4933,
      "q": 25943859,
      "total": 539,
      "edge": 0,
      "logMass": 6904.733517542783,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6904.733517542783,
      "weightedPass": null
    },
    {
      "d": 4933,
      "q": 25943860,
      "total": 540,
      "edge": 0,
      "logMass": 6919.166000790759,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6919.166000790759,
      "weightedPass": null
    },
    {
      "d": 4934,
      "q": 25954383,
      "total": 536,
      "edge": 0,
      "logMass": 6947.469637359539,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6947.469637359539,
      "weightedPass": null
    },
    {
      "d": 4934,
      "q": 25954384,
      "total": 536,
      "edge": 0,
      "logMass": 6953.003058516708,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6953.003058516708,
      "weightedPass": null
    },
    {
      "d": 4935,
      "q": 25964909,
      "total": 524,
      "edge": 0,
      "logMass": 6807.414277857133,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6807.414277857133,
      "weightedPass": null
    },
    {
      "d": 4935,
      "q": 25964910,
      "total": 523,
      "edge": 0,
      "logMass": 6795.921687761342,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6795.921687761342,
      "weightedPass": null
    },
    {
      "d": 4936,
      "q": 25975438,
      "total": 526,
      "edge": 0,
      "logMass": 6875.479569161858,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6875.479569161858,
      "weightedPass": null
    },
    {
      "d": 4936,
      "q": 25975439,
      "total": 525,
      "edge": 0,
      "logMass": 6862.837660637979,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6862.837660637979,
      "weightedPass": null
    },
    {
      "d": 4937,
      "q": 25985968,
      "total": 527,
      "edge": 0,
      "logMass": 6835.987044965118,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6835.987044965118,
      "weightedPass": null
    },
    {
      "d": 4937,
      "q": 25985969,
      "total": 527,
      "edge": 0,
      "logMass": 6835.987044965118,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6835.987044965118,
      "weightedPass": null
    },
    {
      "d": 4938,
      "q": 25996500,
      "total": 536,
      "edge": 0,
      "logMass": 6956.926464182414,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6956.926464182414,
      "weightedPass": null
    },
    {
      "d": 4938,
      "q": 25996501,
      "total": 537,
      "edge": 0,
      "logMass": 6968.561952353307,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6968.561952353307,
      "weightedPass": null
    },
    {
      "d": 4939,
      "q": 26007035,
      "total": 521,
      "edge": 0,
      "logMass": 6767.445716782352,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6767.445716782352,
      "weightedPass": null
    },
    {
      "d": 4939,
      "q": 26007036,
      "total": 521,
      "edge": 0,
      "logMass": 6765.926745378138,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6765.926745378138,
      "weightedPass": null
    },
    {
      "d": 4940,
      "q": 26017572,
      "total": 539,
      "edge": 0,
      "logMass": 6965.59854626426,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6965.59854626426,
      "weightedPass": null
    },
    {
      "d": 4940,
      "q": 26017573,
      "total": 539,
      "edge": 0,
      "logMass": 6971.523597341924,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6971.523597341924,
      "weightedPass": null
    },
    {
      "d": 4941,
      "q": 26028111,
      "total": 528,
      "edge": 0,
      "logMass": 6934.939496380466,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6934.939496380466,
      "weightedPass": null
    },
    {
      "d": 4941,
      "q": 26028112,
      "total": 528,
      "edge": 0,
      "logMass": 6939.803208878761,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6939.803208878761,
      "weightedPass": null
    },
    {
      "d": 4942,
      "q": 26038652,
      "total": 533,
      "edge": 0,
      "logMass": 6880.576193492274,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6880.576193492274,
      "weightedPass": null
    },
    {
      "d": 4942,
      "q": 26038653,
      "total": 534,
      "edge": 0,
      "logMass": 6896.26508666989,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6896.26508666989,
      "weightedPass": null
    },
    {
      "d": 4943,
      "q": 26049195,
      "total": 529,
      "edge": 0,
      "logMass": 6886.77244472833,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6886.77244472833,
      "weightedPass": null
    },
    {
      "d": 4943,
      "q": 26049196,
      "total": 529,
      "edge": 0,
      "logMass": 6884.226945048293,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6884.226945048293,
      "weightedPass": null
    },
    {
      "d": 4944,
      "q": 26059740,
      "total": 539,
      "edge": 0,
      "logMass": 7017.8740378857165,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7017.8740378857165,
      "weightedPass": null
    },
    {
      "d": 4944,
      "q": 26059741,
      "total": 538,
      "edge": 0,
      "logMass": 7005.167520309866,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7005.167520309866,
      "weightedPass": null
    },
    {
      "d": 4945,
      "q": 26070288,
      "total": 542,
      "edge": 0,
      "logMass": 6991.377543284189,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6991.377543284189,
      "weightedPass": null
    },
    {
      "d": 4945,
      "q": 26070289,
      "total": 541,
      "edge": 0,
      "logMass": 6974.301173201078,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6974.301173201078,
      "weightedPass": null
    },
    {
      "d": 4946,
      "q": 26080837,
      "total": 553,
      "edge": 0,
      "logMass": 7140.8966117665805,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7140.8966117665805,
      "weightedPass": null
    },
    {
      "d": 4946,
      "q": 26080838,
      "total": 553,
      "edge": 0,
      "logMass": 7136.662536853563,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7136.662536853563,
      "weightedPass": null
    },
    {
      "d": 4947,
      "q": 26091389,
      "total": 526,
      "edge": 0,
      "logMass": 6768.2094370228315,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6768.2094370228315,
      "weightedPass": null
    },
    {
      "d": 4947,
      "q": 26091390,
      "total": 527,
      "edge": 0,
      "logMass": 6779.852925729822,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6779.852925729822,
      "weightedPass": null
    },
    {
      "d": 4948,
      "q": 26101943,
      "total": 511,
      "edge": 0,
      "logMass": 6726.567962885788,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6726.567962885788,
      "weightedPass": null
    },
    {
      "d": 4948,
      "q": 26101944,
      "total": 511,
      "edge": 0,
      "logMass": 6723.321218827737,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6723.321218827737,
      "weightedPass": null
    },
    {
      "d": 4949,
      "q": 26112499,
      "total": 534,
      "edge": 0,
      "logMass": 6973.395180753024,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6973.395180753024,
      "weightedPass": null
    },
    {
      "d": 4949,
      "q": 26112500,
      "total": 534,
      "edge": 0,
      "logMass": 6976.614088131169,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6976.614088131169,
      "weightedPass": null
    },
    {
      "d": 4950,
      "q": 26123057,
      "total": 519,
      "edge": 0,
      "logMass": 6740.6582313081435,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6740.6582313081435,
      "weightedPass": null
    },
    {
      "d": 4950,
      "q": 26123058,
      "total": 520,
      "edge": 0,
      "logMass": 6753.593520251707,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6753.593520251707,
      "weightedPass": null
    },
    {
      "d": 4951,
      "q": 26133617,
      "total": 546,
      "edge": 0,
      "logMass": 7062.929913617313,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7062.929913617313,
      "weightedPass": null
    },
    {
      "d": 4951,
      "q": 26133618,
      "total": 545,
      "edge": 0,
      "logMass": 7051.471518258506,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7051.471518258506,
      "weightedPass": null
    },
    {
      "d": 4952,
      "q": 26144180,
      "total": 534,
      "edge": 0,
      "logMass": 6933.110081073925,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6933.110081073925,
      "weightedPass": null
    },
    {
      "d": 4952,
      "q": 26144181,
      "total": 534,
      "edge": 0,
      "logMass": 6935.1895541688955,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6935.1895541688955,
      "weightedPass": null
    },
    {
      "d": 4953,
      "q": 26154744,
      "total": 540,
      "edge": 0,
      "logMass": 6958.480220300441,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6958.480220300441,
      "weightedPass": null
    },
    {
      "d": 4953,
      "q": 26154745,
      "total": 539,
      "edge": 0,
      "logMass": 6946.678730652194,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6946.678730652194,
      "weightedPass": null
    },
    {
      "d": 4954,
      "q": 26165311,
      "total": 547,
      "edge": 0,
      "logMass": 7104.223635403222,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7104.223635403222,
      "weightedPass": null
    },
    {
      "d": 4954,
      "q": 26165312,
      "total": 547,
      "edge": 0,
      "logMass": 7104.690034692063,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7104.690034692063,
      "weightedPass": null
    },
    {
      "d": 4955,
      "q": 26175880,
      "total": 539,
      "edge": 0,
      "logMass": 7001.1841004689395,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7001.1841004689395,
      "weightedPass": null
    },
    {
      "d": 4955,
      "q": 26175881,
      "total": 538,
      "edge": 0,
      "logMass": 6988.1812258310765,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6988.1812258310765,
      "weightedPass": null
    },
    {
      "d": 4956,
      "q": 26186450,
      "total": 544,
      "edge": 0,
      "logMass": 7028.386834546965,
      "rho": [
        259,
        0,
        285,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 3667.9492254849774,
      "logNonedge": 7028.386834546965,
      "weightedPass": false,
      "uniquePass": false,
      "heightLog": 3517.4500527260084
    },
    {
      "d": 4956,
      "q": 26186451,
      "total": 544,
      "edge": 0,
      "logMass": 7030.515301272856,
      "rho": [
        287,
        0,
        257,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 3335.5158147856805,
      "logNonedge": 7030.515301272856,
      "weightedPass": false,
      "uniquePass": false,
      "heightLog": 3517.4500527260084
    },
    {
      "d": 4957,
      "q": 26197024,
      "total": 551,
      "edge": 0,
      "logMass": 7107.96118767125,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7107.96118767125,
      "weightedPass": null
    },
    {
      "d": 4957,
      "q": 26197025,
      "total": 551,
      "edge": 0,
      "logMass": 7105.563323926264,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7105.563323926264,
      "weightedPass": null
    },
    {
      "d": 4958,
      "q": 26207599,
      "total": 534,
      "edge": 0,
      "logMass": 6949.124910369121,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6949.124910369121,
      "weightedPass": null
    },
    {
      "d": 4958,
      "q": 26207600,
      "total": 533,
      "edge": 0,
      "logMass": 6933.989197443856,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6933.989197443856,
      "weightedPass": null
    },
    {
      "d": 4959,
      "q": 26218176,
      "total": 545,
      "edge": 0,
      "logMass": 7024.55305310315,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7024.55305310315,
      "weightedPass": null
    },
    {
      "d": 4959,
      "q": 26218177,
      "total": 545,
      "edge": 0,
      "logMass": 7024.250135060944,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7024.250135060944,
      "weightedPass": null
    },
    {
      "d": 4960,
      "q": 26228755,
      "total": 549,
      "edge": 0,
      "logMass": 7113.810569462389,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7113.810569462389,
      "weightedPass": null
    },
    {
      "d": 4960,
      "q": 26228756,
      "total": 549,
      "edge": 0,
      "logMass": 7115.97337276962,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7115.97337276962,
      "weightedPass": null
    },
    {
      "d": 4961,
      "q": 26239337,
      "total": 516,
      "edge": 0,
      "logMass": 6802.735731969646,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6802.735731969646,
      "weightedPass": null
    },
    {
      "d": 4961,
      "q": 26239338,
      "total": 517,
      "edge": 0,
      "logMass": 6819.125449592262,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6819.125449592262,
      "weightedPass": null
    },
    {
      "d": 4962,
      "q": 26249921,
      "total": 521,
      "edge": 0,
      "logMass": 6830.090671037873,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6830.090671037873,
      "weightedPass": null
    },
    {
      "d": 4962,
      "q": 26249922,
      "total": 521,
      "edge": 0,
      "logMass": 6827.042067690971,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6827.042067690971,
      "weightedPass": null
    },
    {
      "d": 4963,
      "q": 26260507,
      "total": 524,
      "edge": 1,
      "logMass": 6835.448858757192,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6826.24564371016,
      "weightedPass": null
    },
    {
      "d": 4963,
      "q": 26260508,
      "total": 525,
      "edge": 1,
      "logMass": 6848.682382399149,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6839.479167352117,
      "weightedPass": null
    },
    {
      "d": 4964,
      "q": 26271095,
      "total": 536,
      "edge": 0,
      "logMass": 6922.037850895539,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6922.037850895539,
      "weightedPass": null
    },
    {
      "d": 4964,
      "q": 26271096,
      "total": 535,
      "edge": 0,
      "logMass": 6912.6809025039265,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6912.6809025039265,
      "weightedPass": null
    },
    {
      "d": 4965,
      "q": 26281685,
      "total": 543,
      "edge": 0,
      "logMass": 7064.553543586939,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7064.553543586939,
      "weightedPass": null
    },
    {
      "d": 4965,
      "q": 26281686,
      "total": 543,
      "edge": 0,
      "logMass": 7060.309169794444,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7060.309169794444,
      "weightedPass": null
    },
    {
      "d": 4966,
      "q": 26292277,
      "total": 538,
      "edge": 0,
      "logMass": 6959.354832213008,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6959.354832213008,
      "weightedPass": null
    },
    {
      "d": 4966,
      "q": 26292278,
      "total": 537,
      "edge": 0,
      "logMass": 6942.2699834268815,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6942.2699834268815,
      "weightedPass": null
    },
    {
      "d": 4967,
      "q": 26302871,
      "total": 540,
      "edge": 0,
      "logMass": 7035.612038665867,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7035.612038665867,
      "weightedPass": null
    },
    {
      "d": 4967,
      "q": 26302872,
      "total": 541,
      "edge": 0,
      "logMass": 7051.087883842022,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7051.087883842022,
      "weightedPass": null
    },
    {
      "d": 4968,
      "q": 26313468,
      "total": 514,
      "edge": 0,
      "logMass": 6740.511419689386,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6740.511419689386,
      "weightedPass": null
    },
    {
      "d": 4968,
      "q": 26313469,
      "total": 515,
      "edge": 0,
      "logMass": 6751.033250054054,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6751.033250054054,
      "weightedPass": null
    },
    {
      "d": 4969,
      "q": 26324067,
      "total": 515,
      "edge": 0,
      "logMass": 6791.425665618953,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6791.425665618953,
      "weightedPass": null
    },
    {
      "d": 4969,
      "q": 26324068,
      "total": 515,
      "edge": 0,
      "logMass": 6791.425665618953,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6791.425665618953,
      "weightedPass": null
    },
    {
      "d": 4970,
      "q": 26334667,
      "total": 532,
      "edge": 0,
      "logMass": 6931.52386329856,
      "rho": [
        257,
        0,
        275,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 3577.331104883379,
      "logNonedge": 6931.52386329856,
      "weightedPass": false,
      "uniquePass": false,
      "heightLog": 3578.895830115693
    },
    {
      "d": 4970,
      "q": 26334668,
      "total": 532,
      "edge": 0,
      "logMass": 6934.742770562401,
      "rho": [
        242,
        0,
        290,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 3798.8684293284095,
      "logNonedge": 6934.742770562401,
      "weightedPass": false,
      "uniquePass": false,
      "heightLog": 3578.895830115693
    },
    {
      "d": 4971,
      "q": 26345270,
      "total": 534,
      "edge": 0,
      "logMass": 6941.447138074192,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6941.447138074192,
      "weightedPass": null
    },
    {
      "d": 4971,
      "q": 26345271,
      "total": 534,
      "edge": 0,
      "logMass": 6940.769383605113,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6940.769383605113,
      "weightedPass": null
    },
    {
      "d": 4972,
      "q": 26355875,
      "total": 553,
      "edge": 0,
      "logMass": 7164.154073179936,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7164.154073179936,
      "weightedPass": null
    },
    {
      "d": 4972,
      "q": 26355876,
      "total": 553,
      "edge": 0,
      "logMass": 7161.256589986143,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7161.256589986143,
      "weightedPass": null
    },
    {
      "d": 4973,
      "q": 26366483,
      "total": 538,
      "edge": 0,
      "logMass": 6973.695159432295,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6973.695159432295,
      "weightedPass": null
    },
    {
      "d": 4973,
      "q": 26366484,
      "total": 538,
      "edge": 0,
      "logMass": 6972.085752920898,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6972.085752920898,
      "weightedPass": null
    },
    {
      "d": 4974,
      "q": 26377092,
      "total": 534,
      "edge": 0,
      "logMass": 6975.07056589744,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6975.07056589744,
      "weightedPass": null
    },
    {
      "d": 4974,
      "q": 26377093,
      "total": 535,
      "edge": 0,
      "logMass": 6986.329721063805,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6986.329721063805,
      "weightedPass": null
    },
    {
      "d": 4975,
      "q": 26387703,
      "total": 533,
      "edge": 0,
      "logMass": 6899.490993653563,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6899.490993653563,
      "weightedPass": null
    },
    {
      "d": 4975,
      "q": 26387704,
      "total": 534,
      "edge": 0,
      "logMass": 6912.090860229874,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6912.090860229874,
      "weightedPass": null
    },
    {
      "d": 4976,
      "q": 26398317,
      "total": 532,
      "edge": 0,
      "logMass": 6954.546831975798,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6954.546831975798,
      "weightedPass": null
    },
    {
      "d": 4976,
      "q": 26398318,
      "total": 531,
      "edge": 0,
      "logMass": 6943.604287536564,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6943.604287536564,
      "weightedPass": null
    },
    {
      "d": 4977,
      "q": 26408933,
      "total": 538,
      "edge": 0,
      "logMass": 7025.898881286723,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7025.898881286723,
      "weightedPass": null
    },
    {
      "d": 4977,
      "q": 26408934,
      "total": 539,
      "edge": 0,
      "logMass": 7042.295041232228,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7042.295041232228,
      "weightedPass": null
    },
    {
      "d": 4978,
      "q": 26419551,
      "total": 536,
      "edge": 0,
      "logMass": 6944.446926103933,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6944.446926103933,
      "weightedPass": null
    },
    {
      "d": 4978,
      "q": 26419552,
      "total": 537,
      "edge": 0,
      "logMass": 6954.554700532933,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6954.554700532933,
      "weightedPass": null
    },
    {
      "d": 4979,
      "q": 26430171,
      "total": 551,
      "edge": 0,
      "logMass": 7129.846847410736,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7129.846847410736,
      "weightedPass": null
    },
    {
      "d": 4979,
      "q": 26430172,
      "total": 551,
      "edge": 0,
      "logMass": 7128.510938298967,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7128.510938298967,
      "weightedPass": null
    },
    {
      "d": 4980,
      "q": 26440793,
      "total": 537,
      "edge": 0,
      "logMass": 6967.72750262633,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6967.72750262633,
      "weightedPass": null
    },
    {
      "d": 4980,
      "q": 26440794,
      "total": 537,
      "edge": 0,
      "logMass": 6960.854370180541,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6960.854370180541,
      "weightedPass": null
    },
    {
      "d": 4981,
      "q": 26451417,
      "total": 553,
      "edge": 0,
      "logMass": 7094.730020162019,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7094.730020162019,
      "weightedPass": null
    },
    {
      "d": 4981,
      "q": 26451418,
      "total": 553,
      "edge": 0,
      "logMass": 7093.541734630585,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7093.541734630585,
      "weightedPass": null
    },
    {
      "d": 4982,
      "q": 26462043,
      "total": 540,
      "edge": 0,
      "logMass": 6953.653191690389,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6953.653191690389,
      "weightedPass": null
    },
    {
      "d": 4982,
      "q": 26462044,
      "total": 541,
      "edge": 0,
      "logMass": 6969.135069870698,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6969.135069870698,
      "weightedPass": null
    },
    {
      "d": 4983,
      "q": 26472672,
      "total": 519,
      "edge": 0,
      "logMass": 6790.114803341492,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6790.114803341492,
      "weightedPass": null
    },
    {
      "d": 4983,
      "q": 26472673,
      "total": 520,
      "edge": 0,
      "logMass": 6799.673897366659,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6799.673897366659,
      "weightedPass": null
    },
    {
      "d": 4984,
      "q": 26483303,
      "total": 542,
      "edge": 0,
      "logMass": 6981.251916279017,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6981.251916279017,
      "weightedPass": null
    },
    {
      "d": 4984,
      "q": 26483304,
      "total": 542,
      "edge": 0,
      "logMass": 6981.251916279017,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6981.251916279017,
      "weightedPass": null
    },
    {
      "d": 4985,
      "q": 26493935,
      "total": 545,
      "edge": 0,
      "logMass": 7040.251007120188,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7040.251007120188,
      "weightedPass": null
    },
    {
      "d": 4985,
      "q": 26493936,
      "total": 544,
      "edge": 0,
      "logMass": 7024.950277425466,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7024.950277425466,
      "weightedPass": null
    },
    {
      "d": 4986,
      "q": 26504570,
      "total": 542,
      "edge": 0,
      "logMass": 7174.85723428365,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7174.85723428365,
      "weightedPass": null
    },
    {
      "d": 4986,
      "q": 26504571,
      "total": 541,
      "edge": 0,
      "logMass": 7162.5265177476,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7162.5265177476,
      "weightedPass": null
    },
    {
      "d": 4987,
      "q": 26515207,
      "total": 541,
      "edge": 0,
      "logMass": 7111.100791733468,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7111.100791733468,
      "weightedPass": null
    },
    {
      "d": 4987,
      "q": 26515208,
      "total": 541,
      "edge": 0,
      "logMass": 7111.457498015457,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7111.457498015457,
      "weightedPass": null
    },
    {
      "d": 4988,
      "q": 26525847,
      "total": 534,
      "edge": 0,
      "logMass": 6930.854342300579,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6930.854342300579,
      "weightedPass": null
    },
    {
      "d": 4988,
      "q": 26525848,
      "total": 535,
      "edge": 0,
      "logMass": 6947.254919348892,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6947.254919348892,
      "weightedPass": null
    },
    {
      "d": 4989,
      "q": 26536488,
      "total": 548,
      "edge": 0,
      "logMass": 7081.769923298466,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7081.769923298466,
      "weightedPass": null
    },
    {
      "d": 4989,
      "q": 26536489,
      "total": 548,
      "edge": 0,
      "logMass": 7082.037515280637,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7082.037515280637,
      "weightedPass": null
    },
    {
      "d": 4990,
      "q": 26547131,
      "total": 548,
      "edge": 0,
      "logMass": 7243.128012690554,
      "rho": [
        274,
        0,
        274,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 3621.3506116969884,
      "logNonedge": 7243.128012690554,
      "weightedPass": false,
      "uniquePass": false,
      "heightLog": 3637.923865778657
    },
    {
      "d": 4990,
      "q": 26547132,
      "total": 548,
      "edge": 0,
      "logMass": 7243.128012690554,
      "rho": [
        286,
        0,
        262,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 3450.3383237140984,
      "logNonedge": 7243.128012690554,
      "weightedPass": false,
      "uniquePass": false,
      "heightLog": 3637.923865778657
    },
    {
      "d": 4991,
      "q": 26557777,
      "total": 543,
      "edge": 0,
      "logMass": 7002.275328140513,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7002.275328140513,
      "weightedPass": null
    },
    {
      "d": 4991,
      "q": 26557778,
      "total": 542,
      "edge": 0,
      "logMass": 6990.3844389542755,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6990.3844389542755,
      "weightedPass": null
    },
    {
      "d": 4992,
      "q": 26568425,
      "total": 550,
      "edge": 0,
      "logMass": 7093.599739798482,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7093.599739798482,
      "weightedPass": null
    },
    {
      "d": 4992,
      "q": 26568426,
      "total": 549,
      "edge": 0,
      "logMass": 7082.174324016453,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7082.174324016453,
      "weightedPass": null
    },
    {
      "d": 4993,
      "q": 26579075,
      "total": 547,
      "edge": 0,
      "logMass": 7069.772102193418,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7069.772102193418,
      "weightedPass": null
    },
    {
      "d": 4993,
      "q": 26579076,
      "total": 547,
      "edge": 0,
      "logMass": 7069.772102193418,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7069.772102193418,
      "weightedPass": null
    },
    {
      "d": 4994,
      "q": 26589727,
      "total": 539,
      "edge": 0,
      "logMass": 6968.810075528489,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6968.810075528489,
      "weightedPass": null
    },
    {
      "d": 4994,
      "q": 26589728,
      "total": 539,
      "edge": 0,
      "logMass": 6965.03916240915,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 6965.03916240915,
      "weightedPass": null
    },
    {
      "d": 4995,
      "q": 26600381,
      "total": 552,
      "edge": 0,
      "logMass": 7085.163883847436,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7085.163883847436,
      "weightedPass": null
    },
    {
      "d": 4995,
      "q": 26600382,
      "total": 552,
      "edge": 0,
      "logMass": 7088.019440149302,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7088.019440149302,
      "weightedPass": null
    },
    {
      "d": 4996,
      "q": 26611037,
      "total": 555,
      "edge": 0,
      "logMass": 7115.394373333661,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7115.394373333661,
      "weightedPass": null
    },
    {
      "d": 4996,
      "q": 26611038,
      "total": 554,
      "edge": 0,
      "logMass": 7103.05964805231,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7103.05964805231,
      "weightedPass": null
    },
    {
      "d": 4997,
      "q": 26621696,
      "total": 548,
      "edge": 0,
      "logMass": 7031.2753889679925,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7031.2753889679925,
      "weightedPass": null
    },
    {
      "d": 4997,
      "q": 26621697,
      "total": 547,
      "edge": 0,
      "logMass": 7020.110334458904,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7020.110334458904,
      "weightedPass": null
    },
    {
      "d": 4998,
      "q": 26632356,
      "total": 542,
      "edge": 0,
      "logMass": 7082.430833895327,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7082.430833895327,
      "weightedPass": null
    },
    {
      "d": 4998,
      "q": 26632357,
      "total": 542,
      "edge": 0,
      "logMass": 7082.430833895327,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7082.430833895327,
      "weightedPass": null
    },
    {
      "d": 4999,
      "q": 26643019,
      "total": 547,
      "edge": 0,
      "logMass": 7073.780917748817,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7073.780917748817,
      "weightedPass": null
    },
    {
      "d": 4999,
      "q": 26643020,
      "total": 548,
      "edge": 0,
      "logMass": 7083.249073593639,
      "rho": [
        0,
        0,
        0,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 0,
      "logNonedge": 7083.249073593639,
      "weightedPass": null
    },
    {
      "d": 5000,
      "q": 26653684,
      "total": 527,
      "edge": 0,
      "logMass": 6936.257558565595,
      "rho": [
        289,
        0,
        238,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 3140.6704774519603,
      "logNonedge": 6936.257558565595,
      "weightedPass": false,
      "uniquePass": false,
      "heightLog": 3599.5692258796594
    },
    {
      "d": 5000,
      "q": 26653685,
      "total": 528,
      "edge": 0,
      "logMass": 6950.6480401286935,
      "rho": [
        261,
        0,
        267,
        0
      ],
      "actualZero": 0,
      "logBad": 0,
      "logP1": 0,
      "logP2": 3507.7840980685232,
      "logNonedge": 6950.6480401286935,
      "weightedPass": false,
      "uniquePass": false,
      "heightLog": 3599.5692258796594
    }
  ],
  "pairs": [
    {
      "d": 4901,
      "q": 25608219,
      "p": 2328169,
      "n": 25609859,
      "r0": 1640,
      "r1": 1639,
      "index": 5,
      "coeff0": [
        1556812,
        423829,
        458938
      ],
      "coeff1": [
        1499093,
        37089,
        392080
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4902,
      "q": 25618675,
      "p": 244003,
      "n": 25620315,
      "r0": 1640,
      "r1": 1639,
      "index": 5,
      "coeff0": [
        40481,
        163970,
        154213
      ],
      "coeff1": [
        77767,
        233478,
        237422
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4903,
      "q": 25629133,
      "p": 826799,
      "n": 25630769,
      "r0": 1636,
      "r1": 1635,
      "index": 1,
      "coeff0": [
        88993,
        268384,
        279386
      ],
      "coeff1": [
        643472,
        417181,
        369647
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4904,
      "q": 25639593,
      "p": 10091,
      "n": 25641231,
      "r0": 1638,
      "r1": 1637,
      "index": 2,
      "coeff0": [
        7120,
        1233,
        8711
      ],
      "coeff1": [
        6945,
        10079,
        6559
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4905,
      "q": 25650055,
      "p": 21647,
      "n": 25651695,
      "r0": 1640,
      "r1": 1639,
      "index": 4,
      "coeff0": [
        5817,
        5270,
        21311
      ],
      "coeff1": [
        19203,
        3355,
        20851
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4906,
      "q": 25660519,
      "p": 90679,
      "n": 25662157,
      "r0": 1638,
      "r1": 1637,
      "index": 2,
      "coeff0": [
        64494,
        81607,
        86808
      ],
      "coeff1": [
        22108,
        29136,
        59173
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4907,
      "q": 25670985,
      "p": 72727,
      "n": 25672631,
      "r0": 1646,
      "r1": 1645,
      "index": 9,
      "coeff0": [
        44281,
        32218,
        15149
      ],
      "coeff1": [
        59180,
        64710,
        54508
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4908,
      "q": 25681454,
      "p": 56821,
      "n": 25683092,
      "r0": 1638,
      "r1": 1637,
      "index": 1,
      "coeff0": [
        16744,
        12680,
        3961
      ],
      "coeff1": [
        1530,
        32388,
        2828
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4909,
      "q": 25691924,
      "p": 1352293,
      "n": 25693567,
      "r0": 1643,
      "r1": 1642,
      "index": 6,
      "coeff0": [
        825957,
        984121,
        647283
      ],
      "coeff1": [
        672111,
        646825,
        518444
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4910,
      "q": 25702397,
      "p": 25704043,
      "n": 25704043,
      "r0": 1646,
      "r1": 1645,
      "index": 8,
      "coeff0": [
        4542019,
        24939849,
        9179749
      ],
      "coeff1": [
        11506722,
        11872827,
        16828637
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4911,
      "q": 25712872,
      "p": 694987,
      "n": 25714519,
      "r0": 1647,
      "r1": 1646,
      "index": 9,
      "coeff0": [
        466978,
        423123,
        354738
      ],
      "coeff1": [
        381222,
        517342,
        186454
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4912,
      "q": 25723349,
      "p": 77719,
      "n": 25724989,
      "r0": 1640,
      "r1": 1639,
      "index": 2,
      "coeff0": [
        22083,
        22348,
        4393
      ],
      "coeff1": [
        17671,
        64885,
        33152
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4913,
      "q": 25733828,
      "p": 111409,
      "n": 25735479,
      "r0": 1651,
      "r1": 1650,
      "index": 12,
      "coeff0": [
        35173,
        106360,
        108451
      ],
      "coeff1": [
        59415,
        44815,
        66411
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4914,
      "q": 25744309,
      "p": 25745957,
      "n": 25745957,
      "r0": 1648,
      "r1": 1647,
      "index": 9,
      "coeff0": [
        24177637,
        15149815,
        16864096
      ],
      "coeff1": [
        15920400,
        2484327,
        3972729
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4915,
      "q": 25754793,
      "p": 25756433,
      "n": 25756433,
      "r0": 1640,
      "r1": 1639,
      "index": 1,
      "coeff0": [
        952908,
        10835963,
        24426947
      ],
      "coeff1": [
        17451793,
        5612821,
        25215763
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4916,
      "q": 25765278,
      "p": 2862991,
      "n": 25766919,
      "r0": 1641,
      "r1": 1640,
      "index": 1,
      "coeff0": [
        2209101,
        1128220,
        911181
      ],
      "coeff1": [
        52967,
        596146,
        763835
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4917,
      "q": 25775766,
      "p": 25777417,
      "n": 25777417,
      "r0": 1651,
      "r1": 1650,
      "index": 11,
      "coeff0": [
        20042985,
        3887956,
        3723157
      ],
      "coeff1": [
        23931125,
        6865530,
        15718420
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4918,
      "q": 25786256,
      "p": 437083,
      "n": 25787897,
      "r0": 1641,
      "r1": 1640,
      "index": 1,
      "coeff0": [
        144141,
        261694,
        71480
      ],
      "coeff1": [
        48136,
        208753,
        356195
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4919,
      "q": 25796748,
      "p": 135781,
      "n": 25798390,
      "r0": 1642,
      "r1": 1641,
      "index": 1,
      "coeff0": [
        46207,
        119145,
        125879
      ],
      "coeff1": [
        53098,
        2192,
        44736
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4920,
      "q": 25807242,
      "p": 25808891,
      "n": 25808891,
      "r0": 1649,
      "r1": 1648,
      "index": 8,
      "coeff0": [
        3579770,
        20496712,
        12884125
      ],
      "coeff1": [
        13616042,
        15328645,
        18338340
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4921,
      "q": 25817738,
      "p": 89963,
      "n": 25819381,
      "r0": 1643,
      "r1": 1642,
      "index": 2,
      "coeff0": [
        57192,
        26537,
        57580
      ],
      "coeff1": [
        4285,
        27844,
        33027
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4922,
      "q": 25828236,
      "p": 215249,
      "n": 25829880,
      "r0": 1644,
      "r1": 1643,
      "index": 2,
      "coeff0": [
        161986,
        47899,
        201109
      ],
      "coeff1": [
        17467,
        142150,
        195002
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4923,
      "q": 25838737,
      "p": 8613461,
      "n": 25840383,
      "r0": 1646,
      "r1": 1645,
      "index": 4,
      "coeff0": [
        7720147,
        8106437,
        4693147
      ],
      "coeff1": [
        2368295,
        6965834,
        5306954
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4924,
      "q": 25849240,
      "p": 2350081,
      "n": 25850891,
      "r0": 1651,
      "r1": 1650,
      "index": 9,
      "coeff0": [
        440574,
        816087,
        1177385
      ],
      "coeff1": [
        1264224,
        311283,
        599099
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4925,
      "q": 25859744,
      "p": 25861393,
      "n": 25861393,
      "r0": 1649,
      "r1": 1648,
      "index": 6,
      "coeff0": [
        16365639,
        24345722,
        22696530
      ],
      "coeff1": [
        21408459,
        7905739,
        366953
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4926,
      "q": 25870251,
      "p": 41263,
      "n": 25871901,
      "r0": 1650,
      "r1": 1649,
      "index": 7,
      "coeff0": [
        27430,
        22709,
        20722
      ],
      "coeff1": [
        28932,
        21448,
        15543
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4927,
      "q": 25880760,
      "p": 3697487,
      "n": 25882409,
      "r0": 1649,
      "r1": 1648,
      "index": 6,
      "coeff0": [
        665180,
        3238622,
        437502
      ],
      "coeff1": [
        533029,
        2575298,
        3584112
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4928,
      "q": 25891271,
      "p": 308249,
      "n": 25892916,
      "r0": 1645,
      "r1": 1644,
      "index": 1,
      "coeff0": [
        76302,
        140743,
        118006
      ],
      "coeff1": [
        264762,
        277378,
        60954
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4929,
      "q": 25901785,
      "p": 114617,
      "n": 25903442,
      "r0": 1657,
      "r1": 1656,
      "index": 13,
      "coeff0": [
        70233,
        8688,
        83678
      ],
      "coeff1": [
        89121,
        57255,
        107392
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4930,
      "q": 25912300,
      "p": 4318991,
      "n": 25913946,
      "r0": 1646,
      "r1": 1645,
      "index": 2,
      "coeff0": [
        2628033,
        2163357,
        3786085
      ],
      "coeff1": [
        3822359,
        2368287,
        2410565
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4931,
      "q": 25922818,
      "p": 53233,
      "n": 25924471,
      "r0": 1653,
      "r1": 1652,
      "index": 8,
      "coeff0": [
        7594,
        34334,
        31469
      ],
      "coeff1": [
        32055,
        29784,
        35798
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4932,
      "q": 25933337,
      "p": 168409,
      "n": 25934986,
      "r0": 1649,
      "r1": 1648,
      "index": 4,
      "coeff0": [
        94254,
        11247,
        86117
      ],
      "coeff1": [
        19812,
        33016,
        79692
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4933,
      "q": 25943859,
      "p": 10399,
      "n": 25945505,
      "r0": 1646,
      "r1": 1645,
      "index": 1,
      "coeff0": [
        714,
        4623,
        5623
      ],
      "coeff1": [
        36,
        9266,
        9438
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4934,
      "q": 25954383,
      "p": 105943,
      "n": 25956035,
      "r0": 1652,
      "r1": 1651,
      "index": 6,
      "coeff0": [
        105226,
        48871,
        71466
      ],
      "coeff1": [
        2782,
        95923,
        49180
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4935,
      "q": 25964909,
      "p": 21839,
      "n": 25966571,
      "r0": 1662,
      "r1": 1661,
      "index": 16,
      "coeff0": [
        5661,
        21668,
        10634
      ],
      "coeff1": [
        1823,
        11071,
        6191
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4936,
      "q": 25975438,
      "p": 12988543,
      "n": 25977086,
      "r0": 1648,
      "r1": 1647,
      "index": 2,
      "coeff0": [
        8497700,
        4619074,
        3209394
      ],
      "coeff1": [
        9794243,
        860551,
        10210530
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4937,
      "q": 25985968,
      "p": 229979,
      "n": 25987627,
      "r0": 1659,
      "r1": 1658,
      "index": 12,
      "coeff0": [
        8330,
        183680,
        150089
      ],
      "coeff1": [
        3029,
        159915,
        222332
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4938,
      "q": 25996500,
      "p": 590867,
      "n": 25998148,
      "r0": 1648,
      "r1": 1647,
      "index": 1,
      "coeff0": [
        258526,
        139134,
        511645
      ],
      "coeff1": [
        415222,
        103625,
        343522
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4939,
      "q": 26007035,
      "p": 131357,
      "n": 26008686,
      "r0": 1651,
      "r1": 1650,
      "index": 4,
      "coeff0": [
        112069,
        539,
        120561
      ],
      "coeff1": [
        23932,
        78035,
        28711
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4940,
      "q": 26017572,
      "p": 13009613,
      "n": 26019226,
      "r0": 1654,
      "r1": 1653,
      "index": 6,
      "coeff0": [
        6723117,
        817452,
        10755422
      ],
      "coeff1": [
        11389656,
        7322504,
        8599114
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4941,
      "q": 26028111,
      "p": 723049,
      "n": 26029764,
      "r0": 1653,
      "r1": 1652,
      "index": 5,
      "coeff0": [
        416688,
        116302,
        300696
      ],
      "coeff1": [
        706315,
        142904,
        303075
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4942,
      "q": 26038652,
      "p": 25087,
      "n": 26040306,
      "r0": 1654,
      "r1": 1653,
      "index": 6,
      "coeff0": [
        8368,
        22059,
        1280
      ],
      "coeff1": [
        1893,
        1742,
        15103
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4943,
      "q": 26049195,
      "p": 59887,
      "n": 26050845,
      "r0": 1650,
      "r1": 1649,
      "index": 1,
      "coeff0": [
        27879,
        57156,
        16233
      ],
      "coeff1": [
        32905,
        55168,
        21014
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4944,
      "q": 26059740,
      "p": 1371653,
      "n": 26061407,
      "r0": 1667,
      "r1": 1666,
      "index": 18,
      "coeff0": [
        242728,
        893875,
        242504
      ],
      "coeff1": [
        1341570,
        1193558,
        154143
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4945,
      "q": 26070288,
      "p": 1002767,
      "n": 26071942,
      "r0": 1654,
      "r1": 1653,
      "index": 5,
      "coeff0": [
        554565,
        355934,
        805610
      ],
      "coeff1": [
        561776,
        331397,
        737562
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4946,
      "q": 26080837,
      "p": 306853,
      "n": 26082505,
      "r0": 1668,
      "r1": 1667,
      "index": 18,
      "coeff0": [
        306666,
        126741,
        230352
      ],
      "coeff1": [
        157242,
        29753,
        182835
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4947,
      "q": 26091389,
      "p": 64747,
      "n": 26093041,
      "r0": 1652,
      "r1": 1651,
      "index": 2,
      "coeff0": [
        62226,
        23260,
        3850
      ],
      "coeff1": [
        22835,
        45514,
        40765
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4948,
      "q": 26101943,
      "p": 395509,
      "n": 26103594,
      "r0": 1651,
      "r1": 1650,
      "index": 1,
      "coeff0": [
        175575,
        291301,
        230519
      ],
      "coeff1": [
        215578,
        308549,
        261329
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4949,
      "q": 26112499,
      "p": 65449,
      "n": 26114151,
      "r0": 1652,
      "r1": 1651,
      "index": 1,
      "coeff0": [
        42413,
        13358,
        34681
      ],
      "coeff1": [
        46986,
        39739,
        57788
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4950,
      "q": 26123057,
      "p": 378619,
      "n": 26124711,
      "r0": 1654,
      "r1": 1653,
      "index": 3,
      "coeff0": [
        268664,
        183452,
        128363
      ],
      "coeff1": [
        173215,
        238596,
        131996
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4951,
      "q": 26133617,
      "p": 26135269,
      "n": 26135269,
      "r0": 1652,
      "r1": 1651,
      "index": 1,
      "coeff0": [
        7394294,
        298789,
        11711014
      ],
      "coeff1": [
        1604443,
        22415082,
        25144827
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4952,
      "q": 26144180,
      "p": 37783,
      "n": 26145836,
      "r0": 1656,
      "r1": 1655,
      "index": 4,
      "coeff0": [
        22603,
        17047,
        5316
      ],
      "coeff1": [
        2144,
        2708,
        12140
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4953,
      "q": 26154744,
      "p": 12037,
      "n": 26156401,
      "r0": 1657,
      "r1": 1656,
      "index": 5,
      "coeff0": [
        1846,
        8199,
        545
      ],
      "coeff1": [
        9311,
        1875,
        2264
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4954,
      "q": 26165311,
      "p": 6541741,
      "n": 26166964,
      "r0": 1653,
      "r1": 1652,
      "index": 1,
      "coeff0": [
        4304959,
        1977503,
        1618324
      ],
      "coeff1": [
        5897984,
        1873298,
        5409931
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4955,
      "q": 26175880,
      "p": 363577,
      "n": 26177544,
      "r0": 1664,
      "r1": 1663,
      "index": 11,
      "coeff0": [
        255921,
        227984,
        77969
      ],
      "coeff1": [
        328244,
        265082,
        167353
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4956,
      "q": 26186450,
      "p": 1540477,
      "n": 26188109,
      "r0": 1659,
      "r1": 1658,
      "index": 6,
      "coeff0": [
        342754,
        1311766,
        156058
      ],
      "coeff1": [
        1266364,
        1463159,
        155412
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4957,
      "q": 26197024,
      "p": 29207,
      "n": 26198679,
      "r0": 1655,
      "r1": 1654,
      "index": 2,
      "coeff0": [
        24571,
        29,
        6852
      ],
      "coeff1": [
        27607,
        24532,
        1373
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4958,
      "q": 26207599,
      "p": 49081,
      "n": 26209254,
      "r0": 1655,
      "r1": 1654,
      "index": 1,
      "coeff0": [
        21038,
        944,
        11272
      ],
      "coeff1": [
        20515,
        23120,
        4145
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4959,
      "q": 26218176,
      "p": 25163,
      "n": 26219846,
      "r0": 1670,
      "r1": 1669,
      "index": 16,
      "coeff0": [
        24825,
        11317,
        17703
      ],
      "coeff1": [
        10241,
        11250,
        19318
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4960,
      "q": 26228755,
      "p": 27611,
      "n": 26230450,
      "r0": 1695,
      "r1": 1694,
      "index": 41,
      "coeff0": [
        22448,
        10687,
        12152
      ],
      "coeff1": [
        10562,
        4732,
        21992
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4961,
      "q": 26239337,
      "p": 25111,
      "n": 26240995,
      "r0": 1658,
      "r1": 1657,
      "index": 3,
      "coeff0": [
        20720,
        18639,
        5427
      ],
      "coeff1": [
        5383,
        4757,
        6606
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4962,
      "q": 26249921,
      "p": 136727,
      "n": 26251584,
      "r0": 1663,
      "r1": 1662,
      "index": 8,
      "coeff0": [
        53130,
        112189,
        82833
      ],
      "coeff1": [
        101375,
        75956,
        88501
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4963,
      "q": 26260507,
      "p": 26262169,
      "n": 26262169,
      "r0": 1662,
      "r1": 1661,
      "index": 7,
      "coeff0": [
        25242169,
        21970515,
        10987296
      ],
      "coeff1": [
        4267703,
        20799463,
        8066786
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4964,
      "q": 26271095,
      "p": 13136377,
      "n": 26272754,
      "r0": 1659,
      "r1": 1658,
      "index": 3,
      "coeff0": [
        13079683,
        1678776,
        10594478
      ],
      "coeff1": [
        2165494,
        10392213,
        2581464
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4965,
      "q": 26281685,
      "p": 3285419,
      "n": 26283352,
      "r0": 1667,
      "r1": 1666,
      "index": 11,
      "coeff0": [
        3111826,
        384253,
        129067
      ],
      "coeff1": [
        2722264,
        2888264,
        807417
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4966,
      "q": 26292277,
      "p": 26293937,
      "n": 26293937,
      "r0": 1660,
      "r1": 1659,
      "index": 4,
      "coeff0": [
        8754889,
        13312552,
        3065022
      ],
      "coeff1": [
        7246839,
        5559871,
        11462409
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4967,
      "q": 26302871,
      "p": 260441,
      "n": 26304541,
      "r0": 1670,
      "r1": 1669,
      "index": 13,
      "coeff0": [
        115773,
        56564,
        1516
      ],
      "coeff1": [
        93913,
        252631,
        164484
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4968,
      "q": 26313468,
      "p": 2923903,
      "n": 26315127,
      "r0": 1659,
      "r1": 1658,
      "index": 2,
      "coeff0": [
        2276383,
        2270938,
        161946
      ],
      "coeff1": [
        1396492,
        1856509,
        1057288
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4969,
      "q": 26324067,
      "p": 27917,
      "n": 26325731,
      "r0": 1664,
      "r1": 1663,
      "index": 7,
      "coeff0": [
        21184,
        16384,
        17513
      ],
      "coeff1": [
        20761,
        21834,
        13189
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4970,
      "q": 26334667,
      "p": 190843,
      "n": 26336334,
      "r0": 1667,
      "r1": 1666,
      "index": 9,
      "coeff0": [
        15483,
        89706,
        100575
      ],
      "coeff1": [
        36468,
        31260,
        56414
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4971,
      "q": 26345270,
      "p": 63031,
      "n": 26346958,
      "r0": 1688,
      "r1": 1687,
      "index": 30,
      "coeff0": [
        20335,
        7299,
        42461
      ],
      "coeff1": [
        30133,
        47982,
        44471
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4972,
      "q": 26355875,
      "p": 15541,
      "n": 26357536,
      "r0": 1661,
      "r1": 1660,
      "index": 3,
      "coeff0": [
        10213,
        9087,
        10712
      ],
      "coeff1": [
        6619,
        6276,
        9358
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4973,
      "q": 26366483,
      "p": 2028319,
      "n": 26368147,
      "r0": 1664,
      "r1": 1663,
      "index": 5,
      "coeff0": [
        78697,
        50692,
        821604
      ],
      "coeff1": [
        19838,
        1776688,
        927125
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4974,
      "q": 26377092,
      "p": 38453,
      "n": 26378758,
      "r0": 1666,
      "r1": 1665,
      "index": 7,
      "coeff0": [
        21768,
        31467,
        1525
      ],
      "coeff1": [
        3938,
        3800,
        15943
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4975,
      "q": 26387703,
      "p": 43691,
      "n": 26389364,
      "r0": 1661,
      "r1": 1660,
      "index": 2,
      "coeff0": [
        359,
        18312,
        32675
      ],
      "coeff1": [
        43108,
        19857,
        29133
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4976,
      "q": 26398317,
      "p": 77647,
      "n": 26399980,
      "r0": 1663,
      "r1": 1662,
      "index": 3,
      "coeff0": [
        2484,
        47224,
        57173
      ],
      "coeff1": [
        65431,
        28720,
        43907
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4977,
      "q": 26408933,
      "p": 26410603,
      "n": 26410603,
      "r0": 1670,
      "r1": 1669,
      "index": 10,
      "coeff0": [
        13669103,
        20327542,
        2879977
      ],
      "coeff1": [
        807731,
        2207963,
        8909419
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4978,
      "q": 26419551,
      "p": 26421217,
      "n": 26421217,
      "r0": 1666,
      "r1": 1665,
      "index": 6,
      "coeff0": [
        2526147,
        16192718,
        6234511
      ],
      "coeff1": [
        26062615,
        17453413,
        23499507
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4979,
      "q": 26430171,
      "p": 26431837,
      "n": 26431837,
      "r0": 1666,
      "r1": 1665,
      "index": 5,
      "coeff0": [
        6077509,
        21014269,
        22733407
      ],
      "coeff1": [
        22995740,
        26248071,
        13727114
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4980,
      "q": 26440793,
      "p": 256723,
      "n": 26442469,
      "r0": 1676,
      "r1": 1675,
      "index": 15,
      "coeff0": [
        9702,
        51467,
        208045
      ],
      "coeff1": [
        28416,
        67714,
        166528
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4981,
      "q": 26451417,
      "p": 26453081,
      "n": 26453081,
      "r0": 1664,
      "r1": 1663,
      "index": 3,
      "coeff0": [
        2595280,
        6569790,
        14431583
      ],
      "coeff1": [
        11614826,
        6467500,
        13270650
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4982,
      "q": 26462043,
      "p": 26463719,
      "n": 26463719,
      "r0": 1676,
      "r1": 1675,
      "index": 14,
      "coeff0": [
        7091572,
        26351056,
        5678956
      ],
      "coeff1": [
        8534722,
        17616330,
        8320385
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4983,
      "q": 26472672,
      "p": 10159,
      "n": 26474354,
      "r0": 1682,
      "r1": 1681,
      "index": 20,
      "coeff0": [
        5485,
        6391,
        9696
      ],
      "coeff1": [
        2307,
        699,
        2210
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4984,
      "q": 26483303,
      "p": 8828327,
      "n": 26484981,
      "r0": 1678,
      "r1": 1677,
      "index": 16,
      "coeff0": [
        4150614,
        524013,
        1936339
      ],
      "coeff1": [
        7786018,
        847400,
        1472593
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4985,
      "q": 26493935,
      "p": 2038123,
      "n": 26495599,
      "r0": 1664,
      "r1": 1663,
      "index": 1,
      "coeff0": [
        1615791,
        839418,
        1090432
      ],
      "coeff1": [
        1979923,
        1332120,
        269205
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4986,
      "q": 26504570,
      "p": 68669,
      "n": 26506234,
      "r0": 1664,
      "r1": 1663,
      "index": 1,
      "coeff0": [
        62156,
        41299,
        24467
      ],
      "coeff1": [
        21565,
        38487,
        42753
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4987,
      "q": 26515207,
      "p": 194977,
      "n": 26516872,
      "r0": 1665,
      "r1": 1664,
      "index": 2,
      "coeff0": [
        115273,
        136046,
        30243
      ],
      "coeff1": [
        4504,
        37111,
        177135
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4988,
      "q": 26525847,
      "p": 1560443,
      "n": 26527531,
      "r0": 1684,
      "r1": 1683,
      "index": 20,
      "coeff0": [
        1250571,
        376993,
        1230484
      ],
      "coeff1": [
        1128266,
        462057,
        298987
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4989,
      "q": 26536488,
      "p": 631861,
      "n": 26538162,
      "r0": 1674,
      "r1": 1673,
      "index": 10,
      "coeff0": [
        84338,
        171087,
        47875
      ],
      "coeff1": [
        474921,
        317391,
        309215
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4990,
      "q": 26547131,
      "p": 10903,
      "n": 26548805,
      "r0": 1674,
      "r1": 1673,
      "index": 10,
      "coeff0": [
        5079,
        7229,
        2212
      ],
      "coeff1": [
        9467,
        1372,
        7650
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4991,
      "q": 26557777,
      "p": 19429,
      "n": 26559443,
      "r0": 1666,
      "r1": 1665,
      "index": 1,
      "coeff0": [
        12750,
        12436,
        2466
      ],
      "coeff1": [
        17394,
        18664,
        3662
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4992,
      "q": 26568425,
      "p": 237233,
      "n": 26570096,
      "r0": 1671,
      "r1": 1670,
      "index": 6,
      "coeff0": [
        28721,
        33769,
        87711
      ],
      "coeff1": [
        221523,
        64642,
        76017
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4993,
      "q": 26579075,
      "p": 11117,
      "n": 26580747,
      "r0": 1672,
      "r1": 1671,
      "index": 7,
      "coeff0": [
        8322,
        4829,
        1379
      ],
      "coeff1": [
        158,
        5652,
        6410
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4994,
      "q": 26589727,
      "p": 26591399,
      "n": 26591399,
      "r0": 1672,
      "r1": 1671,
      "index": 6,
      "coeff0": [
        9841851,
        8523913,
        3325921
      ],
      "coeff1": [
        4756486,
        2591726,
        6640834
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4995,
      "q": 26600381,
      "p": 18397,
      "n": 26602062,
      "r0": 1681,
      "r1": 1680,
      "index": 15,
      "coeff0": [
        7169,
        14937,
        9214
      ],
      "coeff1": [
        15131,
        7103,
        3338
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4996,
      "q": 26611037,
      "p": 24733,
      "n": 26612708,
      "r0": 1671,
      "r1": 1670,
      "index": 5,
      "coeff0": [
        2466,
        22618,
        6973
      ],
      "coeff1": [
        10010,
        11978,
        9288
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4997,
      "q": 26621696,
      "p": 154787,
      "n": 26623364,
      "r0": 1668,
      "r1": 1667,
      "index": 1,
      "coeff0": [
        153227,
        80335,
        95599
      ],
      "coeff1": [
        117068,
        86335,
        75655
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4998,
      "q": 26632356,
      "p": 26634031,
      "n": 26634031,
      "r0": 1675,
      "r1": 1674,
      "index": 8,
      "coeff0": [
        18026006,
        22618690,
        873130
      ],
      "coeff1": [
        12107344,
        9882660,
        6810116
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 4999,
      "q": 26643019,
      "p": 148853,
      "n": 26644687,
      "r0": 1668,
      "r1": 1667,
      "index": 1,
      "coeff0": [
        52013,
        32635,
        58731
      ],
      "coeff1": [
        75361,
        66969,
        60792
      ],
      "chi": [
        -1,
        -1
      ]
    },
    {
      "d": 5000,
      "q": 26653684,
      "p": 8885119,
      "n": 26655357,
      "r0": 1673,
      "r1": 1672,
      "index": 5,
      "coeff0": [
        3275225,
        6941541,
        2926451
      ],
      "coeff1": [
        3763996,
        972509,
        6591480
      ],
      "chi": [
        -1,
        -1
      ]
    }
  ],
  "zeros": [],
  "crosschecks": 485,
  "fullLabels": 6452,
  "earlyLabels": 897
}
```

## 6. Continuation

No actual-zero witness occurred in the six full candidate-conditioned endpoint-pair scans; earlier unconditioned counterexamples remain valid but are not root-adjacent examples. Preserve that distinction. Investigate a uniform short-window estimate that locates the exceptional compatible budgets rather than only bounding density; in particular seek a pointwise constraint coupling the actual q+r cofactors to the nonzero integer carrier. Keep edge prime limitation and both endpoint labels. Existing finite d<=5000 bridge unchanged. Review NOT_REVIEWED.

## 7. Further analytic improvement: exact reduced-coordinate height constant

The earlier LM box used an unreduced numerator and denominator. The actual first-fiber coordinate permits a sharper asymptotic using cancellation in prime-valuation coordinates, without dropping any integer residue. Set M=m0+1 and g=j0-1 in {1,2,3}; then U=2M+g and the exact unsigned coordinate is
  |X0| = binom(2M,M) Beta(M+g,4M+2g+1).
Compare it with R_M=binom(2M,M)/binom(5M,M). The ratio |X0|/R_M is a product/quotient of O(1) integers O(M): expand Beta as factorials and cancel the fixed shifts (including the factor 1/M). Therefore the logarithmic reduced numerator height and denominator height each change by O(log M): for any two nonzero rationals, the sum of the absolute prime-valuation differences weighted by log p is at most the logarithm of the numerator times denominator of their quotient. This controls both positive and negative parts separately.

For p>sqrt(5M), Legendre's factorial valuation formula gives
  v_p(R_M)=floor(2t)+floor(4t)-floor(5t)-floor(t), t=M/p.
It is 1 on fractional-part intervals [1/2,3/5) and [3/4,4/5); -1 on [1/5,1/4) and [2/5,1/2); and 0 elsewhere. The endpoint convention follows the floor formula. For p<=sqrt(5M), the total absolute valuation mass is O(sqrt(M) log M), since each valuation is O(log M/log p). By the prime number theorem in the standard form theta(x)~x, for any fixed nonnegative integer k and 0<a<b<=1, the log-prime mass of p with M/p in [k+a,k+b) is M*(1/(k+a)-1/(k+b))+o(M). Endpoint primes contribute only O(log M) each for finitely many intervals. To justify summing infinitely many k, first truncate at k<K: the omitted large-prime region lies below M/K, so its total log-prime mass is O(M/K) by Chebyshev, since absolute valuation is at most 1 there. Small-prime contribution is o(M) as above. Let M->infinity and then K->infinity. This proves for the reduced fraction X0=u/v:
  log|u| = c_+ M+o(M), log v = c_- M+o(M),
  c_+ = sum_{k>=0} [1/(k+1/2)-1/(k+3/5)+1/(k+3/4)-1/(k+4/5)],
  c_- = sum_{k>=0} [1/(k+1/5)-1/(k+1/4)+1/(k+2/5)-1/(k+1/2)].
The constants are positive. Their numerical bounds, using N=100000 terms and the elementary integral tail upper bound sum (b-a)/(N-1+a), are c_+ in [0.5437416252104361,0.5437431252166861], c_- in [1.659459381777735,1.659460881787735], c_++c_- in [2.203201006988171,2.203204007004421] (displayed floating evaluation, not certified outward rounding). The analytic series and limit are exact; the tail bound is rigorous, with rounding excluded from that assertion. Since d=3M+O(1), the LM three-candidate threshold for the reduced box H_u=|u|, H_v=v is
  3 log(H_u H_v) = (c_++c_-) d+o(d),
instead of the earlier unreduced-box coefficient 5 log 5 - 6 log 2 (~3.888). This improvement pertains to the smaller box that still contains the actual X0, not the larger arbitrary-rational search box. It does not imply the actual coordinate is excluded by a list-size bound. In the six full endpoint-pair sweeps the exact reduced box was already used for the BigInt comparisons, and none of the 12 endpoints passed P1^3 P2>D^3 after zero-root labels were discarded. Those labels directly exclude the endpoints anyway.

The prime-valuation calculation is a further BRC-compatible reduction: prime factors removed by rational reduction are exactly canceled in numerator and denominator of the same scalar coordinate; no original labeled observer or composite coordinate is removed. Next seek a pointwise bound for the arithmetic sieve survivor, rather than extending the finite sign bridge or expecting a list-size bound alone to exclude X0.
