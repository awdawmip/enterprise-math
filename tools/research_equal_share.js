/* Source-only, no-IO equal nominal research-slot planner.
 * Load with: new Function(sourceText + '; return ResearchEqualShare;')().
 * This library requires only standard ECMAScript, with no added runtime. It has no
 * Node, import, filesystem, network, native Task, or authorization dependency.
 * Apply ledger_after_text using GitHub expected_blob_sha CAS, then verify the
 * returned content SHA/readback BEFORE consuming a reserve/start/finish plan.
 * A conflict or UNKNOWN outcome is reconciled under the SAME platform run_id.
 */
const ResearchEqualShare = (() => {
  'use strict';
  const MAP_SCHEMA = 'ENTERPRISE_MATH_MOTHER_PROBLEM_ALLOCATION_MAP_V1';
  const LEDGER_SCHEMA = 'ENTERPRISE_MATH_MOTHER_PROBLEM_SERVICE_LEDGER_V1';
  const PLAN_SCHEMA = 'ENTERPRISE_MATH_MOTHER_PROBLEM_SLOT_PLAN_V1';
  const QUANTUM_SECONDS = 600;
  const SAVE_MARGIN_SECONDS = 120;
  const ACTIVE = new Set(['RESERVED', 'STARTED']);
  const PRIORITY_WEIGHTS = {P0: .4, P1: .3, P2: .2, P3: .1};
  class PlanError extends Error {}
  function require(condition, message) { if (!condition) throw new PlanError(message); }
  function nonempty(value, name) {
    require(typeof value === 'string' && value.trim().length > 0, name + ' is required');
    return value;
  }
  function clock(value) {
    nonempty(value, 'timezone-aware timestamp');
    require(/(?:Z|[+-]\d\d:\d\d)$/.test(value), 'timestamp must include a timezone');
    const result = Date.parse(value);
    require(Number.isFinite(result), 'invalid timestamp: ' + value);
    return result;
  }
  function at(value) { return new Date(value).toISOString().replace(/\.000Z$/, 'Z'); }
  function sorted(value) {
    if (Array.isArray(value)) return value.map(sorted);
    if (value !== null && typeof value === 'object') {
      const result = {};
      for (const key of Object.keys(value).sort()) result[key] = sorted(value[key]);
      return result;
    }
    return value;
  }
  function encoded(value) { return JSON.stringify(sorted(value), null, 2) + '\n'; }
  function clone(value) { return JSON.parse(JSON.stringify(value)); }
  function utf8(text) {
    const out = [];
    for (const letter of text) {
      let n = letter.codePointAt(0);
      if (n >= 0xd800 && n <= 0xdfff) n = 0xfffd;
      if (n < 0x80) out.push(n);
      else if (n < 0x800) out.push(0xc0 | n >> 6, 0x80 | n & 63);
      else if (n < 0x10000) out.push(0xe0 | n >> 12, 0x80 | n >> 6 & 63, 0x80 | n & 63);
      else out.push(0xf0 | n >> 18, 0x80 | n >> 12 & 63, 0x80 | n >> 6 & 63, 0x80 | n & 63);
    }
    return out;
  }
  // A recorded random seed is an allocation lottery input, not an identity or
  // cryptographic proof. This small deterministic mixer only replays the draw.
  function seededValue(text) {
    let h = 2166136261;
    for (const byte of utf8(text)) h = Math.imul(h ^ byte, 16777619) >>> 0;
    h = Math.imul(h ^ h >>> 16, 0x85ebca6b) >>> 0;
    h = Math.imul(h ^ h >>> 13, 0xc2b2ae35) >>> 0;
    return (h ^ h >>> 16) >>> 0;
  }
  const schema = value => value.schema || value.schema_version;
  function newLedger(epoch_id, created_at) {
    clock(created_at);
    return {schema: LEDGER_SCHEMA, epoch_id: nonempty(epoch_id, 'epoch_id'), created_at, revision: 0,
      quantum_seconds: QUANTUM_SECONDS, measurement: 'NOMINAL_RESEARCH_SLOTS_NOT_CPU_OR_TOKENS',
      execution_authorized: false, groups: {}, runs: {}, active_run_by_worker: {}};
  }
  function groupsFrom(map) {
    require(schema(map) === MAP_SCHEMA, 'unsupported allocation-map schema');
    const groups = {};
    for (const group of map.groups || []) {
      const id = nonempty(group.mother_problem_id, 'mother_problem_id');
      require(!Object.hasOwn(groups, id), 'duplicate mother_problem_id'); groups[id] = group;
    }
    require(map.task_assignments && typeof map.task_assignments === 'object', 'task_assignments is required');
    return groups;
  }
  const scientificOpen = group => group.group_kind === 'SCIENTIFIC' && group.status === 'OPEN';
  function budgetAvailable(group) {
    if (!scientificOpen(group)) return false;
    const available = group.available_for_budget === undefined ? true : group.available_for_budget;
    require(typeof available === 'boolean', 'available_for_budget must be a Source boolean');
    if (!available) {
      nonempty(group.availability_reason,'shared-map unavailable reason');
      require(group.evidence && group.evidence.length > 0,'unavailable mother needs source evidence');
      clock(group.recheck_after);
    }
    return available;
  }
  function validateLedger(ledger) {
    require(schema(ledger) === LEDGER_SCHEMA, 'unsupported ledger schema');
    require(ledger.quantum_seconds === 600, 'quantum must be 600 nominal seconds');
    require(ledger.execution_authorized === false, 'service ledger cannot authorize execution');
    require(Number.isInteger(ledger.revision) && ledger.revision >= 0, 'invalid ledger revision');
    for (const field of ['groups','runs','active_run_by_worker'])
      require(ledger[field] && typeof ledger[field] === 'object' && !Array.isArray(ledger[field]), 'invalid ledger ' + field);
    for (const group of Object.values(ledger.groups)) for (const field of ['served_slots','inflight_slots'])
      require(Number.isInteger(group[field]) && group[field] >= 0, 'invalid service counter');
    for (const [worker, id] of Object.entries(ledger.active_run_by_worker)) {
      const run = ledger.runs[id] || {};
      require(run.worker_id === worker && ACTIVE.has(run.state), 'active worker index disagrees with run ledger');
    }
  }
  function bucket(ledger, id) {
    if (!Object.hasOwn(ledger.groups, id)) ledger.groups[id] = {served_slots: 0, inflight_slots: 0,
      observed_wall_elapsed_seconds: 0, started_slots: 0};
    ledger.groups[id].observed_wall_elapsed_seconds ??= 0;
    ledger.groups[id].started_slots ??= 0;
    return ledger.groups[id];
  }
  function race(seed, domain, key, weight=1) {
    const number = seededValue(seed + '\0' + domain + '\0' + key);
    const unit = (number + 1) / (2 ** 32 + 1);
    return [-Math.log(unit) / Math.max(weight, 1e-12), key];
  }
  function minimum(items, score) {
    return items.reduce((best, item) => {
      if (best === undefined) return item;
      const a = score(item), b = score(best);
      return a[0] < b[0] || (a[0] === b[0] && a[1] < b[1]) ? item : best;
    }, undefined);
  }
  function waitingDays(task, now) {
    if (task.scheduling_history_degraded) return [0,false];
    const edges = (task.scheduling_trace || []).filter(e => e.event === 'AVAILABLE');
    if (!edges.length) return [0,false];
    try {
      edges.sort((a,b) => clock(b.at)-clock(a.at) || (b.comment_id||0)-(a.comment_id||0) || (b.phase||0)-(a.phase||0));
      return [edges[0].eligible ? Math.max(0, (now-clock(edges[0].at))/86400000) : 0, true];
    } catch (_) { return [0,false]; }
  }
  function chooseTask(tasks, seed, now) {
    const priorities = [...new Set(tasks.map(t => t.priority || 'P2'))].sort();
    const priority = minimum(priorities, p => race(seed, 'within-mother-priority', p, PRIORITY_WEIGHTS[p] || .1));
    function details(task) {
      const [days,known] = waitingDays(task, now), n = task.successful_claim_count;
      const countKnown = Number.isInteger(n) && n >= 0;
      const weight = (1 + Math.min(3,days/7)) * (countKnown ? (n===0?1.5:1)/(1+Math.min(n,3)) : 1);
      return [weight,known,countKnown,days];
    }
    const chosen = minimum(tasks.filter(t => (t.priority||'P2') === priority), t => race(seed, 'within-mother-task', t.task_id, details(t)[0]));
    const [weight,known,countKnown,days] = details(chosen);
    return [chosen, {method: 'SEEDED_PRIORITY_AND_WAITING_WITHIN_SELECTED_MOTHER', priority_weights: PRIORITY_WEIGHTS,
      selected_task_weight: weight, canonical_waiting_history_available: known,
      canonical_claim_count_available: countKnown, waiting_days: days}];
  }
  function chooseWork(pool, request, group, seed, now) {
    // Advice ranks only current candidates inside the already selected mother.
    // It neither creates a candidate nor supplies any execution authorization.
    let diagnostic = null;
    const text = value => typeof value === 'string' && value.trim().length > 0;
    const object = value => value !== null && typeof value === 'object' && !Array.isArray(value);
    const fallback = (status, reason) => { diagnostic = {status, mother_problem_id: group, reason}; };
    if (Object.hasOwn(request, 'within_mother_preferences')) {
      const preferences = request.within_mother_preferences;
      if (!Array.isArray(preferences)) {
        fallback('FALLBACK_INVALID_ADVICE', 'within_mother_preferences must be a list');
      } else {
        const matching = preferences.filter(p => object(p) && p.mother_problem_id === group);
        if (matching.length > 1) {
          fallback('FALLBACK_AMBIGUOUS_ADVICE', 'multiple advice entries name the selected mother');
        } else if (matching.length === 1) {
          const advice = matching[0];
          if (!['strategy_ref','frontier_ref','rationale'].every(field => text(advice[field])) ||
              !Array.isArray(advice.preferred_work) || !advice.preferred_work.length) {
            fallback('FALLBACK_INVALID_ADVICE', 'advice needs source references, rationale, and ordered exact work selectors');
          } else {
            for (const [index, selector] of advice.preferred_work.entries()) {
              if (!object(selector)) continue;
              let matches = [];
              if (selector.mode === 'CANONICAL_TASK' && text(selector.task_id) && text(selector.publication_id)) {
                matches = pool.tasks.filter(t => t.task_id === selector.task_id && t.publication_id === selector.publication_id);
              } else if (selector.mode === 'REVIEW' && text(selector.result_ref)) {
                matches = pool.reviews.filter(r => r.result_ref === selector.result_ref);
              } else if (selector.mode === 'PORTABLE' && text(selector.frontier_ref)) {
                matches = pool.portable.filter(p => p.frontier_ref === selector.frontier_ref);
              }
              if (matches.length !== 1) continue;
              const chosen = matches[0];
              const choice = selector.mode === 'CANONICAL_TASK'
                ? {mode: 'CANONICAL_TASK', task_id: chosen.task_id, publication_id: chosen.publication_id}
                : {...clone(chosen), mode: selector.mode};
              choice.selection = {method: 'SOURCE_BOUND_PREFERENCE_WITHIN_SELECTED_MOTHER',
                strategy_ref: advice.strategy_ref, frontier_ref: advice.frontier_ref,
                rationale: advice.rationale, preference_index: index};
              return [choice, {status: 'APPLIED', mother_problem_id: group, preference_index: index}];
            }
            fallback('FALLBACK_NO_UNIQUE_MATCH', 'no exact selector uniquely matches a current eligible candidate');
          }
        }
      }
    }
    if (pool.tasks.length) {
      const [chosen, detail] = chooseTask(pool.tasks, seed, now);
      return [{mode: 'CANONICAL_TASK', task_id: chosen.task_id, publication_id: chosen.publication_id, selection: detail}, diagnostic];
    }
    if (pool.reviews.length) {
      const chosen = minimum(pool.reviews, p => race(seed, 'review-result', p.result_ref));
      return [{...clone(chosen), mode: 'REVIEW'}, diagnostic];
    }
    const chosen = minimum(pool.portable, p => race(seed, 'portable-frontier', p.frontier_ref));
    return [{...clone(chosen), mode: 'PORTABLE'}, diagnostic];
  }
  function candidates(map, inventory, request, groups) {
    const byGroup = {}, diagnostics = {unmapped_tasks: [], role_mismatch_tasks: [], stale_mapping_tasks: [], excluded_group_tasks: [], review_only_tasks: [], unknown_waiting_history: true};
    const allowed = request.allowed_task_kinds || ['RESEARCH'];
    require(Array.isArray(allowed), 'allowed_task_kinds must be a list');
    const sourceRole = request.source_role || request.worker_role;
    for (const task of inventory.tasks || []) {
      if (task.dispatch_state !== 'NEEDS_DISPATCH' || !allowed.includes(task.kind)) continue;
      const assignment = map.task_assignments[task.task_id] || {}, group = assignment.mother_problem_id;
      if (assignment.status !== 'MAPPED' || !group) { diagnostics.unmapped_tasks.push(task.task_id); continue; }
      if (assignment.publication_id && assignment.publication_id !== task.publication_id) { diagnostics.stale_mapping_tasks.push(task.task_id); continue; }
      if (!groups[group] || !scientificOpen(groups[group])) { diagnostics.excluded_group_tasks.push(task.task_id); continue; }
      const required = (task.continuation || {}).required_role;
      if (required && required !== sourceRole) { diagnostics.role_mismatch_tasks.push(task.task_id); continue; }
      if (!task.publication_id) continue;
      if (assignment.review_only_publication_id === task.publication_id ||
          task.review_required_for_research_continuation === true ||
          task.evidence_status === 'LEGACY_FROZEN_RETURN_PENDING_DRIVER_REVIEW' ||
          (task.continuation || {}).evidence_status === 'LEGACY_FROZEN_RETURN_PENDING_DRIVER_REVIEW') {
        diagnostics.review_only_tasks.push(task.task_id); continue;
      }
      byGroup[group] ||= {tasks: [], portable: [], reviews: []}; byGroup[group].tasks.push(task);
    }
    for (const portable of request.portable_candidates || []) {
      const group = portable.mother_problem_id;
      require(groups[group] && scientificOpen(groups[group]), 'portable candidate must name an OPEN scientific allocation group');
      for (const field of ['frontier_ref','source_permission_ref','author_ref']) nonempty(portable[field], 'portable ' + field);
      byGroup[group] ||= {tasks: [], portable: [], reviews: []}; byGroup[group].portable.push(portable);
    }
    for (const review of request.review_candidates || []) {
      const group = review.mother_problem_id;
      require(groups[group] && scientificOpen(groups[group]), 'review candidate must name an OPEN scientific allocation group');
      for (const field of ['result_ref','driver_authorization_receipt_ref','author_ref']) nonempty(review[field], 'review ' + field);
      byGroup[group] ||= {tasks: [], portable: [], reviews: []}; byGroup[group].reviews.push(review);
    }
    diagnostics.scientific_open_without_candidate = Object.keys(groups).filter(g => scientificOpen(groups[g]) && !byGroup[g]).sort();
    diagnostics.selection_is_claim = false;
    return [byGroup,diagnostics];
  }
  function runStatus(run, now) {
    if (run.recovery_required) return 'RECOVER_ORIGINAL_RUN_AND_PENDING_WRITES';
    if (run.state === 'RESERVED') return 'VERIFY_EXACT_NATIVE_OR_PORTABLE_AUTHORIZATION_THEN_START';
    if (run.state === 'STARTED') {
      if (now >= clock(run.deadline_at)) return 'CHECKPOINT_AND_RELEASE_NOW_DO_NOT_START_MORE_SCIENCE';
      if (now >= clock(run.save_by_at)) return 'SAVE_AND_PREPARE_LEGAL_HANDOFF';
      return 'CONTINUE_WITHIN_ORIGINAL_SLOT';
    }
    return 'NO_MORE_SCIENTIFIC_WORK_IN_THIS_PLATFORM_RUN';
  }
  function executionEvidence(execution, run, map) {
    require(execution && typeof execution === 'object', 'execution evidence is required');
    require(['CANONICAL_TASK','PORTABLE','REVIEW'].includes(execution.mode), 'unknown execution mode');
    if (execution.mode === 'CANONICAL_TASK') {
      const task = nonempty(execution.task_id, 'exact task_id'), assignment = map.task_assignments[task] || {};
      require(assignment.status === 'MAPPED' && assignment.mother_problem_id === run.mother_problem_id,
        'authorized exact task must belong to the reserved mother problem');
      nonempty(execution.publication_id, 'current publication_id');
      require(!assignment.publication_id || assignment.publication_id === execution.publication_id,
        'new publication requires a current authoritative allocation mapping');
      if (run.state === 'RESERVED')
        require(assignment.review_only_publication_id !== execution.publication_id,
          'review-only publication cannot start a canonical research task');
      nonempty(execution.authorization_receipt_ref, 'genuine current native authorization receipt');
    } else if (execution.mode === 'PORTABLE') {
      for (const field of ['frontier_ref','source_permission_ref','author_ref']) nonempty(execution[field], 'portable ' + field);
      require(execution.mother_problem_id === run.mother_problem_id, 'portable execution must belong to the reserved mother problem');
    } else {
      for (const field of ['result_ref','driver_authorization_receipt_ref','author_ref']) nonempty(execution[field], 'review ' + field);
      require(execution.mother_problem_id === run.mother_problem_id, 'review must belong to the reserved mother problem');
    }
    return clone(execution);
  }
  function plan({operation, allocation_map: map, ledger, inventory={}, request, ledger_raw, ledger_blob_sha}) {
    require(['reserve','start','finish','interrupt','cancel','status'].includes(operation), 'unknown operation');
    const groups = groupsFrom(map); validateLedger(ledger);
    const now = clock(request.now), beforeText = ledger_raw === undefined ? encoded(ledger) : ledger_raw;
    require(encoded(JSON.parse(beforeText)) === encoded(ledger), 'ledger bytes do not match parsed ledger');
    const expected = nonempty(ledger_blob_sha, 'GitHub-provided ledger_blob_sha');
    require(/^[0-9a-f]{40}$/.test(expected), 'ledger_blob_sha must be the GitHub file blob SHA');
    if (request.expected_blob_sha !== undefined) require(request.expected_blob_sha === expected, 'read ledger blob SHA does not match exact input bytes');
    const after = clone(ledger), id = nonempty(request.run_id, 'actual platform run_id'), worker = nonempty(request.worker_id, 'worker_id');
    let run = after.runs[id], changed = false, nextAction = null, diagnostics = {};
    if (run) require(run.worker_id === worker, 'run_id belongs to another worker');
    if (operation === 'reserve') {
      if (run) nextAction = runStatus(run, now);
      else {
        nonempty(request.run_identity_ref, 'verified current platform-run identity reference');
        nonempty(request.worker_role, 'worker_role');
        const seed = nonempty(request.selection_seed, 'new-run random selection_seed');
        require(request.pending_mutation_resolved === true, 'reconcile pending/UNKNOWN writes before reserving another slot');
        require(request.prior_execution_safely_released === true, 'existing own execution must be safely released; passive lease expiry is insufficient');
        require(!after.active_run_by_worker[worker], 'worker has unresolved earlier run ' + String(after.active_run_by_worker[worker] || ''));
        let poolByGroup; [poolByGroup,diagnostics] = candidates(map,inventory,request,groups);
        const globalGroups = Object.keys(groups).filter(g => budgetAvailable(groups[g]));
        diagnostics.source_unavailable_groups = Object.keys(groups).filter(g => scientificOpen(groups[g]) && !budgetAvailable(groups[g])).map(g => ({
          mother_problem_id:g,reason:groups[g].availability_reason,evidence:groups[g].evidence,recheck_after:groups[g].recheck_after,
          recheck_due:now >= clock(groups[g].recheck_after)}));
        if (!globalGroups.length) nextAction = 'NO_OPEN_SCIENTIFIC_MOTHER_PROBLEM';
        else {
          const scores = Object.fromEntries(globalGroups.map(g => [g,(after.groups[g]?.served_slots||0)+(after.groups[g]?.inflight_slots||0)]));
          const least = Math.min(...Object.values(scores));
          const lowest = globalGroups.filter(g => scores[g] === least);
          const executable = globalGroups.filter(g => poolByGroup[g]);
          const selectedScore = executable.length ? Math.min(...executable.map(g => scores[g])) : null;
          const available = executable.filter(g => scores[g] === selectedScore);
          const deferred = selectedScore === null ? [] : globalGroups.filter(g => scores[g] < selectedScore).sort();
          diagnostics.global_group_scores = scores;
          diagnostics.global_minimum_service_groups = lowest.slice().sort();
          diagnostics.minimum_groups_without_worker_candidate = lowest.filter(g => !poolByGroup[g]).sort();
          diagnostics.executable_minimum_service_score = selectedScore;
          diagnostics.deferred_lower_service_groups = deferred;
          if (!available.length) nextAction = 'NO_SLOT_FOR_ROLE_FIND_AUTHORIZED_FRONTIER';
          else {
          const group = minimum(available, g => race(seed,'equal-mother-tie',g));
          const [choice, preferenceDiagnostic] = chooseWork(poolByGroup[group], request, group, seed, now);
          if (preferenceDiagnostic) diagnostics.within_mother_preference = preferenceDiagnostic;
          run = {run_id:id,worker_id:worker,worker_role:request.worker_role,source_role:request.source_role||null,
            run_identity_ref:request.run_identity_ref,mother_problem_id:group,state:'RESERVED',reserved_at:at(now),
            nominal_seconds:600,allocation_map_source_commit:map.source_commit||null,selection_seed:seed,selection:choice,recovery_required:false,
            inventory_snapshot_id:inventory.snapshot_id||null,service_score_before:scores[group]};
          if (deferred.length) run.deferred_lower_service_groups = deferred;
          after.runs[id] = run; after.active_run_by_worker[worker] = id; bucket(after,group).inflight_slots++;
          changed = true; nextAction = 'COMMIT_RESERVATION_CAS_THEN_VERIFY_EXACT_AUTHORIZATION';
          }
        }
      }
    } else if (operation === 'status') {
      require(run, 'unknown run_id'); nextAction = runStatus(run,now);
    } else if (operation === 'start') {
      require(run,'reserve this actual platform run first');
      const execution = executionEvidence(request.execution,run,map);
      if (['STARTED','YIELDED'].includes(run.state)) {
        require(encoded(run.execution) === encoded(execution), 'start retry changes execution evidence'); nextAction = runStatus(run,now);
      } else {
        require(run.state === 'RESERVED', 'cancelled run cannot start');
        require(!run.recovery_required, 'resolve interrupted reservation before start');
        require(request.reservation_cas_verified === true, 'verify committed reservation before start');
        require(groups[run.mother_problem_id] && budgetAvailable(groups[run.mother_problem_id]), 'mother problem is no longer OPEN, scientific, and budget-available');
        require(now >= clock(run.reserved_at), 'start precedes reservation');
        Object.assign(run,{state:'STARTED',execution,started_at:at(now),deadline_at:at(now+600000),save_by_at:at(now+480000)});
        bucket(after,run.mother_problem_id).started_slots++; changed = true;
        nextAction = 'COMMIT_START_CAS_BEFORE_SCIENCE_STOP_BY_DEADLINE';
      }
    } else if (operation === 'interrupt') {
      require(run && ACTIVE.has(run.state), 'only an active slot can be interrupted');
      const reason = nonempty(request.reason,'interruption reason');
      if (!run.recovery_required) {
        Object.assign(run,{recovery_required:true,interrupted_at:at(now),interruption_reason:reason}); changed = true;
      }
      nextAction = 'RECOVER_ORIGINAL_RUN_NO_AUTO_EXPIRY_NO_NEW_SLOT';
    } else if (operation === 'cancel') {
      require(run,'unknown run_id');
      if (run.state === 'CANCELLED') nextAction = runStatus(run,now);
      else {
        require(run.state === 'RESERVED', 'started research consumes service even if no progress; finish it');
        nonempty(request.reason,'cancellation reason');
        require(request.no_science_started === true, 'cannot cancel an executed slot');
        require(request.pending_mutation_resolved === true && request.prior_execution_safely_released === true,
          'cancel requires reconciled writes and no protected execution');
        if (run.recovery_required) nonempty(request.reconciliation_receipt_ref,'interruption reconciliation receipt');
        Object.assign(run,{state:'CANCELLED',ended_at:at(now),cancellation_reason:request.reason,recovery_required:false});
        bucket(after,run.mother_problem_id).inflight_slots--; delete after.active_run_by_worker[worker]; changed = true;
        nextAction = 'COMMIT_CANCELLATION_NO_SERVICE_OR_RESULT_CREDIT';
      }
    } else if (operation === 'finish') {
      require(run,'unknown run_id');
      if (run.state === 'YIELDED') nextAction = runStatus(run,now);
      else {
        require(run.state === 'STARTED','unexecuted reservations cannot be recorded as served');
        const evidence = request.finish_evidence;
        require(evidence && typeof evidence === 'object','finish_evidence is required');
        require(evidence.safe_boundary_verified === true && evidence.pending_mutation_resolved === true,
          'finish requires safe boundary and reconciled writes; passive expiry is insufficient');
        nonempty(evidence.outcome,'honest scientific outcome including NO_PROGRESS or PARTIAL');
        if (run.execution.mode === 'CANONICAL_TASK')
          nonempty(evidence.release_receipt_ref||evidence.terminal_receipt_ref,'verified native release=true checkpoint or legal terminal receipt');
        else if (run.execution.mode === 'PORTABLE') {
          nonempty(evidence.frontier_checkpoint_ref,'portable scientific frontier/checkpoint reference');
          require(['DURABLE','KNOWN_PERSISTENCE_DEBT'].includes(evidence.source_save_status),'portable persistence must be durable or explicitly known debt');
          if (evidence.source_save_status === 'DURABLE') nonempty(evidence.source_evidence_ref,'source commit/path/hash evidence');
          else nonempty(evidence.persistence_debt_ref,'honest known persistence debt reference');
        }
        else nonempty(evidence.review_evidence_ref,'genuine mathematical review evidence/record');
        if (run.execution.protected_research_run_ref)
          nonempty(evidence.release_receipt_ref||evidence.terminal_receipt_ref,'release evidence for an actually protected research run');
        if (run.recovery_required) nonempty(evidence.reconciliation_receipt_ref,'interruption reconciliation receipt');
        require(now >= clock(run.started_at),'finish precedes start');
        const elapsed = (now-clock(run.started_at))/1000;
        Object.assign(run,{state:'YIELDED',ended_at:at(now),recovery_required:false,finish_evidence:clone(evidence),
          observed_wall_elapsed_seconds:elapsed,overrun_wall_seconds:Math.max(0,elapsed-600)});
        const value = bucket(after,run.mother_problem_id);
        value.inflight_slots--; value.served_slots++; value.observed_wall_elapsed_seconds += elapsed;
        delete after.active_run_by_worker[worker]; changed = true;
        nextAction = 'COMMIT_YIELD_ONE_SERVED_SLOT_REGARDLESS_OF_SCIENTIFIC_OUTCOME';
      }
    }
    if (changed) { after.revision++; after.updated_at = at(now); validateLedger(after); }
    const afterText = changed ? encoded(after) : beforeText, selected = run?.execution || run?.selection || {};
    return {schema:PLAN_SCHEMA,operation,execution_authorized:false,selection_is_claim:false,commit_required:changed,
      expected_blob_sha:expected,ledger_after:after,ledger_after_text:afterText,run_id:id,
      mother_problem_id:run?.mother_problem_id||null,exact_task_id:selected.task_id||null,execution_mode:selected.mode||null,
      state:run?.state||null,nominal_seconds:600,next_action:nextAction,diagnostics,
      retry_rule:'CAS_CONFLICT_OR_UNKNOWN_READ_BACK_ORIGINAL_RUN_ID_NEVER_CHANGE_ID',
      measurement_limit:'NOMINAL_SLOTS; WALL_ELAPSED_INCLUDES_INTERRUPTION; CPU_AND_TOKENS_UNOBSERVED'};
  }
  return Object.freeze({plan,newLedger,encoded,PlanError,
    MAP_SCHEMA,LEDGER_SCHEMA,PLAN_SCHEMA,QUANTUM_SECONDS,SAVE_MARGIN_SECONDS});
})();

