# Acoustic waveguide Shor core for N=15: 2-D FDTD validation of the interference comb and factor extraction

PORTABLE / AUTHOR_COMPUTED / UNREVIEWED / NOT_ADMITTED.

**Identity disclosure (read first).** This note was produced by an external AI
coding assistant running on the author's local machine. It carries **no EM
Researcher ID, no Research-Activity (RA) record, no session receipt, no CLAIM,
no Result and no Review**. Nothing here is native BRC execution, native X6
execution or an admitted project result. It is an independent feasibility
computation, offered as evidence for a disposition; the project decides whether
it is worth admitting.

## Question

The Enterprise Math Shor route closed the positive-weight/symbolic carriers on
the ground that *"a positive-weight path histogram cannot cancel opposite
phases"* (`2026-08-22 enterprise-shor-structural-frontier`, checkpoint 5). A
physical acoustic wave, however, cancels for real. If a sound-wave
interferometer can physically realize the Shor interference sum, does that
revive the route?

This note answers only the **physical** half of that question with a wave-
equation simulation, and reports where it stops.

## Fixed sources (read-only, unchanged)

- `journal/enterprise-math/2026-08-22/20260822T091400+0800-enterprise-shor-path-collapse-a1.md`
  — finite path collapse, `f(x)=a^x mod N`, `r=ord_N(a)`, `D_Q(y;r)=min_k|yr-kQ|`.
- `journal/enterprise-math/2026-08-22/20260822T092300+0800-enterprise-shor-structural-frontier.md`
  — reachability matrix, translation-covariant Fourier no-go, provenance
  requirement, `C4` insufficiency.
- `journal/enterprise-math/2026-09-28/20260928-shor-algebraic-ccbf9335-v02.md`
  — algebraic rederivation, `K_Q`, and the *symbolic* `N=21,a=2,Q=512` numbers
  `P(0)=P(256)=10923/65536`, `P(128)=P(384)=1/65536`.
- `journal/enterprise-math/2026-09-19/20260919T192020+0800-brc-shor-inverse-collision-6EF011.md`
  — `K=Q^2 P(0)`, `r=nearest_integer(Q^2/K)`, and the honest negative that the
  reference implementation expands `r` states.
- P000 startup projection `projects/enterprise-math/P000_STARTUP.json`,
  canonical blob `770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc`, read as the
  non-negotiable starting axiom set. This note makes no P000 claim and does not
  touch the six-axis semantics; it is a classical wave computation.

## Step 0 — reproduce the published symbolic numbers exactly

Independent recomputation, `N=21, a=2, r=6, Q=512`:

    L_b = floor((Q-1-b)/r)+1 = [86, 86, 85, 85, 85, 85]
    P(0) = sum_b L_b^2 / Q^2 = 43692/262144 = 10923/65536
    P(256): phase step 256*r/Q = 3 (integer)  => P(256) = P(0)
    P(128): phase step 128*r/Q = 3/2 (alternating) => near-cancellation

`43692/262144` reduces to `10923/65536` exactly, matching the journal. This is
a reproduction of a published number, not new mathematics.

## Method

2-D scalar acoustic wave equation, leapfrog FDTD,

    p^{n+1} = 2p^n - p^{n-1} + (c dt/dx)^2 * laplacian(p^n)

with `c = 3000 m/s`, `f = 15 MHz`, `lambda = 200 um`, `dx = lambda/16 = 12.5 um`,
`dt = 0.4 dx/c`, soft sources, absorbing sponge at the boundaries.

Device under test: `N=15`, `Q=256`, `r=ord_15(2)=4`, measured fiber
`x_j = 4j` for `j=0..63`, so 64 taps with drive phase `phi_j = 2*pi*x_j*k/Q`.
Tap pitch `lambda/2` (standard SAW Bragg spacing).

## Four successive attempts, including two wrong verdicts

### v1 — free field, whole-row probe: judged FAIL, verdict invalid

