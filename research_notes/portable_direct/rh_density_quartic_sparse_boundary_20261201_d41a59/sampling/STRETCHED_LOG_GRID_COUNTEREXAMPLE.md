# A same-kernel stretched-log grid counterexample for the general source class

Date: 2026-12-01. Author contribution: `/root/same_kernel_sparse`, shared-context author collaboration; no independent Review or canonical Task disposition.

## Scope and result

This is a theorem about nonnegative masses at every positive integer, with the original complete integer background and the original kernel. The masses constructed below are not ordinary-prime masses. It therefore does not disprove a sampling criterion for the actual prime source. It proves that the already-used general spectral assumptions, including meromorphy on the real axis, do not alone yield the proposed stretched-log sampling extension.

Retain

\[
\Omega_x(t)=\begin{cases}2-2x/t,&x<t\le2x,\\4x/t-1,&2x<t<4x,\\0,&\text{otherwise},\end{cases}
\quad G_a(x)=\sum_{n\ge1}(1-a_n)\Omega_x(n),
\]

and its Mellin multiplier

\[
K(s)=\frac{(2^s-1)(2^s-2)}{s(s-1)}.
\]

There is a sequence of nonnegative masses \(a_n\), with any prescribed finite nonnegative prefix and eventually rational \(a_n\in[1/2,3/2]\), such that:

1. At every sufficiently large dyadic window, all the log-midpoint samples with
   \[
   m_k=2^{\lfloor\sqrt{k}\rfloor},\qquad
   y_{k,r}=2^{k+(2r+1)/(2m_k)}\quad(0\le r<m_k)
   \]
   satisfy \(G_a(y_{k,r})>0\). The same holds after rounding to the previous square-root integer grid.
2. There are arbitrarily large real \(x_j\) with \(G_a(x_j)<0\) and
   \[
   \lim_{j\to\infty}\frac{\log(-G_a(x_j))}{\log x_j}=\frac34.
   \]
3. Its Mellin transform is meromorphic on \(\Re s>-1/4\), holomorphic at every real \(s>1/2\), and has nonzero poles at a conjugate/reflection-symmetric discrete spectrum. Every spectral multiplicity is one and its counting function obeys \(N(T)\ll T\log(2+T)\).
4. The rightmost spectral real-part supremum is \(\Theta=3/4\), and no pole attains it.

Thus the sampled negative budget is eventually exactly zero while negative peaks of exponent approaching \(3/4\) persist. The obstruction is not fixed finite sampling: the number of nodes tends to infinity as \(\exp(c\sqrt{\log X})\).

## 1. A lacunary spectrum with bounded real parts

Write \(h=\log2\). For \(j\ge1\), set

\[
L_j=4^j,\quad M_j=2^{L_j},\quad
\gamma_j=\frac{2\pi M_j}{h},\quad
\beta_j=\frac34-\frac{2^{-j}}8,
\]

and use the quartet

\[
\mathcal Q_j=\{\beta_j+i\gamma_j,\ \beta_j-i\gamma_j,
\ 1-\beta_j+i\gamma_j,\ 1-\beta_j-i\gamma_j\}.
\]

Define the same-kernel spectral response

\[
S(x)=\sum_{j\ge1}\sum_{\rho\in\mathcal Q_j}K(\rho)x^\rho.
\tag{1}
\]

This converges absolutely and locally uniformly for positive \(x\). Indeed the real parts lie in \([1/4,3/4]\), while \(|K(\rho)|\ll\gamma_j^{-2}\), and the frequencies are strongly lacunary. The counting function is even \(O(1+\log\log(2+T))\).

For these frequencies \(2^\rho=2^{\Re\rho}\) is positive real, so

\[
K(\beta+i\gamma)
=\frac{(2^\beta-1)(2-2^\beta)}{(\beta+i\gamma)(1-\beta-i\gamma)}.
\tag{2}
\]

