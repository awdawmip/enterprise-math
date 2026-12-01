# Ordinary ChatGPT research through GitHub

Protocol: `EM_CHAT_CONTROL_V1` · Chinese: [CHATGPT_ORDINARY_CONTROL.zh-CN.md](CHATGPT_ORDINARY_CONTROL.zh-CN.md)

Use the existing GitHub connector. The server runs the admitted Enterprise Math native writers and returns receipts to the original Issue. **No Python, CLI, git clone, full checkout or visible project MCP tools are required in ordinary ChatGPT. Do not require a switch to Work.** The chat still supplies research, evidence judgments and independent review decisions; successful control transport does not prove mathematical correctness. Check `status.enabled` for actual enabled capabilities.

## Transport applicability

This guide describes the EM_CHAT_CONTROL_V1 GitHub Issue bridge. Its keyless recovery_status does not apply to Sites em_site_control/recovery_status, which requires the caller's own service-issued capability. Where explicitly enabled, owner private custody recovers an existing profile through em_private_session_control/status and calls the native handler through use while keeping the key on the host. Keep each lane's actual session, contribution history and CLAIM/run. A public owner profile is not another researcher's identity, and changing transport or borrowing an older session must not bypass a refusal. Use the current Site's custody contract and profile-discovery response for its consumption route.

For an existing operation, use the subject, transport and original request that own it. For new control work, use the caller’s existing Sites capability or this Issue bridge according to the operation actually advertised. The [Actions request-file bridge](CHATGPT_CONTROL_DISPATCH_BRIDGE.md) returns a dispatch selection and startup packet only. It creates no session, CLAIM or Result. Independent scientific files use the [Source preservation route](RESEARCH_CONSOLE_FALLBACK.md) within existing permissions.

## Bootstrap and envelope

Establish or reuse a valid immutable main snapshot of
`awdawmip/chatgpt-global-knowledge`; read or reuse its `00_BOOTSTRAP.md`,
`OPERATING_MANUAL.md` and `projects/enterprise-math/00_EM_PROJECT_BOOTSTRAP.md`
at that same SHA. Follow the project router for the actual role and action.

Before mathematical reasoning or semantic maintenance, use that router's P000
loader: `projects/enterprise-math/P000_STARTUP.json` is the approved reading
projection of the KB's `projects/enterprise-math/P000_REALITY_FOUNDATION.json`
V4. Once per applicable snapshot compare its `canonical_blob_sha1` with the
original file's blob metadata; a one-line `fetch_file` is sufficient for that
metadata check. Reuse unchanged verified inputs. Read the full original when
the correspondence cannot be verified, a full-schema consumer or explicit
request needs it, or `expand_from_canonical` is triggered. A valid projection
does not require a second full-original read merely for this transport entry.

Source means `awdawmip/enterprise-math`. For research requiring its foundations,
read `definitions/EM_FOUNDATION_STARTUP.json` for TASK, Driver, Steward or frozen
FREE B, or the separate `definitions/EM_FREE_A_FOUNDATION_STARTUP.json` for
FREE A, under `docs/RESEARCHER_STARTUP_CONTEXT_PROTOCOL.md`. These generated
packages preserve the five required Source contracts and their exact source
blobs; the KB V4 projection does not replace Source P000 V5 or its companions.
Use the required scientific version and preserve existing task/candidate pins.
Read current behavioral/control rules separately; neither a refreshed control
snapshot nor a successful server request silently rebases frozen science.

The existing GitHub connector can read those exact files at their applicable
refs without a local CLI or research-session registration. These are source
reads, not additional `EM_CHAT_CONTROL_V1` operations or evidence that a deployed
service has adopted the packages. If a package cannot be used, ordinary roles
read the exact required sources; FREE A uses a matching valid Phase-A package
or a permitted exact selection, never an unfiltered ordinary or mixed-source
fallback. A formed, relevant Phase-A question may trigger precise definitions
or tool material before freeze; whole comparison catalogs and dedup remain B.
Preserve actual source use and exposure. A specific unavailable input affects
dependent work, while independent work continues.

Read only contracts applicable to the current action. Pure transport status,
progress inspection or control/document maintenance does not by itself
activate a research role or require a mathematical bootstrap; maintenance that
changes protected semantics still reads the corresponding protection sources.

Create an Issue in private `awdawmip/kimi-query-bridge`, with label `em:control` and title `[EM-CONTROL] <request_id>`, supplying title/label/body together. The entire body must be **one `json` fenced block**, not bare JSON or explanatory prose. Replace the example IDs before use:

