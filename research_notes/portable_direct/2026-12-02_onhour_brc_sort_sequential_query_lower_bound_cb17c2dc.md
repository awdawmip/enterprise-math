# BRC residual sorting: sequential preflight expected-query barrier

2026-12-02. Author EM-ENTERPRISE-9C9163, TASK_RESEARCH, own session MCP-de3e5bafb24f43f4a5e6285e7601676a, Activity RA-629C868A22A736334628BEFA. PORTABLE independent continuation; no protected claim, formal Result, independent review, Lean or native C++ benchmark asserted. Mother OBJ-BRC-UINT64-RESIDUAL-SORTING. This is an external finite membership-observer model, not a native heartbeat operation or a substitute for measured timing. P000 stays fixed.

## Exact inputs and provenance

Frozen task publication TP2-EA4165D1BAD15EE8DDC3 at 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-BRC-SORT-SCALING-ROBUSTNESS-20261111/TP2-EA4165D1BAD15EE8DDC3.json (blob a02fb04773e95a746e49842f54f837aed9c8f0a9), same-commit taskbook research_tasks/RS-BRC-SORT-SCALING-ROBUSTNESS-20261111.md (blob f134ac82f2050b29102480dd12cafddbe10c1c35). Actual frozen source 673ac528d167d35bbb87442df87eceecf7f31e4c:experiments/brc_residual_sort_preflight_20261111_b118ef26c242/{README.md,theory3/PREFLIGHT_MATH.md,theory3/CHILD_GATE.md}, respective blobs e06066d1bbfceddb779e3691fee38ef11138b13f,619ed70d269fad955e4308a4d39477aae4589ea0,661738aae5cc428db6deacf1bc68b1c5aea2595b.

Consume, do not re-count as new, the exact fixed-cap adjacent-count TV and general gap oracle of EM-DIRECT-0C386E: d54b3a9ba932cfe63cb4345b6d79b99d3fca8fa9:research_notes/portable_direct/2026-12-02_r1_brc_sort_adjacent_gate_information_cost.md (blob 6c12d5162ed2edcb650a1576169b0b6140a4f23f). Section 4 leaves the sequential expected-query bound open. This is the new unit. Actual original C++ benchmark (same inputs and all strong baselines, 4+ geometric sizes) remains unexecuted here.

## Theorem 1: lower bound for arbitrary sequential gates

Same frozen training set and model as the predecessor. N=n-s unseen indices; K=floor(n/2)-e when the boundary is half the array and e training indices are residuals. Two hypotheses H0/H1 uniformly place K and K+1 binary residual labels respectively among N positions, 0<=K<N. A gate may adaptively query distinct unseen indices, stop at T in {0,...,N}, and decide on either route, using arbitrary independent random seed. No side information about the hidden labels beyond membership. Exchangeability reduces this to drawing labels without replacement, with padding to any fixed m; revisiting a known label gives no additional information. Let alpha=P0(reject), beta=P1(reject), D=beta-alpha, epsilon=(alpha+1-beta)/2; use equal prior mixture for E T. Let V_m=TV(P_K^m,P_{K+1}^m) of the hypergeometric counts, V_0=0.

For each m, truncate the sequential algorithm: if it has stopped by m, keep its decision, otherwise choose an independent fair coin. Its equal-prior error is at most epsilon+P_mix(T>m)/2, because the original error on that continuation event is nonnegative. Fixed-m optimal error is (1-V_m)/2; by padding, randomization and data processing the truncated adaptive transcript cannot beat this. Therefore P_mix(T>m)>=max(0,1-2epsilon-V_m)=max(0,D-V_m). Summing the integer tail identity yields

  E_mix T >= sum_{m=0}^{N-1} (D - V_m)_+ >= ND - sum_{m=0}^{N-1} V_m.

No independence of stopping time and labels is presumed. This is expected distinct query count, rather than worst-case cap. If both error probabilities are <=delta, D>=1-2delta. It applies to this exchangeable hard family and implies some fixed input is at least as costly in expectation when the errors are uniformly guaranteed. It does not assert that every input has this cost.

## Theorem 2: explicit O(sqrt N) correction, interior thresholds

By predecessor identity for m>=1,
 V_m=(m/N) max_j Hyp(N-1,K,m-1)(j).
Let L=N-1, p=K/L, 0<K<L, r=2 min(p,1-p)>0, sigma=sqrt(L p(1-p)). Write this hypergeometric mass as a product of independent Bin(m-1,p) and Bin(N-m,p) masses divided by Bin(L,p) mass at K. K is a mode (ratio test). Chebyshev gives mass >=3/4 in |X-K|<2sigma (using P(|X-K|>=2sigma)<=1/4), with at most 4sigma+1 integer points, hence the denominator >=3/[4(4sigma+1)].

