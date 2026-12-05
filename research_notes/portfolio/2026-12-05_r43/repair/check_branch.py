"""Read and verify the first Shor return, its original manifest and the native diagnostic."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

REPO = 'awdawmip/enterprise-math'
TASK = 'RS-SHOR-FAST-ROUGH-INTERVAL-GCD'
PUB = 'TP2-C193F8CB279ADF29D4ED'
RR = 'RR-9E2E2263B072F6819121'
ER = 'ER-B55AFFE878F086432061'
BRANCH = 'a9f36797cefd2527eaaf9ce6a481e8ae2f280d02'
OWNER = 'edf3b750d7af87be0d8f4459d53972cd80c02317'
AUTHOR = 'EM-SHOR-47F805'
CHECKER = 'scripts/check_shor_fast_rough_interval_gcd.py'
RETURN = 'research_returns/SHOR_FAST_ROUGH_INTERVAL_GCD_RETURN_20260828.md'
EXPECTED_STDOUT = 'PASS generated_legal_cases=21477 rational_projector_checks=1280 square_multiplicity_guard=B3_p11_z22'


def api(path):
    return json.loads(subprocess.check_output(['gh', 'api', f'repos/{REPO}/{path}']))


def original(path, commit):
    item = api(f'contents/{path}?ref={commit}')
    data = base64.b64decode(item['content'])
    git_blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
    assert git_blob == item['sha']
    return data, {'path': path, 'git_blob_sha1': git_blob, 'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)}


def verify(source):
    sys.path.insert(0, str(source))
    from control_plane import research_control_bootstrap
    research_control_bootstrap.install(source)
    from control_plane.research_result_records_impl import audit_result_record
    rr_path = f'research_result_records/{TASK}/{RR}.json'
    er_path = f'research_execution_records/{TASK}/{ER}.json'
    raw, rr_pin = original(rr_path, BRANCH)
    execution, er_pin = original(er_path, BRANCH)
    rr, er = json.loads(raw), json.loads(execution)
    assert rr['research_result_id'] == RR and rr['task_publication_id'] == er['publication_id'] == PUB
    assert rr['researcher_id'] == er['researcher_id'] == AUTHOR and rr['owner_head_at_freeze'] == OWNER
    assert rr['execution_record_id'] == er['execution_record_id'] == ER and rr['task_id'] == er['task_id'] == TASK
    assert rr['claim_id'] == er['claim_id'] and 'ROUGH_SEMIPRIME_B2_COARSE_LOCATOR' in rr['unresolved_residue']
    commit = api('commits/' + BRANCH)
    assert [x['sha'] for x in commit['parents']] == [OWNER] and [x['filename'] for x in commit['files']] == [rr_path]
    events = {}
    for number, kind in ((5449273923, 'CLAIM'), (5449392528, 'HANDOFF')):
        comment = api(f'issues/comments/{number}')
        event = json.loads(comment['body'])
        assert comment['user']['id'] == 30957095 and comment['author_association'] == 'OWNER'
        assert (event['event'], event['task_id'], event['publication_id'], event['claim_id'], event['researcher_id']) == (kind, TASK, PUB, er['claim_id'], AUTHOR)
        if kind == 'HANDOFF':
            assert event['result_id'] == RR and BRANCH in event['source_ref']
        events[kind] = dict(id=number, server_time=comment['created_at'])
    outputs = []
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        assert {item['path'] for item in rr['output_manifest']} == {RETURN, CHECKER}
        for item in rr['output_manifest']:
            path = item['path']
            data, pin = original(path, BRANCH)
            assert original(path, OWNER)[0] == data
            assert item['git_blob_sha1'] == 'sha1:' + pin['git_blob_sha1'] and 'sha256' not in item
            outputs.append({**pin, 'original_manifest_hash': 'git_blob_sha1'})
            actual = root / path
            actual.parent.mkdir(parents=True, exist_ok=True)
            actual.write_bytes(data)
        errors = [s.removeprefix(rr_path + ': ') for s in audit_result_record({**rr, '_record_path': rr_path}, er, root)]
        assert sorted(errors) == sorted(['execution-linked field mismatch: publication_id', 'return artifact missing',
            'invalid terminal_verdict', 'invalid method_harvest', 'invalid independence_status', 'invalid source_exposure_status',
            'output digest drift: ' + RETURN, 'output digest drift: ' + CHECKER])
        stdout = subprocess.check_output([sys.executable, '-IB', str(root / CHECKER)], cwd=root, text=True).strip()
        assert stdout == EXPECTED_STDOUT
    return dict(branch=BRANCH, owner_head=OWNER, first_result_time=commit['commit']['committer']['date'], task=TASK, publication=PUB,
                result=RR, execution=ER, author=AUTHOR, events=events, result_pin=rr_pin, execution_pin=er_pin, output_pins=outputs,
                original_status=rr['terminal_verdict'], residue=rr['unresolved_residue'], raw_audit=errors, checker=stdout)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-repo', type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(verify(args.source_repo.resolve()), ensure_ascii=False, indent=2))
