# BRC uint64 residual sorting: exact adjacent-threshold information barrier and cost of preflight

2026-12-02 (Asia/Shanghai). Author EM-DIRECT-0C386E, RA-B82240E8488EF5A1DA5186C4, TASK_RESEARCH / independent PORTABLE. Mother OBJ-BRC-UINT64-RESIDUAL-SORTING. Author proof, NOT_REVIEWED. No native Task claim, Result or benchmark is asserted. P000 fixed; this is an external finite combinatorial observation model, not a native heartbeat calculation.

Frozen input: 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-BRC-SORT-SCALING-ROBUSTNESS-20261111/TP2-EA4165D1BAD15EE8DDC3.json (blob a02fb04773e95a746e49842f54f837aed9c8f0a9), taskbook at same commit research_tasks/RS-BRC-SORT-SCALING-ROBUSTNESS-20261111.md (blob f134ac82f2050b29102480dd12cafddbe10c1c35). Read frozen 673ac528d167d35bbb87442df87eceecf7f31e4c:experiments/brc_residual_sort_preflight_20261111_b118ef26c242/{README.md,REPRODUCE.md,theory3/PREFLIGHT_MATH.md,theory3/CHILD_GATE.md}. Existing preflight analysis already gives adjacent coupling m/N, hypergeometric tails for particular gates, and expected membership-check savings. Do not count those as new. This note strengthens m/N to the exact optimal distinguishability, generalizes to a finite gap and derives a decision-cost barrier. The separate multi-scale performance benchmark is not executed.

## 1. Exact adjacent-count total variation (TV)

After training, freeze the model; n array positions, s known training positions including e residuals, N=n-s, and K=F-e unknown residual labels. For two hypotheses H0 and H1, take an exchangeable uniform random placement of respectively K and K+1 residual labels among the N non-training positions, same known training data, 0<=K<N. Membership-only observations without replacement, at most m distinct queries, 1<=m<=N, randomized/adaptive choice allowed. Realize a binary hard family by holding all visible metadata and training values fixed and choosing the same accepted and rejected uint64 value at each respective label (when the frozen model admits both), with no other information about hidden positions. Results do not apply to arbitrary side-information or scans exceeding the query budget.

Let P_K be Hypergeom(N,K,m), and H=Hypergeom(N-1,K,m-1) with mass h_j (zero outside support). Couple uniform K labels on the other N-1 positions, make one uniformly random distinguished position 0 under H0 and 1 under H1, and sample a uniform subset of m. Both marginal populations are uniform. If distinguished position is absent, counts coincide. Otherwise the first count has law H and the second H+1. Thus
  P_{K+1}(x)-P_K(x)=(m/N)(h_{x-1}-h_x).
The hypergeometric pmf is unimodal by the ratio h_{j+1}/h_j=(K-j)(m-1-j)/((j+1)(N-1-K-(m-1)+j+1)) on the positive support. Hence sum of absolute adjacent differences is 2 max_j h_j, also for a plateau or point mass. Consequently
  TV(P_K,P_{K+1}) = (m/N) max_j h_j.
At m=0 TV=0. At m=N, H is a point mass and TV=1.

Any adaptive randomized membership-only query algorithm capped at m is a randomized function of the first m labels of a uniformly shuffled list: condition on its seed and pad a stopped run with fresh unused labels; exchangeability makes the label sequence law independent of which distinct index is chosen. Given its count, the ordered sequence is uniform on binary sequences with that count under both hypotheses, so its TV equals count TV. Data processing bounds the transcript/decision TV by the formula. A fixed-size uniform subset followed by threshold X>=c attains the difference; the positive portion of h_{x-1}-h_x lies after a mode. Thus this is the exact optimum of beta-alpha (detection minus false rejection) for the exchangeable hard family, not necessarily the best power at any imposed alpha. For a general deterministic array guarantee, an average-case lower bound under this family implies at least one hard input; it does not say that every fixed array has this difficulty.

Equal prior minimum average classification error is (1-TV)/2 (choose the more likely hypothesis per count). Every gate with false rejection <=alpha on all H0 arrays has average power <=alpha+TV on H1 arrays, hence some H1 array has power no larger. Correct complete sorting is maintained by the exact scan and fallback; the lower bound concerns route classification, not ability to sort.

