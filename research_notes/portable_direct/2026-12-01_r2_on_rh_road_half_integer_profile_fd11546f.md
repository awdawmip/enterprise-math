# Anchored composite-road energy: half-integer cosine profile, unconditional L1 realization and certified frequency tails

Date: 2026-12-01. Mother: OBJ-RH-COMPOSITE-ROAD-UNIFORM-ENERGY.
Author: ChatGPT informed portable research, worker 6aca191dbd7c8191a2ba3714fcc5be7d, actual platform run fd11546f-8e14-832d-bfdc-612b46d97556. No native researcher SID, CLAIM, Result or independent review asserted. Source permission: docs/PORTABLE_RESEARCH_PROTOCOL.md (independent informed derivation). Scope: external analytic number theory, not a native Heartbeat/BRC computation.
Budget reserve 72e8906b458b15706a3f8c92a2ec7a664d5f11e9; start 07b15d6576bd06bcf8c5dc06ecbb316239b96349, 2026-12-01T15:07:52.817Z. Native exact task read r2-fd11546f-road-owner-read succeeded: RS-RH-COMPOSITE-ROAD-ANCHORED-COHERENCE / TP2-18F1587AE8A5F365AE29 READY / NEEDS_DISPATCH, no active claim or researcher in that projection. Portable contribution does not change that Task.
Prior lane read-only receipts r2-7247c878-inventory-read and r2-7247c878-t6-owner-read both SUCCEEDED, prior slot YIELDED. No prior write replay.
Current applicable Source and P000 V4/V5 read, ACTIVE worldview, joint relation observer preservation. Frozen science below not rebased.

## 1. Fixed sources and actual gap

- S5: 9d7c4c6eafc5479a6795a128fc0288fc893bed3c:research_notes/COMPOSITE_ROAD_RH_PURE_POSITIVE_ENERGY_20260906.md (blob 962505f62c8b4a3367dc9a5dbc87865a094bd1f0).
- S6: same commit:research_notes/COMPOSITE_ROAD_RH_DISCRETE_L2_NONCOMMUTATION_20260906.md (blob 2c682f0d2f5c7a1bc161ce6bd33f59fa825efc17).
- S7: bf181bfa6c4f1fdbe4ddf6352385c5f4b819cc53:research_notes/COMPOSITE_ROAD_RH_RAMANUJAN_PHASE_COHERENCE_20260906.md (blob 837b730839bca08bf0138db2e8ad7df226abb6fd).
- Frozen handoff index, current read blob c0bbdd3595d4ee9433f4a9e074238019eb340424: artifacts/composite_road_rh/handoff_20260909/source_index.json.
- Exact taskbook: research_tasks/RS-RH-COMPOSITE-ROAD-ANCHORED-COHERENCE_20260909.md, blob b574649f66b9c3b6cb86da2772cb92cc056614f5. Its native read still points to the 2026-09-09 handoff. No later mathematical frontier was established by that receipt.
- Observer constraint definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json blob 3923890d77a02d84b772f789e6912dd14f220d14. Retain signed amplitudes, origin and centering; BRC positive-road structure and S7 relation-spectrum/future-port concept reused, with external analytic transform rather than native arithmetic.

For a>0 set R_a(n)=prod_{p|n}(1-p^{-a}), c=1/zeta(1+a), u(n)=R_a(n)-c. Write
B_N=sum_{n<=N}u(n)-1-c/2, N>=1; extend B_0=b=-1-c/2 only as a bookkeeping coefficient.
From S7, for squarefree q>=2, set alpha_q=c*mu(q)/prod_{p|q}(p^{1+a}-1). Set alpha_q=0 otherwise. Then u(n)=sum_{q>=2}alpha_q c_q(n) with c_q the Ramanujan sum. The Euler product gives |alpha_q|<=q^{-1-a} (the factors at p|q cancel, the remaining product is <=1).
Let C_q(N)=sum_{n=1}^N c_q(n). Then B_N=b+sum alpha_q C_q(N). In fact |C_q(N)|<=N*tau(q), by the divisor identity in section 5, so absolute convergence for fixed N follows from sum tau(q) q^{-1-a}=zeta(1+a)^2.
S5/S6 establish the RH-equivalent O(a) criterion for D(a)=sum_{N>=1}B_N^2/N^2. This round consumes that criterion at its stated scope; it does not reprove Burnol's converse or the completed/raw comparison.

## 2. Exact original complex kernel and its near-zero bound

For h_N(theta)=sum_{n=1}^N exp(i n theta), let F_M(x)=sum_{N=1}^M exp(i N x)/N^2. For theta,phi nonzero modulo 2pi,
K_M(theta,phi)=exp(i(theta-phi))/[(1-exp(i theta))(1-exp(-i phi))]
 * [F_M(0)-F_M(theta)-F_M(-phi)+F_M(theta-phi)].