```json
{"schema":"EM_CHAT_CONTROL_V1","conversation_id":"chat-example-20260922","request_id":"status-20260922-example-01","operation":"status","payload":{}}
```

Required fields are `schema`, `conversation_id`, `request_id`, `operation`, `payload`. The payload must contain only fields allowed for that operation; unknown fields are rejected. `sha256` is optional: **ordinary chats should omit it**. The server always computes the hash; supplied mismatches are rejected. Canonical hashing removes `sha256`, recursively sorts object keys, uses compact UTF-8 JSON with literal non-ASCII characters and no trailing newline. Never guess a digest. Duplicate keys, nonfinite numbers and credential fields are rejected.

`conversation_id` is a stable client-declared logical ID, not platform attestation (1–160 characters; alphanumeric first, then alphanumeric or `:/_.-`). `request_id` uniquely identifies one logical operation (1–128 characters; alphanumeric first, then alphanumeric or `_.-`). The inbox verifies private repository/trusted actor, original immutable body, double-read fingerprint and durable idempotency. Do not edit submitted Issues or create duplicate mutation Issues. Initial requests must be unedited and under 24 hours old. Requests from multiple models/terminals have no fixed five-request admission ceiling; the existing single worker still serializes execution. Ordinary payload limit: 16 KiB; canonical envelope: 32 KiB.

Request admission does not grant a Task CLAIM or execution authority. For a confirmed transient read wait (`WAITING_RESOURCE`), follow the service’s bounded retry on the original ID. If the receipt identifies an unresolved resource dependency, restore it and reconcile the original ID as directed. Reconcile uncertain writes before replay. A cancellation or refusal ends the affected automatic retry. Claim expiry grants no recovery authority.

## Readbacks and read-only operations

Read the original Issue after about 30 seconds, then about every 15 seconds while pending. Match `EM_CHAT_CONTROL_RECEIPT_V1`, original `issue_number`, `conversation_id`, `request_id` and server `request_sha256`. Inspect inner `bridge_receipt.operation/status/receipt/error/next_actions`. Outer `adapter_status=COMPLETE` can contain FAILED or OUTCOME_UNKNOWN; it is not research completion.

| Operation | Required payload | Optional payload |
|---|---|---|
| `status` | `{}` | None; returns operations/enabled/current session, without granting research authority |
| `dispatch` | None | `kind`: RESEARCH (default), GOVERNANCE, ANY; optional `priority`: P0, P1, P2, P3; omission keeps ordinary routing, explicit null is rejected; inspect native `selection_filter` |
| `pre_final` | `{}`; legacy fields accepted | Optional nonblocking communication hint; checks or grants no formal Task completion |
| `tasks` | None | `limit=20` (1–100), `cursor`, `dispatch_state` |
| `task`, `continuation` | `task_id` | An existing service session is bound automatically |
| `artifact` | `packet_request_id`, `path` | `start_char=0`, `char_count=12000` (max 24000), `source_commit`, `related_start=0`; successful continuation/artifact/publish_checkpoint dependency, or a 0.6.6 preserve receipt's `manifest_read` for its neutral manifest |
| `receipt` | `target_request_id` | `start_char=0`, `char_count=12000` (max 24000); pages the target receipt's complete JSON within this conversation |
| `reconcile` | `target_request_id` | None; reconcile an existing uncertain operation rather than replaying it |

When `receipt_truncated=true`, use new read-only `receipt` requests, follow `next_start_char`, and retain returned hash/source_status. Full underlying artifact hash verification does not mean the chat has read every page. QUEUED/RUNNING/POSTING/RECONCILE means keep reading the original request; OUTCOME_UNKNOWN means reconcile, never issue the mutation under another ID. Only an actual canonical NO_DISPATCH establishes no route for its stated kind/snapshot. Permission, source, environment, receipt or ownership errors are not NO_DISPATCH.

## Session and researcher chain

Check status and reuse an existing session in this conversation. For a genuinely new researcher execution:

```json
{"schema":"EM_CHAT_CONTROL_V1","conversation_id":"chat-example-20260922","request_id":"session-20260922-example-02","operation":"session_start","payload":{"role":"RESEARCHER","research_mode":"TASK_RESEARCH","prior_contribution_ids":[]}}
```

