"""Read the R41 R037 control boundary at its exact source; no event or writer is called."""
import argparse
from datetime import datetime
import json
from pathlib import Path
import subprocess
import sys

SOURCE='a6d8a0127ac77195ff0d9b79cbc9d5ed8da5e742'
TASK='RS-R037-R033-R034-INDEPENDENT-ALGORITHM-DATA-REPLICATION-AUDIT'
PUB='TP2-FEE5990D460CCB106345'
PARENT='LEGACY_CONTROL_CUTOVER_RS_R037_R033_R034_INDEPENDENT_ALGORITHM_DATA_REPLICATION_AUDIT'

def main(root):
    assert subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()==SOURCE
    sys.path.insert(0,str(root))
    import research_objective_records as objectives
    from control_plane import research_control_bootstrap as bootstrap
    from tools import research_dispatch_core as dispatch, research_result_records as results, research_task_records as tasks
    bootstrap.install(root)
    p=tasks.current_records(root)[TASK]
    assert p['publication_generation']==1 and p['publication_id']==PUB
    assert p['parent_objective_id']==PARENT and p.get('parent_objective_generation_id') is None
    assert objectives.current_head(PARENT,root) is None
    assert list((root/'research_task_records'/TASK).glob('*.json'))==[root/'research_task_records'/TASK/(PUB+'.json')]
    assert not list((root/'research_execution_records'/TASK).glob('*.json'))
    assert not list((root/'research_result_records'/TASK).glob('*.json'))
    assert results.task_result_state(TASK,root,PUB) is None
    charter=json.loads((root/'control_plane/historical_result_intake_contract.json').read_bytes())
    assert not any(t['target_task_id']==TASK if 'target_task_id' in t else t['task_id']==TASK for t in charter['targets'])
    bare={'event':'UNBLOCK','task_id':TASK,'publication_id':PUB}
    assert dispatch._claimless_generation_gate_reason(p,bare) is None
    assert dispatch._claimless_generation_gate_reason(p,{**bare,'publication_id':'TP2-WRONG'}) is not None
    from tools import research_dispatch as native
    state=native.reduce_definition(native.registered_definition(p,root=root),[bare],now=datetime.fromisoformat('2026-12-05T01:00:00+00:00'),root=root)
    assert any('server-authenticated' in x['reason'] for x in state['ignored_events'])
    print('PASS: only G1, legacy parent without a current Objective head, no canonical mathematical RR/ER or HRI allowlist entry; wrong publication and unsigned mutation rejected.')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('source_checkout',type=Path)
    main(ap.parse_args().source_checkout.resolve())
