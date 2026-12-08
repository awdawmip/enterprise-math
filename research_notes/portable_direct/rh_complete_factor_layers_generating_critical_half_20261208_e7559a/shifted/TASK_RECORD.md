# Fixed scalar shift of the square-root cutoff

2026-12-08. Author branch `/root/full_triprimes`, continuing the existing
EM-DIRECT-E7559A / TASK_RESEARCH author team. No new identity, shared Task,
formal Result or independent Review. Root owns publication.

Inputs: same-round `critical/CRITICAL_HALF_COMPLETE_TRIPRIMES.md` and
`critical/TRUE_LOCAL_INVERSION.md`, plus the exact primitive intervals already
saved in `arithmetic/complete_triprime_certificate.json`.

Question: for a fixed real xi and R=floor(exp(xi)*sqrt(X)), can a scalar cutoff
shift remove the critical triprime mixed coefficient, and what actual
triprime energy remains after its optimal shift? Keep the original kernel,
actual inner coprimality, repeated factors, same roughness cutoff and all
actual source/observation domains. Do not claim a result for whole F or G.

## Predetermined smallest new exact slice

Before executing the new moment calculation, predict for s=log(2) and the
existing chi(t)=psi(t)-psi(2t):

- M0=integral chi(t) dt = 3/4;
- M1=integral chi(t) log(t) dt = 3s/4-7/16;
- M2=integral chi(t) log(t)^2 dt = 9s/8-3s^2/4-35/96;
- V=M2-M1^2/M0 = 2s-3s^2/2-119/192.

Compute these independently by integrating each polynomial monomial times
log(t)^k and evaluating the endpoints 1/2,1,2 as exact polynomials in s.
Mismatch blocks the affected coefficient extension until resolved.

Expected mixed zero: xi*=-c_S-19/24+7s/4. Expected minimized limiting energy
coefficient: zeta(2)^2*s^2*V, which equals pi^4*s^2*V/36 and is positive.
The primary quantifier is infimum over fixed real xi of the limiting
coefficient. Compact-uniform extensions require an explicit written payment
of the shifted divisor shell and repeated-factor constants.
