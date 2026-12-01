# BRC H5: sign-count identifiability and sharp terminal moment hierarchy

Date: 2026-12-02 (Asia/Shanghai). Mother: BRC-BASELINE-RESIDUAL-LAWS.
Author: ChatGPT portable TASK_RESEARCH, worker 6aca19ad73b48191855f3936035e18f4, platform run cee30eb7-f98c-8326-b704-227569fcd3ab. Native researcher identity unconfirmed; no protected Task/CLAIM/Result or independent review claimed.
Status: AUTHOR_ANALYTIC_PROOF / NOT_REVIEWED / NATIVE_RUNTIME_NOT_RERUN.

## Source and exact scope
- Frozen publication: 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-BRC-BASELINE-RESIDUAL-20261002/TP2-20E37C57649A74D4E563.json (blob dd4e0748ff34412f4a0a6da510900c6074ed5234).
- Frozen taskbook: same commit, research_tasks/BRC_BASELINE_RESIDUAL_HIDDEN_RESIDUAL_20261003.md (blob fc202b00ad9cf581f0ce42e99e499381ca9538f2).
- Prior frontier: b61af8438886a3c1eb8ff53297447837bd2ee507:experiments/brc_hidden_residual_20261003_fca717/REPORT.md and HIDDEN_CORRELATED.md (blobs 0174db552e300d1bb3af26f7c8654250b608092e and e2a48f9d3bc1e335360f24c8932cfbeda329789a).
- Actual BRC carrier: 4ef1370c5dfa5fa20ade50906e1df1c544515cfc:src/enterprise_math/brc_transport.py (blob be1debe367263931bd5e93fd750be3ed54624fe1), Affine.then, EffectHistogram.from_terms/then/alternatives/evaluate.
- Current rules: docs/PORTABLE_RESEARCH_PROTOCOL.md, docs/HEARTBEAT_BRC_ONLY_ARITHMETIC.md, research_constraints/heartbeat_brc_only.json, docs/RESIDUAL_FIRST_RESEARCH_CONSTRAINT.md. P000 original and startup projection read with matching canonical digest.

Reuse exactly the H5 model: six axes, independent uniform I_t in {1,...,6}, independent of the entire sign word epsilon_t in {-1,+1}. X_n=sum epsilon_t e_{I_t}, S=sum epsilon_t, P5=I-J/6, H=P5 X_n. The frozen Markov cases remain unchanged. The theorem also applies conditionally to arbitrary fixed words and mixtures of them under the same axis routing. Sharpness constructions below concern that larger mixture class, not a claim about sharp degree for the six frozen Markov parameters.

This is a symbolic identity of the existing positive-mass BRC translation packet and its terminal observer, not a physical propagation model, new kernel, classical comparison run, or new native experiment. H is a readout on the existing six components; it is not a cell or an additional native dimension.

## 1. Exact BRC terminal observer
For a fixed sign epsilon use the packet with six affine translations (I,epsilon e_i), each of mass 1/6 and multiplicity 1. This is the existing EffectHistogram representation; then multiplies weights and multiplicities and composes actions, alternatives adds terms. On this translation submonoid define the Laurent-polynomial readout Phi(E)=sum w*c*z^(6P5 b), for each term (w,Affine(I,b),c). All exponents integral. Because translations add, Phi(E.then(F))=Phi(E)Phi(F). Coalescence adds counts of identical terms and hence preserves Phi. Evaluation at the zero state followed by the scaled observer T=6H and total-mass aggregation gives exactly the coefficients of Phi. This is an observer homomorphism, not an assertion that branch identities or individual weight histograms can be discarded for other queries.

Write A(z)=sum_i z^(6e_i-1)/6 and B(z)=A(z^{-1}). For a sign word with a positive signs, its terminal mass Laurent polynomial is A^a B^(n-a). Thus if p_a=Pr(a), the terminal mass polynomial is G=sum_{a=0}^n p_a A^a B^(n-a). Order independence here is ONLY a theorem about the declared terminal mass readout under independent uniform axes.

## 2. Moment theorem
For two sign-count laws at a common n, the following are equivalent for every integer d>=0:
(i) all mixed terminal H moments of total degree <=d agree;
(ii) the marginal of H_1 has matching moments through degree d;
(iii) all moments of S through order min(n,floor(d/3)) agree.
In particular the entire one-coordinate terminal distribution determines the full sign-count law and hence the entire terminal hidden distribution. Conversely the count law determines that distribution.

Proof. In the formal power series ring over Q (or over R for arbitrary real mixing probabilities), set z_i=1+u_i, C=(A+B)/2, D=(A-B)/2. C(1)=1. D has no terms of degrees 0,1,2: the one-step centered translation vectors have zero mean and identical degree-two moments under sign reversal, and factorial-polynomial coefficients up to degree two depend only on these moments. D has order exactly three. Indeed restricting z_2,...,z_6 to 1, A=(z^5+5z^(-1))/6, B=(z^(-5)+5z)/6. With u=z-1, the cubic coefficients of A and B are respectively 5/6 and -35/6 by the formal binomial identity. Hence D has cubic coefficient 10/3. Define R=D/C; its order is three and its first-coordinate cubic coefficient is 10/3.

