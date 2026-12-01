# Equal-share integration result — PASS

This was a read-only integration inspection plus a separate local simulation.
There were **zero remote writes, native dispatches, native CLAIMs, real research
units, or changes to the real service ledger**. All simulated runs, permissions,
checkpoints, and outputs are expressly labelled `SYNTHETIC`.

## Current runtime data

The compact allocation map validated above was 146,730 bytes. The final publication copy is 146,718 bytes after replacing only the unpublished audit locator with the published mapping-report path; budget and task-mapping fields are unchanged. Its Source and the full
inventory both refer to `7a19cc17df741f4f41277b9b60484009dccc4dd3`, with inventory
as of `2026-12-01T11:20:18.156885+00:00`.

| Check | Result |
|---|---:|
| Current NEEDS_DISPATCH tasks with a known mapping | 349 / 349 |
| Final mapping status | All 349 MAPPED |
| Task kinds retained separately | 323 RESEARCH; 26 GOVERNANCE |
| Publication mismatches / unknown group references | 0 / 0 |
| Scientific resource accounts | 78 |
| Globally budget-available scientific groups | 75 |
| Temporarily unavailable scientific groups | 3 |
| Governance resource groups excluded from scientific share | 7 |

The actual portable JS accepts the compact schema and calculates a global
denominator of 75. Its structured budget fields and Task assignments agree with
the full audit map. Compact wording and relative evidence paths are not byte
identical to the audit version; retained evidence paths are a verified subset
of the full audit evidence. No planner change was required.

The final `status=MAPPED`, `kind=GOVERNANCE` edge was checked using an actual
scientific-mother governance Task. A synthetic read-only RESEARCH_DRIVER plan
with that permitted kind selected
`GOV-T6-SHAPE-MOMENT-PERSISTENT-LINE-DRIVER` under
`EM-T6-SHAPE-MOMENT-EXACT-THRESHOLD`. `execution_authorized` remained false, and
the proposed write was discarded. Pure governance groups remain excluded.

## One complete synthetic rotation

Starting from an isolated synthetic empty ledger, one complete rotation made
75 reservations, 75 starts, and 75 finishes: **225 local state transitions**.
Every one of the 75 available scientific groups received exactly one nominal
600-second slot. Inflight count ended at zero. No unavailable or governance
group received service. The full rotation was run once; it was not rerun after
runtime compaction because the eligible group set was unchanged.

The synthetic execution supplied explicitly fake portable permissions to
exercise allocation. It does **not** prove that every real role already has an
authorized execution unit in every group, nor did it generate mathematical
results. The local synthetic ledger is named `integration_ledger.synthetic.json`
and must never replace the real service ledger.

## Actual handoff constraints exposed by the preview

Five available mothers have no native candidate in the current RESEARCHER
inventory projection: `MP-R1-R284-INTEGER-NONZERO`, `MP-R2-X6-K6`,
`MP-R3-X6-FIXED-MAP-BITS`, `MP-R4-BRC-M14-RESIDUAL-FIDELITY`, and
`MP-R6-BFIXODD32`. Their mapped portable frontier evidence must feed the
applicable Source-authorized portable route. They must not be removed from the
global denominator merely because the native Task projection omits them.

The three temporarily unavailable groups are
`OBJ-FACTOR-BLIND-SQUARE-MULTIPLICATIVE-SHELL-BRIDGE`,
`OBJ-PUBLIC-MATH-ABSORPTION-20261007`, and
`RS-NATIVE-FILAMENT-COUPLED-SELECTION-INDEPENDENT-AUDIT`. Their recorded reason is
the absence of a prepared canonical or explicit bounded portable unit in this
complete join, not mathematical closure. All carry a Source reference and the
next recheck at `2026-12-01T12:20:18.156885+00:00`.

Scientific account `OPEN` is resource-allocation status. It does not upgrade a
legacy parent label into a formal Objective or grant execution authority.
The verified quantity remains equal nominal slots; physical CPU/token equality
and deployed worker compliance are outside this offline integration result.
