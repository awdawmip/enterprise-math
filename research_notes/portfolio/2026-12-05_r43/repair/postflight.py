"""Recheck the Source transaction by immutable commit and replay the supplied Issue 240 snapshot."""
import argparse
import base64
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

TASK = 'RS-SHOR-FAST-ROUGH-INTERVAL-GCD'
OLD = 'TP2-C193F8CB279ADF29D4ED'
BASE = 'e5503870e94c617b14172413cc8314485b982a29'
RR = 'RR-9E2E2263B072F6819121'
ACTIVE = 'research_task_integrity_quarantines.json'
HISTORY = 'research_task_record_audit_quarantines.json'
OLD_REC = f'research_task_records/{TASK}/{OLD}.json'
OLD_BOOK = 'research_tasks/SHOR_FAST_ROUGH_INTERVAL_GCD_20260828.md'
NEW_BOOK = 'research_tasks/SHOR_FAST_ROUGH_INTERVAL_GCD_DRIVER_INTAKE_R43.md'
EXPECTED_BOOK_BLOB = '09fae158ffb373398c758babaca19ef80416bc5b'


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args])



def remote_tree_entry(path, at):
    record = json.loads(subprocess.check_output([
        'gh', 'api', f'repos/awdawmip/enterprise-math/contents/{path}?ref={at}'
    ]))
    contents = base64.b64decode(record['content'])
    digest = hashlib.sha1(b'blob ' + str(len(contents)).encode() + b'\0' + contents).hexdigest()
    assert digest == record['sha']
    return contents, dict(git_blob_sha1=digest, sha256=hashlib.sha256(contents).hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-repo', type=Path, required=True)
    parser.add_argument('--ledger', type=Path, required=True)
    parser.add_argument('--commit', required=True)
    parser.add_argument('--expected-parent', required=True)
    args = parser.parse_args()
    root = args.source_repo.resolve()
    after = args.commit
    parent = args.expected_parent
    assert len(after)==len(parent)==40
    assert git(root, 'rev-parse', 'HEAD').decode().strip() == after
    assert git(root, 'rev-parse', after+'^').decode().strip() == parent
    assert git(root, 'merge-base', BASE, parent).decode().strip() == BASE
    updated = git(root, 'diff', '--name-only', parent, after).decode().splitlines()
    (new_record,) = [p for p in updated if p.startswith(f'research_task_records/{TASK}/')]
    new_id = Path(new_record).stem
    assert set(updated) == {ACTIVE, HISTORY, NEW_BOOK, new_record}
    bindings = {}
    for path in [*updated, OLD_REC, OLD_BOOK]:
        data, bindings[path] = remote_tree_entry(path, after)
        assert data == git(root, 'show', after+':'+path) == (root/path).read_bytes()
        if path in (OLD_REC, OLD_BOOK):
            assert git(root, 'show', parent+':'+path) == data
    sys.path.insert(0, str(root))
    from control_plane import research_control_bootstrap as boot
    boot.install(root)
    from tools import research_task_records as records, research_dispatch_core as dc, research_dispatch as dispatch, research_result_records as results
    from control_plane.research_continuation import _route
    from control_plane import check_post_cutover_publication_envelope as envelope
    assert not records.audit(root) and not envelope.audit(root)
    current = records.current_records(root)[TASK]
    assert current['publication_id'] == new_id and current['supersedes_publication_id'] == OLD
    assert current['effective_leverage'] == 'MEDIUM' and current['effective_priority'] == 'P2'
    assert current['taskbook_blob_sha1'] == 'sha1:'+bindings[NEW_BOOK]['git_blob_sha1']
    assert bindings[NEW_BOOK]['git_blob_sha1']==EXPECTED_BOOK_BLOB
    from tools.research_taskbook import split_taskbook
    meta,_=split_taskbook((root/NEW_BOOK).read_text())
    assert current['publisher_role'] == 'RESEARCH_DRIVER' and current['publisher_id'] == 'EM-DVR-E37119'
    mentions = json.loads(args.ledger.read_bytes())
    events = dc.events_from_github_comments(mentions, root=root)
    task_events = [e for e in events if e.get('task_id') == TASK]
    assert any(e.get('event') == 'HANDOFF' and e.get('publication_id') == OLD and e.get('result_id') == RR for e in task_events)
    definition = dispatch.registered_definition(current, root=root)
    runtime = dispatch.reduce_definition(definition, events, now=datetime.now(timezone.utc), root=root)
    assert runtime['state'] == runtime['dispatch_state'] == 'BLOCKED' and runtime['claim_id'] is None
    assert runtime['hard_block'] == meta['hard_block'] and current['next_action'] == meta['next_action']
    route = _route(runtime, result_available=False)
    assert not route['execution_authorized'] and route['action'] == 'RESOLVE_EXACT_RECORDED_CONTROL_BLOCK'
    assert results.task_result_state(TASK,root,new_id) is None
    original = {e['_github']['comment_id'] for e in task_events if e.get('publication_id') == OLD}
    assert {5449273923,5449392528}.issubset(original)
    for r in task_events:
        if r.get('event')=='HANDOFF' and r.get('publication_id')==OLD:
            assert r.get('result_id')==RR
    assert current['publisher_role']=='RESEARCH_DRIVER' and new_id!=OLD
    ledger_bytes=json.dumps(mentions,sort_keys=True, ensure_ascii=False,separators=(',',':')).encode('utf-8')
    full = dict(commit=after, parent=parent, publication=new_id, source_paths=bindings,
                ledger_comments=len(mentions), ledger_sha256=hashlib.sha256(ledger_bytes).hexdigest(),
                generation_1_events=[{'event':e.get('event'),'github_id':e['_github']['comment_id'],'publication':e.get('publication_id')} for e in task_events],
                state=runtime['state'], dispatch=runtime['dispatch_state'], winner=runtime['claim_id'], hard_block=runtime['hard_block'],
                route=route, source_publication_audit_errors=0, source_envelope_audit_errors=0)
    print(json.dumps(full, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
