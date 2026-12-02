# Online spectral-age residual ledger for conservative integer transport

Date: 2026-12-02. Author: ChatGPT informed PORTABLE research4; native identity unconfirmed. Mother OBJ-CFD-TRUSTWORTHY-ACCELERATION-20260910. AUTHOR_PROVED scoped symbolic arguments / EXACT_AUTHOR_CHECKS / NOT_INDEPENDENTLY_REVIEWED. External scalar finite-volume signed flux model, not native P000 dynamics or positive BRC mass. No claim of benchmark speedup, continuum accuracy, canonical Task completion, or novel literature status.

## Frozen inputs and provenance

Immediate predecessor 0563a34bd00e55dfb5e002591bdec522bec8016e:research_notes/portable_direct/2026-12-02_r2_cfd_fullfield_rms_residual_b688278f.md, blob 148a536b6827cf517125b2655d8a95a3cd91c190, read in full. Earlier 9d121d2ea51c466062dd45b0017864e6bf041a9e:research_notes/portable_direct/cfd_block_discharge_20261202_fb7c7e73/REPORT.md, blob 46965a640df8ece9c163b7cade051565da1f2094, read in full. Preserve their frozen publication TP2-82C34758CCE581473908 and pilot 3b79d9b7128c824826d86f68bcb55ba7ab7533a0; original pilot ZIP not reread. These results build only on the exact stated update, not on unseen raw pilot measurements. Applicable current portable permission docs/PORTABLE_RESEARCH_PROTOCOL.md blob 15c4b2a909baa5042adf95818751a99a4dca84bc.

N>=2 cells on a periodic ring. S shifts to predecessor, D=S-I, P=(7I+S)/8. Given q>=0 integer, rho in [0,7], f=floor((q+rho)/8), a=(q+rho) mod 8, q'=q+Df, rho'=a-ell, 0<=ell<=a integer, rho0=0. Prior exact error split q_T-P^T q0=E_T+B_T+C_T, E=-D rho_T/8, B=-sum_{t<T}P^(T-1-t)D^2 rho_t/64, C=-sum_{t<T}P^(T-1-t)D ell_t/8. RMS R(v)=||v||_2/sqrt(N). Let H_T=-8 C_T, then H_0=0 and H'=PH+D ell. We solve the added discharge channel; the prior base E+B remains unchanged.

## 1. Exact antipodal maximizer and local interval charge

For K_j=P^j delta_0, A_j(h)=sum_i K_j(i)K_j(i-h) is the autocorrelation. It starts at delta_0 and evolves by PP*=(50I+7S+7S*)/64. Reflection symmetry is preserved. Write r=floor(N/2), d_h=A_j(h)-A_j(h+1), 0<=h<r. For N>=4, interior d update is (50 d_h+7 d_(h-1)+7 d_(h+1))/64. At h=0 use (43 d_0+7 d_1)/64. At h=r-1 use (43 d_(r-1)+7 d_(r-2))/64 if N even and (50 d_(r-1)+7 d_(r-2))/64 if N odd. These follow by reflection at 0 and at the opposite endpoint; N=2 and N=3 have a single difference multiplied by 36/64 and 43/64 respectively. All coefficients nonnegative, d_0=1 and remaining differences initially 0. Thus A_j(h) is nonincreasing in circular distance, and its minimum is A_j(r) for every age. Consequently the predecessor's exact zero-sum l1-to-RMS operator norm w_j is sqrt((A_j(0)-A_j(r))/(2N)), with antipodal signed point masses attaining it (unrestricted zero-sum inputs).

For an integer discharge ell in [0,7], use the exact level decomposition ell=sum_{l=1}^7 1_{ell>=l}. Each nonconstant level is a union of disjoint cyclic intervals [i,i+h), 1<=h<N. A constant level contributes zero to D ell. On each interval D 1=-delta_i+delta_(i+h). Discrete coarea: ||D ell||_1=2 R_t, where R_t is the number of these intervals across all levels, since at any interface level changes all have the same sign. Hence
R(C_T) <= (1/4) sum_t sum_intervals w_(T-1-t)(min(h,N-h)).
This pays the actual interval widths, not just their count; w_j(h)<=w_j(r) and w_j(h)<=h w_j(1) for 0<=h<=r by the shift triangle inequality. The interval bound is exact for an isolated interval at one age. It retains orientation/length in the input, but the bound itself forgets cancellation between intervals; no completeness claim for the compressed observation.

