# Author cross-check: actual critical half-cutoff triprimes

Date: 2026-12-08. Checker: /root/layer_generating, same author team.
This is not an independent Review or a formal checker result.

Read critical/TRUE_LOCAL_INVERSION.md and the complete
critical/CRITICAL_HALF_COMPLETE_TRIPRIMES.md. No numerical script was rerun.

## Exact local inversion

The inverse Euler convolution is finite on the actual \(h_{y/m}\) side.
Extending the analytic approximation to \(y/m<1\) before replacing the
sum by convergent infinite constants is necessary and is explicitly paid.
The local zeroth mass is \((p-1)/p\), and its signed logarithmic mass
is that mass times \(-\log p/p\). Consequently the surviving normalized
constant is \(+\sum_{p\mid d}\log p/p\), with the stated sign.
The absolute \(1/4\)-weighted geometric factors converge for \(p\ge3\);
their product is uniformly bounded for a fixed number of factors.

## Cutoff shell and small factors

The odd complement identity makes the full logarithmic source vanish at
the exact parameter \(1/2\). Moving from \(\sqrt n\) to \(\lfloor\sqrt X\rfloor\)
for \(n\in[aX,bX]\) therefore costs \(O(1)\) per distinct triprime.
This includes sources on the cutoff and is the reason that the bad-shell
count is not multiplied by an additional \(L\).

A true divisor in \([R/T,TR]\) is either a prime in that shell or has a
complementary prime in an enlarged constant multiple of the shell.
The shell has reciprocal prime mass \(O((1+\log T)/L)\).
For each such prime, the remaining semiprime count is
\(O((X/p)\log L/L)\). Thus (3.2) has the required order.

Outside the shell, the active divisor set agrees with \(d<\sqrt n\),
and each active argument \(R/d\) exceeds \(T=L^{16}\).
The aggregate analytic tail is therefore \(O(X(\log L)^2/L^5)\).
The local inverse correction is \(O(\log L/L)\) per source, giving
\(O(X(\log L)^3/L^2)\), which is \(o(X/L)\).

## Repetitions and the central measure

For \(p^2q\) with sufficiently small \(p\le cX^{1/4}\), \(q>R\);
the exact interval identity reduces the coefficient to \(O(1+\log p)\).
The remaining prime count contributes the additional \(1/L\), so the
prime tail \(\sum_{p>z}(1+\log p)/p^2\) is paid at \(O(X/L^2)\).
For the complementary \(p\) range, even the integer bound
\(\sum_{p>cX^{1/4}}X/p^2=O(X^{3/4})\) suffices after multiplying by \(O(L)\).
This includes cubes and does not silently remove repeated factors.

In the central domain with minimum prime \(p\le X^\delta\), the
middle prime lies between constant multiples of \(\sqrt X/p\)
and \(\sqrt{X/p}\). Both middle and largest prime have logarithm
comparable to \(L\). The resulting reciprocal interval mass
\(O((1+\log p)/L)\) is precisely what makes (5.3) tend to zero after
normalization by \(X/L\) and then \(\delta\downarrow0\).

The stated Jacobian is exact: in logarithmic variables its determinant
is \((\log n)^2\). After dividing by the three prime logarithms this
leaves \(X/[(L+\log u)\alpha_1\alpha_2\alpha_3]\).
The unordered central integral is \(\pi^2/12\), consistently retaining
the factor \(1/6\). The two elementary integrals in its evaluation are
\(\zeta(2)\) and \(\zeta(2)/2\).

## Original kernel and integer pairing

Substituting the two original kernel moments gives (1.3).
Integrating its coefficient against the outer window and using
\(\int\chi=3/4\), \(\int\chi\log t=3\log2/4-7/16\) reproduces
the mixed constant in (6.2).

The new absolute source masses are \(A_P=O(X)\) and \(A_3=O(X/L)\).
Using these, rather than the different \(r=2/3\) source-square estimate,
correctly pays the integer transfer at \(O(1/(XL))\).
For clarity the displayed constant \(73/4\) belongs to the bilinear
pairing; the twice-mixed block has twice that constant, with the same
order. The branch author accepted and incorporated this presentation
clarification into the current manuscript, without changing the proof
or rerunning its unchanged certificate.

The proof establishes the claimed complete \(X/L\) triprime term.
It does not infer an RH-level joint budget from the vanished \(X\)
coefficient, and does not transfer all \(r=2/3\) interfaces automatically.
