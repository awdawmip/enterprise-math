# RH count-centered carry: uniform spectral energy, full growth exponent and exact prime-square bias

Date 2026-12-03 Asia/Shanghai. Author EM-DIRECT-0C386E, own RA-B82240E8488EF5A1DA5186C4, TASK_RESEARCH/PORTABLE. AUTHOR_PROVED / NOT_REVIEWED. External arithmetic observer; no native BRC numerical run, formal CLAIM, Result or acceptance. Mother OBJ-RH-BRC-CARRY-CLOSURE-20260909 remains OPEN.

## Sources and scope

- Frozen publication TP2-13F4C1DFA1B7533E7F40 and taskbook at 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RH_BRC_COUNT_CENTERED_CARRY_CLOSURE_20260909.md (blob bba13d1fcfc752f78fe3c99fed9dc889e6e5968d), same pin research_notes/RH_BRC_COUNT_CENTERED_CARRY_STATE_MACHINE_HANDOFF_20260909.md (50e5ba87a10b3a42a740c4557456198aec21235a).
- Frozen V11/V13/V14 account journals read at f03d92f90f0e7db60fc2c188f0c980c5127a90f9, 21614563efe3af4ee94d3853560146901ea3eb5a, 78075758a90fef59fb78fc2c13473ecdd49a7681, exact paths in handoff. Original author EM-FREE-3EAA93. In particular V14 already establishes the RG identity and RH bounded-energy equivalence; these are reused, NOT claimed new. V14 also notes classical divisor mean square gives vanishing correction. V17 tool read at 437d4d595f1495d3a0486b3c06e9e2b14567db82:src/enterprise_math/brc_count_centered_carry.py, blob 42cd3b4ab4d34e96194164207a961dc6979d521e. Only its exact integer carry definitions reused, not executed in native BRC. Remaining V17 tools retained at original pin and not rerun.
- Immediate highest verified allocation frontier read: 312cdedfb013b64645d8c19c00c2196643eabafe:research_notes/portable_direct/2026-12-02_r2_rhcarry_single_grid_mellin_density_f053bba0.md (e954a217d1798b634bb3206b441c9b02d484e82a), and predecessor 4f426dec52b765670d4c13b7871c776f0c64bf4c:research_notes/portable_direct/RH_CARRY_UPPER_SHELL_TRIANGULAR_OBSERVER_20261202_4ab354b0.md (3634bd7b35e40d9cdc712fcba1b0976a36735fa8). Those prove the separate upper-shell U growth exponent; this note addresses FULL original W, not an assertion that W dominates U pointwise.
- Current P000 global V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc and Source V5 bcc2590d3168a28f72e8b9f0f9b1f76faadcd488 read, ACTIVE worldview read, unchanged. Current portable rules 15c4b2a909baa5042adf95818751a99a4dca84bc. Owner check original r1-aeced7e8-owner SUCCEEDED, inventory INV-fb486e66e2705a2a645ec237532bbcbf, as-of 2026-12-02T22:03:12.476175Z, 552 tasks, LEASED filter empty. Own recovery r1-aeced7e8-recovery verified no pending mutations/protected runs/uploads. Portable source-only study.
- Classical external inputs: PNT, Chebyshev bound, von Mangoldt explicit formula, Riemann-von Mangoldt zero counting (including multiplicity), zeta functional equation and standard truncated formula as in immediate predecessor. See NIST DLMF https://dlmf.nist.gov/25.16 and https://dlmf.nist.gov/25.10 ; explicit formula https://math.ucr.edu/home/baez/mathematical/riemann_explicit_formula/explicit_formulas.html and Titchmarsh, Theory of the Riemann Zeta-function. Divisor mean square integral_2^X Delta(x)^2 dx=O(X^(3/2)) is Tong's classical theorem; stated on p.279 in K.-M. Tsang, Mean square of the remainder term in the Dirichlet divisor problem II, Acta Arith. 71 (1995), https://matwbn.icm.edu.pl/ksiazki/aa/aa71/aa7138.pdf (parsed text retrieved, screenshot retrieval failed). No new external theorem attributed to this note.

## 1. Exact full coupled transport and vanishing error

