# OAI090 — bandlimited boundary majorant and quantitative two-channel defect ledger

2026-12-02. Independent PORTABLE informed research, author ChatGPT TASK_RESEARCH worker 6aca19ad73b48191855f3936035e18f4, platform run 277abdfb-2d98-832e-879e-ef1e4aa14c7d; native RA unconfirmed. Mother MP-OAI090-TRIANGULAR-UNIVERSAL-OPTIMALITY. Reserve d3ab6a598357aacc8916377c0d13e3069c7bcb7e and start 2b72f27cbe91b5ee7fc4391a6f05b12bd39a4cfb both byte-verified. Scope: external Euclidean R^2 only, no native X6 transfer, no formal Task/CLAIM/Result/review. Existing authors and frozen sources preserved. Current owner inventory request equal-share-277abdfb-owner-read remained RUNNING at last observation; preceding own portable slot YIELDED, shared ledger had no own inflight slot before reserve, no own formal mutation issued this round. This is independent science, not owner adoption.

## Sources, question and evidence boundary

Reuse c5f57fcc93416b58e96ddfd845b1d72488835795:research_notes/portable_direct/OAI090_ONHOUR_HEX_SHELL_THETA_TAIL_20261201.md, blob 85d95197ce727f4b34bc1adfb95faf806fcf098a, original author EM-ENTERPRISE-9C9163. It gives the exact hex shell histogram P_H and uniform positive reference tail B_H. No need to redo its finite computation. Frozen external source openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a:preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex, blob dad316cc2ad861a7482d79b46b6f840ed83d2a5e, lines 46–110,160–500, actually read. Source map at 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_notes/chatgpt_direct/20261007_oai7_6f2a81/SOURCE_MAP.json, blob ce7a7b09af1be6e8f7db1f38be4ce17c6f2d1f77, keeps full_proof_accepted=false. The manuscript proves a qualitative density-only LP limit from a sharp Gaussian auxiliary. This note establishes a stronger finite disk estimate from the same explicit hypothesis, with two retained nonnegative defect channels and an O(1/R) *geometric* boundary cost. It does not validate the manuscript's finite interpolation checker or its infinite correction, and does not claim novelty relative to all literature. Current controls separated from frozen science. Global P000 original blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc and ACTIVE worldview machine blob 739bec415eb8e0772cce0b015232ef6eddead908 read. External coordinates remain external, not a native plane.

## 1. Main conditional theorem

Let k(x)=exp(-pi alpha |x|^2), alpha>0, and A the unit-covolume triangular lattice with b=sqrt(3)/2 and squared radii (m^2+mn+n^2)/b. Assume a real even Schwartz function f satisfies f<=k, hat f>=0 and sharp contacts f(v)=k(v) for nonzero v in A, hat f(w)=0 for nonzero w in A*. Fourier convention exp(-2 pi i x dot xi). Define a=hat f(0). Poisson gives E_A=sum_{v in A minus 0} k(v)=a-f(0)>0. Fourier inversion and hat f>=0 give f(0)>=0, hence a>0. No sharp minorant existence proof is asserted here.

For any finite set X of N>=1 distinct points in B_R, R>=1, put M_X(xi)=sum_{x in X} exp(2 pi i x dot xi), rho=N/(pi R^2), and E_X=N^{-1} sum_{x!=y} k(x-y) (ordered pairs). Choose any sufficiently small epsilon>0 with hat f>=a/2 on B_epsilon. Define
D_X=N^{-1} sum_{x!=y} (k-f)(x-y),
S_X(epsilon)=N^{-1} integral_{|xi|>epsilon} hat f(xi)|M_X(xi)|^2 dxi.
Both are nonnegative. There exists an explicit finite constant C=C(f,epsilon) independent of R,N,X such that
E_X-E_A >= D_X+S_X(epsilon)+a(rho/(1+C/R)-1).       (1)
In particular E_X >= E_A-a( |rho-1|+C/R), and if E_X<=E_A+eta (eta>=0),
D_X+S_X(epsilon) <= eta+a(|rho-1|+C/R).              (2)
Thus even without a translated-disk density bound or minimum separation, a finite window retains both real-space pair gaps and spectral gaps with only the actual density discrepancy and an O(1/R) geometric boundary cost. The O(1/R) is not a claim about the convergence rate of rho, for which centered density alone supplies no rate.