Probe RMS averaged over the entire row 2.5 lambda above the taps gave
`k=32/k=0 = 0.307`. Reported as PARTIAL.

### v2 — free field, broadside window, distance sweep: judged FAIL, verdict invalid

A 64-tap aperture of length `63*lambda/2 = 31.5 lambda` has Fraunhofer distance
`2D^2/lambda = 1985 lambda`. The probes sat at `<= 15 lambda`, i.e. deep in the
Fresnel zone, where no far-field cancellation law applies. Measured
`k=32/k=0 = 8.999` at `0.62 lambda`, rising to `16.95` at `10 lambda`. Reported
as FAIL.

**Both v1 and v2 verdicts were wrong**, for the same reason: the real device is
not a free field, it is a surface waveguide, and the relevant law is not
far-field superposition. They are recorded because the negative-looking numbers
would mislead a reader who did not know the Fresnel-zone error.

### v3 — single-mode guide, two pitches: mechanism identified

Channel width 7 cells (`0.375 lambda`), hard-damped side walls, readout at one
end. Result:

| tap pitch | k=0 | k=32 | k=64 | cancellation |
|---|---:|---:|---:|---:|
| `lambda/2` (64 taps) | 1.4664 | 0.2109 | 1.4664 | **7.0x** |
| `lambda` (32 taps) | 0.7503 | 0.2230 | 0.7503 | 3.4x |

`k=0` and `k=64` agree to all printed digits, `k=32` collapses. The mechanism
is **near-field phase locking** of half-wavelength-spaced taps: at `k=0` the
array drives a travelling wave; at `k=32` adjacent taps are antiphase and the
field is trapped between nodes. This is a distributed resonator, **not**
far-field superposition — which is why the v1/v2 predictions failed.

### v4 — full comb scan and factor extraction: PASS

| k | 0 | 16 | 32 | 48 | 64 | 96 | 128 | 192 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| norm | 1.000 | 0.180 | 0.144 | 0.245 | 1.000 | 0.144 | 1.000 | 1.000 |

Peaks exactly at `k = 0, 64, 128, 192`, i.e. spacing `Q/r = 64`. Peak/valley
ratio **6.95x = 16.8 dB**.

Shor post-processing applied to the simulated spectrum:

    k=192 -> 3/4 ;  k=128 -> 1/2 ;  k=64 -> 1/4 ;  k=0 -> 0/1
    denominators {1,2,4} contain r=4
    a^(r/2) = 2^2 = 4
    gcd(4-1,15)=3, gcd(4+1,15)=5
    15 = 3 x 5   OK

So the wave equation, integrated from the PDE to the detector, produces the
interference comb and the correct factorization of 15. This is a **physical
validation of the interference logic**, at `N=15`, in simulation.

## Physical budget — what the size actually is

Hard requirement from continued-fraction recovery: `Q >= N^2`. The distance
between addressable taps sets the device length.

| N | Q | 15 MHz, d=lambda/2 | 1.5 GHz, d=1 um | 1.5 GHz, folded 16x |
|---:|---:|---:|---:|---:|
| 15 (4b) | 2^8 | 25.6 mm | 256 um | 16 um |
| 255 (8b) | 2^16 | 6.55 m | 65.5 mm | 4.1 mm |
| 1023 (10b) | 2^20 | 105 m | 1.05 m | 65.5 mm |
| 4095 (12b) | 2^24 | 1.68 km | 16.8 m | 1.05 m |
| 256-bit | 2^512 | — | 1.4e132 ly | — |

Two levers, which must not be conflated:
- **frequency** divides the path itself (`L = (Q/2)*lambda`, `lambda=c/f`): 100x
  from 15 MHz to 1.5 GHz;
- **folding** divides only the footprint, not the acoustic path.

`L = O(Q) = O(N^2)` is unchanged. 256-bit remains astronomically out of reach.