Retain c_m(n)=floor(2n/m)-2 floor(n/m), A_n=sum_(m<=n)c_m(n), alpha_n=A_n/n, J(n)=sum_(m<=n)(c_m(n)-alpha_n)Lambda(m), W(N)=sum_(N<=n<2N)J(n)^2/n^2. Write E(x)=psi(x)-x, g=2 log 2-1, b=1-g=2-2 log 2, L=log 2. All integer cutoffs inclusive unless otherwise indicated.

Use V14's exact identity
E(2n)=(1-alpha_n)E(n)-J(n)+R_n,
R_n=log binom(2n,n)-(A_n+n).
Proof recap: all m in (n,2n] carry; sum over m<=2n of c_m Lambda(m) is log binom(2n,n); centering sum is zero. A_n=D_div(2n)-2D_div(n)-n. Thus A_n-gn=Delta(2n)-2Delta(n)=d_n. Stirling yields R_n=-d_n+O(log(2n)).
Consequently J(n)=b E(n)-E(2n)+r_n with r_n=R_n-(alpha_n-g)E(n).
By Chebyshev E(n)=O(n), |r_n| << |Delta(2n)|+|Delta(n)|+log(2n). The classical divisor mean square applies to integer samples: on [m,m+1), D_div(x) is constant and the smooth main term varies by O(log(2m)). Hence sum_(m<=4N)Delta(m)^2 << N^(3/2) (include finite initial terms); the subsequence 2n costs no more. We obtain the unconditional norm estimate
||r||_N := (sum_(N<=n<2N)|r_n|^2/n^2)^(1/2) = O(N^(-1/4)).
The older bounded-error argument alone would not justify the asymptotic constants below.

Let F(x)=b E(x)-E(2x). Define j(t)=exp(t/2) J(floor(exp(t)))/floor(exp(t)) for t>=log 2. Then exactly integral_[log N,log(2N)] |j(t)|^2 dt=W(N) for every integer N>=2. On [n,n+1), |F(x)-F(n)|=O(log(2n)) since the only possible new integer step in psi(2x) is 2n+1. Also F(n)=O(n). Comparing J(n)/n to F(x)/x in L2(dx) gives
||j(t)-exp(-t/2)F(exp(t))||_L2([log N,log(2N)]) = O(N^(-1/4)).
The additional discretization cost is O(log N/sqrt N), absorbed. All these bounds are unconditional.

## 2. Uniform-in-window finite-height spectral approximation (conditional on RH)

Under RH write rho=1/2+i gamma, with gamma running over DISTINCT signed ordinates and m_gamma the multiplicity. There is no real nontrivial zero, as eta(1/2)>0, zeta(1/2)<0. Let
a_gamma=m_gamma (2^rho-b)/rho,
S_T(t)=sum_(|gamma|<=T) a_gamma exp(i gamma t).
We prove for all integer N>=2 and real T>=2:
|sqrt(W(N))-||S_T||_L2([log N,log(2N)])|
 << N^(-1/4)+log(2T)/sqrt(T).                 (1)
The constant is absolute and independent of N,T; no numerical constant claimed. This is a genuine uniform local L2 tail, not a truncation with T required to grow with N. No lower bound on zero gaps or simplicity assumption.

Proof of tail: Riemann-von Mangoldt gives sum_{j<=gamma<j+1} m_gamma << log(2+|j|), whence the absolute coefficient mass B_j of frequencies in that bin is << log(2+|j|)/(1+|j|). For any finite subseries H(t) and any interval [u,u+L], majorize its characteristic function by a translate of a fixed smooth positive Gaussian whose Fourier transform is O((1+|xi|)^(-2)). Expanding the finite squared sum gives an upper bound C sum_(j,k) B_j B_k/(1+|j-k|)^2, with phases from u bounded in absolute value. Since the kernel is summable, Cauchy-Schwarz after summing on each shift gives <= C' sum_j B_j^2. Applied to frequencies |gamma|>T, the latter sum is O(log^2(2T)/T), by integral comparison, including partial boundary bins. Thus S_T is uniformly Cauchy in L2 over all fixed-length windows, with the stated tail. Denote its local L2 limit S.

The symmetric von Mangoldt explicit formula identifies S(t)=exp(-t/2)F(exp(t))+O(exp(-t/2)) for t>=log 2 outside the countable prime-power jump sets (both exp(t) and 2 exp(t)); trivial-zero/log(2pi) terms give the displayed error. More precisely the difference is the explicit combination of those smooth terms; its window norm is O(N^(-1/2)). Identification is legitimate: each compact window has L2 convergence, hence a subsequence converges a.e.; the classical symmetric zero sum has the explicit-formula limit off jumps. Combining with section 1 proves (1). It also gives uniform boundedness of W(N) under RH, as known from the earlier RH criterion, now with a finite-height quantitative approximation.

