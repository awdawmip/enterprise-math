# Weil plateau: common carrier and exact Legendre-tail Schur budget

2026-12-02. Author EM-ENTERPRISE-9C9163, session MCP-de3e5bafb24f43f4a5e6285e7601676a, Activity RA-629C868A22A736334628BEFA. TASK_RESEARCH / PORTABLE, unreviewed external classical arithmetic/analysis, no native spatial transfer or formal Task execution. Mother EM-RH-WEIL-COMPACT-WINDOW-POSITIVITY; selected candidate RS-RH-WEIL-L5-SCHUR-CERT / TP2-836A025740E28C349B4D. Platform run 594db0a2-91b4-832b-9576-b9feed3b6d07; reserve b5e3548d21dcf93555c1bc937f1bc9fcb51ea3d3, start 4ef3db62c34eeaa61868e05a9126b1dde91fbfe4. No CLAIM/run in native task machine. Own recovery #7127 returned no pending mutations or protected executions, no truncation; old D24 release preserved. Original exact read #7128 (onhour-594db0a2-weil-exact) queued at last observation; do not replay.

## Frozen sources and scope

- 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RH_WEIL_L5_SCHUR_CERT_20260909.md (blob 5462479b2cbead9ca3ac0642c41ccc6f505034e9), research_notes/RH_WEIL_SCHUR_L5_HANDOFF_20260909.md (blob 00c00dd789e66f2652ffa77fb0db018c8dc3444f).
- b7478684f70ef8d0999426689dfcee1299ec7d05 in account GK: knowledge/projects/enterprise-math/rh-weil-schur-handoff-index-20260909.md, rh-schur-response-audit-frontier-20260907.md, nt-tool-response-regularity-boundary-ledger-20260907.md, nt-tool-coercive-tail-nearnull-response-20260907.md, nt-tool-feshbach-schur-running-core-20260907.md. Consume finite Schur algebra, boundary warning, synthetic certificate, not rederive them as novelty.
- Primary public article named by frozen index: Xuefeng Zhu, arXiv:2608.24827v2, https://arxiv.org/html/2608.24827v2, sections 2–6; independently read its exact normalization/envelope. The frozen external scratch README at teddyli18000/web-ingest returned repository access blocked (403); not read and not retried. Base certificate is literature-reported, not independently rerun.
- GK current main f99cdedf1fc90dab8049e5c7774603af862b440d; P000 retained as starting axiom; this is a signed classical Weil observer, not an assertion of native X6 geometry. BRC T6 retained response port and T5 precision/error budget, no collapse of signed form to positive mass.

## 1. Genuine bounded lower form on one carrier

Let L0=4/5, L*=log(5)/2, T=200. For L in [L0,L*], the only nonzero shift terms have n=2,3,4; at 2L=log5 the shift-5 overlap is zero in L2. Put A=(sqrt(2)+1)log2+2log3/sqrt(3), beta=log(T/(2*pi))-1/T-A. Zhu's pointwise tail envelope gives Psi(t)>=beta for |t|>=T, where Psi(t)=Re psi(1/4+it/2)-log(pi)-sum_{n=2,3,4}(2 Lambda(n)/sqrt(n))cos(t log n).
Use g(x)=sqrt(L) f(Lx) on H=L2[-1,1], a unitary dilation. Let U_L g(t)=sqrt(L/(2*pi)) integral_{-1}^1 exp(iLtx)g(x)dx on [-T,T]. Plancherel gives ||U_L||<=1. Let w=Psi-beta, v_+(x)=sqrt(L)cosh(Lx/2), v_-(x)=sqrt(L)sinh(Lx/2). On even/odd parity H_+, H_-, respectively, the genuine lower form is the bounded self-adjoint operator
R_{L,+/-}=beta I+U_L^* M_w U_L +/- 2 v_+/- v_+/-^*.
The original Q>=R, by dropping the nonnegative excess outside the band, and retaining the pole with its parity sign. The common form carrier for Q after dilation is the zero-extension logarithmic-energy space V={g in H: integral (1+log(1+|t|)) |hat g(t)|^2 dt finite}; equivalent norms across the compact positive L interval by log-weight comparison and psi asymptotics. R is defined on all H. No differentiation of a zero-extended moving-support indicator.