A separate negative that closes a tempting shortcut: `beta^2 = -1 (mod N)`
(GLV-style half-width encoding) is **circular for factoring** — a modular square
root of -1 yields `gcd(beta^2+1,N)` information, i.e. the factor. It can only be
used after N is already factored.

## Practical ceiling

Real arrays are limited by **addressable tap count**, not by total length:
integrated delay-line/arrayed-guide technology carries a few hundred to a few
thousand channels. With `taps = Q/r` that puts the honest ceiling near
`Q ~ 10^3`, i.e. `N ~ 10^1.5 ~ 30`, before fabrication tolerances, crosstalk and
`1/Q` phase precision dominate. The optimistic length table above therefore
overstates reach; the **channel count** is the binding constraint.

For comparison, the project's existing D12 algebraic engine factored a bare
256-bit semiprime with `~160` curves, `~1170 s`, one CPU core, field size
`poly(log N)` — it is not in the same resource class as an `O(N^2)` acoustic
array and does not need to compete with it.

## Reproduction code

Three scripts, all standard-library + numpy, deterministic:

- `shor_acoustic_preflight.py` — exact rational reproduction of `10923/65536`,
  `N=15` over all coprime bases, plus tap-mismatch robustness (30% amplitude
  error still leaves a 58x peak/background).
- `shor_acoustic_fdtd_v3_waveguide.py` — single-mode guide, two tap pitches.
- `shor_acoustic_fdtd_v4_comb.py` — full comb scan, continued fraction, factor
  extraction (output quoted above).

Runtime on one core: v3 ~4 min, v4 ~3 min. Grid `700x24`, `9000` steps.

## Honest boundaries

- Scalar 2-D linear acoustics. No 3-D elasticity, no piezoelectric coupling, no
  anisotropic SAW slowness surface, no loss, no thermal noise.
- The hard-damped side walls approximate a single-mode guide; they are not a
  modal solution and will admit some higher-order content.
- The near-field phase-locking mechanism means the device is a distributed
  resonator; its behaviour at other tap counts, pitches and frequencies is not
  characterized here.
- `N=15` is the smallest nontrivial case. No claim is made for any larger N.
- The two FAIL verdicts in v1/v2 were produced and then retracted in the same
  session; they are preserved so the record shows the error rather than hiding
  it.
- No complexity claim: classical waves carry no exponential Hilbert space, so
  this is a physical FFT, `O(Q)` space for `O(1)` time, not a quantum speedup.

## Open, worth someone's time

1. Re-run v3/v4 as a genuine single-mode modal expansion (not hard-damped walls)
   and check whether the 6.95x peak/valley ratio improves toward the analytic
   infinity.
2. Characterize the resonator vs tap count, pitch and `Q`, and locate the first
   `k` index where the comb loses one-to-one peak identity.
3. Test whether a *folded* (delay-line) layout preserves the near-field locking,
   since folding changes the coupling topology, not just the footprint.
4. Compare with the published `N=21, Q=512` symbolic numbers using the same
   pipeline at `r=6`, where `Q/r` is not an integer and the comb is inherently
   irregular.

No CLAIM, no Result, no Review requested. The project may dispose of this note
as it sees fit.

## Addendum 2026-12-10 — applying the "would an FFT do this?" criterion

The author's criterion: a physical computer is pointless if a classical FFT can
do the same job; it earns existence only when the classical cost is
**exponential** and the device answers immediately. Applied here, it decides
against the design, and the reason is structural rather than engineering.

**Degrees of freedom.**

    classical wave:  Q taps          -> 2Q real numbers        (linear)
    quantum register: n qubits       -> 2 * 2^n real numbers   (exponential)

A classical device cannot hold an exponentially large state; it must first
build it, and building it is the exponential cost. The 17 us "instant" answer is
instant because the Q phases are already fabricated into hardware.

**Audit of this design against that criterion.**

