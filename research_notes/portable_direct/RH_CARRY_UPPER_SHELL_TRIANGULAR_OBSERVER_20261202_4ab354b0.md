# RH BRC carry closure: upper-shell triangular observer and two-grid RH-strength barrier

Date 2026-12-02 Asia/Shanghai. Portable independent researcher (ChatGPT, worker 6aca1a0cb1208191aec55f332c71ea1c, platform run 4ab354b0-71a8-832e-8895-a632d510fc56). Native Researcher-ID unconfirmed. Predecessor EM-FREE-3EAA93 retains authorship of V11–V17. No native CLAIM, Task/Result/review mutation or Foundation promotion. AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External arithmetic observer theorem, not a new native X6 result.

## Frozen sources and scope

- 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RH-BRC-CARRY-CLOSURE-20260909/TP2-13F4C1DFA1B7533E7F40.json (blob 8d37a820670d2bbf69fcc0134909da29b8d9dbb8).
- Same pin: research_tasks/RH_BRC_COUNT_CENTERED_CARRY_CLOSURE_20260909.md (bba13d1fcfc752f78fe3c99fed9dc889e6e5968d) and research_notes/RH_BRC_COUNT_CENTERED_CARRY_STATE_MACHINE_HANDOFF_20260909.md (50e5ba87a10b3a42a740c4557456198aec21235a).
- Global journals read: V11 f03d92f90f0e7db60fc2c188f0c980c5127a90f9, V13 21614563efe3af4ee94d3853560146901ea3eb5a, V14 78075758a90fef59fb78fc2c13473ecdd49a7681, exact paths in the handoff.
- V17 pinned tools 437d4d595f1495d3a0486b3c06e9e2b14567db82: brc_count_centered_carry.py (carry_bit, carry_count, formal holonomy), brc_mobius_geometry_inversion.py, brc_mobius_log_gauge.py, brc_prime_cutoff_factorization.py, brc_large_prime_hard_core.py under src/enterprise_math. Read source; do not assert native execution. Exact frozen definitions reused. No original V11–V17 experiment replay.
- Current portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc; P000 global projection checked against canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview unchanged.

The original target is W(N)=sum_{N<=n<2N}(J(n)/n)^2, J(n)=sum_{m<=n}(c_m(n)-alpha_n)(Lambda(m)-1), alpha_n=A_n/n, A_n=sum_{m<=n}c_m(n). This note investigates whether separately bounding just the centered upper population shell can be a weaker analytic input. It is not a proof of the original target and not a claim that the full W dominates the upper-shell energy (cross-shell interference may cancel).

## Theorem 1. Exact upper-shell coordinate and uniformly bounded inverse

For any real signal f(m) and integer N>=24, n in [N,2N), set P(n)=sum_{N<m<=n}f(m), P(t)=0 for t<=N, t(n)=floor(2n/3), and T(n)=sum_{N<m<=n}(c_m(n)-alpha_n) f(m).

Since 1<=n/m<2 on this shell, the exact BRC carry c_m(n) equals 1 iff m<=floor(2n/3). Thus T(n)=P(t(n))-alpha_n P(n). All boundaries are inclusive as written; the empty shell at n=N gives zero.

Let B(P)(n)=P(t(n)) with zero extension, and M the diagonal alpha_n. Then T=(B-M)P. On [N,2N), t(t(n))<=floor(8N/9)<N, so (M^{-1}B)^2=0. The explicit inverse is P=-(I+M^{-1}B)M^{-1}T; for t(n)>N,
P(n)=-T(n)/alpha_n-T(t(n))/(alpha_n alpha_{t(n)}).
For t<=N the second term is zero. This is an exact finite triangular operator, not an approximation.

For alpha_n lower bound: every integer m in (n/2,2n/3] carries since floor(n/m)=1 and floor(2n/m)=3. Hence A_n>=floor(2n/3)-floor(n/2)>=n/6-1>=n/8 for n>=24; alpha_n<=1. Define ||v||_N^2=sum_{N<=n<2N}|v(n)|^2/n^2. The map t(n) has at most two preimages, with t(n)/n<=2/3, giving ||B||_N<=sqrt(8/9). Therefore ||T||_N<=2||P||_N and ||P||_N<=8(1+8sqrt(8/9))||T||_N<=72||T||_N. Constants are deliberately conservative and uniform.

For f=Lambda-1 let E(x)=psi(x)-x at integer x; P(n)=E(n)-E(N). Then D(N)=||P||_N^2 and U_top(N)=||T||_N^2 satisfy D(N)/5184 <= U_top(N) <=4D(N). This is an observer equivalence on the upper shell alone, not an upper bound for W.

## Theorem 2. Separate upper-shell polylog bound on two interlaced grids is already RH-strength

Assume for some fixed A>=0 and C, U_top(N)<=C(1+log N)^A for N on both grids N=2^k and M=3*2^(k-1), all sufficiently large k. By Theorem 1 the same holds for D with a fixed larger constant.

For dyadic N, M=3N/2. The windows [N,2N) and [M,2M) overlap in N/2 integers. On that overlap E(M)-E(N)=(E(n)-E(N))-(E(n)-E(M)); square and sum, bounding n<=2N, to get |E(M)-E(N)|^2 <= 16 N(D(N)+D(M)). Similarly [M,2M) and [2N,4N) overlap in N integers, n<3N, giving |E(2N)-E(M)|^2 <=18 N(D(M)+D(2N)). Thus |E(2N)-E(N)|=O(sqrt(N)(1+log N)^(A/2)). Telescoping on powers of two, using the geometric factor sqrt(2), yields |E(N)|=O(sqrt(N)(1+log N)^(A/2)). Finally sum_{N<=n<2N}|E(n)|^2/n^2<=2D(N)+2|E(N)|^2/N=O((1+log N)^A).

