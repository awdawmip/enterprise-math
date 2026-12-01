#!/usr/bin/env python3
"""Independently verify three Q18 (10,8) suffix outputs and original packing.

Uses exact-mass generating-function coefficients and rank-subtree aggregation.
No production join is executed.  No certificate is written before all logs COMPLETE.
"""
from pathlib import Path
from itertools import product
import argparse
import hashlib
import json
import numpy as np

BASE = Path(__file__).resolve().parent.parent
COMPUTE = BASE/'t6_compute_10_8'
C, QL, QR, RL, RR = 2331, 10, 8, 641, 979
NL, NR = 186722182, 1615733203
L, K, MASK30 = 28561, 4826809, (1<<30)-1
FW = (12,25,38)
ATOMS = [(b,b//13,13*(b % 13)-1) for b in range(4,180) if b % 13]
SLABS = [('suffix_7621M_10621M.stdout',762100000,1062100000),
         ('suffix_10621M_13621M.stdout',1062100000,1362100000),
         ('suffix_13621M_end.stdout',1362100000,NR)]
EXPECTED_SOURCE = {
    'high_q.cpp':'bbc74f8870d18f60f27397add2a5c43122ce22832ed87e16c9be9e3b6c2fb368',
    'rank_core.hpp':'bdf403c0669af766c30e3eb68a82ad7350ed40305eb6918da63566cd4a50a78f',
    'q18_10_8_packed_right.cpp':'5ce41ec4aec6060fde11c844d6370f7e694e31e0bd924ebb84848a90a0957f53',
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def exact_mass_suffix(qmax):
    rmax = C-169*qmax
    d = np.zeros((len(ATOMS)+1,qmax+1,rmax+1),dtype=np.int64)
    d[-1,0,0] = 1
    for i in range(len(ATOMS)-1,-1,-1):
        _,q,w = ATOMS[i]
        d[i] = d[i+1]
        if q:
            for j in range(q,qmax+1):
                d[i,j,w:] += d[i,j-q,:-w]
        else:
            for residue in range(w):
                d[i,:,residue::w] = np.cumsum(d[i,:,residue::w],axis=1)
    assert np.all(d >= 0)
    return d

def interval_histogram(d,lo,hi):
    assert 0 <= lo <= hi <= NR
    hist = np.zeros(C+1,dtype=np.int64)
    stats = {'boundary_recursion_nodes':0,'whole_suffix_subtrees':0}
    def rec(start,q,rem,rank):
        stats['boundary_recursion_nodes'] += 1
        exact = d[start,q,:rem+1]
        n = int(exact.sum())
        if n == 0 or rank >= hi or rank+n <= lo:
            return
        if lo <= rank and rank+n <= hi:
            hist[C-rem:C+1] += exact
            stats['whole_suffix_subtrees'] += 1
            return
        if q == 0:
            if lo <= rank < hi:
                hist[C-rem] += 1
            rank += 1
        for j in range(start,len(ATOMS)):
            _,aq,w = ATOMS[j]
            if aq > q:
                break
            if w > rem:
                continue
            count = int(d[j,q-aq,:rem-w+1].sum())
            if count and rank+count > lo and rank < hi:
                rec(j,q-aq,rem-w,rank)
            rank += count
            if rank >= hi:
                break
    rec(0,QR,RR,0)
    assert int(hist.sum()) == hi-lo
    return hist,stats

def unique_line(lines,prefix):
    matches = [line for line in lines if line.startswith(prefix)]
    assert len(matches) == 1,(prefix,len(matches))
    return matches[0]

def parse_histogram(lines,prefix):
    h = np.zeros(C+1,dtype=np.int64)
    seen = set()
    for token in unique_line(lines,prefix+' ').split()[1:]:
        mass,count = map(int,token.split(':'))
        assert 0 <= mass <= C and count > 0 and mass not in seen
        seen.add(mass)
        h[mass] = count
    return h

def coefficient_record(expected,observed):
    bad = np.flatnonzero(expected != observed)
    assert len(bad) == 0,bad.tolist()
    coeffs = {str(i):int(expected[i]) for i in range(C+1) if expected[i]}
    return {'all_2332_mass_coefficients_equal':True,
            'total':int(expected.sum()),'nonzero_coefficients':len(coeffs),
            'verified_coefficients':coeffs}

def packing_extrema():
    cases,high_rank_cases = 0,0
    for key,rank,x,rem,eps in product((0,13**9-1),
             (0,(1<<30)-1,1<<30,NR-1),product((0,L-1),repeat=3),
             (0,RR),product((-1,0,1),repeat=3)):
        kr = (key<<30)|(rank&MASK30)
        packed = (sum(v<<(15*j) for j,v in enumerate(x)) | (rem<<45)
                  | sum((v+1)<<(55+2*j) for j,v in enumerate(eps))
                  | ((rank>>30)<<61))
        assert kr < 1<<64 and packed < 1<<64
        assert kr>>30 == key
        assert ((kr&MASK30)|((packed>>61)<<30)) == rank
        assert tuple((packed>>(15*j))&32767 for j in range(3)) == x
        assert (packed>>45)&1023 == rem
        assert tuple(((packed>>(55+2*j))&3)-1 for j in range(3)) == eps
        cases += 1
        high_rank_cases += int(rank >= 1<<30)
    assert cases == 3456
    # Critical signed-carry boundaries: positive delta is paid by the left (641),
    # negative delta by the right (<=979).  These bounds are not symmetric.
    boundaries = []
    for j,w in enumerate(FW):
        left_limit,right_limit = RL//w,RR//w
        assert left_limit*w <= RL < (left_limit+1)*w
        assert right_limit*w <= RR < (right_limit+1)*w
        for xr,xl,eps,expected in ((left_limit-1,L-1,-1,True),
                                  (left_limit,L-1,-1,False),
                                  (L-right_limit,0,1,True),
                                  (L-right_limit-1,0,1,False)):
            delta = xr-xl-L*eps
            feasible = w*max(delta,0) <= RL and w*max(-delta,0) <= RR
            assert feasible == expected
            included = (eps == 0 or (eps == -1 and xr < RL//w)
                        or (eps == 1 and xr+RR//w >= L))
            assert included == expected
            boundaries.append({'coordinate':j,'epsilon':eps,'x_R':xr,'x_L':xl,
                               'delta':delta,'feasible':feasible})
    return {'status':'PASS','bit_layout_extremal_cases':cases,
            'cases_with_rank_bit30_set':high_rank_cases,
            'rank_extrema':[0,(1<<30)-1,1<<30,NR-1],
            'left_budget':RL,'right_budget':RR,
            'left_negative_epsilon_strict_thresholds':[RL//w for w in FW],
            'right_positive_epsilon_inclusive_limits':[RR//w for w in FW],
            'signed_carry_boundary_cases':boundaries}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('q18_10_8_suffix_verification.json'))
    args = parser.parse_args()
    snapshots = []
    pending = []
    for filename,lo,hi in SLABS:
        path = COMPUTE/filename
        if not path.exists():
            pending.append({'file':filename,'status':'NOT_CREATED'})
            continue
        data = path.read_bytes()
        lines = data.decode().splitlines()
        if not lines or lines[-1] != 'COMPLETE':
            pending.append({'file':filename,'status':'PENDING'})
        else:
            snapshots.append((path,lo,hi,data,lines))
    if pending:
        print(json.dumps({'status':'PENDING','certificate_written':False,'files':pending}))
        raise SystemExit(3)
    hashes = {name:sha((COMPUTE/name).read_bytes()) for name in EXPECTED_SOURCE}
    assert hashes == EXPECTED_SOURCE
    dl = exact_mass_suffix(QL)
    left = np.zeros(C+1,dtype=np.int64)
    left[169*QL:] = dl[0,QL]
    assert int(left.sum()) == NL
    left_max = {'maximum_exact_coefficient':int(dl.max()),
                'maximum_suffix_count':int(dl.sum(axis=2).max())}
    del dl
    dr = exact_mass_suffix(QR)
    assert int(dr[0,QR].sum()) == NR
    records = []
    for path,lo,hi,data,lines in snapshots:
        assert lines.count('COMPLETE') == 1
        assert lines[0] == f'RANK {lo} {hi} TOTAL {NR}'
        right_line = unique_line(lines,'RIGHT ').split()
        left_line = unique_line(lines,'LEFT ').split()
        assert int(right_line[1]) == hi-lo
        assert int(left_line[1]) == NL
        valid = int(left_line[left_line.index('VALID')+1])
        matches = [line for line in lines if line.startswith('MATCH ')]
        assert len(matches) == valid
        expected_right,stats = interval_histogram(dr,lo,hi)
        records.append({'path':str(path),'status':'PASS','stdout_bytes':len(data),
                        'stdout_sha256':sha(data),'right_rank_interval':[lo,hi],
                        'right':coefficient_record(expected_right,parse_histogram(lines,'RIGHT_HIST')),
                        'left':coefficient_record(left,parse_histogram(lines,'LEFT_HIST')),
                        'right_dp_traversal':stats,
                        'left_scope':'complete Q10 base universe',
                        'covered_cross_side_base_pairs':(hi-lo)*NL,
                        'budget_feasible_modular_candidates':valid,'matches':matches,
                        'observed_counts':{'RIGHT':' '.join(right_line),'LEFT':' '.join(left_line)}})
        assert path.read_bytes() == data
    packing = packing_extrema()
    assert [x['right_rank_interval'] for x in records] == [[a,b] for _,a,b in SLABS]
    assert all(a[2] == b[1] for a,b in zip(SLABS,SLABS[1:]))
    pairs = sum(x['covered_cross_side_base_pairs'] for x in records)
    candidates = sum(x['budget_feasible_modular_candidates'] for x in records)
    assert pairs == (NR-762100000)*NL
    result = {'status':'PASS','science_pin':'d84bd940cfb093cdc60e569f15cad58772a51dca',
              'scope':'T6 p13 valuation 1, Q18 split (10,8), new suffix only',
              'model':'exact integer auxiliary side-signature join; not native',
              'parameters':{'C':C,'left_q':QL,'right_q':QR,'left_reduced_budget':RL,
                            'right_reduced_budget':RR,'left_base_count':NL,'right_base_count':NR},
              'method':'independent exact-mass suffix generating-function DP with whole-subtree interval aggregation',
              'source_matches_recovered_original_hashes':True,'source_sha256':hashes,
              'binary_sha256':sha((COMPUTE/'q18_10_8_packed_right').read_bytes()),
              'verifier_sha256':sha(Path(__file__).read_bytes()),
              'original_verifier_sha256':sha((BASE/'t6_source/verify_q18_10_8_packed_1810.py').read_bytes()),
              'dp_left':left_max,
              'dp_right':{'maximum_exact_coefficient':int(dr.max()),'maximum_suffix_count':int(dr.sum(axis=2).max())},
              'slabs':records,'packing_verification':packing,
              'union':{'right_rank_interval':[762100000,NR],'right_base_rows':NR-762100000,
                       'left_universe_reused_in_each_slab':NL,'nonoverlapping_contiguous_partition':True,
                       'covered_cross_side_base_pairs':pairs,'budget_feasible_modular_candidates':candidates},
              'result':('zero_budget_feasible_modular_candidates_in_the_verified_suffix' if candidates == 0
                        else 'positive_candidates_require_roster_and_cancellation_review'),
              'old_prefix_0_to_762100000_reverified':False,
              'full_10_8_branch_closure_claimed':False,
              'production_join_reexecuted_by_verifier':False}
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'status':'PASS','output':str(args.output),'certificate_sha256':sha(args.output.read_bytes()),
                      'union':result['union'],'packing_cases':packing['bit_layout_extremal_cases'],
                      'rank_bit30_cases':packing['cases_with_rank_bit30_set']}))

if __name__ == '__main__':
    main()
