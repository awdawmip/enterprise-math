# Anchored road: absolute L1 compensated limit, Möbius sawtooth transform and endpoint-only RH criterion

Date: 2026-12-02. Independent informed portable author: ChatGPT, worker 6aca191dbd7c8191a2ba3714fcc5be7d, actual platform run 2919596c-c3d0-832f-9463-a4192ecbceb4. No native researcher SID or independent reviewer asserted. Mother OBJ-RH-METHOD-HARVEST-20261121. Status AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED. Classical Fourier auxiliary observer of the frozen full positive arithmetic road, not native X6 or native BRC arithmetic. No Task/CLAIM/Result mutation.

## 0. Frozen sources and scope

- Immediate predecessor (EM-DIRECT-780BBE, RA-0ABD84561C86E53067DB0322): 24e003bd3a62c26e52e3976d80c79fc5e5fad1cf:research_notes/portable_direct/2026-12-02_r6_rh_anchored_halfgrid_gram.md, sections 1,2,4,5. It proved the finite anchored odd-half-grid Gram, cell-average compression, and finite-horizon projection limit; uniform passage to the infinite compensated norm remained open. Preserve its contribution.
- Taskbook 1b1d7fea70b1e16dea96de13be770ced1c17185a:research_tasks/RS-RH-METHOD-TRANSFER-20261121.md blob 187b3cbef3f792de4028628b3b0d2a3c153c2171, publication TP2-677F61D1BCF81D4E4FE3 (source locator only, not acquired authorization).
- Frozen road 9fc068244e4f1117f1e75df5eb0285c6697d21d7:research_notes/COMPOSITE_ROAD_RH_RAMANUJAN_PHASE_COHERENCE_20260906.md blob 837b730839bca08bf0138db2e8ad7df226abb6fd, sections 1,4; same commit research_notes/COMPOSITE_ROAD_RH_PURE_POSITIVE_ENERGY_20260906.md blob 962505f62c8b4a3367dc9a5dbc87865a094bd1f0, sections 1,2. Use inherited RH-equivalent discrete anchored energy, not an asserted new independent proof of the entire criterion.
- Global normative entry both immutable blobs checked at db27a0a2a1bbc0ca3ba51aa1b840374918309cec; P000, ACTIVE worldview, current portable and mother-share controls read. No scientific pin changed. Original owner query r2-2919596c-owner-read SUCCEEDED: as-of 2026-12-02T11:10:53.241254Z, total 552, LEASED filter empty; observation not execution authority. No protected own run or pending native mutation; prior ledger run 8967bcdc-1538-8324-8fa3-46672f678cf8 YIELDED. RESERVE b0f04e23776f09163bd941844eb37995655b57cc rev424; START fb993caca9c8a0b9b3abda7be326ff6098297b21 rev425; immutable bytes verified.

## 1. Definitions and exact compensated all-grid reduction

Fix a>0; R_a(n)=prod_{p|n}(1-p^{-a}), c_a=1/zeta(1+a), beta_a(q)=mu(q)/prod_{p|q}(p^{1+a}-1), S_a(N)=sum_{n<=N}R_a(n), d=1+c_a/2, B_{a,N}=S_a(N)-1-c_a(N+1/2). Let e_N(t)=cos((2N+1)pi t), h(t)=csc(pi t), w(t)=(2/pi)log cot(pi t/2), t in (0,1/2). Then integral_t^{1/2} h=w(t)/2.

Define G_m(t) as the sum of h(r/m) over 1<=r<m/2, r/m>=t, plus half the endpoint h(1/2) if m even. G_1=0. Define the all-grid discrepancy
    J_m(t)=G_m(t)-m w(t)/2.
At grid discontinuities one may use midpoint values (equality statements below in Lp or a.e.); the half-weight at 1/2 remains mandatory.

For the reduced-residue grid define G_q^prim similarly, requiring gcd(r,q)=1 including the half-weighted endpoint. By exact Mobius inclusion-exclusion,
    J_q^prim=G_q^prim-phi(q)w/2=sum_{d|q}mu(d)J_{q/d}.
Indeed inclusion-exclusion also holds for the half-weighted endpoint, and sum mu(d)q/d=phi(q).

In the predecessor's cutoff F_{a,Q}=f_{a,Q}-C_{a,Q}w, the q block of f is c_a beta_a(q) G_q^prim and its contribution to C is c_a beta_a(q)phi(q)/2 for q>=2: the paired frequencies have A=2c_a beta_a(q), the endpoint q=2 has A=c_a beta_a(2). Thus the *compensated* block equals c_a beta_a(q)J_q^prim exactly, and
    F_{a,Q}=-d w+c_a sum_{2<=q<=Q}beta_a(q)J_q^prim.