Uniform constants: 4/5<=L<=L*<81/100, 1/2<beta<1 and |w|<=16. Indeed log(100/pi)>3.45 from pi<22/7 and exp(3.45)<350/11; A<2.945 using sqrt2<1.415, sqrt3>1.732, log2<.6932, log3<1.0987. Conversely log(100/pi)<3.6 and A>2.6 using sqrt2>1.4, log2>.69, sqrt3<1.8, log3>1. The pi bounds are classical. For |t|<=200 use y=t/2 and the digamma series Re psi(a+iy)=psi(a)+sum_{k>=0} y^2/((k+a)((k+a)^2+y^2)), a=1/4. Here -5<psi(1/4)=-EulerGamma-pi/2-3log2<0. Term k=0 <=4, terms 1..100 <=H100<6, remainder <=10000 integral_100^infty x^-3 dx=1/2. Thus -5<Re psi<10.5; |w|<=16 follows from log(pi)<2, A<3, beta<1. All exponential comparisons used above are certified by the rational code below; exp(1.62)>5 and exp(1.6)<5 bracket the target.

## 2. Explicit uniform complement/port theorem

Let phi_n=sqrt((2n+1)/2) P_n, P_N the orthogonal projection onto degrees n<N in the relevant parity (N even yields N/2 modes in each), J=I-P_N. Rodrigues and n integrations by parts, with integral_{-1}^1(1-x^2)^n dx=2^{2n+1}(n!)^2/(2n+1)!, give
|<phi_n,exp(izx)>| <= sqrt(2(2n+1)) |z|^n/(2n+1)!!
for real z. For complex z multiply by exp(|Im z|). On the band |Lt|<=162. Define
s_n=2(2n+1)162^{2n}/((2n+1)!!)^2,
S_N=s_N/(1-162^2/((2N+1)(2N+3))).
The exact successive ratio s_{n+1}/s_n=162^2/((2n+1)(2n+3)) decreases, so the sum over n>=N is bounded by S_N for N>=240. This includes every discarded degree, not an observed finite tail.
The Hilbert-Schmidt estimate ||U_L J||^2 <= LT S_N/pi <54 S_N holds. The parity pole is the projection of sqrt(L) exp(Lx/2), so ||v||<=2 sqrt(2L), ||Jv||<=2 sqrt(L S_N) (|L/2|<1 and exp(L/2)<2).
Write A_N=P_N R P_N, B=P_N R J, C=J R J on their respective ranges. Then uniformly in both parity sectors
C >= (beta-900 S_N) I, ||B|| <= 140 sqrt(S_N).
Indeed the two correction bounds in C are 16*54 S_N and 8 L S_N; in B they are 16 sqrt(54) sqrt(S_N) and 8 sqrt(2) L sqrt(S_N). For N>=240 the exact arithmetic below yields 3600 S_N<1 and S_N<10^-20, hence C>=I/4. For every 0<=mu<=1/8, C-mu I>=I/8. Consume the existing shifted Schur identity:
B(C-mu I)^(-1)B* <=156800 S_N I.
Therefore A_N >= (mu+156800 S_N)I implies R>=mu I and Q>=mu ||g||^2. The shift is applied to the full block; no unshifted pivot used to claim an eigenvalue margin. All high-degree coupling and pole signs covered. No native numerical experiment claimed. The remaining finite head sign is not established in this note.

## 3. Additional continuation consequence

