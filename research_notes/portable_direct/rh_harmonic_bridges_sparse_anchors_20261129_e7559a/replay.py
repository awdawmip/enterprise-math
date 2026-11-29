#!/usr/bin/env python3
"""Replay this round's five new certificates; read pinned predecessors only."""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--previous',type=Path,default=ROOT/'previous/riemann_block_means_green_anchor_cost_20261128')
    a=p.parse_args();previous=a.previous.resolve()
    deps=json.loads((ROOT/'DEPENDENCIES.json').read_text())
    for row in deps['pinned_input_files']:
        path=previous/row['path_in_previous']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256'],path
    with tempfile.TemporaryDirectory(prefix='em-r10-replay-') as d:
        temp=Path(d)
        commands=[
          ([sys.executable,str(ROOT/'harmonic_green/certify_harmonic_green.py'),'--check'],None,None),
          ([sys.executable,str(ROOT/'sparse_anchor/certify_sparse_anchor.py'),'--previous',str(previous/'bounded_source_anchors/bounded_source_anchors_certificate.json'),'--output',str(temp/'sparse.json')],temp/'sparse.json',ROOT/'sparse_anchor/sparse_anchor_certificate.json'),
          ([sys.executable,str(ROOT/'verify_transfer_weights.py'),'--output',str(temp/'weights.json')],temp/'weights.json',ROOT/'transfer_weights_certificate.json'),
          ([sys.executable,str(ROOT/'prime_certificate/certify_new_observations.py'),'--previous',str(previous),'--output',str(temp/'primes.json')],temp/'primes.json',ROOT/'prime_certificate/new_observations_certificate.json')]
        # This standalone checker writes next to its script, so run its exact
        # bytes in the temporary directory instead of editing the saved output.
        bridge=temp/'check_harmonic_bridge.py'
        shutil.copyfile(ROOT/'anchor_bridge/check_harmonic_bridge.py',bridge)
        commands.insert(1,([sys.executable,str(bridge)],temp/'harmonic_bridge_certificate.json',ROOT/'anchor_bridge/harmonic_bridge_certificate.json'))
        for command,actual,expected in commands:
            print('Running',Path(command[1]).name,flush=True)
            result=subprocess.run(command,cwd=ROOT,text=True,capture_output=True,check=True)
            if actual is not None:
                assert actual.read_bytes()==expected.read_bytes(),f'Certificate differs: {expected.name}'
            print(result.stdout.strip(),flush=True)
            print('PASS: exact saved certificate reproduced',flush=True)
    print(f'PASS: five new certificates; {len(deps["pinned_input_files"])} pinned predecessor files; no old program executed.')

if __name__=='__main__':main()
