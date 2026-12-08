#!/usr/bin/env python3
"""Replay only Round22's new finite evidence; retain frozen analytical scope."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PREVIOUS_NAME = 'riemann_semiprime_entropy_fixed_factor_residual_spectrum_20261205'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--previous', type=Path, default=HERE/'previous'/PREVIOUS_NAME)
    parser.add_argument('--result', type=Path, default=HERE/'REPLAY_RESULT.json')
    args = parser.parse_args()
    deps = json.loads((HERE/'REPLAY_DEPENDENCIES.json').read_text())
    dependency_rows = []
    for row in deps['files']:
        p = args.previous/row['path']
        got = digest(p)
        if got != row['sha256']:
            raise RuntimeError('Frozen dependency mismatch: '+row['path'])
        dependency_rows.append({'path':row['path'], 'sha256':got, 'status':'MATCH'})

    outputs = [
        'simplex_probe_certificate.json',
        'generating/minimal_probe.json',
        'generating/generating_certificate.json',
        'arithmetic/complete_triprime_certificate.json',
        'critical/critical_half_certificate.json',
        'shifted/shifted_cutoff_certificate.json',
    ]
    replay_rows = []
    with tempfile.TemporaryDirectory(prefix='em_r22_replay_') as temporary:
        tmp = Path(temporary)
        for directory in ['generating','arithmetic','critical','shifted']:
            (tmp/directory).mkdir()
        commands = [
            ['probe_simplex.py','--output',str(tmp/outputs[0])],
            ['generating/certify_generating.py','--output-dir',str(tmp/'generating')],
            ['arithmetic/certify_complete_triprime.py','--output',str(tmp/outputs[3])],
            ['critical/certify_critical_half.py','--output',str(tmp/outputs[4])],
            ['shifted/certify_shifted_cutoff.py',
             '--primitives',str(tmp/outputs[3]),'--output',str(tmp/outputs[5])],
        ]
        for command in commands:
            completed = subprocess.run([sys.executable,'-B',str(HERE/command[0]),*command[1:]],
                                       text=True,capture_output=True,check=False)
            if completed.returncode:
                raise RuntimeError(command[0]+' failed:\n'+completed.stderr[-3000:])
        for path in outputs:
            actual = (tmp/path).read_bytes()
            expected = (HERE/path).read_bytes()
            if actual != expected:
                raise RuntimeError('New certificate differs from saved bytes: '+path)
            replay_rows.append({'path':path,'bytes':len(actual),
                                'sha256':hashlib.sha256(actual).hexdigest(),
                                'status':'BYTE_EXACT'})
    result = {
        'schema':'EM_R22_UNIFIED_REPLAY_V1','status':'PASS',
        'scientific_predecessor':deps['scientific_predecessor'],
        'frozen_dependencies':dependency_rows,'new_certificate_replays':replay_rows,
        'new_generators_executed':5,
        'cross_branch_binding':'Shifted-cutoff generator consumes this replay newly generated triprime primitive certificate.',
        'predecessor_programs_executed':0,
        'new_original_G_queries':0,'new_zero_queries':0,
        'scope':'Exact bounded algebra and constants only; infinite-parameter conclusions use the stated written proofs.',
    }
    args.result.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(json.dumps({'status':'PASS','frozen_dependencies':len(dependency_rows),
                      'new_generators':5,'BYTE_EXACT_certificates':len(replay_rows),
                      'predecessor_programs_executed':0},indent=2))


if __name__ == '__main__':
    main()