## 2. Online dyadic spectral ledger: exact rational updates, O(log N) counters

For a nonzero Fourier mode m use k=min(m,N-m), a=4 sin^2(pi k/N), |lambda|=sqrt(1-7a/64). Since sin(pi k/N)>=2k/N, and sqrt(1-x)<=1-x/2,
|lambda|<=1-7 k^2/(8N^2).
For bands b with L_b=2^b<=r, U_b=min(2L_b-1,r), multiplicity c_b=2(U_b-L_b+1) minus 1 if N even and U_b=r. Sum c_b=N-1. Set alpha_b=1-7L_b^2/(8N^2). For each current interval reduced length h=min(h_raw,N-h_raw), its normalized Fourier endpoint amplitude is <=min(2,2pi k h/N)/N<=min(2,7U_b h/N)/N. Define rational input
A_b(t)=(1/N^2) sum_intervals min(2N,7U_b h).
A_b<=||D ell||_1/N<=7; global constant discharges have A_b=0. Choose fixed positive integer Q. Initialize integer z_b=0; at each step set
z_b' = ceil(alpha_b z_b + Q A_b).
Everything is exact integer arithmetic: denominator 8N^2, numerator (8N^2-7L_b^2) z_b + 8Q sum min(2N,7U_b h). No complex arithmetic or time-history storage is required for this certificate.

Induct from H'=PH+D ell: for every m in b, |Hhat_m|<=z_b/Q. Parseval gives
R(C_T)^2 <= (1/(64 Q^2)) sum_b c_b z_b^2.
This is a simultaneous full-field bound, not a per-mode independence assumption. With unrounded real counter Z_b'=alpha_b Z_b+A_b, induction gives 0<=z_b/Q-Z_b<1/(Q(1-alpha_b)) for finite T (<= suffices), and z_b <=(7Q+1)/(1-alpha_b) uniformly in T. Hence fixed-point rounding overhead in the RMS certificate is at most sqrt(sum_b c_b/(Q^2(1-alpha_b)^2))/8 by triangle inequality. Finite horizon independent bit bound: z_b bounded by O(Q N^2/L_b^2), so each counter needs O(log Q+log N) bits (intermediate products likewise). Number of bands floor(log2 r)+1. This is a bounded-memory certificate for the discharge channel, not a compression of the complete q,rho state.

A simple implementation scans level runs O(N) at fixed remainder width and accumulates each interval into each band O(R_t log N). A faster exact input aggregation is available: for each interval, the term min(2N,7U_b h) is linear in U_b in a prefix of the sorted bands and constant in the suffix. Binary search the cutoff and range-add 7h to a slope difference array on the prefix, 2N to a constant difference array on the suffix. Prefix sums and multiplication by U_b recover all inputs in O(R_t log B+B) integer operations after interval extraction, B=number of bands. The verifier below uses the simpler direct accumulation, not the optimized implementation. All complexities exclude transport update and scanning/storage overhead; no measured acceleration.

## 3. Uniform online admission and reachable perpetual discharge

For prescribed rational added-error budget epsilon, compute candidate next z and accept iff sum c_b z_b'^2<=64Q^2 epsilon^2. Otherwise set ell=0 and update counters with A=0. As alpha_b<1, ceil(alpha_b z_b)<=z_b for integer nonnegative z_b; fallback preserves the inequality. Starting from zero, induction establishes R(C_T)<=epsilon for ALL T>=0, with no bound on cumulative raw interface charge. Combine with predecessor's base uniform bound for R(q_T-P^T q0); the old relative error division by mean density still applies. The new acceptance need not dominate raw TV acceptance pointwise: take min of bounds when both are retained. It does not control the base carry error by itself.