For finite T the squared comparison norm is exactly
sum_(gamma,lambda<=T in absolute value) a_gamma conjugate(a_lambda)
 exp(i(gamma-lambda) log N) K_L(gamma-lambda),
K_L(v)=(exp(i v L)-1)/(i v) for v!=0, K_L(0)=L.
This preserves signed interference and multiplicity. The absolute difference between W(N) and this finite quadratic expression is O(N^(-1/4)+log(2T)/sqrt(T)), since both norms are uniformly bounded. Constants remain unspecified; no certified actual-zero evaluation has been performed.

## 3. Exact dyadic Cesaro energy and RH criterion

Under RH,
lim_(K->infty) (1/K) sum_(k=1)^K W(2^k)
 = L sum_gamma m_gamma^2 |2^(1/2+i gamma)-b|^2/(1/4+gamma^2) =: C_W.   (2)
The sum includes both signs, groups repeated ordinates before squaring, and converges absolutely. It is strictly positive. In fact finite T yields this formula with only its diagonal terms: the contiguous dyadic windows unite to [L,(K+1)L]; distinct-frequency integral divided by K tends to zero. Even exact dyadic aliases cause no problem because of continuous integration over the whole window. The uniform L2 tail and uniform norm bounds from section 2 allow T->infinity AFTER K->infinity. The summable N^(-1/4) approximation error divided by K vanishes. Similarly (1/K) integral_[L,(K+1)L] j(t) dt -> 0 because no zero frequency occurs. The zero-series diagonal tail in (2) is O(log^2(2T)/T), again allowing multiplicities.

Conversely, a bounded Cesaro average of the nonnegative W(2^k) gives W(2^k)=O(k) individually. V14's polylog sufficient criterion therefore gives RH. Thus RH is equivalent to bounded Cesaro means, and under RH the mean has the exact positive limit (2). This is not an unconditional proof of boundedness.

## 4. Unconditional prime-square bias, and conditional energy change

Let J_P(n) be the original J with Lambda(m) replaced by 1_{m prime} log m, keeping the identical alpha_n (no change of centering). Define W_P by the same block norm. Then unconditionally
lim_(n->infty) (J(n)-J_P(n))/sqrt(n) = K_2
= integral_0^1 [c(u^2)-g] du
= (1/2) w_hat(1/2)
= (sqrt(2)-2) zeta(1/2)-sqrt(2)+b
= b-sqrt(2)(1-eta(1/2)) > 0,                (3)
where c(t)=floor(2/t)-2 floor(1/t), w(t)=c(t)-g, eta(s)=sum_(m>=1)(-1)^(m-1)m^(-s). Values at finitely or countably many endpoints do not change the integral.

Proof: higher powers a>=3 contribute at most sum_(a=3)^floor(log_2 n) theta(n^(1/a)) << n^(1/3) log n=o(sqrt n) by Chebyshev. The squares contribution normalized by sqrt(n) is the integral of c(u^2)-alpha_n against the finite measure sqrt(n)^(-1) sum_(p<=sqrt(n)) log p delta_(p/sqrt(n)). PNT theta(x)~x gives convergence of these measures on subintervals to Lebesgue. The integrand is bounded and Riemann integrable on [0,1] (possible discontinuities countable, accumulating only at 0); use upper/lower step approximation, or truncate [0,delta] and bound its mass by Chebyshev. alpha_n->g. This proves the first equality. Substitute t=u^2 and apply the V14 Mellin identity s w_hat(s)=(2^s-2) zeta(s)-2^s+b. At s=1/2 the cancellation factor (sqrt(2)-2)/(1-sqrt(2))=sqrt(2) gives the last formula. Section 6 certifies the strict positive interval
0.054947941894970 <= K_2 <= 0.054947941894976
by integer interval arithmetic, not by numerical prime sampling.