Its real part is positive. Uniformly for our real parts, the elementary bounds

\[
10^{-4}2^{-2L_j}\le\Re K(\rho)\le|K(\rho)|\le2^{-2L_j}
\tag{3}
\]

suffice. For example, \(9/8<2^\beta<7/4\) implies
\((2^\beta-1)(2-2^\beta)>1/32\); writing
\(A=\gamma^2+\beta(1-\beta)\) and \(D=\gamma(1-2\beta)\),
\(\Re[\rho(1-\rho)]^{-1}=A/(A^2+D^2)>1/(3\gamma^2)\).
Finally \(8<2\pi/h<10\). These give a lower bound \(1/9600\), stronger than the lower constant in (3).

## 2. Every stretched-log midpoint is eventually positive

Let \(\ell_k=\lfloor\sqrt{k}\rfloor\) and \(u=k+(2r+1)/(2m_k)\).
For every mode with \(L_j\ge\ell_k+1\),

\[
e^{i\gamma_j h u}
=\exp\left(2\pi i\,2^{L_j-\ell_k-1}(2r+1)\right)=1.
\tag{4}
\]

All such modes are exactly aliased to a positive real contribution, including their reflected partners. This statement is uniform over the entire finite sample set.

Only modes with \(L_j\le\ell_k\) can contribute negatively. For their right-half-plane terms,

\[
\beta_j\le\frac34-\frac1{8k^{1/4}}.
\]

Using \(\sum_j2^{-2L_j}<1\), their total absolute contribution is at most

\[
2\,2^{(3/4)(k+1)-(1/8)k^{3/4}}.
\tag{5}
\]

All reflected terms, if conservatively counted regardless of their sign, have total absolute value at most \(2\,2^{(5/16)(k+1)}\).

Choose \(j=j(k)\) with

\[
k^{2/3}\le L_j<4k^{2/3}.
\]

For large \(k\) this is an aliased positive mode. Its conjugate pair contributes at least

\[
\frac1{5000}\,2^{(3/4)k-9k^{2/3}}.
\tag{6}
\]

Indeed \(2L_j<8k^{2/3}\) and
\((k+1)/(8\sqrt{L_j})\le k^{2/3}/4\). The lower bound (6) eventually dominates (5) and the reflected bound. Hence, uniformly in \(r\),

\[
S(y_{k,r})\ge\frac1{10000}\,2^{(3/4)k-9k^{2/3}}>0
\tag{7}
\]

for all sufficiently large \(k\). The numerical constants are intentionally loose. For the spectral comparison alone, one may take an explicit very large starting window such as \(k\ge2^{84}\); the later source discretization introduces only a decaying error.

## 3. Explicit negative peaks between the samples

Let

\[
q_j=32\,8^j,\qquad
\delta_j=2^{-L_j-1},\qquad x_j=2^{q_j+\delta_j}.
\tag{8}
\]

At this point the \(j\)-th mode has phase \(-1\), while all later modes have phase \(+1\). The phase of earlier modes need not be used: absolute bounds suffice.

Put

\[
E_l(q)=\beta_l q-2L_l.
\]

At \(q=q_j\),

\[
E_j(q_j)=\frac34q_j-6L_j.
\tag{9}
\]

For \(l=j-r<j\), exact subtraction gives

\[
E_j(q_j)-E_{j-r}(q_j)
=L_j\{4(2^r-1)+2(4^{-r}-1)\}\ge\frac52L_j.
\tag{10}
\]

For \(l=j+r>j\),

\[
E_j(q_j)-E_{j+r}(q_j)
=L_j\{4(2^{-r}-1)+2(4^r-1)\}
\ge4L_j4^{r-1}.
\tag{11}
\]

The small factor from \(\delta_j\) is bounded by 2. Consequently the sum of all other right-half-plane conjugate pairs is bounded by