Strict separation on an actual legal trajectory: N=2, q0=(8,9), rho0=0, singleton blocks and discharge ell=(0,1) each step. f=(1,1), q'=q, rho'=0, so this is a reachable fixed point, with raw interface charge 2 each step. P has nontrivial eigenvalue 3/4, so actual error RMS=(1/2)(1-(3/4)^T)<=1/2 and E=B=0. Raw cumulative L_T=2T diverges; any finite cap must eventually reject this candidate. Our sole band L=U=1,c=1,alpha=25/32,A=1, Q=100000 gives z/Q <= (1+1/Q)/(1-25/32), and R(C_T) certified <=(4/7)(1+1/Q)<3/5. Thus the new admission accepts the same nonzero legal discharge forever at a fixed finite certified error budget 3/5, even with quantization. This is a concrete mathematical improvement in admissible history, not a large-grid accuracy/speed benchmark.

## 4. Exact author verification

Predeclared scope: N=2..32, ages 0..40, all kernel distances; all fixed binary 0/7 profiles N=2..10 over four steps; six deterministic sequence types for each N=2..32 over 64 steps (moving impulse, moving interval, seeded multilevel, seeded even levels, constant, changing blocks). These are arbitrary bounded discharge arrays for the linear C channel, not claimed all reachable. Verify exact coarea/reconstruction, RMS bound against direct integer kernel evolution, upward rounding error, fixed cap, and compare certificate strictly with unaged TV bound. Added explicit reachable N=2 trajectory for 1024 steps. General proofs do not depend on finite tests. The deterministic pseudo-random generator is not an independent validation dataset. Exact BigInt, author checks. Output:
```json
{
  "kernelCases": 1271,
  "kernelDistances": 32103,
  "profiles": 2230,
  "steps": 20080,
  "coarea": 20080,
  "certificate": 20080,
  "rounding": 63024,
  "cap": 63024,
  "strictBetter": 8218,
  "reachable": 1024
}
```
The strictBetter count is for certificate comparisons (not actual solver errors); 8218 of 20080 step cases strictly improve over the unaged bound, not a universal dominance statement.

