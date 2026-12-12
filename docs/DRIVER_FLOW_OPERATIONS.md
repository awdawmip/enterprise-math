# Driver evidence synthesis and follow-up through ordinary ChatGPT

Use the existing private `EM_CHAT_CONTROL_V1` GitHub inbox. These operations run
the current native Source functions; they do not create a third Driver review or
choose mathematical dispositions. Use the own active Driver session and declare
all prior contributions. Read the actual Result and relevant review evidence before judging; review count and order are chosen as needed.

All four operations take the own successful Result `artifact` request as
`result_request_id`. Optional `reviewer_contribution_ids` supplements the actual
Source session history; omission never clears known contributions. Session/Driver
IDs, Result hash, exact review set and Source commits are derived by the service.

The `status` response and authenticated MCP `em_status` publish
`operation_contracts` for all four operations. The checked-in machine-readable
copy is [DRIVER_FLOW_CONTRACT.json](DRIVER_FLOW_CONTRACT.json). Each includes the
exact payload schema, required fields, enums, defaults, role obligations and the
native Source validation boundary. Ordinary Driver receipts repeat their own
`operation_contract`, including when evidence needs paging. Rejected requests
include `recovery.operation_contract` and `recovery.next_action`.

| Operation | Additional payload |
|---|---|
| `review_flow_state` | None. Read the exact current review IDs, reference passes, synthesis, follow-up and their evidence pins. |
| `review_reference` | `pass_number` as a positive integer label, explicit `finding`, explicit `independence_status`. Native pass 1 is semantic; pass 2 is adversarial. |
| `review_synthesize` | Explicit `disposition`, `rationale`, `destination_class`; optional `destination_ref_or_none`. Crosschecks are optional; with none the record says NOT_PERFORMED. |
| `followup_materialize` | The own successful `driver_publish` request as `publication_request_id`, plus `followup_spec_filename`. The spec states an explicit planning/publication decision; gate annotations are optional. |

`independence_status` accepts exactly `CLEAN_INDEPENDENT_CONTEXT`,
`SHARED_CONTROL_CONTEXT_DISCLOSED`, `NOT_INDEPENDENT`, or `NOT_APPLICABLE`.
It has **no default**. Select the truthful actual context classification, and
put its explanation in `finding`. Use `CLEAN_INDEPENDENT_CONTEXT` only after
checking actual clean independence; disclose shared control context with
`SHARED_CONTROL_CONTEXT_DISCLOSED`; explain nonindependence or inapplicability
with the other two values. None exempts the caller from Source author/contribution
overlap checks. A new session, Driver ID, or correctly spelled value does not
establish independence. Never rewrite a prose declaration into a favorable enum
without making this judgment.

`finding` is nonblank analysis (at most 12000 characters), not a fixed keyword.
Pass 1 checks semantic evidence across the complete exact review set. Pass 2
checks adversarial/control consistency. Their order and count are not prerequisites; additional positive labels use REVIEW_CROSSCHECK. An identical
existing pass is consumed without another Source write; new findings have their own immutable identity and preserve the earlier finding.

`disposition` accepts `ACCEPTED`, `REJECTED`, `PARKED`, `CLOSED`, `SUPERSEDED`,
`RETURN_TO_OWNER`, `REQUEST_REPLICATION`, or `REQUEST_REVISION`.
`destination_class` accepts `NONE`, `FOUNDATION`, `TOOL`, `L4`, `REPLICATION`,
`FOLLOWUP_TASK`, or `ARCHIVE`. Both require an explicit judgment and have no
default. `rationale` is nonblank, at most 12000 characters.
`destination_ref_or_none` defaults to the empty string and accepts up to 2000
characters. Optional `reviewer_contribution_ids` defaults to an empty supplement;
the service always retains known contribution history. Payloads reject unknown
fields and preserve the active Driver role and current DA requirements.

