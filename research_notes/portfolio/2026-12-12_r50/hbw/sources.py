"""Verify published HBW sources before executing the typed BRC comparison."""
import ast
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SRC = 'src/enterprise_math/'
REL = SRC + 'heartbeat_weighted_germ_lift.py'
TEST = 'tests/test_heartbeat_weighted_germ_lift.py'
WL = 'research_notes/heartbeat_weighted_lift_20260927_AD0416/'
WM = 'research_notes/heartbeat_weighted_germ_lift_20260927_AD0416/'
WL_PIN = '9fcdbe1ad147a125464ae35fcf1dff493cec505d'
WM_PIN = '6dd526fbf08aa97baea181548c0d8240f7c12b82'
TASK_PIN = '143a0fe1d12f75ccef8c3a4fd25a94ae5af69c57'


def read_json(name):
    return json.loads((ROOT / name).read_text())


def check(test, why):
    if not test:
        raise ValueError(why)


def manifest(git=False):
    pins = {}

    def bind(name, commit):
        data = (ROOT / name).read_bytes()
        blob = sha1(b'blob ' + str(len(data)).encode() + b'\x00' + data).hexdigest()
        if git:
            ref = commit + ':' + name
            check(subprocess.check_output(['git', 'cat-file', 'blob', ref], cwd=ROOT) == data, ref)
        pins[name] = dict(blob=blob, sha256=sha256(data).hexdigest(), commit=commit)
        return data

    for task in ('WL-WM-RECONCILE', 'WEIGHTED-STABILIZER-IMAGE-KERNEL',
                 'WEIGHTED-MULTILAYER-FAMILY'):
        bind(f'research_tasks/RS-HBW-{task}-20260927.md', TASK_PIN)
    for rel in ('RESEARCH_NOTE.md', 'BRC_EXECUTION_RECEIPT.json', 'THEOREM_LEDGER.json',
                'RESULTS.json'):
        bind(WL + rel, WL_PIN)
        bind(WM + rel, WM_PIN)
    bind(WL + 'PUBLICATION.json', WL_PIN)
    bind(WL + 'snapshot/' + REL, WL_PIN)
    bind(WL + 'snapshot/' + TEST, WL_PIN)
    bind(TEST, WM_PIN)
    bind(SRC + '__init__.py', WM_PIN)
    pending = {'heartbeat_weighted_germ_lift', 'brc_feedback'}
    # Relative-import closure of the scientific module, not unrelated public re-exports.
    while pending:
        name = min(pending)
        pending.remove(name)
        path = SRC + name + '.py'
        if path not in pins:
            tree = ast.parse(bind(path, WM_PIN))
            pending.update(node.module for node in ast.walk(tree)
                           if isinstance(node, ast.ImportFrom) and node.level == 1)
    pub = read_json(WL + 'PUBLICATION.json')
    old = pub['preserved_git_blobs']
    receipt = read_json(WL + 'BRC_EXECUTION_RECEIPT.json')
    for kind, rel, key in [('source', REL, 'extension_sha256'), ('tests', TEST, 'tests_sha256')]:
        record = pins[WL + 'snapshot/' + rel]
        check(record['blob'] == old['original_' + kind] and record['sha256'] == receipt[key], rel)
    check(pins[REL]['blob'] == pub['concurrent_variant']['source_blob'], REL)
    for name, digest in read_json(WL + 'RESULTS.json')['frozen_brc_sources'].items():
        check(pins[SRC + name]['sha256'] == digest, name)
    for name, digest in read_json(WM + 'RESULTS.json')['checks']['unchanged_source_blobs'].items():
        check(pins[SRC + name]['blob'] == digest, name)
    return pins


def verify(git=False):
    data = manifest(git)
    check(data == read_json(HERE / 'sources.json'), 'source drift')
    return data


if __name__ == '__main__':
    if sys.argv[1:] == ['--manifest']:
        print(json.dumps(manifest(git=True), indent=2, sort_keys=True))
    else:
        print('source files verified', len(verify(git='--git' in sys.argv)))
