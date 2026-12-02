# Full-field RMS residual bound and abstract sharpness for conservative integer transport
2026-12-02. Author: ChatGPT informed portable research2; native researcher identity unconfirmed. AUTHOR_PROVED (scoped written arguments), EXACT_SUPPLEMENTARY_FINITE_CHECKS, NOT_REVIEWED. External scalar finite-volume model; no P000 native dynamics or signed-to-positive BRC identification. No formal Task execution, admission, novelty, or acceleration claimed.

## Sources and exact scope
Mother OBJ-CFD-TRUSTWORTHY-ACCELERATION-20260910. Continue the research4 note 9d121d2ea51c466062dd45b0017864e6bf041a9e:research_notes/portable_direct/cfd_block_discharge_20261202_fb7c7e73/REPORT.md (blob 46965a640df8ece9c163b7cade051565da1f2094), in particular its exact augmented residual equation (1), block-interface budget, and per-mode bounds. Original publisher EM-DIRECT-8F8257D1; publication TP2-82C34758CCE581473908 at 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-CFD-SPARSE-FACE-RESIDUAL-20260929/TP2-82C34758CCE581473908.json (01bef62be0c2e6a2f7ab1a2269d0e87d4db3c16b), taskbook same commit research_tasks/RS-CFD-SPARSE-FACE-RESIDUAL-20260929.md (0a989c5d907fe8eacfaddc9fde20cc7e666ae306). Frozen pilot 3b79d9b7128c824826d86f68bcb55ba7ab7533a0:research_notes/cfd_pilots/20260928_8F8257D1/CHECKPOINT.md (e9f8484569299721c13128d0a5891ec81d73d110). Original 35-file Drive ZIP not fetched/verified this run; no new large-grid pilot measurement. Baseline figures are original pilot observations, not new timing.

## 1. Full-field theorem
On N>=2 periodic cells let S shift v_i to v_(i-1), D=S-I, P=(7I+S)/8. q0 nonnegative integer, rho0=0. Update shared face f_i=floor((q_i+rho_i)/8), a_i=(q_i+rho_i) mod 8, q'=q+Df, rho'=a-ell, with 0<=ell_i<=a_i. Previous block discharge accepts ell constant on each block only if cumulative L_T=sum_{t<T}||D ell_t||_1 stays within budget, otherwise ell=0. The theorem applies to all such trajectories and more general discharges in that range; full carry is ell=0. All q and rho have the prior positivity, conservation and width conditions. The norm used here is R(v)=(sum_i |v_i|^2/N)^(1/2), i.e. RMS in density quanta. No continuum-PDE error is included.

Reuse the exact equation, verified directly from 8f=q+rho-rho'-ell:
e_T=q_T-P^T q0=E_T+B_T+C_T,
E_T=-D rho_T/8,
B_T=-(1/64) sum_{t=1}^{T-1} P^(T-1-t) D^2 rho_t,
C_T=-(1/8) sum_{t=0}^{T-1} P^(T-1-t) D ell_t.
T denotes time power, not transpose. All terms have zero total mass. Center rho by 7/2; its RMS is at most 7/2, hence R(E_T)<=7/8.

Let Fourier coefficients be normalized by 1/N, so Parseval gives R(v)^2=sum_m |vhat_m|^2. For a nonzero mode define d=exp(-2 pi i m/N)-1, a=|d|^2, lambda=1+d/8, r=|lambda|. Exactly r^2=1-7a/64; 0<a<=4. Write j=T-1-t. Cauchy-Schwarz with weights r^j yields
|d^2 sum_j lambda^j rhohat_(T-1-j)|^2
 <= [a/(1-r)] sum_j a r^j |rhohat_(T-1-j)|^2
 <= (128/7) sum_j a r^j |rhohat_(T-1-j)|^2.