This follows by expanding the two geometric sums before summing over N. At finite denominator cutoff, expand the complete centered quadratic form including b^2 sum 1/N^2 and 2 Re of b times each linear frequency channel; no diagonal-only quotient is taken. The M->infinity formula follows from absolute convergence of F_M and uses the same expression with F(x)=sum exp(i N x)/N^2.

Let A=1/|sin(theta/2)|, B=1/|sin(phi/2)|, relabel A<=B. The bound |h_N(theta)|<=min(N,A), and the analogous B bound, give
|K_M|, |K_infinity| <= A[4+log(B/A)].
Indeed the ranges N<=A, A<N<=B, N>B contribute at most A, A(1+log(B/A)), 2A respectively (rounding endpoints with floor B>=B/2). This is a uniform asymmetric near-zero bound. Away from zero the kernel is continuous even at collisions: the series has a constant/N^2 majorant on each compact separated set. This is not a summed bound on the entire rational-frequency population.

## 3. Exact real profile for the equivalent midpoint-weighted energy

Replace the weight 1/N^2 by 1/k_N^2, k_N=N+1/2. Define D*(a)=sum_{N>=1} B_N^2/k_N^2. Then (4/9)D<=D*<=D, including infinite values. This is a change of observer weight with explicit two-sided comparison, not an equality of the two weights.

For q>2 choose reduced residues 1<=r<q/2 with theta=2pi r/q. Each represents both conjugate frequencies. Give each selected angle multiplicity 1. For q=2 use angle pi with multiplicity 1/2. Write m_q=sum multiplicities=phi(q)/2; all finite sums below use these exact multiplicities. For any q>=2,
C_q(N)=sum_theta multiplicity*[sin(k_N theta)/sin(theta/2)-1].
This follows from the Dirichlet kernel 1+2 sum_{n=1}^N cos(n theta)=sin(k_N theta)/sin(theta/2). It handles the unpaired q=2 correctly.

On 0<t<=pi put
f(t)=(2/pi) log cot(t/4),
A_q(t)=sum_theta multiplicity*1_{t<=theta}/sin(theta/2),
P_q(t)=A_q(t)-m_q f(t).
The log singularity of f is integrable and square integrable. Its cosine coefficients are exactly
integral_0^pi f(t) cos(k_N t) dt = 1/k_N, N>=0.
Proof: f(pi)=0, f'(t)=-1/[pi sin(t/2)]. Integrate by parts; the endpoint t=0 term vanishes since t log t->0. The remaining integral is (pi k_N)^{-1} times the integral of sin(k_N t)/sin(t/2), equal to pi by the finite Dirichlet kernel.
Since integral_0^theta cos(k_N t)dt=sin(k_N theta)/k_N,
integral_0^pi P_q(t) cos(k_N t)dt = C_q(N)/k_N.
In particular the N=0 coefficient vanishes for every complete denominator block.

For finite Q>=2 define
g_Q(t)=b[f(t)-(4/pi)cos(t/2)]+sum_{2<=q<=Q}alpha_q P_q(t).
The factor 4/pi removes exactly the N=0 coefficient of b f (equal to 2b), because the squared norm of cos(t/2) is pi/2. All N>=1 coefficients retain B_{Q,N}/k_N, with B_{Q,N}=b+sum_{q<=Q}alpha_q C_q(N).

The functions cos(k_N t), N>=0, are a complete orthogonal system of squared norm pi/2 on [0,pi]. For example extend evenly on [-pi,pi] and anti-periodically under translation by 2pi; ordinary Fourier completeness on the 4pi interval gives the assertion. With Pi_M denoting projection onto N=1,...,M (excluding zero),
sum_{N=1}^M B_{Q,N}^2/k_N^2 = (pi/2)||Pi_M g_Q||_2^2,
sum_{N>=1} B_{Q,N}^2/k_N^2 = (pi/2)||g_Q||_2^2.
These are exact, preserve every finite signed cross term and the constant channel, and require no RH premise.