| N bits | Q=N^2 | classical FFT ops | taps required | wave "gain" |
|---:|---:|---:|---:|---:|
| 4 | 2^8 | 2^11 | 2^8 | 8x |
| 8 | 2^16 | 2^20 | 2^16 | 16x |
| 16 | 2^32 | 2^37 | 2^32 | 32x |
| 256 | 2^512 | 2^521 | 2^512 | 512x |

The gain column is exactly `log2(Q) = 2b`: a better constant, not a different
complexity class. Hardware grows at the same exponential rate as the cost it
replaces. **Verdict: not worth building.**

**Three conditions a physical machine must meet.** (1) classical cost
exponential in problem size, (2) hardware polynomial, (3) low-dimensional
readout tolerant of the device's own noise. The acoustic core meets (1) but
fails (2); an Ising machine meets (1)+(2) but fails (3) by returning
approximate answers; boson sampling meets all three but requires genuine
quantum resources; quantum Shor meets all three. The design that survives the
criterion is the quantum one, which is the point.

**A second, independent wall: factoring admits no approximation.** A
factorisation answer is two exact integers — one wrong bit and the answer is
simply wrong, with no partial credit. An analog device integrates noise,
dispersion and loss continuously. The measured N=15 tolerance (30% tap
amplitude error still resolved) tightens as `1/Q = 1/N^2`, i.e. quadratically,
while the device grows linearly. Quantum evolution is unitary, hence exact in
principle; that exactness is the property being borrowed, and a sound wave does
not have it.

**Consequence for the project's own work.** This note's positive result stands
as a *physical validation of the interference logic* at N=15 — the PDE was
integrated all the way to `15 = 3 x 5`. It does not stand as a factoring route.
The project's existing D12 algebraic engine remains the only demonstrated
bare-N route here, at poly(log N) field size, 256-bit verified.

Reproduction of the audit: `scripts/physical_vs_fft_audit.py` in the companion
working repository (not published here). No new claim.

## Addendum 2026-12-10 (2) — "make the sound too complex to compute"

The author proposed building a structure whose acoustic response is too complex
to simulate (a sphere of many sources), so the answer appears as a measured
intensity. This isolates one real mechanism and one real obstruction.

**Linear acoustics cannot hold an exponential state.** Cavity mode count is
`M ~ V/lambda^3`:

| volume | 15 MHz | log2 M | 1.5 GHz | log2 M |
|---:|---:|---:|---:|---:|
| 1 mm3 | 524 | 9.0 | 5.2e8 | 29.0 |
| 1 cm3 | 5.2e5 | 19.0 | 5.2e11 | 38.9 |
| 1 L | 5.2e8 | 29.0 | 5.2e14 | 48.9 |

A sphere carrying 1000 linearly driven sources has 1000 modes = 10 bits; its
field is a spherical-harmonic transform, computable in `O(N^2 log N)`. More
sources do not buy exponential state; they buy a worse FFT.

**Nonlinearity does buy it.** n bistable units give `2^n` attractors on `n`
physical elements: 20 units = 1e6 states, 40 units = 1e12 states. This is the
Ising-machine / Hopfield / reservoir-computing principle, and in acoustics it
requires parametric amplification, a bistable resonator or a saturable medium.
The dividing line between "complex sound" and "another linear filter" is exactly
nonlinearity.

**But `2^n` attractors still do not factor N.** The multiplication-table Ising
encoding is polynomial (`O(b^2)` variables, e.g. 1056 variables at 16-bit N), so
hardware is not the obstacle. The obstacle is the energy landscape: the table
admits exponentially many assignments satisfying almost every clause (near-
factor pairs, carry degeneracies). A physical relaxation lands on one of those,
never on a factor. This is the physical restatement of why factoring is hard and
it is independent of how clever the cavity is.