## 2. Construct a bandlimited majorant with only boundary-order cost

Choose a real even nonzero smooth nonnegative bump h with support in B_{epsilon/2}; let K=|inverseFourier(h)|^2 / integral |inverseFourier(h)|^2. K is a nonnegative Schwartz probability density; hat K is supported in B_epsilon (product-convolution identity), K(0)>0. Put p=4 (any p>2 works), m=int_{|z|<=1}K(z)dz>0, T=sup_{d>=0}(1+d)^p int_{|z|>d}K(z)dz<infinity, c=2^p T/m, G=||grad K||_1. Here the vector gradient norm is Euclidean pointwise. Let
w_R(y)=(1+||y|-R|)^{-p},
u_R=1_{B_R}+c w_R, phi_R=u_R*K.
phi_R is real even, bandlimited to B_epsilon, in L1 and L2; it is continuous by convolution, and its transform is integrable by compact support and boundedness. Fourier inversion is consequently valid at every point.

For x in B_R set d=R-|x|. If |z|<=d then x-z in B_R by triangle inequality, so
1-(1_{B_R}*K)(x) <= int_{|z|>d}K(z)dz <= T(1+d)^{-p}.
The function y -> ||y|-R| is 1-Lipschitz. For |z|<=1, w_R(x-z)>=(2+d)^{-p}>=2^{-p}(1+d)^{-p}. Consequently c(w_R*K)(x)>=T(1+d)^{-p}. Adding proves phi_R(x)>=1 for every x in B_R, including the boundary. The correction is distributed in a collar with a decaying weight, rather than inflating the entire disk and paying a global tail loss.

Radial integration gives W_R=||w_R||_1 <=2 pi [2R/(p-1)+1/((p-1)(p-2))]. Indeed the inside integral is bounded by R int_0^R (1+t)^(-p)dt and the outside integral equals R/(p-1)+1/((p-1)(p-2)). For R>=1 set W=2 pi[2/(p-1)+1/((p-1)(p-2))], so W_R<=WR; also ||w_R||_2^2<=W_R. Young's inequality with ||K||_1=1 yields
||phi_R||_2^2 <= ||u_R||_2^2 <= pi R^2+(2c+c^2)WR.
For the derivative, grad(1_{B_R}*K) equals convolution of the distributional gradient of the indicator, a vector boundary measure of total variation 2 pi R, with K. Its L1 norm is <=2 pi R; the alternative convolution with grad K gives L-infinity norm <=G. Therefore squared L2 norm <=2 pi R G. Young gives ||grad(w_R*K)||_2<=G||w_R||_2. The squared norm of a sum is bounded by twice the sum of squared norms, so
||grad phi_R||_2^2 <= (4 pi G + 2 c^2 W G^2)R.
These bounds count the retained collar contribution; no unbounded-domain error is omitted.

## 3. Weighted Fourier Cauchy–Schwarz

Let H=sup_{|xi|<=epsilon}||Hess hat f(xi)||_op. Evenness gives grad hat f(0)=0, so |hat f(xi)-a|<=H|xi|^2/2. On the chosen ball, hat f>=a/2 implies
1/hat f(xi) <= 1/a + H |xi|^2/a^2.
Parseval and the gradient identity give
J_R = integral_{B_epsilon} |hat phi_R|^2 / hat f
<= ||phi_R||_2^2/a + H||grad phi_R||_2^2/(4 pi^2 a^2)
<= pi R^2/a + L R,
L=(2c+c^2)W/a + H(4 pi G+2 c^2 W G^2)/(4 pi^2 a^2).
All constants finite, nonnegative; let C=aL/pi. Since phi_R>=1 on X, Fourier inversion yields integral M_X hat phi_R = sum_X phi_R >=N (evenness makes the sign convention immaterial). Weighted Cauchy–Schwarz, using support B_epsilon and its positive hat f, now gives
N^2 <= (integral_{B_epsilon} hat f |M_X|^2) J_R.
Divide by N and use the denominator bound to get low-frequency weighted mass >=a rho/(1+C/R). This avoids replacing hat f by its minimum on a shrinking frequency ball, which would introduce a curvature loss unrelated to boundary size.