\[
4\left((j-1)2^{-(5/2)L_j}+2^{1-4L_j}\right)2^{E_j(q_j)}.
\tag{12}
\]

The reflected terms are bounded by \(2\,2^{(5/16)(q_j+1)}\). Both bounds are negligible relative to the negative main pair, whose magnitude is at least \(2^{E_j(q_j)}/5000\). Thus for sufficiently large \(j\),

\[
S(x_j)\le-\frac1{10000}\,2^{(3/4)q_j-6L_j}.
\tag{13}
\]

The upper bound \(|S(x)|\ll x^{3/4}\) and \(L_j/q_j=2^{-j}/32\to0\) prove the claimed negative-peak exponent.

## 4. Return to a full nonnegative source on integer locations

The following construction avoids differentiating a non-absolutely-convergent density series. Define the continuous cumulative defect

\[
B(t)=\sum_{j\ge1}\sum_{\rho\in\mathcal Q_j}\frac{t^\rho}{\rho},\qquad t>0.
\tag{14}
\]

Because \(\sum_j\gamma_j^{-1}<\infty\), this is a real, locally uniformly convergent series. Its increments over intervals of length at most one satisfy

\[
\sup_{|v-t|\le1}|B(v)-B(t)|
\ll t^{-1/4}\bigl(1+\log\log(3+t)\bigr),\qquad t\ge2.
\tag{15}
\]

For each spectral term, bound the increment both by the derivative estimate \(O(t^{-1/4})\) and by \(O(t^{3/4}/\gamma_j)\). Split the sum at \(\gamma_j=t\). There are \(O(1+\log\log(3+t))\) lower frequencies, and the lacunary upper tail has \(\sum_{\gamma_j>t}\gamma_j^{-1}\ll1/t\). The reflected terms satisfy the same bound.

For large integers set

\[
b_n=B(n)-B(n-1),\qquad a_n^{(0)}=1-b_n.
\]

Equation (15) gives \(b_n\to0\), so eventually \(a_n^{(0)}\in[3/4,5/4]\). If rational tail masses are desired, choose a positive dyadic rational \(a_n\) with

\[
|a_n-a_n^{(0)}|\le n^{-2}.
\tag{16}
\]

For all sufficiently large \(n\), these lie in \([1/2,3/2]\). Before that point, keep any prescribed finite nonnegative masses and fill any remaining finite segment with nonnegative masses. Such a finite change has no effect once the compact kernel support is beyond it.

Interpret the continuous integral against \(B\) by integration by parts,

\[
\int\Omega_x(t)\,dB(t):=-\int B(t)\partial_t\Omega_x(t)\,dt.
\]

Uniform convergence in (14) permits termwise integration. The same-kernel identity is

\[
\int\Omega_x(t)\,d(t^\rho/\rho)=K(\rho)x^\rho,
\]

so this integral equals \(S(x)\). The integer cumulative source is the step function \(B(\lfloor t\rfloor)\), up to a constant canceled by the compactly supported kernel. The total variation of \(\Omega_x\) as a function of \(t\) is 2. Therefore (15), integration by parts, and (16) give

\[
\boxed{G_a(x)=S(x)+O\!\left(x^{-1/4}(1+\log\log(3+x))\right).}
\tag{17}
\]

The rational-rounding contribution is \(O(x^{-1})\). This error preserves (7) and (13).

The source still has every integer as a background position. Only the scalar defect mass is changed; no composite or joint direction has been declared redundant. The scalar readout is the same already-declared auxiliary observation of the native X6 setting, not a replacement spatial model.

One may also retain any prescribed positive square-root bias: add
\(2c\sqrt t/K(1/2)\), with fixed \(c\ge0\), to \(B(t)\). This adds
\(c\sqrt x+O(x^{-1/2})\) to the integer response, keeps the masses eventually positive, and changes none of the sampled-positive or negative-peak conclusions. Its additional real Mellin pole is at \(s=1/2\), outside the required open real interval \(s>1/2\).

