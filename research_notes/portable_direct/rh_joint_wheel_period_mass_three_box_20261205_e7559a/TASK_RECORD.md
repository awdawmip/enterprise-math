# Round 18 working record

Date: 2026-12-05, Asia/Hong_Kong. Executor: root / EM-DIRECT-E7559A.

The current task is continued from the frozen Round 17 source. Before expanding
new complex work, the root executor predicted the joint bad-source coefficients
for R=6,W=6 and independently checked them using the original finite divisor
weights, trial-division arithmetic, and direct source values. The expected nonzero
coefficients were b5=-1/6, b10=-1/12, b15=-1/24, b30=1/24.

The predetermined acceptance criterion was exact equality at all 60 declared
integers, together with an exact denominator/spacing check for R=10,W=6. The
new result was PASS; this is evidence for the new finite algebra slice, not a
replacement for the universal proofs. No archived green suite was used as the
probe. Delegated probe scopes and the arithmetic branch's preserved original
failed prediction are recorded in CONTEXT_PROVENANCE.json and branch notes.

```json
{
  "new_prediction": {
    "5": "-1/6",
    "10": "-1/12",
    "15": "-1/24",
    "30": "1/24"
  },
  "direct_divisor_source_cases": 60,
  "exact_mismatches": [],
  "spacing_parameters": {
    "R": 10,
    "W": 6
  },
  "denominators": [
    1,
    2,
    3,
    5,
    6,
    7,
    10,
    14,
    15,
    21,
    30,
    42
  ],
  "frequency_count": 65,
  "actual_min_circular_gap": "1/210",
  "required_gap": "1/600",
  "actual_max_lcm": 210,
  "status": "PASS",
  "scope": "New joint wheel coefficients and denominator spacing; not a proof of all asymptotic claims."
}
```

## Current verified increments

- The joint wheel coefficient identity, shared denominator spacing, and universal
  constant 6 have a written proof and exact new coefficient certificate.
- The specified R=X^(3/4), W primorial up to log(X)/80 family has explicit closed
  integer root error <54 X^(-1/32), including derivative and endpoint fees.
- Actual rough-source correlation remains the open arithmetic target.

## Execution accounting

The root joint-wheel generator ran once for its initial algebra and once after
adding the polynomial-family exponent checks. The final unified replay, when
recorded in REPLAY_RESULT.json, is an additional execution. Existing Round 17
energies are read as frozen inputs; their main generators are not rerun.

The unified replay has now actually completed: all three new certificates are
BYTE_EXACT; 15 frozen dependencies match; all 11 common coefficient/period rows
match. Each branch generator was run twice during development/final binding and
once in this replay, for nine new main-generator executions in this phase. The
small pre-expansion probes and manual author algebra checks are separate work.
