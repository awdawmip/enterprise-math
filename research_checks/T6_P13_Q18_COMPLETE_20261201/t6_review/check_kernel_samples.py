#!/usr/bin/env python3
"""Read-only sample/unrank comparison against the reconstructed production kernel."""
from pathlib import Path
import hashlib
import json
import subprocess
import verify_q9_fiber as ref

BASE = Path(__file__).resolve().parent.parent
EXE = BASE/'t6_compute/q18_9_9_tail'
TARGETS = [0, 1, 112, 1000000, 464999999, 465000000, 465000001, 701567519, 701567520]
result = subprocess.run([str(EXE), '--sample', *map(str, TARGETS)], check=True,
                        capture_output=True, text=True)
atoms = [(b, b//13, 13*(b % 13)-1) for b in range(4, 180) if b % 13]
R, Q = 810, 9
table = [[[0]*(R+1) for _ in range(Q+1)] for _ in range(len(atoms)+1)]
table[-1][0] = [1]*(R+1)
for i in range(len(atoms)-1, -1, -1):
    b, aq, w = atoms[i]
    for q in range(Q+1):
        for r in range(R+1):
            table[i][q][r] = table[i+1][q][r]
            if q >= aq and r >= w:
                table[i][q][r] += table[i][q-aq][r-w]
assert table[0][9][810] == 701567521

def rank_word(word):
    rank, start, q, rem = 0, 0, Q, R
    for chosen in word:
        if q == 0:
            rank += 1
        for i in range(start, len(atoms)):
            b, aq, w = atoms[i]
            if aq > q or w > rem:
                continue
            if b == chosen:
                start, q, rem = i, q-aq, rem-w
                break
            rank += table[i][q-aq][rem-w]
        else:
            raise AssertionError('invalid word')
    assert q == 0
    return rank, rem

checked = []
for line in result.stdout.splitlines():
    if not line.startswith('SAMPLE '):
        continue
    fields = line.split()
    ib, ir, inn, ic, ij = [fields.index(x) for x in ('B','RAW','NORMAL','COORD','J')]
    rank, rem = int(fields[1]), int(fields[3])
    word = tuple(map(int, fields[ib+1:ir]))
    raw = tuple(map(int, fields[ir+1:inn]))
    normal = tuple(map(int, fields[inn+1:ic]))
    co = tuple(map(int, fields[ic+1:ij]))
    key = int(fields[ij+1])
    assert rank_word(word) == (rank, rem)
    independent_raw = tuple(sum(pow(pow(b,-1,m), k,m) for b in word) % m
                            for k,m in enumerate(ref.MOD,1))
    assert raw == independent_raw
    assert normal == ref.norm(raw)
    x,z = ref.coords(normal)
    assert co == (*x,*z)
    h = normal[0]+13*normal[1]+2197*normal[2]
    assert key == h*2197+z[0]+13*z[1]
    assert sum(b//13 for b in word) == 9
    assert sum(13*b-1 for b in word) == 2331-rem
    checked.append({'rank':rank,'rem':rem,'word':word})
assert [x['rank'] for x in checked] == TARGETS
out = {'status':'PASS','source_sha256':hashlib.sha256(EXE.with_suffix('.cpp').read_bytes()).hexdigest(),
       'binary_sha256':hashlib.sha256(EXE.read_bytes()).hexdigest(),
       'samples':checked, 'production_search_intervals_executed':[],
       'checks':'rank, remaining mass, raw signature, normalized signature, fiber coordinates, full key'}
print(json.dumps(out,indent=2))