No unproved convergence of the isolated anchor C_{a,Q} is used.

## 2. Absolute Banach-space convergence and regrouping

Monotone quadrature for h, using the grid from ceil(mt)/m to floor(m/2)/m and the half endpoint, yields |J_m(t)|<=3 h(t)<=3/(2t). To see the first bound: the difference of the full grid sum and integral between its first and last nodes is between the last and first node values; the initial omitted subcell has cost <=h(t), terminal subcell plus half correction cost <=h(t); if no node, the interval is shorter than one cell. For m>=2 and 0<t<1/m there is no interior node before 1/m, so |J_m(t)| <=(3/2)m+(m/2)log(1/(mt)) by integrating h<=1/(2t). For m=1, J_1=-w/2 and the same integrated bound follows directly. These estimates prove
    ||J_m||_1 <= C log(2m),
    ||J_m||_p <= C_p m^{1-1/p} for p>1,
by splitting at 1/m and integrating (1+log(1/(mt)))^p on the first interval and t^{-p} on the second.

Frozen Euler coefficients satisfy c_a |beta_a(q)|<=q^{-1-a} on squarefree q (cancel factors at p|q in c_a's Euler product). Consequently the compensated q series is absolutely convergent in L1 for every a>0, since sum tau(q)log(2q)/q^{1+a}<infinity; in Lp, p>1, whenever a>1-1/p, since sum tau(q)/q^{1+a-(1-1/p)}<infinity. The cutoff L1 error is explicitly bounded by
    C sum_{q>Q} tau(q)log(2q)/q^{1+a}
    <= C Q^{-a/2} sum_{q>=1} tau(q)log(2q)/q^{1+a/2}.
Absolute convergence also holds uniformly on every compact subinterval away from zero using the pointwise quadrature bound, except for the harmless choice of jump value.

Fubini in L1 now justifies exact regrouping by m=q/d. Including q=1 temporarily, the coefficient of J_m is, for squarefree m,
    c_a sum_{m|q} beta_a(q)mu(q/m)
    = c_a beta_a(m) prod_{p not|m}(1+1/(p^{1+a}-1))
    = mu(m)/m^{1+a},
and zero otherwise. The removed q=1 term is c_a J_1=-c_a w/2. Since d=1+c_a/2 this gives the canonical L1 function
    F_a(t) = lim_Q F_{a,Q}(t) in L1
           = -w(t)+sum_{m>=1} mu(m)J_m(t)/m^{1+a}.
This is a signed regrouping with all original squarefree denominator labels represented, not diagonal averaging. It is unconditional for a>0, including the small-thickness range. L2 cutoff convergence is proved for a>1/2 only by these absolute estimates; for a<=1/2 do not infer it from L1.

## 3. Exact sawtooth and compensated norm identity

Write psi(x)={x}-1/2 off integers, psi(integer)=0. On an interior interval d psi(mx)=m dx - sum_r delta_{r/m}. At 1/2 the midpoint value psi(m/2)=0 for even and odd m, precisely incorporating the half atom at the upper endpoint. For t not a grid point, integration by parts of the signed grid discrepancy gives
    J_m(t)=h(t)psi(mt)+int_t^{1/2} h'(x)psi(mx)dx.
The sign follows by integrating -h d psi; the upper endpoint term vanishes. It also follows by elementary summation by parts over grid subintervals. Define
    U_a(t)=sum_{m>=1} mu(m)psi(mt)/m^{1+a}.
The series is absolutely uniformly convergent for a>0, since |psi|<=1/2. Interchange with the integral on [t,1/2], t>0, is justified by bounded h' there. Then
    F_a=-w+ h U_a+ int_t^{1/2} h'(x)U_a(x)dx  (a.e.).
In L2(0,1), the Fourier sine series of psi is -sum_{k>=1}sin(2pi k t)/(pi k). By absolute convergence in m of the weighted L2 norms, its composed series has exact Fourier coefficients:
    U_a(t)= -(1/pi) sum_{n>=1} R_a(n) sin(2pi n t)/n, in L2.
For each n the divisor convolution is sum_{m|n}mu(m)/m^a=R_a(n). This sine coefficient identity does not require Davenport's uniform convergence theorem at a=0 or RH.

The half-grid coefficients can alternatively be verified directly. The complete nonzero m-grid cosine sum is m*1_{m|n}-1; pairing frequencies and using the finite sine-sum identity gives
    int J_m e_N = [m floor(N/m)-(N+1/2)]/[pi(2N+1)].
This holds also for m=1 (J_1=-w/2). Therefore absolute L1 convergence proves
    int F_a e_N = [sum_{m<=N}mu(m)m^{-a}floor(N/m)-1-c_a(N+1/2)]/[pi(2N+1)]
                = B_{a,N}/[pi(2N+1)].
N=0 is included, B_{a,0}=-d. Put V_a=F_a+(4d/pi)e_0, deleting exactly the zero-horizon coefficient. The mixed cosine basis has squared norms 1/4 and is complete in L2(0,1/2). Its coefficients determine any L1 function as well: extend evenly at 0 and oddly at 1/2 to a 2-periodic function, which has only odd cosine harmonics; zero coefficients imply zero L1 function by the Fejer approximate identity. If the coefficients of V_a are square summable, Riesz-Fischer constructs an L2 function with the same coefficients and L1 uniqueness identifies it with V_a. Hence, in the extended-real sense,
    E_a^*=sum_{N>=1} B_{a,N}^2/(N+1/2)^2 = pi^2 ||V_a||_2^2.
Thus the inherited RH criterion is now an exact norm of one explicitly defined L1 limit, without assuming a strong L2 frequency-cutoff passage. This is NOT a proof that the full q-cutoff L2 norms are bounded or converge for small a.

## 4. New unconditional endpoint localization at thickness scale a log(1/a)

Let U_0=-sin(2pi t)/pi and g_a=U_a-U_0. The coefficient of n=1 cancels exactly, since R_a(1)=1. For n>=2, 0<=R_a(n)<=a log n; if n=p^k, R_a(n)<=a log p, whereas if n has >=2 distinct prime factors R_a(n)<=a^2(log n)^2 (use 1-exp(-x)<=x and other factors <=1). Thus ||g_a||_{L2(0,1)}=O(a) by Parseval and sum log^2 n/n^2<infinity.

A stronger *local* bound follows from classical elementary Chebyshev psi(X)=sum_{n<=X}Lambda(n)<=C X. For completeness, theta(2m)-theta(m)<=log binom(2m,m)<=2m log 2; dyadic summation gives theta(X)<=C X, and summing theta(X^{1/k}) over k gives the stated psi bound. For X>=2, this and the above factor bounds imply
    sum_{2<=n<=X} R_a(n) <= C a X + C a^2 X log^2(2X),
    sum_{n>X} R_a(n)^2/n^2 <= C [a^2 log(2X)+a^4 log^4(2X)]/X.
For the second, on dyadic n-blocks sum Lambda(n)^2 <= log(2X)*psi(2X) at that block scale, and bound the non-prime-power contribution by a^4 log^4(n); summing dyadic tails gives the displayed bound.

For 0<s<=1/2 use X=floor(1/s)>=2 and split g_a's Fourier series at X. On [0,s], |sin(2pi n t)|<=2pi n s for low frequencies, hence the low part is uniformly O(a+a^2 log^2(2/s)); the high part has full-period L2 squared bounded by the second estimate. Therefore
    integral_0^s |g_a(t)|^2 dt <= C a^2 s [L_s + a^2 L_s^4], L_s=log(2/s),
with absolute C, all a>0. This is an analytic inequality, not a numerical fit.

Substitute U_0 into the exact transform: h U_0=-2 cos(pi t)/pi and h' U_0=2(h-sin(pi t)), so -w+hU_0+int h'U_0=-4 e_0/pi. Thus
    V_a = h g_a + int_t^{1/2} h'(x)g_a(x)dx + (2c_a/pi)e_0.
Here c_a<=a from zeta(1+a)>=int_1^infty x^{-1-a}dx=1/a. For t>0, use |h'|<=pi/(4t^2) and h<=1/(2t). On each dyadic subinterval [2^jt,min(2^{j+1}t,1/2)], Cauchy-Schwarz and the local bound give
    integral_{2^jt}^{min(...)} |h'g_a| <= C a/(2^j t) [sqrt(L_t)+a L_t^2].
Sum j to get the same bound with C a/t. On [s,2s] the h*g_a term has squared norm <=C a^2/s [L_s+a^2 L_s^4]. The integral term has the same shell bound by the preceding pointwise estimate; the anchor has total squared norm O(a^2). Summing shells from delta to 1/2, using monotonicity of L and geometric sum of reciprocal scales, proves the NEW uniform exterior bound, for 0<delta<=1/4 and 0<a<=1:
    integral_delta^{1/2}|V_a|^2 <= C a^2/delta [log(2/delta)+a^2 log^4(2/delta)].

In particular for delta(a)=a log(2/a), small a, exterior energy is O(a). For every fixed eps>0, with delta_eps(a)=a log(2/a)^{1+eps}, the exterior energy is O(a/log(2/a)^eps)=o(a) as a->0. The original inherited equivalence therefore sharpens to
    RH iff integral_0^{a log(2/a)} |V_a(t)|^2 dt = O(a) as a->0.
The equivalence follows by adding the unconditional exterior bound and using the exact extended-real identity; the converse is immediate from nonnegativity. All possible leading normalized energy is confined to this shrinking endpoint region (with the slightly larger delta_eps for the little-o statement). The remaining inner region is OPEN: no RH claim and no absolute L2 convergence claim for the raw frequency cutoffs at small a.

## 5. A rigorous obstruction to fixed partitions with absolute variation

For any fixed nondegenerate interval I strictly within (0,1/2), the predecessor's V_I(Q)=sum |b_x| of all interior atoms diverges as Q->infinity for every 0<a<=1. Indeed for prime q sufficiently large, at least |I|q/2 reduced residues r/q lie strictly inside I; |b_x|=c_a/(q^{1+a}-1)/sin(pi x)>=c_a q^{-1-a}. Their total is >=(c_a |I|/2) q^{-a}; sum over primes diverges since sum 1/p diverges and a<=1. Every fixed finite partition has such an interior subinterval in at least one cell, so the absolute-variation compression cost cannot stay bounded along any unbounded Q subsequence at fixed small a. This refutes only that fixed-partition certificate route; variable refining cells and signed compensation remain possible. The signed J_m regrouping above avoids this artificial divergence in L1, not by deleting composite frequencies.

## 6. Actual finite check and its limited scope

V8 exact integer checks performed in current run: q=2..512, N=0..512, 262143 half-grid coefficient inclusion-exclusion checks against the independent Ramanujan gcd formula; 131838 half-weighted grid counts (q=2..512, threshold j/(2q), j=0..q); 1536 BigInt divisor-product checks at integer a=1,2,3, n=1..512. Zero failures. These verify the finite arithmetic identities/endpoint accounting, NOT the trig integrals, unbounded estimates or RH. Those are analytically proved above. No native BRC experiment.

Reproducible exact check (ECMAScript):
~~~js
const max=512,mu=Array(max+1).fill(1),phi=Array.from({length:max+1},(_,i)=>i),prime=Array(max+1).fill(true);prime[0]=prime[1]=false;
for(let p=2;p<=max;p++)if(prime[p]){for(let k=p;k<=max;k+=p){mu[k]*=-1;phi[k]=phi[k]/p*(p-1);if(k>p)prime[k]=false}for(let k=p*p;k<=max;k+=p*p)mu[k]=0}
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a};let coeff=0,grids=0,div=0;
for(let q=2;q<=max;q++){let cumul=0;const ds=[];for(let d=1;d<=q;d++)if(q%d===0)ds.push(d);for(let N=0;N<=max;N++){if(N>0){let m=q/gcd(q,N);cumul+=mu[m]*phi[q]/phi[m]}let c=ds.reduce((s,d)=>s+mu[d]*(2*(q/d)*Math.floor(N/(q/d))-2*N-1),0);if(c!==2*cumul)throw Error("coeff "+q+" "+N);coeff++}
for(let j=0;j<=q;j++){let direct=0;for(let r=1;2*r<=q;r++)if(2*r>=j&&gcd(r,q)===1)direct+=2*r===q?1:2;let inc=0;for(let d of ds){let m=q/d;let count=0;for(let r=1;2*r<=m;r++)if(2*r*d>=j)count+=2*r===m?1:2;inc+=mu[d]*count}if(inc!==direct)throw Error("grid "+q+" "+j);grids++}}
for(let n=1;n<=max;n++)for(let a of [1,2,3]){let direct=0n;for(let d=1;d<=n;d++)if(n%d===0)direct+=BigInt(mu[d])*BigInt(n/d)**BigInt(a);let x=BigInt(n)**BigInt(a);for(let p=2;p<=n;p++)if(prime[p]&&n%p===0){let k=BigInt(p)**BigInt(a);x=x/k*(k-1n)}if(x!==direct)throw Error("div "+n+" "+a);div++}
return {coeff,grids,div,failures:0};
~~~

## 7. Next science and disposition

When assigned again, attack the inner endpoint by scaling t=a y and deriving the signed integral/sine profile at fixed y and a->0, with a uniform y->0 residual estimate; investigate whether local Fourier/sieve estimates reduce the exterior logarithmic loss. The exact anchor is retained in V_a. The absolute fixed-cell variation route is ruled out at small a. No extra scientific unit opened after saving; prior protected formal freeze debt unchanged. Activity association and independent mathematical review remain pending.