Near full scan: for m=N-1, H has only the two possible missing-label counts, so TV=max(K,N-1-K)/N. TV is nondecreasing in m by padding/truncation data processing. Thus any deterministic query cap m<=N-1 implies average error >=(1-max(K,N-1-K)/N)/2; at a balanced threshold this approaches 1/4. For guarantees of both false rejection and missed detection below that bound even against adjacent counts, worst-case cap must allow reading all N positions. This is a cap statement, not an expected-query lower bound for unconstrained sequential tests.

## 2. Exact gap formula and risk of a gate

For H1 count K+h, 1<=h<=N-K, telescoping the adjacent upper-tail differences gives for any integer c:
  Pr_{K+h}(X>=c)-Pr_K(X>=c)
  = (m/N) sum_{j=0}^{h-1} Pr(Hypergeom(N-1,K+j,m-1)=c-1).
The likelihood ratio of adjacent hypergeometric laws on common positive support is
  P_{K+1}(x)/P_K(x) = (K+1)/(K+1-x) * (N-K-m+x)/(N-K).
It is nondecreasing in x. General K+h ratio is product on common support, and endpoint supports move to the right; zeros give only the same single crossing. Therefore TV for gap h is exactly the maximum of the displayed tail difference over c (including trivial tails). This yields a reproducible finite-gap oracle for any new preflight threshold; no numerical approximation is needed. With known e, K=floor(n/2)-e gives the actual admissibility boundary, rather than identifying training count with covered training count.

Let a=pi0 L0 and b=pi1 L1 be prior-weighted, nonnegative misrouting losses for rejecting a good model and attempting a bad model respectively, assumed fixed per hypothesis for this abstract decision problem. Without observations best constant risk is min(a,b); with any gate its risk is a alpha+b(1-beta). If a>=b, improvement is b(beta-alpha)-(a-b)alpha <= b TV. If a<=b, improvement is a(beta-alpha)-(b-a)(1-beta) <= a TV. Hence any gate's expected gross improvement over best constant route is <=min(a,b) TV. In a fixed-m probe with additional cost cm, c>0, the necessary condition for strictly positive net improvement is
  cm < min(a,b)*(m/N)*max_j h_j
for adjacent counts. In particular, if min(a,b)<=cN no fixed-size adjacent probe can pay even under the weaker coupling bound. This is a loss-model result, not a timing model for the C++ implementation: real route losses vary with layout, memory, cache, and input, and probes may also supply reusable state. It does not rule out gates designed for large separated gaps, one-sided early rejection, or exact scans. It does give a precise reason not to stack more samples just to resolve the exact half-residual threshold.

A robust approach is to reserve preflight for distributions where validated cost differences and margins make the gap oracle favorable; otherwise use the best calibrated baseline, with complete scan/fallback preserving all multiplicities. Keep learning and validation samples separate. For a deterministic preflight index set, an adversary can place the distinguishing residual in the unqueried set; this is a separate exact worst-case obstruction.

## 3. Author-side exact finite checks

JS BigInt arithmetic executed in code mode. Adjacent identity checked at all 2870 triples 1<=N<=20,0<=K<N,1<=m<=N against direct positive mass differences. General gap tail identity at every threshold and equality of maximum tail with TV checked at 3366 parameter tuples 2<=N<=12,0<=K<N,1<=h<=N-K,1<=m<=N. Zero mismatches. For n below, s=1024,e=0,K=floor(n/2). TV entries truncated downward to 12 decimal places; equal prior error entries similarly. These are exact combinations, not fitted or empirical probabilities.

| n | m | TV | minimum equal-prior error |
|---:|---:|---:|---:|
| 16384 | 64 | 0.000417236014 | 0.499791381992 |
| 16384 | 1024 | 0.001724401672 | 0.499137799163 |
| 65536 | 64 | 0.000099392184 | 0.499950303907 |
| 65536 | 1024 | 0.000398994083 | 0.499800502958 |
| 262144 | 64 | 0.000024436524 | 0.499987781737 |
| 262144 | 1024 | 0.000097950586 | 0.499951024706 |
| 400000 | 64 | 0.000015975197 | 0.499992012401 |
| 400000 | 1024 | 0.000064088371 | 0.499967955814 |
| 1048576 | 64 | 0.000006075510 | 0.499996962244 |
| 1048576 | 1024 | 0.000024391182 | 0.499987804408 |