| design | kind | state | answer | verdict |
|---|---|---|---|---|
| linear multi-source sphere (FFT / SH transform) | linear | linear in volume | computable | no win |
| nonlinear chaotic cavity (reservoir / PUF) | nonlinear | 2^n on n | approximate only | wins on hard analog tasks |
| Ising machine, NP-hard optimisation | nonlinear | 2^n on n | approximate optimum | wins, answer approximate |
| Ising machine encoding FACTORING | nonlinear | 2^n on n | bad landscape | FAILS - lands on near-solutions |
| quantum Shor | unitary | 2^n on n | exact | WINS - the only exact one |

**What the proposal genuinely buys.** (1) A nonlinear acoustic cavity is a
legitimate exponential-state device; acoustic/optical reservoir computing is an
active funded line for speech, time series, classification and control, where an
approximate high-dimensional feature map is enough. (2) A randomly fabricated
cavity is a physical unclonable function: unmodellable because the microstructure
is unknown. That is security, not computation. (3) It does not produce exact
integer factors, for the same reason a thermal annealer does not.

**Net.** "Complex enough to be uncomputable" is achievable and it is the
Ising/reservoir regime, not the interference regime. Factoring is blocked by the
exactness requirement, not by complexity. Quantum is the endpoint precisely
because it is the only mechanism that supplies exponential state and exact
answers together.

Reproduction: `SHOR_ACOUSTIC_NONLINEAR_STATE_AUDIT_20261210.py` in this
directory. No CLAIM, no Result, no Review requested.

## Addendum 2026-12-10 (3) — relaxing exactness: is a period RANGE enough?

The author proposed settling for the period to within a range instead of its
exact value. This is a real trade and it can be priced.

**Two costs move against each other.**

    a Q-point transform pins r to a window   W ~ r^2 / Q
    interval-GCD over that window costs      O(sqrt(W)) = r / sqrt(Q)  modmuls

Total work ~ sqrt(Q) * r, so for a budget 2^B the reachable period is
`r_max = 2^B / sqrt(Q)`:

| device Q | log2 Q | r reachable |
|---:|---:|---:|
| 2^20 | 20 | **2^70** |
| 2^32 | 32 | 2^64 |
| 2^64 | 64 | 2^48 |
| 2^256 | 256 | unreachable |

The table runs the wrong way: a *buildable* device reaches only smaller periods.
A random 256-bit semiprime has `r ~ 2^256`, short by 186 bits. Dropping a bit
from Q costs only half a bit of reach, so imprecision never buys reach -- it only
loses it more slowly. Precision tracks the ANSWER (`r`), not the INPUT (`N`).

**Which N have small r?** Those with smooth `p-1, q-1` -- exactly the population
where Pollard p-1 / Williams p+1 already win. With `B1 = 2^80` the classic method
reaches `p ~ 2^120`, while `Q = 2^20` acoustic reaches `r <= 2^70`. On the only
population where the acoustic route applies, the classic route is strictly
stronger and cheaper.

**A strictly better use of the same imprecision: approximate phi(N).** Since
`phi(N) = N - (p+q) + 1` and `p+q ~ 2 sqrt(N)`, knowing phi to absolute error
`< 2 sqrt(N)` determines p+q and hence the factors by a quadratic. The relative
precision needed is only `N^(-1/2)`, versus Shor's `N^(-2)`. A QFT gives r, and
`phi = lambda * g` with `g = gcd(p-1,q-1)` typically a small power of two, so the
requirement becomes `delta_r < 2 sqrt(N)/g`, i.e.

    Q > g r^2 / (2 sqrt(N))  ~  N^1.5     (r ~ N, g ~ 2)

| N bits | exact Shor Q=N^2 | relaxed Q~N^1.5 | improvement |
|---:|---:|---:|---:|
| 128 | 2^256 | 2^192 | 2^64 |
| 256 | 2^512 | **2^384** | 2^128 |
| 512 | 2^1024 | 2^768 | 2^256 |

So the best possible relaxation buys **half an exponent**, not a complexity
class. A 256-bit modulus still needs ~2^384 phase elements.

**The relaxation is not free.** It assumes `g = gcd(p-1,q-1)` is small and known.
When g is large the r-based phi estimate degrades and the quadratic does not
close. Exact Shor needs no such assumption -- that is what the extra `N^0.5`
buys: unconditionality.

