#!/usr/bin/env python3
"""Certified new weighted observations and actual sparse q* anchors.

Reuses the archived 80-digit interval arithmetic and gamma certificate.  One
new sieve and 3512 prime log intervals serve all new observations.  No old
road table or old statistic is regenerated.  Every finite bound is outward
integer arithmetic; no floating point sign decisions enter the certificate.
"""
import argparse
import hashlib
from fractions import Fraction
import importlib.util
import json
from math import isqrt
from pathlib import Path
import sys
sys.dont_write_bytecode = True


def locate(root, name):
    found = list(root.rglob(name))
    if len(found) != 1:
        raise ValueError((name, len(found)))
    return found[0]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--previous', type=Path, required=True)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('new_observations_certificate.json'))
    args = parser.parse_args()
    helper = locate(args.previous, 'certify_fast_harmonic_energy.py')
    const = locate(args.previous, 'three_thickness_certificate.json')
    oldpath = args.previous/'block_means/quarter_block_certificate.json'
    spec = importlib.util.spec_from_file_location('iv_new_observations', helper)
    iv = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(iv)
    S = iv.S
    gamma = iv.decode(json.loads(const.read_text())['regular_constants']['gamma'])
    old = {z['k']:z for z in json.loads(oldpath.read_text())['rows']}
    limit, kmax = 32768, 14
    spf = list(range(limit+1))
    for p in range(2, isqrt(limit)+1):
        if spf[p] == p:
            for n in range(p*p, limit+1, p):
                if spf[n] == n:
                    spf[n] = p
    primes = [p for p in range(2, limit+1) if spf[p] == p]
    logs = {p:iv.LOG_TWO if p == 2 else iv.log_int(p) for p in primes}
    def log_composite(n):
        z = iv.ZERO
        while n > 1:
            p = spf[n]
            z = iv.add(z, logs[p])
            n //= p
        return z
    lam = [iv.ZERO]*(limit+1)
    for p in primes:
        n=p
        while n <= limit:
            lam[n] = logs[p]
            n *= p
    theta, psi, psi_h = [iv.ZERO], [iv.ZERO], [iv.ZERO]
    weighted_b = [iv.ZERO]
    harmonic = [iv.ZERO]
    for n in range(1, limit+1):
        prime_value = logs[n] if n >= 2 and spf[n] == n else iv.ZERO
        harmonic.append(iv.add(harmonic[-1],iv.qmul(iv.ONE,1,n)))
        theta.append(iv.add(theta[-1],prime_value))
        psi.append(iv.add(psi[-1],lam[n]))
        psi_h.append(iv.add(psi_h[-1],iv.qmul(lam[n],1,n)))
        weighted_b.append(iv.add(weighted_b[-1],iv.qmul(iv.sub(iv.ONE,prime_value),1,n)))
    qcache = {}
    def qvalue(n):
        if n not in qcache:
            bg = iv.qmul(iv.sub(iv.add(iv.ONE,gamma),log_composite(n)),n)
            qcache[n] = iv.sub(iv.add(bg,iv.qmul(psi_h[n],n)),psi[n])
        return qcache[n]
    def root(z):
        lo = isqrt(max(0,z[0])*S)
        hi = isqrt(max(0,z[1])*S)
        hi += hi*hi < max(0,z[1])*S
        return lo,hi
    def directed(means, X):
        M = len(means)
        rows=[]
        d=1
        while d < M:
            positive=negative=undecided=0
            terms=[]
            for i in range(M-d):
                v=iv.sub(means[i+d],means[i])
                positive += v[0] > 0
                negative += v[1] <= 0
                undecided += v[0] <= 0 < v[1]
                terms.append(iv.square(iv.positive(v)))
            value=iv.qmul(iv.total(terms),1,X*d)
            rows.append({'d':d,'pairs':M-d,'positive':positive,'nonpositive':negative,
                         'undecided':undecided,'value':iv.record(value)})
            d*=2
        zs=[iv.decode(z['value']) for z in rows]
        best=(max(z[0] for z in zs),max(z[1] for z in zs))
        winners=[rows[i]['d'] for i,z in enumerate(zs)
                 if all(z[0]>v[1] for j,v in enumerate(zs) if j!=i)]
        return best,rows,winners
    checks={'direct_green_pair_identities':0,'direct_tail_pair_identities':0,'nonnegative_pair_coefficients':0,'direct_q_kernel_identities':0}
    rows=[]
    oldCkey='C_plus'
    for k in range(1,kmax+1):
        X=1<<k;r=1<<(3*k//4);M=X//r
        nodes=list(range(X,2*X+1,r))
        # Harmonic Green inputs: exact cell averages of X times cumulative b/n.
        # Common global cumulative constant is harmless; intervals pay its
        # full error.  All signs and the original 1/n survive the calculation.
        wg=[iv.qmul(iv.total(weighted_b[a:a+r]),X,r) for a in nodes[:-1]]
        # Tail inputs: harmonic-weighted means of the actual integer deficit.
        wf=[]
        for a,b in zip(nodes,nodes[1:]):
            numer=iv.total(iv.qmul(iv.sub((n*S,n*S),theta[n]),1,n*(n+1)) for n in range(a,b))
            wf.append(iv.qmul(numer,a*b,b-a))
        wbar=iv.qmul(iv.total(wg),1,M)
        pnodes=[iv.ZERO]
        for w in wg:
            pnodes.append(iv.add(pnodes[-1],iv.qmul(iv.sub(wbar,w),r,X)))
        assert pnodes[-1][0]<=0<=pnodes[-1][1]
        pnodes[-1]=iv.ZERO  # exact Dirichlet endpoint, proved by sum cancellation
        cg,lg,win_g=directed(wg,X)
        cf,lf,win_f=directed(wf,X)
        # Direct nonnegative source coefficients independently check the two
        # different weighted observations and their endpoint conventions.
        def survival(m,a,b):
            if m <= a:
                return Fraction(1)
            if m >= b:
                return Fraction(0)
            return Fraction(a*(b-m),(b-a)*m)
        for lag in lg:
            d=lag['d'];D=r*d
            for i in range(M-d):
                a=X+i*r;c=a+D
                g_direct=t_direct=iv.ZERO
                for m in range(a+1,c+r):
                    count=max(min(r,m-a)-max(0,m-a-D),0)
                    gc=Fraction(X*count,r*m)
                    tc=survival(m,c,c+r)-survival(m,a,a+r)
                    assert gc>=0 and tc>=0
                    checks['nonnegative_pair_coefficients']+=2
                    src=iv.sub(iv.ONE,logs[m] if spf[m]==m else iv.ZERO)
                    g_direct=iv.add(g_direct,iv.qmul(src,gc))
                    t_direct=iv.add(t_direct,iv.qmul(src,tc))
                assert iv.overlap(g_direct,iv.sub(wg[i+d],wg[i]))
                assert iv.overlap(t_direct,iv.sub(wf[i+d],wf[i]))
                checks['direct_green_pair_identities']+=1
                checks['direct_tail_pair_identities']+=1
        # Exact original closed-window Jensen masses and parabolic omission.
        masses=[iv.ZERO for _ in nodes]
        rho2=iv.ZERO
        interp_energy=iv.ZERO
        green_interp=green_bubble=iv.ZERO
        for j,(a,b) in enumerate(zip(nodes,nodes[1:])):
            h=b-a
            for n in range(a,b):
                masses[j]=iv.add(masses[j],iv.rat(Fraction(b-n,h*n*n)))
                masses[j+1]=iv.add(masses[j+1],iv.rat(Fraction(n-a,h*n*n)))
                interp=iv.add(iv.qmul(qvalue(a),b-n,h),iv.qmul(qvalue(b),n-a,h))
                interp_energy=iv.add(interp_energy,iv.qmul(iv.square(iv.positive(interp)),1,n*n))
                pg=iv.add(iv.qmul(pnodes[j],b-n,h),iv.qmul(pnodes[j+1],n-a,h))
                green_interp=iv.add(green_interp,iv.qmul(iv.square(iv.positive(pg)),1,n*n))
                bubble=iv.sub(iv.add(iv.qmul(harmonic[a],a*(b-n),h),iv.qmul(harmonic[b],b*(n-a),h)),iv.qmul(harmonic[n],n))
                if n==a:
                    bubble=iv.ZERO
                green_bubble=iv.add(green_bubble,iv.qmul(iv.square(iv.positive(bubble)),1,n*n))
                t=n-a
                rho2=iv.add(rho2,iv.rat(Fraction(t*t*(h-t)*(h-t),4*a*a*n*n)))
        masses[-1]=iv.add(masses[-1],iv.rat(Fraction(1,(2*X)**2)))
        interp_energy=iv.add(interp_energy,iv.qmul(iv.square(iv.positive(qvalue(2*X))),1,4*X*X))
        anchor2=iv.total(iv.mul(mu,iv.square(iv.positive(qvalue(n)))) for n,mu in zip(nodes,masses))
        if interp_energy[0]>anchor2[1]:
            raise AssertionError('Jensen mass comparison failed')
        root_upper=iv.add(root(anchor2),root(rho2))
        sharp_root=iv.add(root(interp_energy),root(rho2))
        low_root=iv.positive(iv.sub(root(interp_energy),iv.mul(iv.qmul(iv.LOG_TWO,k+1),root(rho2))))
        eg=iv.qmul(cg,(X-r)*(X*X-1),12*X*X*X)
        g_general=iv.add(root(eg),iv.qmul(root(((X-1)*S,(X-1)*S)),r*r,8*X*X))
        inherited=old[k][oldCkey]
        row={'k':k,'X':X,'r':r,'M':M,
             'harmonic_green_C':iv.record(cg),'green_lags':lg,'green_unique_max_lags':win_g,
             'harmonic_tail_C':iv.record(cf),'tail_lags':lf,'tail_unique_max_lags':win_f,
             'old_uniform_C':inherited,
             'green_general_root_bound':iv.record(g_general),
             'green_reconstructed_coarse_node_values':[iv.record(v) for v in pnodes],
             'green_interpolant_positive_energy':iv.record(green_interp),
             'green_exact_bubble_energy':iv.record(green_bubble),
             'green_direct_full_root_upper':iv.record(iv.add(root(green_interp),root(green_bubble))),
             'sparse_anchor_energy':iv.record(anchor2),'sparse_interpolant_energy':iv.record(interp_energy),
             'curvature_omission_energy':iv.record(rho2),
             'sparse_full_root_upper':iv.record(root_upper),
             'sparse_full_energy_upper':iv.record(iv.square(root_upper)),
             'actual_full_energy_lower':iv.record(iv.square(low_root)),
             'actual_full_energy_upper':iv.record(iv.square(sharp_root)),
             'nodes':[{'n':n,'q_star':iv.record(qvalue(n)),'jensen_mass':iv.record(mu)} for n,mu in zip(nodes,masses)],
             'green_means':[iv.record(z) for z in wg], 'tail_means':[iv.record(z) for z in wf]}
        rows.append(row)
    bridges=[]
    for left,right in zip(rows,rows[1:]):
        delta=iv.sub(iv.decode(right['tail_means'][0]),iv.decode(left['tail_means'][-1]))
        value=iv.qmul(iv.square(iv.positive(delta)),1,left['X'])
        bridges.append({'k':left['k'],'X':left['X'],'from':[left['nodes'][-2]['n'],2*left['X']],
                        'to':[right['X'],right['X']+right['r']],
                        'difference':iv.record(delta),'positive_bridge_over_X':iv.record(value)})
    for n,q in qcache.items():
        bg=iv.qmul(iv.sub(iv.add(iv.ONE,gamma),log_composite(n)),n)
        direct=iv.add(bg,iv.total(iv.qmul(lam[m],n-m,m) for m in range(2,n) if lam[m]!=iv.ZERO))
        assert iv.overlap(q,direct)
        checks['direct_q_kernel_identities']+=1
    deps=[{'path_in_previous':str(p.relative_to(args.previous)),
           'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in [helper,const,oldpath]]
    out={'schema':'EM_WEIGHTED_SPARSE_PRIME_CERTIFICATE_V1','date':'2026-11-29',
         'status':'PASS','arithmetic':'80-digit outward integer intervals; finite atanh certified logarithms; archived gamma enclosure',
         'dependencies':deps,'identity_checks':checks,'counts':{'windows':kmax,'means_per_family':sum(z['M'] for z in rows),
         'directed_pairs_per_family':sum(t['pairs'] for z in rows for t in z['green_lags']),
         'lag_groups_per_family':sum(len(z['green_lags']) for z in rows),'bridges':len(bridges),
         'distinct_complete_history_q_star_samples':len(qcache),'new_prime_log_intervals':len(primes),
         'new_sieves':1,'sieve_largest_integer':limit,'full_integer_prefix_entries':limit,
         'new_thickness_exponentials':0,'old_certificates_regenerated':0},
         'rows':rows,'bridges':bridges,
         'scope':'Finite certificate for new observations only; no asymptotic prime bound or end-to-end sublinear runtime claimed. Global history and prime powers included in q*. Ordinary-prime deficits retain every integer background. Bridge k=14 is not computed since its next window lies beyond this fixed source prefix.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(out['counts']))
    for z in rows:
        print(z['X'],z['harmonic_green_C']['lower'],z['harmonic_tail_C']['lower'],z['sparse_anchor_energy']['lower'])

if __name__=='__main__':
    main()