Optional `task_id` binds a known task. Declare actual prior contribution IDs; an empty example is not permission to omit existing contributions. Driver uses role/mode RESEARCH_DRIVER; role and mode cannot be mixed. Only one unclosed service session per conversation. Real session IDs/keys, role IDs, claims, ERs, publication/taskbook pins and generation are server-derived. Keys remain private on the server. Chats pass their successful prerequisite request IDs, never session_key, manual pins or fabricated identities.

Reuse this lane’s valid registered session. Scheduled science first obtains a mother-problem slot under [equal shares](MOTHER_PROBLEM_EQUAL_SHARE.md); a saved unfinished frontier does not confer another slot. Reconcile original unknown requests and safely persist genuinely in-flight work first. Within the allocated mother, use exact task/continuation → prepare_exact or typed continuation → claim/open, consuming the original successful receipts. Advertised GitHub Chat worker_pull(task_id=selected_task) may obtain a packet and continue from it; it recovers own runs first, so a lawful persistence/release boundary is required before switching. Sites retains its existing native identity and exact route. A budget ticket, registration or prepare is not a CLAIM. Existing GitHub evidence may still use freeze_github when an actual formal Result is needed.

| Operation | Required payload | Notes |
|---|---|---|
| `prepare` | `dispatch_request_id` | Successful dispatch; optional execution_branch must be main and allowed_outputs must be empty |
| `prepare_exact` | `task_request_id` | Successful task/continuation; native eligibility still enforced |
| `claim` | `prepare_request_id` | Successful prepare/prepare_exact/continuation_prepare |
| `open` | `claim_request_id` | Legacy claim-only compatibility; a combined claim receipt with run already supplies run_request_id |
| `resume` | `run_request_id` | Successful same-session resume yields a new request ID/generation; stop using the old one |
| `artifact_upload` | `upload_id`, `filename`, `part_index`, `content` | `final=false` default; final part must use true |
| `publish_checkpoint` | `run_request_id`, `upload_request_ids` | Optional progress notes and state are described below. `release=false` default; true publishes CONTINUATION and releases. Keep false before freeze |
| `freeze` | `run_request_id`, `publication_request_id`, `return_filename`, `metadata` | Publication must be the same run's successful publish_checkpoint |
| `session_close` | `reason` | Pending requests, active claims or unresolved staged uploads must be resolved first; see the verified neutral-preservation route in 0.6.6 |

Upload IDs and filenames are simple 1–96 character names (alphanumeric first, then alphanumeric or `_.-`, no slash). Parts start at zero and are contiguous up to index 128. Maximum 16000 UTF-8 bytes and 24000 JSON-escaped bytes per part, 1 MiB per file, 16 files/4 MiB per publication. Use a new request ID for each part; retain upload_id/filename. `upload_request_ids` lists the successful **final complete part request** for each file, not upload IDs or all part IDs. Uploading never executes code.

The V2 checkpoint contract accepts optional `completed_units` and `do_not_repeat` string arrays, optional text or null for `current_unfinished_unit` and `next_action`, and optional `continuation_state` (`OPEN`, `COMPLETE`, `UNKNOWN`). Describe the author’s actual unit. A completed unit can have a null successor while formal Task or review status follows its own records. Existing complete V1 notes remain readable. Use the capabilities advertised by the actual service. Use service-generated immutable blob URLs, not custom branch@commit-plus-path strings.

`freeze.metadata` has exactly seven explicit fields: `terminal_verdict`, `hard_target_disposition`, `unresolved_residue`, `method_harvest`, `independence_status`, `source_exposure_status`, `next_control_plane_recommendation`. They report the actual task-bounded verdict, hard-target disposition, remaining gaps, method outputs, independence, exposure and next control action. Native contracts validate values/types; there is **no default PASS**. Server derives the current ER/pin/write authorization. Only native admission, Source publication and complete readback permit frozen HANDOFF. Frozen Result still awaits independent Driver review.

## Existing-frontier continuation

Read exact continuation/artifacts, classify completed/unfinished/conflicted/unknown units and preserve verified work. `continuation_prepare` currently supports a canonically released predecessor with **no live claim and NEEDS_DISPATCH**, not client-declared stale takeover. Required: `packet_request_id`, `reason`. If persisted checkpoint state is SOURCE_BYTES_AND_RECORDED_CLAIM_VERIFIED, pass only those fields and preserve the native frontier. Otherwise provide `artifact_request_ids` and `frontier_notes` under the supported progress-note schema; actual fully hashed artifacts must include authenticated last-progress evidence. Server inherits contributors. Then claim/open. A frozen Result awaiting review alone does not block research. Active owners, source restrictions and specialized lanes retain their actual authority checks.