The following are complete payload examples for an **isolated control fixture**.
Replace request references with your own successful requests, read the evidence,
and author the actual finding/disposition before a real mutation. The shared
context and ACCEPTED selections illustrate syntax; they are not defaults or
recommendations for a scientific review.

`review_flow_state`:
```json
{"result_request_id":"result"}
```

`review_reference` (choose a positive label for an actual
adversarial finding):
```json
{"result_request_id":"result","pass_number":1,"finding":"CONTROL FIXTURE: exact-set semantic check in explicitly shared control context; no scientific claim is evaluated.","independence_status":"SHARED_CONTROL_CONTEXT_DISCLOSED"}
```

`review_synthesize`:
```json
{"result_request_id":"result","disposition":"ACCEPTED","rationale":"CONTROL FIXTURE: both exact-set checks consumed; isolated writer validation only.","destination_class":"NONE"}
```

`followup_materialize`:
```json
{"result_request_id":"result","publication_request_id":"publish","followup_spec_filename":"portable.json"}
```

The `portable.json` file is uploaded with `artifact_upload` then published by
`driver_publish` in this same Driver session. Its required top-level fields are
`decision`; `gate_decisions` is optional and `tasks` defaults to `[]`. The full native spec
contract, optional annotation names, actual decision fields and
conditional closure obligations are published in
`operation_contracts.followup_materialize.followup_spec_contract` and
[DRIVER_FLOW_CONTRACT.json](DRIVER_FLOW_CONTRACT.json). Source
`research_driver_followup_contract.json` and its native writers remain
authoritative for task admission and successor/closure semantics. In particular,
no research continuation is blocked by an absent follow-up plan; actual Task or closure writes retain their own native validation.
For `TASK_SCOPE_CLOSURE_PORTFOLIO_CONTINUATION`, explicitly include
`"terminal_scope":"TASK"` and the exact seven-field `portfolio_continuation`
object. Its `remaining_parent_scope` and `evidence_refs` are nonempty arrays of
unique nonblank strings; `next_action` is a concrete nonblank string. The native
accepted PASS/SUCCESS and satisfaction prerequisites still apply. A native
`AUDIT_COMPLETE` Result also qualifies only when its raw hard target is literally
`SATISFIED`; the explicit Driver assessment alternative cannot retype an audit
target. The Result verdict and bytes remain unchanged, and parent completion
is not granted.

For a definite adapter `REJECTED` response, no native submission occurred.
Read `recovery`, correct the exact rejected fields after truthful judgment,
read `review_flow_state` again, and send one corrected request with a new
`request_id` (and a new inbox issue). Do not edit/replay an already-bound issue.
Wrong role or missing DA requires the caller's own real authorized Driver;
contribution overlap requires a genuinely independent authorized reviewer.
For `OUTCOME_UNKNOWN`, reconcile the original request ID and never retry under a
new ID. Source result/review drift requires re-reading and re-evaluation.

For multiple existing reviews, read their exact state and crosscheck only as needed,
then synthesize and materialize. Existing immutable records survive a new Driver
session/conversation. Read and consume prior steps instead of overwriting them.
A new Driver retains the original reviewer/synthesis author in provenance and is
recorded separately as the current materialization publisher. Never borrow the
old Driver ID or infer independence from a new session.

The service freezes both Result bytes and the complete current review set including
raw review hashes. A drift before Source CAS requires re-evaluation, not timestamp
selection. Unknown remote outcomes use `reconcile` with the original request ID.
Successful materialization returns real Task/publication IDs. Continue their
smallest unfinished question; do not stop at a control summary or publish an empty
follow-up merely to satisfy a lifecycle gate. A justified native parent closure
is distinct from Task-scope continuation.

For routing, a dispatch or receipt response with `action_summary_complete=true`
and `paging_required_for_selected_action=false` contains all selected-action
metadata. Proceed to its exact Task/continuation or eligible preparation without
paging unrelated activity history. `receipt_truncated` alone does not require
reading those diagnostics. The original raw receipt remains available in bounded
pages. This exception concerns routing metadata only: actual task, Result, review
and artifact evidence still must be read as needed, across pages.

