#!/usr/bin/env python3
"""New phase-preserving bias constants, reusing archived regular constants."""
import argparse
import hashlib
import importlib.util
import json
from math import isqrt
from pathlib import Path
import sys
sys.dont_write_bytecode=True


def locate(root,name):
    found=list(root.rglob(name))
    if len(found)!=1:
        raise ValueError((name,len(found)))
    return found[0]


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--previous',type=Path,required=True)
    ap.add_argument('--output',type=Path,default=Path(__file__).with_name('prime_bias_constants_certificate.json'))
    args=ap.parse_args()
    helper=locate(args.previous,'certify_fast_harmonic_energy.py')
    oldpath=locate(args.previous,'log_energy_constants_certificate.json')
    spec=importlib.util.spec_from_file_location('bias_intervals',helper)
    iv=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(iv)
    old=json.loads(oldpath.read_text())['constants']
    cstar=iv.decode(old['C_star'])
    log4pi=iv.decode(old['log_4pi'])
    log2=iv.decode(old['log_2'])
    gamma=iv.sub(iv.add(cstar,log4pi),iv.qmul(iv.ONE,2))
    log3=iv.log_int(3)
    root=isqrt(2*iv.S*iv.S)
    sqrt2=(root,root+1)
    csq=iv.sub(iv.qmul(sqrt2,6),iv.qmul(iv.ONE,8))
    ct=iv.mul(sqrt2,iv.sub(iv.sub(iv.qmul(log3,3),gamma),log4pi))
    crude=iv.mul(iv.add(iv.qmul(sqrt2,3),iv.qmul(iv.ONE,4)),cstar)
    gap=iv.sub(csq,ct)
    upper=iv.add(csq,ct)
    energy_floor=iv.sub(iv.qmul(iv.ONE,136),iv.qmul(sqrt2,96))
    assert iv.overlap(energy_floor,iv.square(csq))
    tail2=iv.sub(iv.add(iv.ONE,log2),iv.qmul(log3,3,2))
    q2=iv.qmul(iv.sub(iv.add(iv.ONE,gamma),log2),2)
    log2pi=iv.sub(log4pi,log2)
    # 1/sqrt2=sqrt2/2; this checks the algebra through the original road value.
    fh=iv.qmul(iv.mul(iv.add(iv.sub(q2,log2pi),tail2),sqrt2),1,2)
    ct_second=iv.sub(iv.mul(iv.qmul(sqrt2,3),cstar),iv.qmul(fh,4))
    assert iv.overlap(ct,ct_second)
    assert gap[0]>0 and ct[1]<crude[0]
    assert csq[0]>0 and ct[0]>0 and cstar[0]>0
    constants={'square_main_coefficient':iv.record(csq),'exact_spectral_coefficient_mass':iv.record(ct),
               'strict_positive_margin':iv.record(gap),'exact_RH_integer_limsup':iv.record(upper),
               'unconditional_positive_energy_limsup_floor':iv.record(energy_floor),
               'crude_three_point_spectral_bound':iv.record(crude),'sqrt2':iv.record(sqrt2),
               'log3':iv.record(log3),'q_star_at_2':iv.record(q2),'trivial_zero_tail_at_2':iv.record(tail2)}
    out={'schema':'EM_SINGLE_KERNEL_BIAS_CONSTANTS_V1','date':'2026-11-30','status':'PASS',
         'arithmetic':'80-digit outward integer intervals; integer square root; certified log3 from finite atanh primitives, including helper log2 initialization',
         'dependencies':[{'path_in_previous':str(p.relative_to(args.previous)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in [helper,oldpath]],
         'constants':constants,'checks':{'original_road_constant_identity':True,'positive_margin':True,'phase_bound_strictly_better':True},
         'costs':{'new_logarithm_arguments':[3],'helper_initialization_logarithm_arguments':[2],
                  'new_finite_atanh_series_arguments':['2','3/2'],'new_finite_atanh_series_count':2,
                  'new_integer_square_root_arguments':[2],
                  'new_prime_sieves':0,'new_zero_evaluations':0,'new_thickness_exponentials':0,
                  'old_certificate_programs_executed':0},
         'scope':'Numbers are unconditional exact constant enclosures; using the spectral mass for q* and the displayed limsup requires RH. Prime-square asymptotics use PNT and analytic proof, not this finite computation.'}
    args.output.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    for name,v in constants.items():
        print(name,v['lower'],v['upper'])


if __name__=='__main__':
    main()