## Independent Driver

Use a genuine independent Driver session/conversation and declare all contributions; a new ID does not establish independence. Chain: session_start(RESEARCH_DRIVER) → driver_activate → continuation → artifact(exact Result/evidence) → artifact_upload(report and required followup spec) → driver_publish → review. Reuse an already-authorized session rather than reactivating repeatedly.

| Operation | Required payload | Optional/conditions |
|---|---|---|
| `driver_activate` | `reason` | previous_authority defaults null; non-null replacement is not supported through this Chat operation |
| `driver_publish` | `upload_request_ids` | Own complete report/spec uploads |
| `review` | `publication_request_id`, `result_request_id`, `review_filename`, `metadata` | `followup_spec_filename`; always optional; omission records that no follow-up plan was materialized |

`result_request_id` is the Driver's own successful **artifact request**, not a worker freeze request. It must read actual `research_result_records/<Task-ID>/<Result-ID>.json` with complete underlying byte hash verified. Read all necessary pages/evidence before judging. Server derives `result_id` and `expected_result_sha256`; do not supply or calculate them manually. Review metadata requires `disposition`, `destination_class`, `reviewer_contribution_ids`, optionally `destination_ref_or_none`. No automatic ACCEPTED or successor is chosen. Native gates retain current ACTIVE DA/session, contributor independence, current Result bytes and HEAD CAS. Report publication is not formal review; consume verified review/followup before claiming progress.

## Failure actions

| Error | Next action |
|---|---|
| ONE_JSON_BLOCK_REQUIRED / EXACT_CHAT_OPERATION_FIELDS_REQUIRED | Correct fence/fields after verified rejection, with a new request ID; do not edit history |
| ENVELOPE_HASH_MISMATCH / CHAT_REQUEST_SHA256_MISMATCH | After verified rejection, omit optional sha256 in a new request; do not guess |
| PREREQUISITE_NOT_SUCCEEDED | Read original dependency to completion/failure; do not skip it |
| CHAT_SESSION_START_REQUIRED / CHAT_ACTIVE_SESSION_EXISTS_USE_EXISTING_OR_CLOSE | Complete session start, or inspect/reuse existing session; close only after durable handoff |
| CHAT_DEPENDENCY_SESSION_MISMATCH / CHAT_RUN_SESSION_MISMATCH | Repair own-conversation dependency chain; do not borrow request IDs or old generations |
| STALE_EXECUTOR_GENERATION / CANONICAL_CLAIM_FENCED | Read current continuation; continue only with lawful ownership |
| CHAT_CONTINUATION_REQUIRES_NATIVE_RELEASE_NO_LIVE_TAKEOVER | Preserve current owner/frozen state; follow control recovery |
| COMPLETE_OWN_UPLOAD_REQUIRED | Check final=true, complete receipt and final-part request ID |
| EXACT_NATIVE_FREEZE_FIELDS_REQUIRED | Supply all seven truthful fields; never fabricate PASS |
| VERIFIED_RESULT_ARTIFACT_REQUIRED | Read the actual authorized Result via Driver continuation/artifact |
| *_DISABLED / authorization or admission failure | Preserve exact error, task and unfinished unit; do not invent authority or NO_DISPATCH |
| OUTCOME_UNKNOWN / SUBMIT_UNKNOWN | Retain original operation and reconcile; never replay under a new ID |
| `receipt_truncated=true` | First inspect the complete-action-summary flags; page evidence or incomplete actions as needed under the 0.6.4 rules |

Error recovery does not permit rewriting historical events or fabricating DA/ER/RR/DR records. Preserve P000, FREE firewalls, task scope, provenance, author/verifier separation and Foundation/Working Truth gates.

## Acceptance limits

Read-only canaries use status and exact continuation/artifact with sha256 omitted. Do not invent tasks, seize active claims or activate fake Drivers for a demo. Formal acceptance requires the original task's current lawful dispatch/owner route, user authorization and separate researcher/Driver sessions. Report transport, formal freeze, formal review and mathematical/experimental validation separately.

Native spectralDNS/shenfun/MPI/FFTW, Lean or other task-required checks still need real capable hosts and the specified evidence; this adapter is not an arbitrary shell or code executor. When an execution environment is missing, preserve the frontier and smallest unfinished unit instead of repeating mathematics to fill an execution count. Tests or documentation publication alone do not prove original ChatGPT end-to-end success.