For n=400000 and m=1024, alpha=1% implies power <= 1.0064088372% (round upward). For equal priors and hypothetical equal misroute losses N membership checks each, gross expected gain <= (N/2)*TV, about 12.79 checks for 1024 probes, not including any other cost. At m=N-1 in the same population the best average error is (1-200000/398976)/2, about 24.94%. Prior-specific constants and calibrated real loss data are necessary for stronger performance claims.

Checker (paste into ordinary JS engine, no IO required). Mode search includes both possible adjacent modes; floor(m*(K+1)/(N+1)) is a mode by the ratio above.
```js
function C(n,k){if(k<0||k>n)return 0n;k=Math.min(k,n-k);let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-k+i)/BigInt(i);return v}
function mass(N,K,m,x){return C(K,x)*C(N-K,m-x)}
function tv(N,K,m){if(!m)return [0n,1n,0];const n=N-1,k=K,b=m-1;let mode=Math.floor((b+1)*(k+1)/(n+2));let best=0n,at=mode;for(let x=Math.max(0,mode-2);x<=Math.min(b,mode+2);x++){const z=mass(n,k,b,x);if(z>best){best=z;at=x}}return [BigInt(m)*best,BigInt(N)*C(n,b),at]}
function decimal(a,b,places=12){const s=(a*10n**BigInt(places)/b).toString().padStart(places+1,"0");return s.slice(0,-places)+"."+s.slice(-places)}
let adj=0,gap=0;
for(let N=1;N<=20;N++)for(let K=0;K<N;K++)for(let m=1;m<=N;m++){let l=0n;for(let x=0;x<=m;x++){let z=mass(N,K+1,m,x)-mass(N,K,m,x);if(z>0n)l+=z}let [a,b]=tv(N,K,m);if(l*b!==a*C(N,m))throw Error("adj mismatch");adj++}
for(let N=2;N<=12;N++)for(let K=0;K<N;K++)for(let h=1;h<=N-K;h++)for(let m=1;m<=N;m++){let l=0n,tail=0n,best=0n;for(let x=m;x>=0;x--){let z=mass(N,K+h,m,x)-mass(N,K,m,x);if(z>0n)l+=z;tail+=z;if(tail>best)best=tail;let sum=0n;for(let j=0;j<h;j++)sum+=mass(N-1,K+j,m-1,x-1);if(tail*BigInt(N)*C(N-1,m-1)!==BigInt(m)*sum*C(N,m))throw Error("tail mismatch")}if(l!==best)throw Error("single crossing");gap++}
let results=[];for(let n of [16384,65536,262144,400000,1048576])for(let m of [64,1024]){let N=n-1024,K=Math.floor(n/2);let [a,b,mode]=tv(N,K,m);results.push({n,N,K,m,mode,tv:decimal(a,b),minEqualPriorError:decimal(b-a,2n*b),alphaOnePercentMaxPower:decimal(b+100n*a,100n*b)})}
console.log({adj,gap,results});
```

## 4. Frontier / unfinished

Author proof of the stated external binary-observer theorem, not an implementation benchmark or proof of superiority for any sorting algorithm. Existing fifth-to-seventh rounds already establish output correctness for their measured cases and particular gates; no remeasurement claimed here. Preserve full multiset including residuals. Next when allocated: use exact finite-gap TV/ROC and separately measured route losses for four geometric sizes, fixed-distribution vs scaling-distribution, calibrate a root gate on disjoint inputs and verify every output against full sorting. A potentially useful separate question is a lower bound on expected queries (not just worst-case cap) for a sequential gate with specified costs. Mother remains OPEN; no independent review.

Own recovery receipt r1-5ed721c6-own-recovery: runs=[], uploads=[], original previous continuation SUCCEEDED; no pending own mutation. Active owner query r1-5ed721c6-active-owner SUCCEEDED: as-of 2026-12-01T16:05:23.652175Z, total 552, 0 LEASED, not current write authority. Exact task continuation r1-5ed721c6-sort-continuation was RUNNING at last check before composing; independent portable proof uses frozen taskbook and published theory, not a native continuation claim.