For an existing integration route selected by an `ACCEPTED / FOLLOWUP_TASK`
exact-set synthesis, `EXISTING_CONTROL_ASSET_BOUND` creates only a follow-up
binding. Set `tasks: []`, and supply one `existing_task_publications` row with
the synthesis's exact `task_id`, `publication_id`, and
`task_role: INTEGRATION_OR_TOOL_HARVEST`. Optional satisfaction annotations use actual evidence and may use
`SATISFIED_BY_EXISTING_CONTROL_ASSET` and cite `Task-ID/Publication-ID` in
`evidence_refs`. This narrow decision cannot use the integration asset to
declare Task/parent closure. REQUIRED annotations are planning advice and do not force another publication.

If that exact destination has been superseded, the current authorized Driver
may explicitly supply `current_destination_continuation` with exactly
`publication_id`, a nonblank `rationale`, and unique `evidence_refs` containing
both the original and current `Task-ID/Publication-ID` references. Read the
current taskbook and explain the routing decision. Source requires a complete
same-Task, same-parent, Driver-published INTEGRATION/MAINTENANCE supersession
chain to the current operational publication and pins every publication's raw
bytes and taskbook. It never advances the destination automatically. An absent
or quarantined current head must first be repaired through canonical publication
authority; the continuation cannot restore its Result or review authority.
Use a new immutable taskbook path for any repairing publication; overwriting a
historical taskbook does not preserve the chain's pinned evidence.

The binding retains the original synthesis, reviews and destination publisher;
the current Driver/session/DA is recorded separately. Existing destinations are
not newly derived task publications. This routes remaining work only: it does
not transfer mathematical acceptance to a later generation, resolve selectors,
grant Working Truth/Foundation, or close the parent. Do not create another
review or synthesis merely to update this routing reference.

No Working Truth, Foundation, P000 change, automatic ACCEPTED disposition or
unperformed experiment is implied by this transport. A result is a mathematical
or evidence contribution; registering, polling or inspecting the queue alone is
not that result.

No fixed six-gate matrix, reference-pass count, Lean proof or follow-up packet is required to save or continue research. Unperformed review is marked honestly. Formal acceptance, exact source provenance, own current Driver authority, contribution independence, immutable writes and original-ID unknown-outcome handling remain separate actual checks.

## Single-review destination succession

For one operational immutable `ACCEPTED / FOLLOWUP_TASK` review, select
`EXISTING_PUBLISHED_TASK_BOUND`. Keep the original publication in the single
`existing_task_publications` row. The integration role describes this binding
and leaves the destination's lineage and research role unchanged. Use an
empty `tasks` list. When correcting a prior packet, identify its exact
`supersedes_followup_packet_id` and retain all historical bytes.

If the same Task was republished with its scope and owner intact, explicitly
select its current publication in `current_destination_continuation`. Supply
the same three fields described above, including both exact references and
the reason the route still holds. The original review, reviewed Result and
publication remain fixed. The authorized publisher independently verifies
the current source and destination. At write time the destination must be
the unique operational head. For each step the native writer checks adjacent
generations, publication chronology, the Task and parent, Driver publication,
kind, lineage, parent Task, owner, frontier, next action, research value and
terminal scope. Any documentary migration must agree with the direct link.
The taskbook body and substantive frontmatter must also agree. The only
metadata exceptions are policy review, required source reads, migration
provenance and objective generation. Each successor publication ID must bind
its taskbook blob and publisher. The immutable original ID stays anchored in
the accepted review, including for publications predating the current recipe.
The packet records all publication and taskbook pins in order. Its ID also
binds the selected publication. Without the extra selection the original ID
formula and current-destination checks apply.

This route never restores quarantined authority. It grants no review,
execution or completion. An unrelated change in the Task's scope calls for
a fresh routing decision outside this narrow operation. Verify the running
transport's advertised support separately from the Source implementation.
