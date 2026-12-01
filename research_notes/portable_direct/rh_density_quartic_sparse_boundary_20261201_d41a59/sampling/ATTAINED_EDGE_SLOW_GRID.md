# If the right spectral edge is attained, every growing log mesh detects it

Date: 2026-12-01. Shared-context author derivation; not an independent Review.

## Statement

Use the original fixed prime kernel and its already-proved expansion

\[
G(x)=\sum_\rho c_\rho x^\rho+O(\sqrt x),\qquad
c_\rho=m_\rho K(\rho),\qquad \sum_\rho|c_\rho|<\infty.
\]

Let \(\Theta=\sup_\rho\Re\rho>1/2\). Assume at least one zero has real part exactly \(\Theta\). Let \(m_k\to\infty\) be any sequence of positive integers, with no quantitative lower rate. In the window \(X_k=2^k\), use log midpoints

\[
y_{k,j}=2^{k+(j+1/2)/m_k}
\]

and round to the previous square-root integer grid, preserving multiplicity and weights \(1/m_k\). Then there are constants \(c,d>0\) and a set of window indices of positive lower natural density such that at least \(d m_k\) sample occurrences satisfy

\[
G(n_{k,j})\le-c\,n_{k,j}^{\Theta}.
\tag{1}
\]

Consequently the sampled negative-square budget has exponent

\[
\limsup_{k\to\infty}\frac{\log(1+\mathcal B_{k,-})}{\log X_k}=2\Theta-1,
\]

and is bounded below by a fixed positive multiple of \(X_k^{2\Theta-1}\) on a positive-density set of windows. The positive side has the same conclusions.

Thus under the explicitly stated attained-edge hypothesis, a mesh as slow as \(m_k=\lceil\log\log(k+3)\rceil\) already detects the off-critical edge. This is a conditional result for the actual prime kernel. It leaves the unachieved-supremum case open, which the companion general-source counterexample shows is a substantive distinction.

## Proof

Write \(t=\log x\) and split the zero series at the attained edge:

\[
e^{-\Theta t}G(e^t)=A(t)+r(t),\qquad
A(t)=\sum_{\Re\rho=\Theta}c_\rho e^{i(\Im\rho)t}.
\tag{2}
\]

The absolute coefficient sum implies uniform convergence of \(A\), hence uniform continuity and uniform almost periodicity. It also gives \(r(t)\to0\): each lower-real-part term tends to zero after normalization, and dominated convergence applies to the absolutely summable coefficient sequence. The \(O(\sqrt x)\) term vanishes because \(\Theta>1/2\). This argument does not require a spectral gap below \(\Theta\), nor finitely many zeros on the edge.

Conjugate symmetry makes \(A\) real. Its frequencies are nonzero and distinct after merging multiplicities. For every nontrivial zero \(\rho\), \(K(\rho)\ne0\): the numerator factors \(2^s-1\) and \(2^s-2\) can vanish only on \(\Re s=0\) and \(\Re s=1\), respectively, while \(0<\Re\rho<1\). Thus the attained edge contains a nonzero coefficient. Its Bohr mean is zero, and

\[
V:=\mathsf M(A^2)=\sum_{\Re\rho=\Theta}|c_\rho|^2>0.
\]

Put \(C=\sum_{\Re\rho=\Theta}|c_\rho|\), so \(|A|\le C\). If \(\mu=\mathsf M(A_-)=\mathsf M(A_+)\), then

\[
V\le C\,\mathsf M|A|=2C\mu,
\qquad \mu\ge V/(2C)>0.
\tag{3}
\]

Continuous functions of a uniformly almost periodic function possess their Bohr means. In particular this applies to \(A_-\) and \(A_-^2\), by uniform polynomial approximation on \([-C,C]\). Equation (3), Cauchy, and positivity yield
\(\mathsf M(A_-^2)\ge V^2/(4C^2)>0\).

For each window, uniform continuity gives

\[
\left|\frac1{m_k}\sum_j A_-(h(k+(j+1/2)/m_k))
-\frac1h\int_{kh}^{(k+1)h}A_-(t)\,dt\right|\to0,
\tag{4}
\]

where \(h=\log2\). This convergence is uniform with respect to the starting point of a window, because a single modulus of continuity works for every translate. Hence the Cesàro average of the discrete window means tends to \(\mu\).

Let \(a=V/(4C)\), and let \(p_k\) be the fraction of midpoint occurrences with \(A\le-a\). Pointwise,

\[
\frac1{m_k}\sum_j A_-(t_{k,j})\le a+C p_k.
\]

Thus

\[
\liminf_{K\to\infty}\frac1K\sum_{k\le K}p_k
\ge\frac{\mu-a}{C}\ge\frac{V}{4C^2}>0.
\tag{5}
\]

Set \(\delta=V/(4C^2)>0\) and \(d=\delta/2\). Since \(0\le p_k\le1\), the average of \(p_k\) over the first \(K\) windows is at most \(d+(1-d)\,\#\{k\le K:p_k\ge d\}/K\). Therefore (5) gives the explicit lower-density bound

\[
\liminf_{K\to\infty}\frac{\#\{k\le K:p_k\ge d\}}K
\ge\frac{\delta-d}{1-d}=\frac{\delta}{2-\delta}>0.
\]

On their indicated nodes, (2) gives \(G(y)/y^\Theta\le-a/2\) for all sufficiently large windows.

The already-established global Lipschitz bound \(|G(y)-G(n)|\ll|y-n|\) and square-root-grid rounding error \(|y-n|\le\sqrt{X_k}/2\) give

\[
|G(y)-G(n)|/X_k^\Theta\ll X_k^{1/2-\Theta}\to0.
\]

Also \(n/y\to1\) uniformly. After slightly reducing the constant, this proves (1). It remains valid when several midpoints round to the same integer, since the entire proof counts occurrences and retains their weights.

Each such node contributes \(G(n)_-^2/n\ge c^2 n^{2\Theta-1}\ge c^2 X_k^{2\Theta-1}\); a fixed fraction of nodes gives the asserted budget lower bound. The upper bound follows from \(|G(x)|\ll x^\Theta\). The positive side follows by replacing \(A\) with \(-A\).

## Exact scope of the advance

The previous fixed-power theorem treated every possible zero configuration, including an unachieved right edge. The present statement improves the allowed mesh growth only under an additional attained-edge condition. It does not assert that zeta's rightmost real-part supremum is attained. The companion construction shows why that condition cannot simply be dropped using only absolute spectral summability and real-axis Mellin holomorphy.

Dependency: `awdawmip/enterprise-math@6ae1850089e8bcc735d70884b6abe5a585872a2f`, `research_notes/portable_direct/rh_arbitrary_power_sampling_fourier_20261201_56ed42/arbitrary_power/ARBITRARY_POWER_SAMPLING.md`.