Since the masses are eventually bounded, \(G_a\) has a uniform Lipschitz bound for large real \(x\): away from its knots, \(|\partial_x\Omega_x(n)|\le4/n\) and the active source is \(x<n<4x\). Rounding a center by \(O(\sqrt x)\) therefore costs \(O(\sqrt x)\), which is negligible compared with the positive lower bound (7). Thus nearest-integer rounding and the previous square-root-grid rounding both preserve eventual sampled positivity.

## 5. Mellin poles, real-axis analyticity, and the unachieved supremum

Initially for \(\Re s>3/4\),

\[
\int_2^\infty S(x)x^{-s-1}\,dx
=\sum_j\sum_{\rho\in\mathcal Q_j}
\frac{K(\rho)2^{\rho-s}}{s-\rho}.
\tag{18}
\]

On every compact set avoiding the listed poles, the right side converges locally uniformly, since its far-frequency terms are \(O(\gamma_j^{-3})\). It is therefore a meromorphic continuation, with residue \(K(\rho)\ne0\) at each listed pole. There are no real poles. Equation (17) adds a function holomorphic on \(\Re s>-1/4\), so it cannot cancel any pole in \(\Re s>1/2\).

Thus this construction retains the exact properties used by the previous general analytic argument: absolute summability of kernel coefficients, conjugate/reflection symmetry, the zero-counting upper bound, real-axis holomorphy, and nonzero Mellin residues. It changes the source from actual primes, so it supplies a barrier for those assumptions rather than a statement about zeta zeros.

## 6. Extension to every fixed stretched-log exponent below one

The same method applies to \(m_k=2^{\lfloor k^a\rfloor}\) for each fixed \(0<a<1\). Choose \(q>0\) with

\[
p:=\frac1{1+q}>a,
\]

use \(L_j=R^j\) with a fixed integer power of two \(R>1\), and set \(\beta_j=\Theta-dL_j^{-q}\), with \(1/2<\beta_1<\Theta<1\). The coefficients remain comparable to \(2^{-2L_j}\).

Resolved modes have total magnitude at most
\(O(2^{\Theta k-d k^{1-aq}})\). Choose an aliased mode with \(L_j\asymp k^p\); it contributes positively at least \(c2^{\Theta k-Ck^p}\). The strict inequality \(1-aq>p\) follows from \(a<p\). Hence eventual positivity holds. At the central dominance windows

\[
k_j=\operatorname{round}\left(\frac{2}{dq}L_j^{q+1}\right),
\]

the cost function \(d k L^{-q}+2L\) has its strict minimum at \(L=L_j\). Fixed-ratio neighboring modes have gaps \(c_{q,R}L_j\), and the same half-period phase shift produces negative peaks with exponent approaching \(\Theta\). The integer-source return and Mellin proof are unchanged; for general \(\Theta\), the unit-increment and integerization error is \(O(x^{\Theta-1}(1+\log\log x))\), and its Mellin transform is holomorphic on \(\Re s>\Theta-1\).

This establishes a counterexample for every prescribed stretched-log rate. It does not establish a counterexample for every possible \(X^{o(1)}\) grid, such as \(m_k\approx\exp(k/\log k)\). The lacunary dominance construction itself encounters a potentially meaningful summability threshold there; no positive or negative theorem for that regime is claimed.

## Scientific dependency

The original kernel, its Mellin multiplier, and the finite-phase obstruction are from the fixed scientific source:

`awdawmip/enterprise-math@6ae1850089e8bcc735d70884b6abe5a585872a2f`,
`research_notes/portable_direct/rh_arbitrary_power_sampling_fourier_20261201_56ed42/arbitrary_power/ARBITRARY_POWER_SAMPLING.md`.

The new content here is the infinite lacunary spectrum, its growing-grid dominance proof, the explicit negative peaks, and the cumulative-defect return to eventually positive rational masses on the full integer population.