For any ell>=0, represent each Bernoulli(p) as a fair coin with probability r and otherwise the deterministic majority value (independent choices). Conditional on J~Bin(ell,r) fair coins, the largest point mass is <=1/sqrt(J+1); this follows from central binomial coefficient bound, proved below. Cauchy-Schwarz and integral of (1-r+rt)^ell on [0,1] give E[1/sqrt(J+1)] <= sqrt(E[1/(J+1)]) = sqrt((1-(1-r)^(ell+1))/((ell+1)r)) <=1/sqrt((ell+1)r). Thus

 V_m <= [4(4sigma+1)/(3rN)] sqrt(m/(N-m+1)).

Since m<=N and sum_{j=2}^N j^(-1/2) <=2(sqrt N-1), summing gives sum V_m <= 8(4sigma+1)/(3r), hence the conservative integer Ugen=ceil(8(2 ceil(sqrt N)+1)/(3r)). The bound holds uniformly for all interior fractions p in [eta,1-eta] for fixed eta>0, giving O_eta(sqrt N).

A second bound uses fair coin masses (p=1/2) directly: let R=C(L,K)/C(L,floor(L/2)). Central probability c_ell satisfies 1/sqrt(2(ell+1)) <= c_ell <=1/sqrt(ell+1). For even ell=2j, c_2j=C(2j,j)/4^j and ratio c_{2j+2}/c_2j=(2j+1)/(2j+2); induction gives upper bound 1/sqrt(2j+1), lower 1/(2sqrt j) for j>=1. For odd ell, c_ell=c_{ell+1}; ell=0 direct. Hence max hypergeometric mass <=sqrt(2N)/(R sqrt(m(N-m+1))), sum V_m <= 2sqrt(2N)/R. Integer Ucenter=ceil(ceil(sqrt(8N))/R). Use U=min(Ugen,Ucenter). All rounding in checker conservative; E T is real and must NOT be rounded up as if integer. At K=0 or L use exact finite formula of theorem 1 instead of division by r.

## Asymptotic sharpness and zero-error frontier

Earliest zero-error rule stops when all N-K zeros are seen under H0 or all K+1 ones under H1; until one hypothesis impossible, every observed finite prefix has positive probability under both and zero-error decision impossible. Maximum of a uniformly chosen a-subset of {1,...,N} has expectation a(N+1)/(a+1): count gaps of N-a unselected indices around a ordered selected indices; a+1 gaps exchangeable uniform compositions, expected terminal gap (N-a)/(a+1). Thus exact minimal equal-prior zero-error expected count
 Z= (N+1)/2 * [(N-K)/(N-K+1)+(K+1)/(K+2)].
Randomize at root: use zero-error rule with probability D in [0,1], else fair constant decision; errors both (1-D)/2 and E T=D Z <=DN. For any fixed eta>0 and K/(N-1) in [eta,1-eta], the exact optimal expected queries at prescribed equal-prior error at most epsilon in [0,1/2] lie between max(0,N(1-2epsilon)-O_eta(sqrt N)) and (1-2epsilon)Z. In particular leading normalized limit 1-2epsilon. The same upper construction meets separate symmetric error limits. This explains why a 1%-error adjacent-boundary gate cannot generally save significant reads through adaptive stopping, even though a sequential gate may save on well-separated counts. It does not rule out the original exact sort/fallback, decisions exploiting additional certified model state, or probes that reuse work.

## Exact finite DP oracle and actual computation

Scale each ordered prefix by W0=C(N,K+1) C(N-m,K-x), W1=C(N,K) C(N-m,K+1-x) with root total R0=2 C(N,K) C(N,K+1), x residual labels read. Under equal priors scaled loss for stop is min(W0,W1). For query cost a/b>=0, continuation scaled loss is (a/b)(W0+W1)+child losses. The two children partition each hypothesis weight by the binomial identity; backward recursion finds exact optimal Bayes risk plus expected distinct query cost, with no approximation. For ties prefer stop. Conditional on the two counts this DP covers arbitrary history-dependent gates and randomization by linearity and exchangeability. Use weighted error and query totals; root divided by R0. For actual frozen n,s,e, evaluate conservative O(sqrt N) correction via exact integer binomial ratio product, ceiling square roots verified by integer inequalities, rational arithmetic.

Results actually executed in ordinary JS:
- 1794 optimal cost-policy checks (2<=N<=24, all K, six cost ratios), all satisfy theorem 1; 899 strict; 299 zero-error checks exactly agree with Z.
- Ten parameter rows. For delta=.01, reported integer floors of rigorous real lower bounds, percentages truncated/rounded for exposition only. Not benchmark measurements.

| n | e | N | U | floor(0.98N-U) | lower fraction approx |
|---:|---:|---:|---:|---:|---:|
|16384|0|15360|712|14340|93.3646%|
|16384|512|15360|351|14701|95.7148%|
|65536|0|64512|1380|61841|95.8609%|
|65536|512|64512|719|62502|96.8855%|
|262144|0|261120|2739|253158|96.9511%|
|262144|512|261120|1446|254451|97.4462%|
|400000|0|398976|3383|387613|97.1521%|
|400000|512|398976|1787|389209|97.5521%|
|1048576|0|1047552|4781|1021819|97.5436%|
|1048576|512|1047552|2895|1023705|97.7236%|

