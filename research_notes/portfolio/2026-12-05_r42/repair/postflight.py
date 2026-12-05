"""Recheck the Source transaction by immutable commit and replay the supplied Issue 240 snapshot."""
import argparse
import base64
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

TASK='RS-SIMPLE-LOOP-R4-MACRO-DEPTH-CLASSIFICATION'
OLD='TP2-9AB05574C3CA5534CB39'
BASE='ba15dd3e4fddac4b91d603d1bd9c65b5c713bfe2'
ACTIVE='research_task_integrity_quarantines.json'
HISTORY='research_task_record_audit_quarantines.json'
OLD_REC=f'research_task_records/{TASK}/{OLD}.json'
OLD_BOOK='research_tasks/SIMPLE_LOOP_R4_MACRO_DEPTH_CLASSIFICATION_20260828.md'
NEW_BOOK='research_tasks/SIMPLE_LOOP_R4_MACRO_DEPTH_CLASSIFICATION_DRIVER_INTAKE_R42.md'
RR='RR-43098A66BEAEFCBC0F4B'
ACTION=(f'RESEARCH_DRIVER: verify the Generation-1 source and authenticated handoff 5449496603 for {RR}, '
        'retain its G1 publication, author and nonblind provenance, and decide a lawful intake route before review. '
        'Keep this stable task out of fresh research dispatch pending explicit disposition. Do not rerun the '
        'delivered classification or create a replacement-collision successor without separate authority.')
BLOCK={'missing_object':f'Authorized Generation-1 intake and Driver disposition for {RR} at original {OLD}',
       'necessity':'The original owner handed off a completed branch result. Its RR/ER are not operational main records; fresh selection would repeat the old mathematical request.',
       'owner':'RESEARCH_DRIVER / authorized historical-result intake or publication-lifecycle authority',
       'unblock_condition':'Record the actual source-approved G1 intake/review route and its explicit disposition. Any separately scoped new execution needs its own valid authority and claim. An exact G1 RR on a branch alone grants neither.'}
def git(root,*args):
    return subprocess.check_output(['git','-C',str(root),*args])

AFTER = '7a8f6328d42e2a0fca7d5ec5e7846bdc457e6338'
G2 = 'TP2-3D41F5A7FFA7CA948144'
NEW_REC = f'research_task_records/{TASK}/{G2}.json'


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
    args = parser.parse_args()
    root = args.source_repo.resolve()
    assert git(root, 'rev-parse', 'HEAD').decode().strip() == AFTER
    assert git(root, 'rev-parse', AFTER+'^').decode().strip() == BASE
    updated = git(root, 'diff', '--name-only', BASE, AFTER).decode().splitlines()
    assert set(updated) == {ACTIVE, HISTORY, NEW_BOOK, NEW_REC}
    bindings = {}
    for path in [*updated, OLD_REC, OLD_BOOK]:
        data, bindings[path] = remote_tree_entry(path, AFTER)
        assert data == git(root, 'show', AFTER+':'+path) == (root/path).read_bytes()
        if path in (OLD_REC, OLD_BOOK):
            assert git(root, 'show', BASE+':'+path) == data
    from sys import path as import_path
    import_path.insert(0, str(root))
    from control_plane import research_control_bootstrap as boot
    boot.install(root)
    from tools import research_task_records as records, research_dispatch_core as dc, research_dispatch as dispatch, research_result_records as results
    from control_plane.research_continuation import _route
    from control_plane import check_post_cutover_publication_envelope as envelope
    assert not records.audit(root) and not envelope.audit(root)
    current = records.current_records(root)[TASK]
    assert current['publication_id'] == G2 and current['supersedes_publication_id'] == OLD
    assert current['effective_leverage'] == 'MEDIUM' and current['effective_priority'] == 'P2'
    assert current['taskbook_blob_sha1'] == 'sha1:'+bindings[NEW_BOOK]['git_blob_sha1']
    assert current['publisher_role'] == 'RESEARCH_DRIVER' and current['publisher_id'] == 'EM-DVR-E37119'
    mentions = json.loads(args.ledger.read_bytes())
    events = dc.events_from_github_comments(mentions, root=root)
    task_events = [e for e in events if e.get('task_id') == TASK]
    assert any(e.get('event') == 'HANDOFF' and e.get('publication_id') == OLD and e.get('result_id') == RR for e in task_events)
    definition = dispatch.registered_definition(current, root=root)
    runtime = dispatch.reduce_definition(definition, events, now=datetime.now(timezone.utc), root=root)
    assert runtime['state'] == runtime['dispatch_state'] == 'BLOCKED' and runtime['claim_id'] is None
    assert runtime['hard_block'] == BLOCK and current['next_action'] == ACTION
    route = _route(runtime, result_available=False)
    assert not route['execution_authorized'] and route['action'] == 'RESOLVE_EXACT_RECORDED_CONTROL_BLOCK'
    assert results.task_result_state(TASK,root,G2) is None
    ledger_bytes = json.dumps(mentions, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    full = dict(commit=AFTER, parent=BASE, publication=G2, source_paths=bindings,
                ledger_comments=len(mentions), ledger_sha256=hashlib.sha256(ledger_bytes).hexdigest(),
                generation_1_events=[{'event':e.get('event'),'github_id':e['_github']['comment_id'],'publication':e.get('publication_id')} for e in task_events],
                state=runtime['state'], dispatch=runtime['dispatch_state'], winner=runtime['claim_id'], hard_block=runtime['hard_block'],
                route=route, source_publication_audit_errors=0, source_envelope_audit_errors=0)
    print(json.dumps(full, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