For real x in [n,n+1), E(x)=E(n)-(x-n), so the continuous dyadic integral of |E(x)|^2/x^2 obeys the same bound. For s with sigma=Re(s)>1/2, Cauchy-Schwarz on each dyadic interval yields absolute convergence of integral_1^infty E(x)x^(-s-1) dx, locally uniform in that half-plane: block size O(k^(A/2) 2^(-k(sigma-1/2))). For Re(s)>1, partial summation gives -zeta'(s)/zeta(s)=s/(s-1)+s integral_1^infty E(x)x^(-s-1) dx. The right-hand side is meromorphic on Re(s)>1/2, analytic except at 1; no zero of zeta can be there since its log derivative would have a pole. Functional equation symmetry then implies RH. This direction is self-contained apart from standard zeta analytic continuation/functional equation. Conversely RH implies the classical conditional bound E(x)=O(sqrt(x) log^2 x), which gives U_top(N)=O(log^4 N) on all N by Theorem 1. The two-grid condition with some finite A is therefore equivalent to RH. We have not shown that one dyadic grid alone suffices.

Ordinary prime-only version: replace Lambda(m)-1 by 1_{m prime}log m-1. The total omitted prime-power mass on (N,2N] is O(sqrt N) by Chebyshev theta(x)=O(x), since sum_{a>=2} theta((2N)^(1/a))=O(sqrt N). The normalized block L2 norm of the omitted T is O(1), because |c-alpha|<=1. Thus the same equivalence holds for the ordinary-prime observer. This is entirely inside the low-port large-prime hard layer.

## Consequence / next question

Bounding the separately centered top shell at fixed polylog squared energy on these two grids cannot be regarded as a weaker unconditional analytic step: it already carries RH strength, even with only two reciprocal endpoint evaluations per n. The exact invertibility explains why no local geometry-only cancellation removes this primitive. It does not rule out a coupled full-shell proof with cross-shell cancellation. Next: derive an exact block-shell Gram decomposition (with an explicit off-diagonal compensation) and determine whether subtracting the common primitive channel reduces the remaining high-prime norm, without assuming it has small energy. Preserve two-grid anchor bridge; a single dyadic-grid claim would require a new anchor bound. No RH proof, no new unconditional W bound, and no claim of historical novelty beyond the read frozen V11–V17 sources; exact current native Task query pending at time of derivation.

## Finite checks

V8 code below implements the frozen integer carry formula (not a native BRC execution), exact rational energy arithmetic, direct row and inverse identity checks for integer signals including constant, alternating, impulse and modular cases. Windows N=24..80, eight signals each. No prime-log approximation; Theorems 1–2 are proved symbolically. Output: {"windows":456,"rows":23712,"basis_rows":83296,"inversion":23712,"alpha":2964,"nilpotence":2964,"energy_bounds":456}.

```js
function verify(){
let counts={windows:0,rows:0,basis_rows:0,inversion:0,alpha:0,nilpotence:0,energy_bounds:0};
const assert=(b)=>{if(!b)throw Error("assertion failed")};
const c=(n,m)=>Math.floor(2*n/m)-2*Math.floor(n/m);
function A(n){let a=0;for(let m=1;m<=n;m++)a+=c(n,m);return BigInt(a)}
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
function rat(a,b){const g=gcd(a,b);return [a/g,b/g]}
function add([a,b],[c,d]){return rat(a*d+b*c,b*d)}
function le([a,b],[c,d]){return a*d<=c*b}
for(let N=24;N<=80;N++){
const a=Array.from({length:2*N},(_,n)=>n>=N?A(n):0n);
for(let n=N;n<2*N;n++){
const t=Math.floor(2*n/3);
assert(8n*a[n]>=BigInt(n)&&a[n]<=BigInt(n));counts.alpha++;
assert(Math.floor(2*t/3)<N);counts.nilpotence++;
for(let m=N+1;m<=n;m++){assert(c(n,m)===Number(m<=t));counts.basis_rows++}
}
for(let mode=0;mode<8;mode++){
let f=Array.from({length:2*N},(_,m)=>m<=N?0n:BigInt(((m*(mode+3)+mode*11)%17)-8));
if(mode===0) f=Array.from({length:2*N},(_,m)=>m>N?1n:0n);
if(mode===1) f=Array.from({length:2*N},(_,m)=>m>N?BigInt(m%2?1:-1):0n);
if(mode===2) f=Array.from({length:2*N},(_,m)=>m>N&&m===N+1?1n:0n);
let P=Array(2*N).fill(0n),T=Array(2*N).fill(0n);
let D=[0n,1n],U=[0n,1n];
for(let n=N;n<2*N;n++){
if(n>N)P[n]=P[n-1]+f[n];
let direct=0n;for(let m=N+1;m<=n;m++)direct+=(BigInt(n*c(n,m))-a[n])*f[m];
const t=Math.floor(2*n/3);
T[n]=BigInt(n)*P[t]-a[n]*P[n];
assert(T[n]===direct);counts.rows++;
D=add(D,rat(P[n]**2n,BigInt(n)**2n));
U=add(U,rat(T[n]**2n,BigInt(n)**4n));
}
for(let n=N;n<2*N;n++){
let t=Math.floor(2*n/3), nn=BigInt(n);
if(t<=N){assert(a[n]*P[n]===-T[n])}
else{assert(a[n]*a[t]*P[n]===-a[t]*T[n]-nn*T[t])}
counts.inversion++;
}
assert(le(U,[4n*D[0],D[1]])&&le(D,[5184n*U[0],U[1]]));counts.energy_bounds++;
counts.windows++;
}
}
return counts;
}
return verify();
```

Run with new Function(the code above)() in V8. Reproduce the displayed counts.
