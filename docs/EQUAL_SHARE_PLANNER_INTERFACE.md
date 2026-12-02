# Equal mother-problem research-slot planner: integration interface

This file specifies the tested Source-only implementation. The primary portable
consumer is `tools/research_equal_share.js`; `tools/research_equal_share.py` is an
optional local CLI with the same JSON decisions. Neither implementation dispatches,
claims, writes GitHub, or grants research permission. Source, native role and
authorization rules remain with their existing owners.

## Files and real integration boundary

- Code: `tools/research_equal_share.js`.
- Shared allocation map: `research_controls/mother_problem_allocation_map.json`.
- Shared budget ledger: `research_controls/mother_problem_service_ledger.json`.
- Policy: root-managed `research_resource_allocation_policy.json`.

The existing backend `src/research_worker_pull.py` at
`awdawmip/em-research-mcp@b5bd80b76460362187d599461089c388c6dcd981` consumes an exact
`task_id`; it does not consume this ledger. It first recovers pending mutations,
unopened CLAIMs, and own unfinished runs. Therefore the worker must resolve its
original pending request and safely release an existing research run before
using a newly selected exact task. A saved OPEN scientific frontier is a valid
yield boundary. The worker then uses the existing exact task preparation and
claim/open chain, or the Source-authorized portable/review route. The budget
reservation is never a substitute for that chain.

If `worker_pull` is advertised, it can consume `task_id`, then its returned
`packet_request_id`. Otherwise the ordinary exact task/continuation → prepare →
claim/open sequence remains applicable. A stale dependency, role, publication,
or ownership gate may reject an initially selected task. The worker may prepare
another lawful task in the **same reserved mother group**, or an applicable
portable/review unit in that group. It must not fall back to its habitual mother
problem. Cancel an unused reservation only after resolving all mutations and
releasing any actually created native execution.

## Global fairness and accounting

Compute `served_slots + inflight_slots` across the full shared-map roster of
budget-available OPEN SCIENTIFIC mothers. Select the lowest score with a lawful
candidate for this run; ties use the saved seed. The diagnostic
`global_minimum_service_groups` remains all global minima. A fallback reservation
records `deferred_lower_service_groups` both in diagnostics and in the run;
deferral changes no skipped group's counts and restores its priority as soon as
it has a lawful candidate. Only if no score has a candidate, return
`NO_SLOT_FOR_ROLE_FIND_AUTHORIZED_FRONTIER`. A frozen publication explicitly
marked for Driver review is excluded as a canonical task candidate, not as an
independent scientific question.

A portable candidate may reproduce an earlier calculation, proof step, or
certificate using permitted materials. Preserve exact sources, real author and
actual verification evidence; label this work reproduction rather than a new
theorem or an official Task, Result, or review.

The allocation map may mark `available_for_budget: false` only with a shared
`availability_reason`, nonempty `evidence`, and `recheck_after`. This is not a
worker-local capability flag. Exclusion does not reset or manufacture service.
The planner reports overdue rechecks and retains prior service when a group
returns. Unmapped tasks and governance groups never silently become new equal
share scientific groups.

Each actual platform automation run can reserve at most one 600-second nominal
slot. `RESERVED` and `STARTED` each contribute one inflight slot. A safely ended
started slot becomes `YIELDED`, moves one inflight to served, and is charged even
if its mathematical outcome is `NO_PROGRESS`, `BLOCKED`, or `PARTIAL`. Scientific
completion is not required. Cancelling a never-started reservation adds no served
slot. Children, continuations, publication refreshes, and role changes do not
reset the mother counter. No historical CLAIM replay is used to bootstrap time.

The worker starts saving by minute 8, stops opening new scientific work by minute
10, and performs the existing legal checkpoint/handoff. This is cooperative
execution, not physical process preemption. `observed_wall_elapsed_seconds`
includes interruption and is not measured CPU, token use, or scientific work.
Recovery work belongs to the original mother's evidence: if measurable, include
the actual recovery platform run ID and observed cleanup duration in
`finish_evidence`. Do not invent successful service for a vanished or unknown run.
Pure control/routing overhead is not a mathematical research slot.

## Portable JS call

Read the Source JS and the exact ledger text with the existing GitHub connector.
The connector supplies the ledger's blob `sha`; this planner does not invent an
internal hash chain. These names below are local variables, not tool API names:

```javascript
const core = new Function(scriptText + '; return ResearchEqualShare;')();
const plan = core.plan({
  operation: 'reserve',
  allocation_map: allocationMap,
  ledger: JSON.parse(ledgerText),
  ledger_raw: ledgerText,
  ledger_blob_sha: ledgerRead.sha,
  inventory: canonicalInventory,
  request
});
```

The module has no Node, import, filesystem, network, external package, or native
backend dependency. Use a supported code-mode V8 environment to run it; lack of
Python is not a new research gate. If a worker has no code execution capability,
report that limitation without consuming the slot or privately changing the
global denominator.

### Reserve request

```json
{
  "run_id": "<verified current platform run ID>",
  "worker_id": "<stable automation ID>",
  "run_identity_ref": "<platform run-details observation for this invocation>",
  "now": "<current UTC ISO timestamp>",
  "worker_role": "PUBLIC_MATH_INTAKE",
  "source_role": "RESEARCHER",
  "selection_seed": "<new-run random seed retained for retries>",
  "pending_mutation_resolved": true,
  "prior_execution_safely_released": true,
  "allowed_task_kinds": ["RESEARCH"],
  "portable_candidates": [],
  "review_candidates": []
}
```

