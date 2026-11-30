#!/usr/bin/env python3
"""Exact checks of the bounded-source single-window sharpness construction."""
from fractions import Fraction as Q
from pathlib import Path
import json
from validate_new_results import omega


def main():
    examples=[]
    for X in (8,16,32,64,128):
        r=4
        while r<=X:
            f={n:Q(0) for n in range(X-1,2*X+2)}
            for n in range(X,2*X+1):
                t=(n-X)%r
                f[n]=-Q(t*t*(r-t)*(r-t),16*X*r*r)
            b={4*m:m*(f[m+1]-2*f[m]+f[m-1]) for m in range(X,2*X+1)}
            assert max(map(abs,b.values()))<=Q(1,2)
            for n in range(X,2*X+1):
                observed=sum((w*omega(n,m) for m,w in b.items()),Q(0))
                assert observed==f[n]
            assert all(f[n]==0 for n in range(X,2*X+1,r))
            energy=sum((f[n]**2/(n*n) for n in range(X,2*X+1)),Q(0))
            lower=Q(r**4,2**24*X**3)
            assert energy>=lower
            examples.append({'X':X,'r':r,'max_abs_source':str(max(map(abs,b.values()))),
                             'energy_over_claimed_lower_bound':float(energy/lower)})
            r*=2
    result={'status':'PASS','example_count':len(examples),
            'proof_arithmetic':'Fraction exact; displayed ratios are comparison-only floats',
            'scope':'bounded auxiliary source, single window, prescribed uniform grid',
            'actual_prime_optimality_claimed':False,'new_prime_or_log_evaluations':0,
            'examples':examples}
    Path(__file__).with_name('local_sharpness_validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='examples'},indent=2))


if __name__=='__main__':
    main()
