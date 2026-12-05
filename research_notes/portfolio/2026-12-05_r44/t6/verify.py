"""Compile and recompute every Q17 split. Optionally run the pinned earlier algorithm too."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
LEGACY = 'research_notes/portable_direct/T6_P13_Q18_ASYMMETRIC_11_7_20261203_a8bd66fa.js'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--legacy-root', type=Path, help='Source checkout containing the immutable JS at the path in the report')
    args = parser.parse_args()
    reference = json.loads((HERE / 'verification.json').read_text())
    with tempfile.TemporaryDirectory() as workspace:
        exe = Path(workspace) / 'check'
        subprocess.run(['g++','-O3','-std=c++17','-Wall','-Wextra','-pedantic',str(HERE/'check.cpp'),'-o',str(exe)],check=True)
        subprocess.run([str(exe),'--self-test'],check=True)
        for row in reference['splits']:
            expected = row['independent_cpp']
            qa,qb=map(str,(expected['QA'],expected['QB']))
            actual = json.loads(subprocess.check_output([str(exe),qa,qb]))
            if actual != expected:
                raise ValueError(f'Q17({qa},{qb}) C++ report differs')
            if args.legacy_root:
                js=json.loads(subprocess.check_output(['node',str(HERE/'legacy_replay.js'),str(args.legacy_root/LEGACY),qa,qb]))
                if js!=row['pinned_js']:
                    raise ValueError(f'Q17({qa},{qb}) pinned JS report differs')
            print(f'Q17({qa},{qb}) lifts={actual["lifts"]} probes={actual["probes"]} exact={actual["exact"]}')
    if sum(r['independent_cpp']['probes'] for r in reference['splits']) != reference['total_candidate_probes']:
        raise ValueError('aggregate mismatch')


if __name__=='__main__':
    main()
