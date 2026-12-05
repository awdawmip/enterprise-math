# Round21 joint residual working record

Executor: joint_residual author branch under the existing EM-DIRECT-E7559A
directed activity. Frozen science: Round20 Source
97615c4bf1bcb59e2fd971c5eac726e1f0537b0c.
Current rules are inherited from the parent and cached under context/r21_rules.
Scope is the existing original scalar observer; every prime/composite source,
the original reciprocal kernel, and its actual endpoints are retained.

## New task slice predicted before execution

Let omega(v)=Omega_1(v), with the original two pieces on (1,2] and (2,4).
Put b=log(2). Predict the three source-shape logarithmic moments

- mu0=2b;
- mu1=5b^2-2b;
- mu2=(26/3)b^3-10b^2+4b.

Predict the generating function
M(s)=2(2^s-1)(2^(s+1)-1)/(s(s+1)), with removable singularities at0,-1.
The independent check integrates each original kernel piece times log(v)^j
for j=0,1,2 and compares exact simplified expressions, then checks the
generating-function rational identity and its first three coefficients.
The input has no prime prefix, original G query, or zero query.

For the residual decomposition, use symbolic inner products u=<P,P>,
v=<P,F>, w=<F,F>. The exact identity to check is
E_A-(<P,A>)^2/u = w-v^2/u for A=F-P, and
E_F = v^2/u + (w-v^2/u). Its nonnegativity and applicability are proved
in the text using Cauchy--Schwarz, not inferred from a finite example.

## Arithmetic input

Primary author paper Johnston--Yang, arXiv:2204.01980v2, Corollary1.2 and
Table1 first row were opened directly: theta remainder at all y>=2 is
at most9.40*y*log(y)^1.515*exp(-0.8274*sqrt(log(y))). Only its stated
bound and its all-fixed-log-order consequence are used. No best-current
comparison or finite-zero computation is introduced.

## Execution state

The declared slice executed once and passed every exact comparison.
The saved program is certify_joint_residual.py and its output is
joint_residual_certificate.json. It performed6 symbolic definite-integral
calls, no new prime or G data. Python3.12.16 and SymPy1.14.0 were observed.
The branch did not repeat the generation; any later root unified replay is
recorded by the root separately.

The manuscript derives explicit real-source PNT transfer, all fixed log orders,
strictly positive finite-order residual energy, a moving-order geometric-tail
payment, both integer versions and the exact amplitude/orthogonal decomposition.
One JavaScript string escape produced a form-feed instead of literal TeX
backslash-frac in formula(3.5); it was found and corrected before handoff.
This was a manuscript representation error; the independently computed coefficient
and the certificate were unchanged.