This uses a/(1-r)=64(1+r)/7, not an assumption of independent modes or independent times. Sum modes, then use centered rho RMS <=7/2 separately at each time. Therefore
R(B_T)^2 <= (7/128) sum_{j=0}^{T-2} max_{m !=0} a_m r_m^j.
For T=1 the bulk is zero. For T>=2 use r<=exp(-7a/128), max a<=4 for j=0, and max_{a>=0} a exp(-7aj/128)=128/(7e j) for j>=1. Writing H_n=sum_{j=1}^n 1/j, H_0=0, gives
R(B_T)^2 <= 7/32 + H_(T-2)/e.
A rational upper bound replaces 1/e with 3/8 (e>8/3 by its positive series).
For every zero-sum v, sum |v_i|=V implies sum |v_i|^2 <= 2(V/2)^2. Proof: the positive and negative parts both have sum V/2; each squared norm is at most the square of its sum. Thus R(v)<=V/sqrt(2N). Since P is a convex combination of isometric shifts, it contracts R. This proves
R(C_T)<=L_T/(8 sqrt(2N)).
Combine:
R(q_T-P^T q0) <= 7/8 + sqrt(7/32+H_(T-2)/e) + L_T/(8 sqrt(2N))   (T>=2).
For T=1 omit the bulk term. If M=sum q0>0, stochastic mass preservation and Cauchy-Schwarz give R(P^T q0)>=M/N, so relative L2 <= (N/M) times the bound. If M=0, q and reference are identically zero (relative error undefined). This gives an a priori error budget: for target relative epsilon with T fixed, let A_T be the first two terms; if epsilon M/N>=A_T then L_T <= 8 sqrt(2N)(epsilon M/N-A_T) suffices. Otherwise this bound cannot certify the target, not proof that the target fails. Full-carry comparison uses twice A_T plus one discharge term by subtracting the two decompositions. This does not assume the discharge preserves the full-carry rho trajectory.

## 2. Uniform long-time version
a_min=4 sin^2(pi/N)>=16/N^2 by concavity of sin on [0,pi/2]. Set J=2N^2. For j>=J, a exp(-7aj/128) is decreasing on a>=a_min, because j>=128/(7a_min). The tail sum over all such j is at most a_min/(1-exp(-7a_min/128)) <=128/7+a_min<=128/7+4. (Use exp(x)>=1+x.) Including j=0 and early harmonic sum, a bound valid for all T>=2 is
R(B_T)^2 <= 23/16 + H_min(T-2,J-1)/e.
This makes the base error O(sqrt(1+log min(T,N^2))) and uniform in time at fixed N. One can take the minimum with the sharper finite-horizon bound. This is an improvement over the previous note's per-mode 15/8 bound summed by Parseval, which gives (15/8)sqrt(N-1) for base RMS. At frozen pilot N=512,T=4096: previous 42.38495, new 2.74339; at N=8192,T=65536: previous 169.69527, new 2.99891 (approximately 56.59-fold bound improvement, not an actual error or speed improvement). The rational-majorant values are 2.76027 and 3.01838. Values displayed are ordinary numerical evaluations of proven analytic constants, not certified pilot measurements.

## 3. Exact aged compression certificate
Let K_j=P^j delta_0, the periodic binomial kernel, ordinary unnormalized Euclidean norm in this paragraph. Write A_j(h)=sum_i K_j(i)K_j(i-h) and w_j=sqrt((||K_j||_2^2-min_h A_j(h))/(2N)).
For any zero-sum v, ||v||_1=V, write v=(V/2)(p-q) with p,q probability vectors, unless V=0. P^j v is a convex combination (times V/2) of shifted kernel differences. Their maximal RMS distance is sqrt(2(||K_j||_2^2-min A_j)/N), attained by two point masses at a minimizing shift. Hence R(P^j v)<=V w_j, and w_j is the exact operator norm on the zero-sum l1 unit ball, attained by a signed pair. Thus
R(C_T) <= (1/8) sum_{t<T} ||D ell_t||_1 w_(T-1-t).
w_0=1/sqrt(2N); w_j nonincreasing since P is contractive. This bound pays each discharge by its age and spatially propagated maximum, even if original discharges have identical raw scalar mass. It is an offline/full-horizon exact mathematical certificate; evaluating all w_j or maintaining arbitrary horizons may be costly. No implementation of a fast age ledger or claim of savings is made. The sharp operator norm is on arbitrary signed zero-sum vectors, not necessarily on reachable discharge histories.

## 4. Order sharpness of the abstract bounded-history equation
The logarithmic square-root growth cannot in general be removed solely from the range 0<=rho<=7. This is a statement about the linear bulk operator with independent bounded histories, NOT a counterexample to an improved bound on the actual carry dynamics.

