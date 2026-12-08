# True local coprimality: the logarithmic constant and a uniform tail

This lemma uses the predecessor's proved estimate

\[
h_t=\sum_{m\le t}\frac{\mu(m)^2}{\varphi(m)}
=\log t+c_S+O(t^{-1/4})\quad(t\ge1),
\qquad c_S=\gamma_E+\sum_p\frac{\log p}{p(p-1)}.
\tag{1}
\]

Set h_t=0 for 0<t<1. Increasing the absolute constant in (1) gives

\[
|h_t-\log t-c_S|\le C_0t^{-1/4}\qquad(t>0).
\tag{2}
\]

Indeed, for t=e^{-u}<1, the needed bound follows from
\((u+|c_S|)e^{-u/4}\le 4/e+|c_S|\). This extension matters when the inverse
series has terms with m>y; those terms are not discarded without a payment.

For squarefree d let

\[
a_d(m)=\begin{cases}
\displaystyle\prod_{p\mid d}\left(-\frac1{p-1}\right)^{v_p(m)},
&\text{every prime factor of m divides d},\\
0,&\text{otherwise}.
\end{cases}
\]

The local factor identity
\((1+(p-1)^{-1}T)\sum_{k\ge0}(-T/(p-1))^k=1\)
gives the exact finite convolution

\[
h_y^{(d)}:=\sum_{\substack{n\le y\\(n,d)=1}}
\frac{\mu(n)^2}{\varphi(n)}
=\sum_{m\ge1}a_d(m)h_{y/m}.
\tag{3}
\]

Only m<=y contribute to (3). Assume every p|d is at least 3. The infinite
constant, logarithmic, and 1/4-weighted absolute sums all converge. Their
exact signed values are

\[
\sum_m a_d(m)=\frac{\varphi(d)}d,
\qquad
\sum_m a_d(m)\log m
=-\frac{\varphi(d)}d\sum_{p\mid d}\frac{\log p}{p}.
\tag{4}
\]

For the second identity use
\(\sum_{k\ge0}kx^k=x/(1-x)^2\), with x=-1/(p-1), and multiply the other
prime-local masses. Substituting (2) into (3), extending only the absolutely
convergent main terms, proves

\[
\boxed{
\frac d{\varphi(d)}h_y^{(d)}
=\log y+c_S+\sum_{p\mid d}\frac{\log p}{p}+E_d(y),
}
\tag{5}
\]

where, for all y>0,

\[
|E_d(y)|\le C_0 y^{-1/4} B(d),\qquad
B(d)=\prod_{p\mid d}
\frac{p/(p-1)}{1-p^{1/4}/(p-1)}.
\tag{6}
\]

The denominator is positive for p>=3. For any fixed j, squarefree d with
at most j prime factors has B(d)<=B(3)^j. In particular this is uniform as
the primes vary or tend to infinity. The empty product covers d=1.

Consequently the *actual* coefficient, retaining its inner coprimality, is

\[
\boxed{
\lambda_d=\mu(d)\left[
\log(R/d)+c_S+\sum_{p\mid d}\frac{\log p}{p}
\right]
+O_j((R/d)^{-1/4})\qquad(d\le R).
}
\tag{7}
\]

This improves an unsigned O((log R)/p) local deletion bound: after keeping
the local normalization d/phi(d), the surviving first correction is
log(p)/p. No coprimality condition is replaced by independence.

## Exact new finite slice

At d=15, y=30, the inverse support consists of
m=1,3,5,9,15,25,27. Combining the last two h_1 terms gives

\[
h_{30}^{(15)}
=h_{30}-\frac12h_{10}-\frac14h_6+\frac14h_3+
\frac18h_2-\frac1{16}h_1
=\frac{160733}{55440}.
\]

The direct restricted sum and the independently constructed inverse sum
were executed with exact rational arithmetic after the prediction was
recorded. This finite check is algebraic evidence; (2)--(7) are the uniform
written proof.

## Dependency and scope

The only substantive inherited analytic input is (1), proved and retained
in `recovered_round21/package/FULL_SEMIPRIME_ENTROPY_AND_SIGNED_BLOCKS.md`
§2 and its stated predecessor. This is an auxiliary scalar observation of
the unchanged ordinary-integer/prime sources. It changes no project
foundation, task status or formal review status.