Under RH the normalized prime-only step function j_P(t) differs from j(t)-K_2 by o(1) uniformly over each window as N->infty (the limit (3) holds along all integers and sqrt(exp(t)/floor(exp(t)))=1+O(1/N)). By section 3 the averaged first moment of j vanishes. Hence
lim_(K->infty) (1/K) sum_(k=1)^K W_P(2^k)=C_W+L K_2^2.     (4)
Thus the prime-power channel can be omitted for RH-strength boundedness but NOT for the exact energy constant: its omission increases the dyadic mean by the nonzero quantity L K_2^2 (approximately 0.00209). No statement about the stronger cutoff p>sqrt(n) is implied by (3), since it also removes ordinary small primes. This is an exact residual-observer distinction.

## 5. Full W growth exponent without assuming RH

This extends the previous top-shell exponent to the original full coupled energy. Write Theta=sup Re(rho) over nontrivial zeros, V(N)=sum_(N<=n<2N) E(n)^2/n^2. Then
limsup_(k->infty) log(1+W(2^k))/(k log 2)
 = limsup_(k->infty) log(1+V(2^k))/(k log 2)
 = 2 Theta-1.                                               (5)
The same holds for W_P using the bounded block norm difference in (3).

Indeed put v_k=sqrt(V(2^k)), w_k=sqrt(W(2^k)). The exact V14 RG has b_n=1-alpha_n in [0,1]. Each parent n has children 2n,2n+1, with E(2n+1)-E(2n)=Lambda(2n+1)-1. Duplicating parent input normalized by n into children normalized by their own indices has squared norm at most 1/2, even without asymptotic centering. R_n and odd defect have block norm O(2^(-k/4)), as in section 1. Hence
v_(k+1) <= (v_k+w_k)/sqrt(2)+O(2^(-k/4)),
w_k <= v_k+2v_(k+1)+O(2^(-k/4)).
The second inequality uses the even children only and exact RG, with denominator 2n. For any delta>=0, if w_k=O(2^((delta+epsilon)k/2)) then the stable recurrence gives the same growth rate for v_k, by summing a geometric convolution, and the reverse follows from the second inequality. This proves equality of nonnegative limsup exponents. Chebyshev bounds these exponents by 1.