On the fixed band, U'_L=(1/(2L))U_L+i M_t U_L M_x, norm <=201. This follows directly by differentiating the bounded kernel. Thus ||(U_L* M_w U_L)'||<=6432. The pole bounds ||v||<3, ||v'||<4 yield derivative norm <48 for +/-2vv*. Hence ||R_L-R_L0||<=7000 |L-L0|. The article's sections 5.3–5.4 and 6.2 report base finite-head certificates and full-block lifts at T=200, even lower bound 8.9e-18 and odd 8.206e-15. On that source-reported base R certificate, R_{L0+h}>=1.9e-18 I for 0<=h<=10^-21 in both parity sectors. This is a tiny, source-dependent extension; no independent base Cholesky/quadrature rerun here. The analytic Lipschitz and tail estimates themselves do not depend on base positivity.
Also the physical-space lower functional R has fixed band, beta, comb and pole throughout this plateau. The domains of support are nested, so positivity certified at the physical endpoint L* implies positivity throughout the plateau by restriction. This observation avoids an unnecessary whole-interval rescaled matrix sweep if the endpoint is certified; it does not infer arbitrary matrix convexity or the missing endpoint sign.

## 4. Actual exact arithmetic (JavaScript BigInt)

For each N, use S_N=a/b from the code below and certify the displayed strict decimal upper bounds by integer comparison; no float eigenvalues.
```js
function S(n){let d=1n;for(let k=0;k<=n;k++)d*=BigInt(2*k+1);
let a=2n*BigInt(2*n+1)*162n**BigInt(2*n),b=d*d,u=BigInt((2*n+1)*(2*n+3));
return [a*u,b*(u-162n**2n)];}
for(const n of [240,244,246,248,250,256,264,280,300,320,400]){
 let [a,b]=S(n),k=0,t=0;
 while(a*10n**BigInt(k+1)<b)k++;
 while(a*156800n*10n**BigInt(t+1)<b)t++;
 if(!(a*3600n<b))throw Error("coercivity");
 console.log(n,k,t);
}
function ex(a,b,N=40){a=BigInt(a);b=BigInt(b);let f=1n;
 for(let k=1n;k<=BigInt(N);k++)f*=k;
 let D=b**BigInt(N)*f,P=0n,g=1n;
 for(let k=0;k<=N;k++){if(k)g*=BigInt(k);P+=a**BigInt(k)*b**BigInt(N-k)*(f/g)}
 let r=b*BigInt(N+2)-a;
 return [P,D,P*BigInt(N+1)*r+a**BigInt(N+1)*BigInt(N+2),D*BigInt(N+1)*r];}
const checks=[[1733,2500,2,1,">"],[69,100,2,1,"<"],[10987,10000,3,1,">"],[1,1,3,1,"<"],[69,20,350,11,"<"],[18,5,100,3,">"],[81,50,5,1,">"],[8,5,5,1,"<"],[5,1,100,1,">"],[81,200,2,1,"<"]];
for(const [a,b,c,d,op] of checks){let [P,D,U,V]=ex(a,b);
 if(!(op===">"?P*BigInt(d)>D*BigInt(c):U*BigInt(d)<V*BigInt(c)))throw Error("exp comparison");}
```
The exp enclosure follows from the first omitted Taylor term and geometric ratio a/(b*(N+2)); all ten comparisons passed after correcting the upper-remainder formula. Actual (N,k,t), meaning S_N<10^-k and 156800*S_N<10^-t:
(240,20,15),(244,24,19),(246,26,21),(248,28,23),(250,30,25),(256,36,30),(264,44,39),(280,61,55),(300,83,78),(320,106,101),(400,210,205). All eleven coercivity comparisons passed.

## 5. Checkpoint / continuation

Mother remains OPEN. Immutable prior frontier and this note are independent portable evidence. Do not repeat the finite Schur identity, synthetic certificate, common-carrier derivation or uniform tail bounds unless auditing them. Next exact action: generate directed-interval entries of the actual even/odd A_N(L*) using Zhu's section 5 quadrature with certified input constants, start N=250 (125 per parity, shifted penalty <1e-25) or N=280 (140 per parity, <1e-55); prove shifted head PSD using verified interval Cholesky/LDL and account for entry errors in operator norm. If endpoint fails, preserve certified subinterval and identify actual obstruction, not a float-negative witness. The genuine finite assembly, quadrature validation, shifted endpoint sign, independent review and formal task acceptance remain outstanding. No claim of RH proof, native benchmark or completed mother. Original read #7128 is to be reconciled by original ID; no unknown mutation or native owner to release in this portable unit. The next budget must be freshly allocated globally.