`worker_role` is an operational duty and does not grant a Source identity. The
actual Source role is recorded separately. `allowed_task_kinds` narrows the
worker's candidates, not the global share denominator. Current native
`continuation.required_role`, when supplied, is screened before selection; the
native exact preparation is still the final authorization gate. A candidate
whose current publication differs from its allocation-map publication needs an
updated authoritative mapping. Creation time is not fabricated waiting age.

Use a fresh random `selection_seed` once for a new platform run and keep it for
retries. The shared ticket records it. The seed chooses among equal mother
service counts. Within the selected mother only, existing P0/P1/P2/P3
40/30/20/10 shares and verifiable waiting/claim evidence influence child choice.
If the projection lacks that history, the plan explicitly reports missing
history rather than fabricating an unclaimed bonus or past waiting debt.

A portable candidate is:

```json
{
  "mother_problem_id": "<shared allocation group>",
  "frontier_ref": "<real bounded scientific frontier>",
  "source_permission_ref": "<applicable Source portable permission>",
  "author_ref": "<real author/session>",
  "mode": "PORTABLE"
}
```

A driver mathematical review candidate is:

```json
{
  "mother_problem_id": "<shared allocation group>",
  "result_ref": "<real Result and evidence subject>",
  "driver_authorization_receipt_ref": "<own genuine Driver session/active DA>",
  "author_ref": "<real driver>",
  "mode": "REVIEW"
}
```

Reading an inventory with zero LEASED tasks is not evidence that a portable
worker is idle. Reconcile the worker's actual own activity before asserting the
two reserve boundary booleans.

### Commit a plan through the existing connector

When `commit_required` is true, update the shared ledger using exactly:

- expected current blob SHA = `plan.expected_blob_sha`;
- replacement UTF-8 content = `plan.ledger_after_text`;
- the existing GitHub update-file connector and the authorized Source branch.

On success, verify the returned commit/content SHA or read the ledger at that
**immutable successful commit**. Another worker may already have advanced main,
so do not demand that latest-main bytes still equal the prior successful write.
On a CAS conflict, read the current ledger and recalculate the same operation
under the original platform run ID. On an unknown outcome, reconcile the
original ticket/receipt before any new write; never manufacture a replacement
run ID or repeat a native CLAIM. A reservation does not expire automatically.

The plan fields include `commit_required`, `expected_blob_sha`,
`ledger_after_text`, `ledger_after`, `run_id`, `mother_problem_id`,
`exact_task_id` (nullable), `execution_mode`, `state`, `next_action`, and
diagnostics. `execution_authorized` and `selection_is_claim` are always false.

### Start

Commit and verify the reservation first, then obtain the real native, portable,
or review authorization. Submit `operation: "start"` with the original run and
worker IDs, current `now`, `reservation_cas_verified: true`, and `execution`.
Commit and verify this start before starting new science. A start CAS conflict
does not invalidate or justify repeating the already obtained native permission.

For `CANONICAL_TASK`, execution contains `mode`, `task_id`, `publication_id`, and
`authorization_receipt_ref`; any actual `claim_id` may also be included. For
`PORTABLE` or `REVIEW`, use the real candidate fields above with the respective
mode. Review does not require a fabricated researcher CLAIM. If the execution
really holds a protected research run, record `protected_research_run_ref` and
release it before finishing.

### Finish, interruption, and cancellation

`operation: "finish"` uses the original run and worker IDs, current `now`, and
`finish_evidence`. Common evidence is `safe_boundary_verified: true`,
`pending_mutation_resolved: true`, and an honest `outcome`.

- `CANONICAL_TASK`: a verified `release_receipt_ref` for a native
  checkpoint with release=true, or a `terminal_receipt_ref` for a real lawful
  terminal boundary. Passive lease expiry is not release evidence.
- `PORTABLE`: `frontier_checkpoint_ref`, `source_save_status: "DURABLE"`,
  and `source_evidence_ref` with real commit/path/hash. If the write is known
  not to have happened, use `source_save_status: "KNOWN_PERSISTENCE_DEBT"`
  plus `persistence_debt_ref`; never call an unknown write settled.
- `REVIEW`: `review_evidence_ref` for real mathematical review material or its
  durable record. It does not require release of a nonexistent research run.
- Any real `protected_research_run_ref` additionally requires native release
  or lawful terminal evidence.

`interrupt` requires a reason, keeps the inflight budget, and records recovery
required. `finish` after interruption additionally needs a
`reconciliation_receipt_ref`. `cancel` is allowed only before science starts,
with `no_science_started: true`, a reason, safely released execution, resolved
mutations, and interruption reconciliation if applicable. A started slot with
zero useful output must finish and count; it cannot cancel to obtain free time.

`status` performs no write and reports the original slot's save/deadline or
recovery action. A repeated platform run never receives a second slot after
yield/cancel. Neither timeout nor model retry silently turns an interrupted run
into completed science.

## Optional Python CLI

```bash
python tools/research_equal_share.py \
  --operation reserve \
  --allocation-map allocation_map.json \
  --ledger ledger.json \
  --ledger-blob-sha <GitHub-returned-current-file-blob-SHA> \
  --inventory inventory.json \
  --request request.json \
  --output-plan plan.json \
  --output-ledger proposed_ledger.json
```

The initial ledger is published once by the authorized deployment. A worker
must not initialize its own empty ledger when a read fails.

## Verification

`python tests/test_research_equal_share.py` runs ten focused offline regressions.
Each operation fixture is also executed through the portable JS in an IO-free
VM, and its complete returned plan is compared with Python. These cover child
multiplicity, priority imbalance, unfinished continuations, concurrent CAS,
idempotent retries, cancellation, interruption, deadline saving, portable and
review evidence, role-specific global fairness, temporarily blocked reentry,
and current-publication mapping. These tests execute no real research or remote
mutation. The implementation does not claim to measure or enforce physical CPU
or token equality.
