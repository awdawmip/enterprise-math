#!/usr/bin/env python3
"""Reweight preserved R11 intervals on the new quarter-power grids.

No sieve, logarithm, zeta, kernel-value, or complete-road evaluation is run.
The original certificate is checked byte-for-byte against its pinned digest.
"""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import hashlib
import json

ROOT=Path(__file__).resolve().parent


def outward(q, places=80, upper=False):
    scale=10**places
    n=q.numerator*scale
    z=-((-n)//q.denominator) if upper else n//q.denominator
    return z


def decimal(z, places):
    sign='-' if z<0 else ''
    z=abs(z)
    scale=10**places
    return sign+str(z//scale)+'.'+str(z%scale).zfill(places)


def interval(lo,hi):
    return {'integer_bounds':[str(outward(lo)),str(outward(hi,upper=True))],
            'denominator_power_of_10':80,
            'lower':decimal(outward(lo,35),35),
            'upper':decimal(outward(hi,35,True),35)}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--source-certificate',type=Path,
                        default=ROOT/'inputs'/'r11_prime_trapezoid_certificate.json')
    args=parser.parse_args()
    inp=ROOT/'inputs'
    extracted=json.loads((inp/'quarter_grid_old_intervals.json').read_text())
    raw=args.source_certificate.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==extracted['source']['sha256']
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==extracted['source']['git_blob_sha1']
    old=json.loads(raw)
    observed={r['n']:r['G'] for r in extracted['observations']}
    raw_nodes={}
    # The source rows contain the original square-root samples.
    for row in old['rows']:
        for item in row['nodes']:
            n=item['n']
            if n in raw_nodes:
                assert raw_nodes[n]==item['G']
            raw_nodes[n]=item['G']
    for n,G in observed.items():
        assert G==raw_nodes[n]
        assert int(G['integer_bounds'][0])>0
    out=[]
    used=set()
    for window in extracted['windows']:
        X,r,nodes=window['X'],window['r'],window['nodes']
        assert r==1<<((3*window['k'])//4)
        assert nodes==list(range(X,2*X+1,r))
        assert all((n-X)%window['old_r']==0 for n in nodes)
        mu={n:Q(0) for n in nodes}
        for n in range(X,2*X+1):
            if n==2*X:
                a=n-r
            else:
                a=X+((n-X)//r)*r
            t=n-a
            mu[a]+=Q(r-t,r*n*n)
            mu[a+r]+=Q(t,r*n*n)
        assert sum((w*n for n,w in mu.items()),Q(0))==sum((Q(1,n) for n in range(X,2*X+1)),Q(0))
        lower=upper=Q(0)
        weights=[]
        for n in nodes:
            used.add(n)
            g=observed[n]
            den=10**g['denominator_power_of_10']
            lo,hi=(Q(int(v),den) for v in g['integer_bounds'])
            assert 0<lo<=hi
            lower+=mu[n]*lo*lo
            upper+=mu[n]*hi*hi
            weights.append({'n':n,'hat_weight':interval(mu[n],mu[n])})
        out.append({'k':window['k'],'X':X,'r':r,'node_count':len(nodes),
                    'old_node_count':(1<<((window['k']+1)//2))+1,
                    'positive_hat_square_budget':interval(lower,upper),
                    'negative_hat_square_budget':interval(Q(0),Q(0)),
                    'weights':weights})
    result={'schema':'RH_QUARTER_KERNEL_REAGGREGATION_V1','status':'PASS',
            'source':extracted['source'],'source_bytes':len(raw),
            'arithmetic':'exact Fraction on retained outward 80-place G intervals',
            'distinct_centres':len(used),'node_occurrences':sum(r['node_count'] for r in out),
            'strictly_positive_distinct_centres':len(used),
            'new_sieves':0,'new_logarithms':0,'new_G_evaluations':0,
            'old_generator_runs':0,'scope':'new exact hat-weight aggregation of preserved intervals',
            'rows':out}
    (ROOT/'quarter_grid_certificate.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='rows'},ensure_ascii=False,indent=2))
    for row in out:
        print(row['X'],row['node_count'],row['positive_hat_square_budget']['lower'],row['positive_hat_square_budget']['upper'])


if __name__=='__main__':
    main()
