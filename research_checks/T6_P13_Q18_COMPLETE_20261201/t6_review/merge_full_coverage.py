#!/usr/bin/env python3
"""Merge an immutable tail certificate with newly certified prefix restoration.

Reads certificates only; does not repeat a join or any tail histogram calculation.
"""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
TAIL = HERE/'production_histograms_verification.json'
PREFIX = HERE/'prefix_histograms_verification.json'
OUTPUT = HERE/'full_coverage_verification.json'
EXPECTED_TAIL_SHA256 = 'fdbf251ad8fe3fc503e4aa4b1354fa378fa43f3ae7fbbb0249c8ce9b4ccbf674'
N = 701567521

def read_certificate(path):
    data = path.read_bytes()
    value = json.loads(data)
    assert value['status'] == 'PASS', (str(path), value.get('status'))
    return value, hashlib.sha256(data).hexdigest()

tail, tail_hash = read_certificate(TAIL)
assert tail_hash == EXPECTED_TAIL_SHA256
prefix, prefix_hash = read_certificate(PREFIX)
assert prefix['coverage_purpose'] == 'historical_prefix_evidence_restoration_recomputation'
assert prefix['historical_prefix_0_to_465M_independently_certified'] is True
for key in ('science_pin','model','parameters','reconstructed_kernel_sha256'):
    assert tail[key] == prefix[key], key
assert tail['union']['right_rank_interval'] == [465000000,N]
assert prefix['union']['right_rank_interval'] == [0,465000000]
records = sorted(prefix['files']+tail['files'], key=lambda x:x['right_rank_interval'][0])
expected = [(0,232500000),(232500000,465000000),(465000000,470000000),(470000000,N)]
assert [tuple(x['right_rank_interval']) for x in records] == expected
for record in records:
    lo,hi = record['right_rank_interval']
    assert record['status'] == 'PASS'
    assert record['rank_order'] == 'rank_L < rank_R'
    assert record['right']['rank_interval'] == [lo,hi]
    assert record['left']['rank_interval'] == [0,hi-1]
    assert record['right']['all_2332_coefficients_equal'] is True
    assert record['left']['all_2332_coefficients_equal'] is True
    assert record['right']['total'] == hi-lo
    assert record['left']['total'] == hi-1
    assert record['covered_unordered_pairs'] == (hi-lo)*(lo+hi-1)//2
    assert record['budget_feasible_modular_candidates'] == 0
    assert record['matches'] == []
assert sum(x['right']['total'] for x in records) == N
pairs = sum(x['covered_unordered_pairs'] for x in records)
assert pairs == N*(N-1)//2
result = {
    'status':'PASS',
    'scope':'T6 p13 valuation 1, Q18 split (9,9), exact integer auxiliary model',
    'science_pin':tail['science_pin'],
    'parameters':tail['parameters'],
    'reconstructed_kernel_sha256':tail['reconstructed_kernel_sha256'],
    'all_base_rows':N,
    'all_unordered_distinct_base_pairs':pairs,
    'right_rank_interval':[0,N],
    'rank_order':'rank_L < rank_R',
    'nonoverlapping_contiguous_partition':True,
    'all_eight_mass_histograms_verified_at_every_2332_coefficients':True,
    'budget_feasible_modular_candidates':0,
    'scope_result':'No nontrivial budget-feasible free-fiber match in the complete (9,9) auxiliary branch',
    'mother_problem_claim':'This does not certify other Q18 splits or the entire T6 mother problem',
    'native_execution':False,
    'historical_missing_prefix_certificate_recovered':False,
    'historical_prefix_evidence_gap_resolved_by_current_recomputation':True,
    'prefix_restoration':{
        'interval':[0,465000000],
        'base_rows':465000000,
        'purpose':'Evidence restoration because historical code/output/certificate originals were unavailable',
        'certificate_path':str(PREFIX),
        'certificate_sha256':prefix_hash,
        'covered_unordered_pairs':prefix['union']['covered_unordered_pairs']
    },
    'new_tail':{
        'interval':[465000000,N],
        'base_rows':N-465000000,
        'certificate_path':str(TAIL),
        'certificate_sha256':tail_hash,
        'existing_tail_certificate_preserved_byte_for_byte':True,
        'tail_join_or_histogram_check_repeated_for_this_merge':False,
        'covered_unordered_pairs':tail['union']['covered_unordered_pairs']
    },
    'slabs':records,
    'merger_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
OUTPUT.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':result['status'],'output':str(OUTPUT),'base_rows':N,
                  'unordered_distinct_pairs':pairs,'budget_feasible_modular_candidates':0,
                  'full_certificate_sha256':hashlib.sha256(OUTPUT.read_bytes()).hexdigest()}))