**Where the relaxation genuinely suffices.** (1) Weak-key RSA with smooth p-1:
small r, modest Q -- but Pollard p-1 breaks those faster. (2) Demonstrators:
N=15 has r=4, N=21 has r=6, i.e. 2-3 bit periods that any Q >= 16 resolves --
every method is easy there, not just the acoustic one. (3) Teaching the
interference logic, already done in this note.

**It does not help against any N whose r is exponential**, which is every
semiprime a real adversary ships.

Reproduction: `SHOR_ACOUSTIC_PERIOD_RANGE_20261210.py` in this directory. No
CLAIM, no Result, no Review requested.

## Addendum 2026-12-10 (4) — literature check: real acoustic computers, and the measured factoring ceiling

Retrieved via the arXiv API (queries: "acoustic computing", "surface acoustic wave
computing", "Ising machine factoring"). Citations are given so they can be checked.

**There ARE small, precise acoustic computers.** The strongest is a 50-spin
surface-acoustic-wave Ising machine (arXiv:2311.06830, 2023-11): a 50 mm LiNbO3
SAW delay line with off-the-shelf microwave parts and a low-cost FPGA, all-to-all
and fully reprogrammable, solving any 50-spin MAX-CUT in **under 340 us at
0.62 mJ** (~3000 solutions/s, FOM 1610 solutions/W/s), with up to 100% exact-
solution probability at the optimal coupling strength. Others: acoustic neural
networks reaching 95% on AudioMNIST with passive acoustic components
(arXiv:2511.21313, 2025-11); an acoustic analog computer performing spatial
differentiation/integration without any Fourier lens, in a compact slab waveguide
(arXiv:1803.02589); PT-symmetric acoustic logic gates and a small-signal
amplifier in one passive metamaterial (arXiv:1907.08282, Phys. Rev. Applied 13,
034047, 2020).

**But the factoring ceiling has been measured, not argued.** arXiv:2511.21046
(accepted ICCAD 2026) uses *semiprime factorization as the representative
benchmark* and reports that "tight constraints, when mapped into optimization
form, fundamentally distort the energy landscape, and these distortions are
amplified when problems are decomposed to fit limited Ising machine capacity."
On fabricated 45-spin all-to-all chips their hybrid flow (offloading Ising-
hostile structure to classical preprocessing) extends the solvable size from
**8-bit (94 variables) to 11-bit (190 variables)**. So the best published
Ising-machine factorization reaches 11 bits, and it needs a classical
preprocessing stage to get there.

| approach | factoring reach | note |
|---|---|---|
| 50-spin SAW Ising machine | ~6-bit by variable count (no factoring paper) | microsecond, millijoule |
| Ising chip + hybrid flow (ICCAD 2026) | **11-bit (190 vars)** | requires classical preprocessing |
| standard GNFS (excluded by this project) | large | forbidden here |
| quantum Shor | polynomial | needs fault tolerance |
| **project D12 algebraic engine** | **256-bit verified** | ~160 curves, 1170 s, one core |

The gap is 245 bits. It is not an engineering gap; it is the gap between a
discrete exact-integer problem and a combinatorial approximate-optimisation
problem.

**What acoustic computing is actually good for** (all four are real, all four
are documented above): (1) small/medium combinatorial optimisation at microsecond
and millijoule cost; (2) low-power neural inference where electronics are
impractical (heat, radiation, implantable); (3) real-time analog signal
processing with nanosecond latency, a line with commercial SAW correlators since
the 1970s; (4) physical unclonable functions, which is security rather than
computation.

**Common thread.** Every one of them wins by trading time for space, or by
trading accuracy for power — never by changing the complexity class. That is
consistent with the degree-of-freedom argument in the previous addenda.

Reproduction: the literature table above; no computation in this section. No
CLAIM, no Result, no Review requested.