Take N=2^m, m>=4, T=2N^2. Select distinct positive modes k=1,2,4,...,N/16 (m-3 modes), each paired with its conjugate. Let a_k=4 sin^2(pi k/N)<=1/4, r_k=sqrt(1-7a_k/64). Use disjoint integer age windows I_k=[ceil(1/a_k),floor(2/a_k)]. Disjointness follows a_(2k)/a_k=4 cos^2(pi k/N)>2 whenever two adjacent selected modes occur. Every window fits j=0,...,T-2 since a_min>=16/N^2; it has at least 1/a_k-1>=3/(4a_k) integers. Set rho_(T-1-j)(i)=(7/2)(1+cos(2 pi k i/N+phi_j)) for j in I_k, choosing phi_j so lambda_k^j d_k^2 rhohat_k has the same argument for all j in that window. All unused rho are zero, including endpoints. This is an allowed real-valued bounded input history, not claimed reachable. The mode coefficient has magnitude 7/4 for every active j. Since r_k>=1-7a_k/64, Bernoulli gives r_k^j>=1-7a_k j/64>=25/32 for j<=2/a_k. Therefore at time T, the bulk has magnitude at least (7/4)*(3/4)*(25/32)/64=525/32768 at each selected positive mode, and equally at the conjugates. Parseval:
R(B_T) >= (525/32768) sqrt(2(m-3)).
This extends as an existence result to integer histories with entries in {0,7}: the product cube of admissible independent real entries is the convex hull of its vertices, and the norm of a linear image is convex, so at least one vertex has RMS no smaller. Endpoints are fixed to zero. It does not construct a legal q,rho trajectory. The actual recurrence imposes congruence and temporal/spatial constraints; exploiting those to remove the logarithm remains the next mathematical dependency. Hence the uniform upper bound is order-optimal on the enlarged bounded-history class.

## 5. Exact finite author checks
Reuse the prior note's predeclared finite grid, not a new held-out performance experiment: 256 initial N=2 vectors in 0..15, 256 N=4 vectors in 0..3, six N=8 fixed profiles, all times 1..8,1..16,1..64 respectively; block sizes dividing N and budgets 0,4,16. Compute exact integer numerators at common denominator 8^(t+1) for E,B,C and q-P^t q0. Verify decomposition, positivity/mass, endpoint and discharge squared inequalities, rational majorant for bulk (3/8 harmonic), and the looser total squared bound 3 times sum of component squared bounds. This last check is for total RMS, not a direct relative-error assertion; relative bound follows from analytic mass inequality. Approximate max values are diagnostic only. Exact assertions use BigInt. Source code below, execute new Function(code+';return verify();')(). Author execution result:
```json
{
  "vectors": 518,
  "cases": 3912,
  "steps": 53760,
  "identity": 53760,
  "bulk": 53760,
  "endpoint": 53760,
  "discharge": 53760,
  "total": 53760,
  "maxBulk_approx": 0.6498870849609375,
  "maxActual_approx": 1.5546875
}
```
Elapsed for this exact small check: 727 ms (not compiled transport benchmark). All assertion checks passed. Re-run on immutable saved source as part of readback. No formal verification or independent review.