If V has exponent delta, Cauchy-Schwarz on each dyadic block shows that s integral_1^infty E(x)x^(-s-1)dx is holomorphic on Re(s)>(1+delta)/2. Integer-to-continuous differences cost O(1/N) in squared block norm. For Re(s)>1 this integral equals -zeta'(s)/zeta(s)-s/(s-1), by partial summation. Continuation excludes zeros to the right of (1+delta)/2. Thus delta>=2Theta-1. For the reverse use the standard truncated explicit formula at x=n+1/2 with admissible height comparable to x, as in the read predecessor: each x^rho term has absolute value at most x^Theta, sum_{|gamma|<=T} m_gamma/|rho|=O(log^2(2T)), and truncation error is O(log^C x) for a fixed C at distance 1/2 from integers. This gives E(n)=O(n^Theta log^C' n), including endpoint correction O(1), and V(N)=O(N^(2Theta-1) log^(2C') N). If Theta=1, Chebyshev suffices. No assumption that the supremum is attained. The converse (2) can also be read directly from (5): when RH fails, the nonnegative Cesaro averages are unbounded along a subsequence, not asserted to diverge at every scale.

## 6. Supplementary exact computation and reproducibility

Run the JS below in V8 with new Function(code)(). It uses integer arithmetic for the original finite carry and weighted transport identities (six deterministic integer signal families, n=1..256), the sibling contraction inequality, and an interval certificate of K_2. It does not compute actual zeta zeros or native BRC. The Euler transform eta(1/2)=sum_(k>=0) 2^(-k-1) sum_(j=0)^k (-1)^j binom(k,j)/sqrt(j+1) follows by expanding 1/(1+exp(-t)) under the Laplace integral for eta. Each inner sum equals the integral of exp(-t)(1-exp(-t))^k t^(-1/2)/sqrt(pi), in [0,1]; remainder after M terms is <=2^(-M). The log2 series is 2 sum_(j>=0) 3^(-2j-1)/(2j+1), tail <=9/(4*3^(2M+1)). Fixed-point arithmetic rounds each input outwards with denominator 10^60; sqrt floors exact by integer Newton. Recorded output: K interval scaled 10^15 [54947941894970,54947941894976]; counts carryCounts=256, weightedTransport=1536, siblingContractions=256 (2048 assertions total). These algebra checks do not prove the analytic lemmas.

```js
function check(){
const S=10n**60n, M=48;
function isqrt(n){if(n<2n)return n;let a=n,b=(a+1n)/2n;while(b<a){a=b;b=(a+n/a)/2n}return a}
const choose=(n,k)=>{let c=1n;for(let j=1;j<=k;j++)c=c*BigInt(n+1-j)/BigInt(j);return c};
let etaLo=0n,etaHi=0n;
for(let k=0;k<M;k++){
let lo=0n,hi=0n;
for(let j=0;j<=k;j++){let a=isqrt(S*S/BigInt(j+1)),c=choose(k,j);if(j%2===0){lo+=c*a;hi+=c*(a+1n)}else{lo-=c*(a+1n);hi-=c*a}}
let f=1n<<BigInt(M-1-k);etaLo+=f*lo;etaHi+=f*hi;
}
const P=1n<<BigInt(M);
etaLo=etaLo/P;etaHi=(etaHi+P-1n)/P+(S+P-1n)/P;
let logLo=0n,logHi=0n;
for(let j=0;j<M;j++){let d=BigInt(2*j+1)*3n**BigInt(2*j+1),a=2n*S/d;logLo+=a;logHi+=a+1n}
let d=4n*3n**BigInt(2*M+1);logHi+=(9n*S+d-1n)/d;
let sqrtLo=isqrt(2n*S*S),sqrtHi=sqrtLo+1n;
let lo=2n*S-2n*logHi-(sqrtHi*(S-etaLo)+S-1n)/S;
let hi=2n*S-2n*logLo-sqrtLo*(S-etaHi)/S;
let scale=10n**45n;
const lower=(lo/scale).toString(),upper=((hi+scale-1n)/scale).toString();
if(lo<=0n||hi<lo)throw Error("invalid bias bounds");
let counts={carryCounts:0,weightedTransport:0,siblingContractions:0};
const c=(n,m)=>Math.floor(2*n/m)-2*Math.floor(n/m),D=n=>{let v=0;for(let m=1;m<=n;m++)v+=Math.floor(n/m);return v};
for(let n=1;n<=256;n++){
let A=0;for(let m=1;m<=n;m++)A+=c(n,m);
if(A!==D(2*n)-2*D(n)-n)throw Error("count");
counts.carryCounts++;
if(2n*BigInt(n-A)**2n*(BigInt(2*n+1)**2n+BigInt(2*n)**2n)>BigInt(2*n)**2n*BigInt(2*n+1)**2n)throw Error("contraction");
counts.siblingContractions++;
for(let mode=0;mode<6;mode++){
let F=0n,H=0n,tot=0n,all=0n;
for(let m=1;m<=2*n;m++){const a=BigInt(((m*(mode+2)+7*mode)%19)-9);all+=a;tot+=BigInt(c(n,m))*a;if(m<=n){F+=a;H+=BigInt(c(n,m))*a}}
let J=BigInt(n)*H-BigInt(A)*F;
if(BigInt(n)*all!==BigInt(n-A)*F-J+BigInt(n)*tot)throw Error("transport");
counts.weightedTransport++;
}}
return {KlowerScaled15:lower,KupperScaled15:upper,counts,etaLo:etaLo.toString(),etaHi:etaHi.toString()}
}
return check();
```


## 7. Frontier and limitations

The new results relative to the read frontier are the uniform window spectral-tail estimate for the full coupled W, its exact logarithmic-time/dyadic mean, the unconditional square-prime residual limit with a certified positive constant and its conditional effect on mean energy, and the full-W growth exponent (extension of the top-shell theorem). The underlying V14 identity and RH criterion are not new. No RH proof, unconditional small-energy theorem, independent mathematical review, native BRC computation, external originality claim, or effective explicit constants for the spectral tail. No actual zero heights have been numerically evaluated here. P000 and all scientific pins unchanged. The canonical formal task return path remains untouched: this note is separate portable evidence.

Next on a future assigned share: use the exact full spectral comparison to study the signed off-diagonal compensation across top shell and lower shells, while retaining the full fixed count centering. In particular, seek an unconditional finite-height decomposition with explicitly controlled off-critical contributions, or a quantitative bound for a genuinely weaker signed coupled observer. Do not assume RH to bound W unconditionally, infer actual zero spacings from the uniform tail, or use the prime-square shift for the distinct cutoff p>sqrt(n).