Define K_j(S)=[x^j](1+x)^a(1-x)^(n-a), S=2a-n, and M_j=E K_j(S). Direct finite factorization gives
G = C^n sum_{j=0}^n M_j R^j.
The signed difference D is solely an algebraic readout coordinate; it is not a signed BRC branch mass. The series are formal Laurent-polynomial expansions at the identity, not numerical dynamics, trigonometry, or a replacement evolution scheme.

The identity (1-x^2)F'=(S-nx)F for F=(1+x)^a(1-x)^(n-a) gives K_0=1, K_1=S and
(j+1)K_{j+1}=S K_j-(n-j+1)K_{j-1}.
Consequently K_j has degree j, leading coefficient 1/j!, and parity j. The first j+1 K polynomials form a triangular basis for all polynomials through degree j (j<=n).

Modulo total degree d+1, G depends only on M_j for 3j<=d. Conversely restrict to the first coordinate, divide by C^n, and compare coefficients of u^(3j) successively. Once lower M_i agree, the first difference at j contributes exactly (10/3)^j times the difference in M_j to degree 3j; terms with larger index have higher order. Thus equality of scalar coefficients to degree d forces equality of these M_j. Coefficients of z^T expanded at 1 are falling-factorial moments divided by factorials; the corresponding multivariate coefficients form an invertible triangular polynomial basis by total degree. Scaling T=6H is invertible for the moment comparisons. This proves (i)-(iii).

At d=3n we recover M_0,...,M_n, hence the moments of S through n. The n+1 possible S values are distinct; Lagrange interpolation recovers their probabilities. The same identification can be seen without moment inversion: the largest possible T_1 conditioned on a is n+4a and its mass is (1/6)^a(5/6)^(n-a)>0. In descending a order, subtract the already recovered larger-a distributions and use the next extreme atom. Both inversions prove exact uniqueness, not numerical conditioning or a low-cost implementation.

## 3. Sign-reflection symmetry and sharpness
If p_a=p_{n-a}, then M_odd=0. The information through degree d is exactly the first min(floor(n/2),floor(d/6)) moments of S^2, together with normalization. In particular full count-law identification needs at most degree 6 floor(n/2). This follows from the even K basis and the floor(n/2)+1 distinct values of S^2; n=0,1 in the symmetric case require only normalization. The previous symmetric six-order sensitivity is the j=2 case of the hierarchy, and the previous second/fourth-order universality is consistent with it. Those earlier formulas are not re-proved by a new native run.

The degrees 3n (general n>=1) and 6 floor(n/2) (symmetric n>=2) are worst-case sharp over the respective mixture classes.
General case: assign p_even(a)=2^(1-n) binom(n,a) on even a and zero otherwise, and p_odd analogously on odd a. Both normalize. Their difference annihilates polynomials of degree <n by the nth finite difference and is nonzero on degree n. By the theorem they match all H moments below degree 3n but not at 3n.
Symmetric case: put m=floor(n/2), x_i=(n-2i)^2, 0<=i<=m. Let c_i=1/product_{h!=i}(x_i-x_h). By leading-coefficient comparison in Lagrange interpolation, sum_i c_i x_i^k=0 for k<m and =1 for k=m. Perturb the uniform orbit masses by +/-delta c_i, where delta>0 is rational and small enough for all masses to stay positive. Split each nonzero orbit equally between its two reflected signs and keep the zero orbit as a singleton. These two symmetric laws agree through degree m-1 in S^2, differ at m, and hence agree on all H moments below degree 6m but differ at 6m. Realize both constructions as actual sign-word mixtures by selecting count then a word with that count, independent of axis routing. This proves a sharp information lower bound, not a computational complexity lower bound.

## 4. Boundary and next question
Only terminal count law is recoverable; permutations of a sign word cannot be distinguished by the terminal observer. For example (+,-) and (-,+) have identical terminal mass polynomials A B, while their first-step marginal differs (cubic coefficient of A-B is nonzero). The full ordered history or the last sign is still required for general path-dependent or next-step operations. Do not use this quotient as an unrestricted BRC state compression.

New scientific increment: exact all-degree identifiability, constructive scalar inversion, sharp moment cutoff in general and reflection-symmetric count-law classes. The proof is algebraic and complete at its stated scope; no new native numerical execution or independent review occurred. Targeted repository searches for "Krawtchouk hidden residual" and "H5 sign count identifiability" returned no matches; this is not a global novelty certification.
Next: quantify inversion stability and finite-precision cost for the scalar readout; distinguish arbitrary count-law recovery from the narrower frozen stationary Markov family. For path-dependent queries identify which extra ordered sign statistics are minimally sufficient. Do not repeat previous bounded simulations or this proof.