```javascript
function verify(){
 const shift=v=>v.map((_,i)=>v[(i+v.length-1)%v.length]);
 const D=v=>{const s=shift(v);return v.map((x,i)=>s[i]-x)};
 const stepP=v=>{const s=shift(v);return v.map((x,i)=>7n*x+s[i])};
 const sum=v=>v.reduce((a,b)=>a+b,0n);
 const sq=v=>sum(v.map(x=>x*x)); const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>b===0n?a:gcd(b,a%b);
 let vectors=0,cases=0,steps=0,identity=0,bulk=0,endpoint=0,discharge=0,total=0,maxBulk=0,maxActual=0;
 function check(q0,T,block,budget){
  cases++; const N=q0.length,n=BigInt(N);let q=q0.slice(),rho=q.map(()=>0n),ref=q.slice(),B=rho.slice(),C=rho.slice(),scale=1n,L=0n,hnum=0n,hden=1n;
  for(let t=0;t<T;t++){
   const f=q.map((x,i)=>(x+rho[i])/8n),a=q.map((x,i)=>(x+rho[i])%8n);
   let ell=a.map((_,i)=>{let start=i-i%block;return a.slice(start,start+block).reduce((u,v)=>u<v?u:v,7n)});
   let cost=sum(D(ell).map(abs)); if(L+cost>BigInt(budget)){ell=ell.map(()=>0n);cost=0n}L+=cost;
   const ds=D(rho),d2=D(ds),de=D(ell);
   B=stepP(B).map((x,i)=>x-d2[i]*scale);
   C=stepP(C).map((x,i)=>x-de[i]*8n*scale);
   const df=D(f);q=q.map((x,i)=>x+df[i]);rho=a.map((x,i)=>x-ell[i]);ref=stepP(ref);scale*=8n;
   const den=8n*scale,E=D(rho).map(x=>-x*scale),err=q.map((x,i)=>x*den-8n*ref[i]);steps++;
   if(err.some((x,i)=>x!==E[i]+B[i]+C[i])||sum(q)!==sum(q0)||q.some(x=>x<0n)||rho.some(x=>x<0n||x>7n))throw Error("identity/conservation");identity++;
   if(64n*sq(E)>49n*n*den*den)throw Error("endpoint");endpoint++;
   if(128n*sq(C)>L*L*den*den)throw Error("loss");discharge++;
   if(t>=2){const j=BigInt(t-1);hnum=hnum*j+hden;hden*=j;const d=gcd(hnum,hden);hnum/=d;hden/=d}
   if(32n*hden*sq(B)>n*den*den*(7n*hden+12n*hnum))throw Error("bulk");bulk++;
   const lhs=128n*hden*n*sq(err),rhs=3n*den*den*(126n*n*n*hden+48n*n*n*hnum+L*L*n*hden);
   if(lhs>rhs)throw Error("total");total++;
   maxBulk=Math.max(maxBulk,Math.sqrt(Number(sq(B))/N)/Number(den));maxActual=Math.max(maxActual,Math.sqrt(Number(sq(err))/N)/Number(den));
  }
 }
 for(let x=0;x<16;x++)for(let y=0;y<16;y++){vectors++;for(const b of [1,2])for(const L of [0,4,16])check([BigInt(x),BigInt(y)],8,b,L)}
 for(let k=0;k<256;k++){vectors++;let q=Array.from({length:4},(_,i)=>BigInt(k>>2*i&3));for(const b of [1,2,4])for(const L of [0,4,16])check(q,16,b,L)}
 for(const q of [[128,0,0,0,0,0,0,0],[0,1,2,3,4,5,6,7],[127,0,127,0,127,0,127,0],[1,1,1,1,1,1,1,1],[7,7,7,7,7,7,7,7],[2147483640,0,0,0,0,0,0,0]]){vectors++;for(const b of [1,2,4,8])for(const L of [0,4,16])check(q.map(BigInt),64,b,L)}
 return {vectors,cases,steps,identity,bulk,endpoint,discharge,total,maxBulk_approx:maxBulk,maxActual_approx:maxActual};
}
```

## 6. Control/provenance and next
Reserve and start were verified at 21e04d8fc561b7e291ea018b5a075b2d7350497f and 5b4075762290cec1e3ed76636b7d864237a97c81 respectively. Exact native task read r2-b688278f-cfd-exact-read SUCCEEDED at 2026-12-02T05:15:03.974726Z, Source 5b4075762290cec1e3ed76636b7d864237a97c81, publication unchanged, READY/NEEDS_DISPATCH, owner taskbook/unassigned, claim_id null; projection only, no authorization. Lane ledger prior portable slots yielded, no active budget lane or unknown write shown in current ledger. No new native research identity/CLAIM, no protected run, no Task mutation. Native activity association and independent review pending. P000 Source V5, global V4 projection match and ACTIVE worldview retained; external engineering model only. Global read entry verified main e7baf0b403877359160db68efe13ee7700a05af5. No native BRC execution: signed oriented flux needs its own operator semantics, as frozen task explicitly requires.

Next allocated round: seek recurrence-specific cancellations (e.g. enforce rho_t congruences rather than independent histories); or prove actual reachable-history lower bound. Test low-cost conservative age budget against frozen pilot ZIP after read and digest, predeclare held-out profiles/horizons, compare bitpacked full carry and discharge with all overhead. New analytic error bound does not establish speedup or continuum accuracy. Preserve the original frozen scientific inputs and other authors' work.
