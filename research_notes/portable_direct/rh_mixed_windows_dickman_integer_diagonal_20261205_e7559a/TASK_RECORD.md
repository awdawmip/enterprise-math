# Round 19 working record

Date: 2026-12-05, Asia/Hong_Kong. Executor: root / EM-DIRECT-E7559A.
Existing activity RA-D2F111EA1C0D4B1DBEFBC1B4 is continued from Round 18.
The fixed original kernel, all integer/composite sources, ordinary primes and
the existing P000 / Heartbeat X6 fixed-axis scalar observation remain the scope.

## New small prediction before expanding the diagonal transfer

For the single actual source n=6 on the closed integer window [2,4], the root
predicts the following before running an independent symbolic calculation:

- sum over j=2,3,4 of Omega_j(6)^2/j^2 = 1/6;
- its continuous integral is 19/18 - (4/3) log(2);
- its maximum on [2,4] is 1/9, attained at x=3;
- at height h=0 for Omega_x(6)/x, the superlevel interval has integer count
  minus length +1; at height h=1/6 it has count minus length -1.

The predetermined acceptance test is exact symbolic equality for the first
three values and exact rational equality for both superlevel discrepancies.
This probes the closed endpoints and the layer-cake bound needed by the new
integer diagonal transfer, not a universal analytic theorem. Prior valid
control and unaffected source evidence are reused; no old main is rerun.

Actual result: PASS. The independent symbolic antiderivative, direct rational
original-kernel values, and direct strict-superlevel counts agree with all five
predictions. The machine-readable record is preserved as `minimal_probe.json`.

## New diagonal implementation

The first complete generation of `integer_diagonal_certificate.json` passed
with status `PASS_EXACT_INTERVAL`. It covers 212 kernel-source cases, 1,908
rational level cases, and three actual composite-source windows. Single-run
cost: a mu/phi sieve through 10, 896 rational source values, 2,357 divisor
updates, 115 B-node observations, and 256 finite logarithmic series on 255
distinct rational arguments (including one log2 initialization).

No ordinary-prime G observation, prime log-weight prefix, zeta-zero query, or
archived main was executed. A later unified replay is counted separately.
The finite check supports the implementation; the written layer-cake and
asymptotic proofs carry their own all-parameter claims.

## Scope retained during the new extension

The positive outer-window theorem changes only the energy window weight. It
preserves the fixed original kernel, complete source, and prime arithmetic.
The primorial dispersion result is an exact weighted-divisor limit, not a
probabilistic assumption about actual primes. The remaining coprime-source
correlation bound, original mixed-hat deficit, and true skeleton anchors stay
open. No independent review or formal Result is registered in this round.