In particular the real paired centered kernel has an elementary Green component:
sum_{N>=0} sin(k_N theta)sin(k_N phi)/k_N^2=(pi/2)min(theta,phi), 0<=theta,phi<=pi.
This follows by Parseval on two interval indicators, not by taking limits at coincident frequencies. For P_theta=1_{t<=theta}/s_theta-f(t), s_theta=sin(theta/2), define I(theta)=integral_0^theta f.
Then
sum_{N>=1} [sin(k_N theta)/s_theta-1][sin(k_N phi)/s_phi-1]/k_N^2
=(pi/2)[min(theta,phi)/(s_theta s_phi)-I(theta)/s_theta-I(phi)/s_phi+pi].
Here integral f^2=pi from its cosine coefficients, since sum_{N>=0}1/k_N^2=pi^2/2. The missing N=0 term is zero for these centered channels. The min term has a cusp at theta=phi but is continuous away from zero; the other terms are essential centering corrections. As theta<=phi->0 the first term is 4/phi*(1+O(phi^2)), while I(theta)/s_theta=(4/pi)(log(4/theta)+1)+O(theta^2 log(1/theta)). The signed full sum, not the min term alone, is the observer.

## 4. New unconditional all-denominator L1 theorem and explicit local L2 tails

For all a>0 the profile series converges absolutely in L1(0,pi) and locally uniformly and in L2 on every [delta,pi], delta>0. The proof below pays for the entire denominator tail, not a finite-frequency fit.

For q>2 set
D_q(t)=sum_theta multiplicity*1_{t<=theta}-m_q(pi-t)/pi.
By inclusion-exclusion on reduced residues in the interval [qt/(2pi),q/2], each count of multiples of a divisor differs from its continuous length divided by that divisor by at most one. Thus |D_q(t)|<=tau(q), including rounding at endpoints. For q=2 the half-weight endpoint gives D_2(t)=t/(2pi), so the bound also holds. Apply summation by parts to w(t)=1/sin(t/2), a decreasing function:
P_q(t)=w(t)D_q(t)+integral_t^pi w'(u)D_q(u)du,
because f(t)=pi^{-1}integral_t^pi w(u)du. Consequently
|P_q(t)|<=2 tau(q) w(t)<=2pi tau(q)/t.
For t0=2pi/q and 0<t<t0 the discrete A_q is constant; hence
|P_q(t)|<=q tau(q)+m_q log(t0/t),
using |P_q(t0)|<=q tau(q), |f'(t)|<=1/t. The q=2 endpoint works with the same formula.
Since integral_0^1 log(1/s)ds=1 and integral_0^1 log^2(1/s)ds=2,
||P_q||_1 <= 2pi tau(q)[1+log(q/2)]+pi <= 3pi tau(q)(1+log q).
Similarly ||P_q||_2^2<=8pi q tau(q)^2 (split at t0, square with (x+y)^2<=2x^2+2y^2, use m_q<=q/2).
Therefore absolute L1 summability follows from sum q^{-1-a} tau(q)(1+log q)<infinity, for every a>0. Global absolute L2 summability follows for a>1/2; this only recovers the old absolute-control barrier, not the small-a goal.

Define the actual full profile, as an L1 function with explicit pointwise representative on (0,pi],
g_a(t)=b[f(t)-(4/pi)cos(t/2)]+sum_{q>=2}alpha_q P_q(t).
For Q>=2 put S_{a,Q}=sum_{q>Q}tau(q)q^{-1-a}. We have for every delta in (0,pi)
||g_a-g_Q||_{L2([delta,pi])} <= 2pi delta^{-1/2} S_{a,Q},
sup_{t in [delta,pi]}|g_a-g_Q| <= (2pi/delta) S_{a,Q},
||g_a-g_Q||_1 <= 3pi sum_{q>Q}tau(q)(1+log q) q^{-1-a}.
Explicit tail: with r=2^{-a}, L=1+log(2Q), h=log 2, the elementary divisor-count bound sum_{n<=x}tau(n)<=x(1+log x) and dyadic partition give
S_{a,Q}<=2 Q^{-a}[ L/(1-r)+h r/(1-r)^2].
For the log-weighted sum in the L1 tail use
2 Q^{-a}[L^2/(1-r)+2Lh r/(1-r)^2+h^2 r(1+r)/(1-r)^3].
This is an explicit enclosure on the entire omitted denominator tail in the stated norms. The constants are not uniform as a->0. There is no assumption that a composite or high denominator is redundant.

## 5. Exact limiting identity including divergence, and remaining problem

The L1 theorem allows passage to every individual coefficient since cos(k_N t) is bounded:
integral_0^pi g_a(t) cos(k_N t)dt=B_N/k_N for N>=1, and 0 for N=0.
If g_a belongs to L2, Parseval gives D*(a)=(pi/2)||g_a||_2^2. Conversely, if D*(a)<infinity, the square-summable coefficients define an L2 function by Riesz-Fischer. It has the same coefficients as g_a. The difference is L1 and all its half-integer cosine coefficients vanish; the even, 2pi-antiperiodic extension to the 4pi circle has every Fourier coefficient zero. Fourier uniqueness in L1 (e.g. Fejer convergence) forces equality almost everywhere. Thus the identity holds with extended value +infinity:
D*(a)=(pi/2)integral_0^pi |g_a(t)|^2 dt.
Equivalently, without assuming either finiteness or interchanging denominator/horizon limits,
D*(a)=sup_M lim_{Q->infinity}(pi/2)||Pi_M g_Q||_2^2.