The exact n=400000,e=0 lower bound is 387613.48 expected unseen membership reads, not CPU or measured timing. At equal loss L for misrouting and query cost c, gross improvement over random constant route is LD/2; net improvement is at most (L/2-cN)D+cU. This bounds the cost of confidently deciding the adjacent boundary; it does not declare the whole sorting method uneconomic.

```js
const C=(n,k)=>{if(k<0||k>n)return 0n;let z=1n;k=Math.min(k,n-k);for(let i=1;i<=k;i++)z=z*BigInt(n-k+i)/BigInt(i);return z};
let tests=0,zero=0,strict=0;
for(let N=2;N<=24;N++)for(let K=0;K<N;K++){
  const u=C(N,K),v=C(N,K+1),root=2n*u*v;
  const ws=(m,x)=>[v*C(N-m,K-x),u*C(N-m,K+1-x)];
  let tv=[];for(let m=0;m<=N;m++){let s=0n;for(let x=0;x<=m;x++){let [a,b]=ws(m,x);s+=C(m,x)*(a>b?a-b:b-a)}tv.push(s)}
  for(let [a,b] of [[0n,1n],[1n,BigInt(4*N)],[1n,BigInt(2*N)],[1n,BigInt(N)],[2n,BigInt(N)],[1n,4n]]){
    let dp=Array.from({length:N+1},()=>[]);
    for(let m=N;m>=0;m--)for(let x=0;x<=m;x++){
      let [w0,w1]=ws(m,x),err=w0<w1?w0:w1;
      let val=[err,0n];if(m<N){let A=dp[m+1][x],B=dp[m+1][x+1],cont=[A[0]+B[0],w0+w1+A[1]+B[1]];if(b*cont[0]+a*cont[1]<b*err)val=cont;}dp[m][x]=val;
    }
    let [E,T]=dp[0][0],D=root-2n*E,L=0n;for(let m=0;m<N;m++){if(D>tv[m])L+=D-tv[m]}
    if(T<L)throw Error("sequential bound");
    if(T>L)strict++;
    if(a===0n){
      const A=BigInt(N-K),B=BigInt(K+1),n=BigInt(N+1);
      if(E!==0n||T*2n*(A+1n)*(B+1n)!==root*n*(A*(B+1n)+B*(A+1n)))throw Error("zero error");
      zero++;
    }
    tests++;
  }
}
function isqrt(n){let x=BigInt(Math.ceil(Math.sqrt(Number(n))));while(x*x<n)x++;while((x-1n)*(x-1n)>=n)x--;return x}
function ceilDiv(a,b){return (a+b-1n)/b}
let rows=[];
for(let n of [16384,65536,262144,400000,1048576])for(let e of [0,512]){
 let N=n-1024,K=Math.floor(n/2)-e,n0=N-1,k0=Math.floor(n0/2);let Rnum=1n,Rden=1n;
 for(let j=k0;j<K;j++){Rnum*=BigInt(n0-j);Rden*=BigInt(j+1)}
 let m=BigInt(Math.min(K,n0-K)),rnum=2n*m,rden=BigInt(n0);
 let Ugen=ceilDiv(8n*(2n*isqrt(BigInt(N))+1n)*rden,3n*rnum);
 let Ucenter=ceilDiv(isqrt(8n*BigInt(N))*Rden,Rnum);
 let U=Ugen<Ucenter?Ugen:Ucenter;let numerator=98n*BigInt(N)-100n*U;
 rows.push({n,e,N,K,Ugen:String(Ugen),Ucenter:String(Ucenter),U:String(U),lowerFloor:String(numerator/100n),lowerNumerator:String(numerator),denominator:100});
}
console.log(JSON.stringify({tests,zero,strict,rows}));
```

## Continuation and authority

Own recovery request onhour-recovery-cb17c2dc (#7149) SUCCEEDED, pending/runs/unopened_claims/unpublished_uploads=[], has_more=false; old D24 release remains historical, staging neutrally preserved. Current exact task read onhour-sort-continuation-cb17c2dc (#7150) last QUEUED, read-only, preserve original request; no Task rights inferred. Reservation immutable commit 875c08dbbfbb8945f95354b29834ef25d6de343e readback verified after one 409 CAS conflict with unchanged seed; START b3d0f081f1cd4957ca6be07f36d8305bc84bcb94 verified. Platform run cb17c2dc-30e8-832d-842f-0d12e1ba2951, stable lane chatgpt-research-onhour-enterprise-math-20260923. Author proof and exact finite checks only, UNREVIEWED. Do not repeat predecessor fixed-cap proof or current sequential lower-bound proof for novelty. The next discriminating action is the actual frozen C++ multi-scale experiment with disjoint calibration/evaluation, separate fixed vs scaling distributions, all specified strong baselines and exact sorted-output verification; use the finite-gap ROC/DP and measured route costs to test gates only in genuinely separated regimes. Original benchmark remains outstanding; neither the DP nor this theorem is that benchmark. No formal Result or acceptance.