Exact Fourier inversion on the finite pair sum gives
E_X = D_X + N^{-1} integral hat f |M_X|^2 - f(0).
Subtract E_A=a-f(0), separate B_epsilon and its complement, and substitute the lower bound. This proves (1). For nonnegative rho, 1-rho/(1+C/R)=(1+C/R-rho)/(1+C/R)<=|1-rho|+C/R. Equations (1) and (2) follow, also for rho greater than one.

## 4. Consequences and the periodic zero-defect identity

Suppose a locally finite centered-density-one configuration has a sequence R_j->infinity with E_{X_j}->E_A, where X_j=C intersect B_{R_j}. Equation (2) (eta=max(0,E_{X_j}-E_A)) gives D_{X_j}->0 and S_{X_j}(epsilon)->0. Any compact set U of nonzero real-space displacements with inf_U(k-f)=delta>0 therefore has o(N_j) ordered pairs in U; indeed its pair count/N_j <=D_{X_j}/delta. Any compact frequency set V away from zero with inf_V hat f=gamma>0 has N_j^{-1} int_V |M_{X_j}|^2 ->0; choose epsilon smaller than dist(V,0), then bound by S/gamma. This is a necessary local contact and spectral concentration condition along an energy-minimizing subsequence, not a sufficient crystallization theorem, and not a claim of convergence along all R without an energy hypothesis.

For a periodic configuration X=union_i (x_i+Lambda) with N distinct motif representatives modulo a full-rank lattice Lambda of covolume N, put S(w)=sum_i exp(2 pi i w dot x_i). Its ordered energy per particle includes all differences x_i-x_j+lambda except the exact self term i=j,lambda=0. By Poisson periodization (Schwartz absolute convergence),
E_periodic-E_A = (1/N) sum_{i,j,lambda}' (k-f)(x_i-x_j+lambda) + (1/N^2) sum_{w in Lambda* minus 0} hat f(w)|S(w)|^2.      (3)
The coefficient is 1/(N covol Lambda)=1/N^2; the zero frequency term is exactly a since S(0)=N. Both summands are nonnegative. Thus equality holds iff every actual nonzero displacement is a contact of k-f and every nonzero reciprocal mode with nonzero S(w) lies in the zero set of hat f. No assertion that these zero sets equal precisely the triangular lattice shells; extra zeros and possible motif cancellations are explicit remaining issues. Using merely Fourier support or unlabeled pair support without multiplicities would not preserve (3).

## 5. Reference interval and continuation

The earlier exact P_H<=E_A<=P_H+B_H gives a checkable target without identifying the unknown auxiliary's pointwise defect magnitudes. If E_X is known and f,epsilon,C are bounded, then (1) gives
D_X+S_X(epsilon) <= E_X-P_H+a(1-rho/(1+C/R)).
An upper approximation to E_X and a lower approximation P_H suffice; the prior tail B_H bounds the additional slack in this use of P_H. In the periodic case E_periodic-P_H bounds both exact channels in (3). At alpha=1 the prior H=6 reference interval is [0.1595952669639283657699920515700208819451634, 0.1595952669639283657699920515700208819451653], copied from the fixed predecessor, not recomputed here.

Evidence: complete author analytic proof of the finite-window lemma and conditional consequences, using explicit positive kernel, collar bound, weighted Fourier Cauchy–Schwarz, and Poisson normalization. No numeric constant C for a particular f has been evaluated; no checker execution, numerical experiment, formal verification, independent review, or native BRC claim. The main finite-window lemma is valid for every f meeting its hypotheses; application to each alpha depends on the external construction. General density convergence without quantitative rho is not claimed. The next substantive step: obtain certified a, epsilon and Hessian bounds from the actual corrected auxiliary, with pointwise positive-gap lower bounds on chosen compact annuli, to turn the conditional ledger into quantitative structural exclusion of noncontact displacement and reciprocal modes. A separate proof is needed to infer rigidity or characterize all minimizers; the zeros and motif cancellations cannot be silently discarded. Mother OPEN, current unit COMPLETE at analytic conditional scope. Activity association pending; no protected run or Task modified.