Consuming S5/S6, RH iff integral |g_a|^2=O(a) as a->0. For each fixed a>0 the only possible L2 singularity is t=0. This does not show that the contribution away from zero is O(a) uniformly as a->0. The new explicit local tails permit certified finite-interval approximations and a precise remaining near-zero signed-discrepancy problem. Next: exploit the correlated Mobius coefficients in sum alpha_q P_q(t) at t~1/q; prove a scale-adapted small-a square-integral bound with paid near-zero residual. No claim of RH proof, new zero-free region, or global novelty.

## 6. Exact arithmetic cross-check and adversarial phase test

For squarefree q, c_q(n)=prod_{p|q}(p-1 if p|n else -1); independently C_q(N)=sum_{d|q} mu(q/d)d floor(N/d) from the divisor expression for c_q. The following JS was executed in code-mode, for external arithmetic (not native BRC). It checks all 38 squarefree q in [2,64] and 0<=N<=2q: 2428 exact comparisons, max difference zero. In particular C_2(N) over one period is (-1,0) and C_3 is (-1,-2,0). All checks use exact small integers or BigInt rational operations.
An adversarial finite test retains the nonzero constant b=-2 and uses sign choices for the two full q-blocks. The four systems have the same individual signed-amplitude squares. For M=12 the polarization E(++ )+E(-- )-E(+-)-E(-+) equals 8 sum_{N<=12} C_2(N) C_3(N)/k_N^2, positive. It is exactly 62615488/14402025. This proves phase loss on that finite paired observer, independent of the conditional RH interpretation. It is not a claim that all four sign assignments are the actual road coefficients. The exact symbolic Fourier proof above, not numerical integration, proves the profile identities.

~~~js
function primes(n){let p=[];for(let d=2;d*d<=n;d++){if(n%d===0){p.push(d);n/=d;if(n%d===0)return null;}}if(n>1)p.push(n);return p;}
function mu(n){const p=primes(n);return p===null?0:(p.length%2?-1:1);}
function floorSum(q,N){let s=0;for(let d=1;d<=q;d++)if(q%d===0)s+=mu(q/d)*d*Math.floor(N/d);return s;}
function term(p,n){return p.reduce((v,d)=>v*(n%d===0?d-1:-1),1);}
let checks=0,blocks=0,maxMismatch=0;
for(let q=2;q<=64;q++){const p=primes(q);if(p===null)continue;blocks++;let c=0;for(let N=0;N<=2*q;N++){if(N)c+=term(p,N);const z=floorSum(q,N);maxMismatch=Math.max(maxMismatch,Math.abs(c-z));checks++;}}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a;}
function add(x,y){let n=x[0]*y[1]+y[0]*x[1],d=x[1]*y[1],g=gcd(n,d);return [n/g,d/g];}
function energy(s,t,M){let v=[0n,1n];for(let N=1;N<=M;N++){let z=BigInt(-2+s*floorSum(2,N)+t*floorSum(3,N));v=add(v,[4n*z*z,BigInt(2*N+1)**2n]);}return v;}
const ens=[[1,1],[-1,-1],[1,-1],[-1,1]].map(([s,t])=>energy(s,t,12));
let pol=add(add(ens[0],ens[1]),add([-ens[2][0],ens[2][1]],[-ens[3][0],ens[3][1]]));
let cross=[0n,1n];for(let N=1;N<=12;N++)cross=add(cross,[32n*BigInt(floorSum(2,N)*floorSum(3,N)),BigInt(2*N+1)**2n]);
console.log({blocks,checks,maxMismatch,energies:ens.map(x=>x.map(String)),polarization:pol.map(String),expected:cross.map(String),equal:pol[0]===cross[0]&&pol[1]===cross[1]});
~~~
Actual run output:
blocks=38; checks=2428; maxMismatch=0.
energies in order (++),(--),(+-),(-+):
438023306113941656/34562797670025625;
3022970765348824/9687150904055625;
28118433885047224/9687150904055625;
594650902293198568/103688393010076875.
polarization=expected=62615488/14402025; equal=true.

Status: PARTIAL / theorem-level analytic reduction and explicit tails at fixed a>0, author-checked. No independent Review, native Activity association pending, no shared Task mutation. Further science remains OPEN.