```javascript

function verify(){
 const abs=x=>x<0n?-x:x, min=(a,b)=>a<b?a:b, sum=v=>v.reduce((a,b)=>a+b,0n);
 const D=v=>v.map((x,i)=>v[(i+v.length-1)%v.length]-x);
 const ceil=(a,b)=>(a+b-1n)/b;
 let kernelCases=0,kernelDistances=0,profiles=0,steps=0,coarea=0,certificate=0,rounding=0,cap=0,strictBetter=0;
 let state=20261202;const rnd=()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state};
 function runs(ell){let n=ell.length,R=[];for(let level=1;level<=7;level++){for(let i=0;i<n;i++)if(ell[i]>=level&&ell[(i+n-1)%n]<level){let h=1;while(h<n&&ell[(i+h)%n]>=level)h++;R.push([i,h]);}}return R;}
 for(let n=2;n<=32;n++){
  let k=Array.from({length:n},(_,i)=>i===0?1n:0n),r=Math.floor(n/2);
  for(let j=0;j<=40;j++){
   let a=Array.from({length:r+1},(_,h)=>sum(k.map((x,i)=>x*k[(i+n-h)%n])));
   for(let h=0;h<r;h++){if(a[h]<a[h+1])throw Error("autocorrelation monotonic");kernelDistances++;}
   let best=2n*(a[0]-a[r]);for(let h=0;h<n;h++){let dist=sum(k.map((x,i)=>(x-k[(i+n-h)%n])**2n));if(dist>best)throw Error("antipodal");kernelDistances++;}
   kernelCases++; k=k.map((x,i)=>7n*x+k[(i+n-1)%n]);
  }
 }
 function check(n,T,kind,mask){
  profiles++; const N=BigInt(n),Q=100000n,den=8n*N*N;
  let bands=[]; for(let L=1;L<=Math.floor(n/2);L*=2){let U=Math.min(2*L-1,Math.floor(n/2)),cnt=2*(U-L+1)-(n%2===0&&U===n/2?1:0);bands.push({L:BigInt(L),U:BigInt(U),cnt:BigInt(cnt),z:0n,exact:0n,exactDen:1n});}
  let v=Array(n).fill(0n),scale=1n,raw=0n;
  for(let t=0;t<T;t++){
   let ell=Array.from({length:n},(_,i)=>kind===0?((mask>>i)&1)*7:kind===1?(i===t%n?7:0):kind===2?((i+t)%n<Math.ceil(n/3)?7:0):kind===3?rnd()%8:kind===4?Math.floor((rnd()%8)/2)*2:kind===5?7:((Math.floor(i/3)+t)%8));
   const de=D(ell.map(BigInt)),R=runs(ell),recon=Array(n).fill(0n);
   for(let [i,h] of R){recon[i]-=1n;recon[(i+h)%n]+=1n;}
   let V=sum(de.map(abs));if(de.some((x,i)=>x!==recon[i])||V!==2n*BigInt(R.length))throw Error("coarea");coarea++;raw+=V;
   let old=v;v=old.map((x,i)=>7n*x+old[(i+n-1)%n]+8n*scale*de[i]);scale*=8n;
   for(let b of bands){
    let gap=7n*b.L*b.L,alpha=den-gap;
    let A=min(7n*N*N,sum(R.map(([i,h])=>min(2n*N,7n*b.U*BigInt(Math.min(h,n-h))))));
    b.z=ceil(alpha*b.z+Q*A*8n,den);
    b.exact=alpha*b.exact+8n*A*b.exactDen;b.exactDen*=den;
    if(b.z*b.exactDen<Q*b.exact||gap*(b.z*b.exactDen-Q*b.exact)>den*b.exactDen)throw Error("rounding");rounding++;
    if(gap*b.z>den*(7n*Q+1n)+gap)throw Error("cap");cap++;
   }
   let B=sum(bands.map(b=>b.cnt*b.z*b.z)),s=sum(v.map(x=>x*x));
   if(s*Q*Q>N*scale*scale*B)throw Error("RMS");certificate++;steps++;
   if(2n*N*B<raw*raw*Q*Q)strictBetter++;
  }
 }
 for(let n=2;n<=10;n++)for(let m=0;m<2**n;m++)check(n,4,0,m);
 for(let n=2;n<=32;n++)for(let k=1;k<=6;k++)check(n,64,k,0);
 // Reachable fixed point: q=(8,9), rho=0, singleton full discharge.
 let z=0n, q=[8n,9n],rho=[0n,0n], reachable=0;
 for(let t=0;t<1024;t++){
  let f=q.map((v,i)=>(v+rho[i])/8n),ell=q.map((v,i)=>(v+rho[i])%8n);
  q=q.map((v,i)=>v-f[i]+f[1-i]);rho=ell.map(()=>0n);
  z=ceil(25n*z+32n*100000n,32n);
  if(q[0]!==8n||q[1]!==9n||ell[0]!==0n||ell[1]!==1n||5n*z>24n*100000n)throw Error("reachable admission");reachable++;
 }
 return {kernelCases,kernelDistances,profiles,steps,coarea,certificate,rounding,cap,strictBetter,reachable};
}

```

## 5. Control and next

Reserve CAS 5b36d4cfa6aa0de57d762cc78e97f56f2dd8c844 and start CAS 3b6c13ae105ba7cd86fe1c1fc83a091f6a2a5566 fully verified against returned immutable bytes. Full global roster 75 candidates; minimum service score 2, 63 tied, none deferred. Prior same worker portable slot YIELDED; no own active budget record or prior unknown mutation indicated. Original owner query r4-aa3a4b22-owner-read returned BACKEND_IDENTITY_CHECK_UNAVAILABLE, operation_sent=false; no native owner or Task authority confirmed; no new native session, claim, protected execution, mutation or Activity association asserted. Scope strictly independent saved-source math. Global entry blobs read 00_BOOTSTRAP a51caacd85a59f4764d14eac868e5197cae2438f and OPERATING_MANUAL 108cd58e0458070b5f1a8171d2f66c8c3d0aa613; global P000 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc and ACTIVE worldview blob 739bec415eb8e0772cce0b015232ef6eddead908 read, Source foundation startup e187042f8b16f974c962609b9c69c457e6a84a02 read. No native BRC simulation; signed flux and positive BRC kept separate.

Next when mother reallocated: implement and benchmark optimized range accumulation and fixed-point admission against the frozen pilot after ZIP verification; compare bitpacked full carry and raw TV cap, all scans/memory/cost, held-out profiles, actual relative error and failures. Study reachable carry-history cancellations in B_T separately; no bound eliminating sqrt(log N) proved for actual dynamics. Formal independent review and Activity association pending.