## Final-interaction gate

Communication and formal completion authority are separate under [PORTABLE_RESEARCH_PROTOCOL.md](PORTABLE_RESEARCH_PROTOCOL.md). Ordinary reports of actual results, remaining work and next actions do not require `pre_final`. No eight-field self-declaration or remote request is required just to permit a response. The bridge's `pre_final {}` is an optional, nonblocking hint returning `authorized=false` and `formal_task_completion_checked=false`; legacy liveness/receipt fields are compatibility input, not reply permission. Diagnostic unavailability cannot prohibit an honest blocker report or establish parent completion. Registration, freeze, review, close and ending a reply cannot grant Task/parent completion or release a CLAIM by themselves.

When formal completion authority is actually needed, use the current native checks, including the CLI's `--formal-task-completion`, and their actual Task, parent-objective and evidence constraints. Current formal operation contracts still apply when those operations are actually called. Do not treat the bridge's optional hint as that formal check. Preserve real identity and the EM-Source-Status footer, reporting success or debt from actual persistence/readback rather than manufacturing a research write for a badge.

Existing session, Task, CLAIM and execution bindings cannot be dropped or relabeled by ordinary reporting. Shared mutations still verify identity, publication, owner/lease, CAS, idempotency and scientific dependencies. Status, a footer or a completed message does not imply mathematical acceptance.

## Portable research delivery (2026-09-23)

Follow [PORTABLE_RESEARCH_PROTOCOL.md](PORTABLE_RESEARCH_PROTOCOL.md) for scheduled research and task authoring. A missing execution environment does not prevent mathematical reasoning or automatically disable a schedule. Preserve actual pending native checks and publish a precise portable next question.

## Continuation repair additions (2026-09-23)

Public receipts expose `delivery_requirements`, without exposing private capability keys. If `continuation_seed.state=CURRENT_TASK_INPUTS_WITH_NO_RECORDED_OWNER_PROGRESS`, read its `input_artifacts` through this conversation's successful artifact requests. Supply those request IDs and truthful `frontier_notes` to `continuation_prepare`, with `completed_units=[]`. Current task inputs are not evidence of a predecessor's completed work. Exact task/publication/predecessor CLAIM/comment binding, source firewalls and new claim/open admission remain required; an active owner cannot be displaced through this seed route.

Closed Researchers and those that never claimed/opened work still report actual results and remaining work. Do not register again or request `pre_final` merely to reply. The current communication contract above supersedes older mandatory pre_final/liveness guidance; formal research state continues through the real native operations.


## 0.6.4: review synthesis, follow-ups and complete action summaries

Use `review_flow_state`, `review_reference`, `review_synthesize` and `followup_materialize` through the same private GitHub inbox; exact fields are in [Driver operations](DRIVER_FLOW_OPERATIONS.md). Each uses the current Driver's successful Result artifact request. A successor uses its own active session/DA, preserving historical authors while recording the current publication actor separately. Preserve the exact review set. Crosscheck count and order are chosen as needed; an explicit synthesis supplies a single operational judgment when needed. Follow-up is optional, never a reason to manufacture another review or Task. The service does not choose mathematical dispositions or parent closure.

When `action_summary_complete=true` and `paging_required_for_selected_action=false`, the selected action's task/publication, targets, ownership, predecessor CAS, guards, filters and source constraints are complete. Continue that action without paging unrelated activity history even when receipt_truncated is true. Unknown or oversized action shapes remain explicitly incomplete. Actual task, Result, review and artifact evidence must still be read as needed across pages.

Released predecessor claims use exact continuation and `continuation_prepare`; ordinary `prepare` is for genuinely fresh work. Other unfinished tasks or reviews are portfolio work, not a global completion prerequisite for this valid unit.


## 0.6.5: restore work after context loss

Scheduled conversations follow the [autonomous research execution protocol](AUTONOMOUS_RESEARCH_OPERATIONS.en.md) and [equal mother-problem shares](MOTHER_PROBLEM_EQUAL_SHARE.md): reconcile unknown effects and safely preserve started work first, then allocate each new scientific slot. An unfinished own frontier cannot confer indefinite continuation. The same real logical conversation preserves its ID across compaction; a new conversation uses its own identity and Source continuation.

Use `recovery_status` with payload `{}` before fresh dispatch. No session registration is required for this read-only operation. It lists only the authenticated subject's pending requests, unopened own claims, current local run pointers and complete unpublished upload pointers, with a concrete `next_action`. It submits no native request, refreshes no claim, observes no chat liveness and grants no current Source authority. Discover it through `status.recovery_hint`.

Preserve the stable conversation_id after compaction within the same actual logical conversation. A genuinely new conversation uses its own identity and Source continuation. Reconcile uncertain writes under the original request ID. For `ADMITTED_NOT_SUBMITTED`, use `receipt` for the original target to resume that admission. Do not submit a duplicate. Revalidate current exact Source ownership before open/resume or any write. Closed, fenced or successfully frozen/released runs offer no old writer path; staged uploads are not Source publications.

Each collection is bounded to 20. `has_more`/`truncated` never means undisplayed work is absent. Large responses preserve `recovery_summary.next_action`, `state_sha256`, limits and truncation; page the original receipt only for relevant remaining pointers, then obtain a new snapshot after resolving work. Full Driver `operation_contracts` remain discoverable in status receipts or the top-level field even after compaction. Choose the truthful published independence enum and put its prose explanation in `finding`. See [Driver operations](DRIVER_FLOW_OPERATIONS.md).

## 0.6.6: preserve old staging before successor identity issuance

This is an operation protocol after capability discovery, **not evidence that a version is deployed or the affected task has recovered**. First inspect actual `status` for enabled `session_preserve_staging` and its returned `operation_contracts`. If unavailable, do not invent parameters, delete old uploads, or rebind their ownership.

When Source requires a new successor Researcher but unresolved staging prevents the old service session in this logical conversation from closing:

1. Read `recovery_status`; use the original request ID's `receipt/reconcile` for pending or uncertain effects. A currently owned active CLAIM/run still requires normal checkpoint/HANDOFF; neutral preservation does not bypass ownership.
2. The **actual logical conversation still bound to that old service session** submits `session_preserve_staging` with only a truthful `reason`. The server binds subject/session/identity; do not supply an old session_id or successor identity. It losslessly preserves unresolved complete and incomplete uploads, original parts/request provenance and hashes in a neutral immutable Source archive with a separate disposition audit. Original local rows remain immutable. This is not a TASK_CHECKPOINT, Result, review, current-task input or research progress, and grants no execution authority.
3. Read the successful inner receipt for that original request and inspect `source_commit`, `manifest_path`, `manifest_sha256` and `source_readback_verified`. Follow returned `manifest_read` through paged `artifact` readback and retain original attribution. If no staging requires preservation, follow that receipt without inventing a manifest. OUTCOME_UNKNOWN means reconcile the original preserve request, never replay under a new ID.
4. Independently pass the old session's `session_close` guards and verify revocation. Preservation itself neither closes the session nor revokes Driver DA. Then ordinary `session_start` in the **same actual logical conversation** issues a new service session/Researcher identity, retaining server-known and truthfully declared prior contributions. A new identity does not establish reviewer independence or rebind historical artifact_upload requests. A genuinely new conversation uses its own conversation_id; it cannot copy another conversation's ID to invoke that old capability.
5. The new session reads current exact continuation. If `SOURCE_BYTES_AND_RECORDED_CLAIM_VERIFIED` checkpoint exists (as for D24), `continuation_prepare` contains only that successful packet's `packet_request_id` and truthful `reason`; do not override its frontier with `artifact_request_ids/frontier_notes`. Only successful preparation permits the lane's canonical CLAIM/open sequence. Consume completed units without repeating them.

The P11 bare-publication initial marker is a different case. Only after Source returns a `CURRENT_TASK_INPUTS_WITH_NO_RECORDED_OWNER_PROGRESS` seed, read its exact `input_artifacts`, pass this conversation's successful artifact request IDs, and keep `frontier_notes.completed_units=[]`. Accepted parent results belong in provenance/`do_not_repeat`; the publication marker and unpublished drafts are not completed predecessor research. Re-reading the parent Result cannot repair a missing seed.

Saving, continuation and future directions require no six-gate checklist. Omitted annotations are NOT_REVIEWED. Formalization is deferred; Lean is not a default progress or acceptance prerequisite. Use the proposition’s reproducible human proof or recalculation. Resume renews only a canonically still-live own claim, never a local checkpoint timestamp. Definite transient read-only waits resume their original ID with 5–300s backoff; cancellations and refusals are terminal, and unknown writes reconcile their original ID.
