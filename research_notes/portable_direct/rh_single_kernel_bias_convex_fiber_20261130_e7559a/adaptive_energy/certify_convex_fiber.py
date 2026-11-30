#!/usr/bin/env python3
"""New convex-fiber envelope certificate, reusing the 17 archived q* values.

No sieve, source sum, logarithm routine, gamma calculation, or old program is
run.  The only nonrational background is bracketed by a proved alternating
rational series after its affine part cancels.  All signs use exact intervals.
"""
import argparse
from fractions import Fraction as F
from functools import cache
import hashlib
import json
from pathlib import Path

DIGITS = 80
S = 10 ** DIGITS
ZERO = (0, 0)
EVEN_ORDER = 64


def ceildiv(a, b):
    return -((-a) // b)


def rat(x):
    x = F(x)
    return x.numerator * S // x.denominator, ceildiv(x.numerator * S, x.denominator)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def sub(x, y):
    return x[0] - y[1], x[1] - y[0]


def qmul(x, p, q=1):
    if isinstance(p, F):
        p, q = p.numerator, p.denominator * q
    if p < 0:
        lo, hi = qmul(x, -p, q)
        return -hi, -lo
    return x[0] * p // q, ceildiv(x[1] * p, q)


def positive(x):
    return max(0, x[0]), max(0, x[1])


def positive_square(x):
    lo, hi = positive(x)
    return lo * lo // S, ceildiv(hi * hi, S)


def maximum(xs):
    return max(x[0] for x in xs), max(x[1] for x in xs)


def decode(z):
    scale = 10 ** (DIGITS - z['denominator_power_of_10'])
    return tuple(int(v) * scale for v in z['integer_bounds'])


def decimal(n, places=35, upper=False):
    unit = 10 ** (DIGITS - places)
    v = ceildiv(n, unit) if upper else n // unit
    sign = '-' if v < 0 else ''
    v = abs(v)
    return f'{sign}{v // 10**places}.{v % 10**places:0{places}d}'


def record(x):
    return {'lower': decimal(x[0]), 'upper': decimal(x[1], upper=True),
            'integer_bounds': [str(x[0]), str(x[1])],
            'denominator_power_of_10': DIGITS,
            'width_upper': str(F(x[1] - x[0], S))}


@cache
def curved_background(a, u):
    """g(a+u)-g(a)-(log(a)+1)u; 0<=u<=a, exact remainder bracket."""
    assert 0 <= u <= a
    if u == 0:
        return ZERO
    term = rat(F(u*u, 2*a))
    total = ZERO
    for j in range(2, EVEN_ORDER + 1):
        total = add(total, term) if j % 2 == 0 else sub(total, term)
        term = qmul(term, u * (j-1), a * (j+1))
    # The next (odd) term is negative.  Alternating partial sums bracket the
    # exact background, including every outward arithmetic error above.
    lower = sub(total, term)
    return lower[0], total[1]


def geometric_checks():
    counts = {'geometries': 0, 'nonnegative_sources': 0,
              'lifted_continuous_checks': 0, 'moment_checks': 0,
              'neighbor_secant_checks': 0, 'refinement_checks': 0,
              'refinement_energy_checks': 0, 'series_recurrence_checks': 0}
    for a in range(2, 14):
        for offsets in [(0, 1, 3, 7), (0, 2, 5, 8), (0, 3, 4, 6)]:
            nodes = [a+t for t in offsets]
            b = nodes[-1]
            counts['geometries'] += 1
            for kind in range(5):
                source = {m: (F(0) if kind == 0 else
                              F(1) if kind == 1 else
                              F((m*m+3*m+kind) % 7, 3) if kind == 2 else
                              F(9 if m % 3 == 0 else 0) if kind == 3 else
                              F((m+kind) % 4, m+1))
                          for m in range(2, b+3)}
                transported = dict(source)
                for left, right in zip(nodes, nodes[1:]):
                    for m in range(left+1, right):
                        dm = source[m]
                        transported[m] = 0
                        transported[left] += F(left*(right-m), (right-left)*m) * dm
                        transported[right] += F(right*(m-left), (right-left)*m) * dm
                assert all(v >= 0 for v in transported.values())
                assert sum(F(v,m) for m,v in source.items()) == sum(F(v,m) for m,v in transported.items())
                assert sum(source.values()) == sum(transported.values())
                counts['moment_checks'] += 2
                counts['nonnegative_sources'] += 1

                def lifted(y, src):
                    return F(7,4)*y + sum(F(v,m)*max(y-m, 0) for m,v in src.items())

                def interpolate(y, grid):
                    for left,right in zip(grid,grid[1:]):
                        if left <= y <= right:
                            return ((right-y)*lifted(left,source)+(y-left)*lifted(right,source))/(right-left)
                    raise AssertionError(y)

                for half in range(2, 2*(b+3)+1):
                    y = F(half,2)
                    old, new = lifted(y,source), lifted(y,transported)
                    if a <= y <= b:
                        assert new == interpolate(y,nodes)
                        assert new >= old
                        j = min(len(nodes)-2, next(i for i in range(len(nodes)-1) if nodes[i] <= y <= nodes[i+1]))
                        pairs = []
                        if j >= 1:
                            pairs.append((nodes[j-1],nodes[j]))
                        if j+2 < len(nodes):
                            pairs.append((nodes[j+1],nodes[j+2]))
                        for u,v in pairs:
                            extension=((v-y)*lifted(u,source)+(y-u)*lifted(v,source))/(v-u)
                            assert extension <= old
                            counts['neighbor_secant_checks'] += 1
                    else:
                        assert new == old
                    counts['lifted_continuous_checks'] += 1

                for j,(left,right) in enumerate(zip(nodes,nodes[1:])):
                    for x in range(left+1,right):
                        fine=nodes[:j+1]+[x]+nodes[j+1:]
                        slack=interpolate(F(x),nodes)-lifted(F(x),source)
                        assert slack >= 0
                        gain=F(0)
                        direct=F(0)
                        for half in range(2*left,2*right+1):
                            y=F(half,2)
                            phi=F(y-left,x-left) if y<=x else F(right-y,right-x)
                            assert interpolate(y,fine)==interpolate(y,nodes)-slack*phi
                            counts['refinement_checks'] += 1
                        for n in range(left,right+1):
                            # A rational convex background tests positive-part
                            # algebra; source-transport identities above are
                            # independent of the chosen background.
                            g=F(n*n,2*a)
                            u=interpolate(F(n),nodes)-g
                            v=interpolate(F(n),fine)-g
                            phi=F(n-left,x-left) if n<=x else F(right-n,right-x)
                            gain += F(max(u,0)**2-max(u-slack*phi,0)**2,n*n)
                            direct += F(max(u,0)**2-max(v,0)**2,n*n)
                        assert gain==direct and gain>=0
                        counts['refinement_energy_checks'] += 1
    # Exact recurrence and nested alternating bracketing before fixed-scale use.
    for a in range(2,18):
        for u in range(0,a+1):
            terms=[F(u**j,j*(j-1)*a**(j-1)) for j in range(2,10)]
            for j in range(2,9):
                assert terms[j-1] == terms[j-2]*F(u*(j-1),a*(j+1))
                assert 0<=terms[j-1]<=terms[j-2]
                counts['series_recurrence_checks'] += 1
            s2=terms[0]
            s3=s2-terms[1]
            s4=s3+terms[2]
            s5=s4-terms[3]
            assert s3<=s5<=s4<=s2
    return counts


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--previous',type=Path,required=True)
    ap.add_argument('--output',type=Path,default=Path(__file__).with_name('convex_fiber_certificate.json'))
    args=ap.parse_args()
    inp=args.previous/'prime_certificate/new_observations_certificate.json'
    previous=json.loads(inp.read_text())
    row=next(v for v in previous['rows'] if v['X']==16384)
    nodes=[v['n'] for v in row['nodes']]
    q=[decode(v['q_star']) for v in row['nodes']]
    assert len(nodes)==17 and nodes[0]==16384 and nodes[-1]==32768
    cap_energy=lower_energy=parabolic_energy=interp_energy=ZERO
    cap_square=direct_cross=ZERO
    counts={'closed_integer_outputs':0,'archived_q_intervals':len(q),
            'positive_cap_outputs':0,'nonpositive_cap_outputs':0,
            'undecided_cap_outputs':0,'positive_lower_outputs':0,
            'new_sieves':0,'new_source_queries':0,'new_logarithm_calls':0,
            'old_programs_rerun':0}
    cells=[]
    for i,(a,b) in enumerate(zip(nodes,nodes[1:])):
        h=b-a
        cap_h=curved_background(a,h)
        right_h=curved_background(a,nodes[i+2]-a) if i+2<len(nodes) else None
        left_a=nodes[i-1] if i>=1 else None
        left_h=curved_background(left_a,a-left_a) if i>=1 else None
        cell_upper=cell_lower=ZERO
        positive_n=[]
        for n in range(a,b):
            t=n-a
            f=add(qmul(q[i],h-t,h),qmul(q[i+1],t,h))
            c=sub(qmul(cap_h,t,h),curved_background(a,t)) if t else ZERO
            u=add(f,c)
            p=rat(F(t*(h-t),2*a))
            if t:
                assert c[0]>=0 and c[1]<=p[0]
            low_candidates=[]
            if t==0:
                low=q[i]
            else:
                if i>=1:
                    hp=a-left_a
                    line=add(qmul(q[i],hp+t,hp),qmul(q[i-1],-t,hp))
                    bg=sub(qmul(left_h,hp+t,hp),curved_background(left_a,n-left_a))
                    low_candidates.append(add(line,bg))
                if i+2<len(nodes):
                    cnode=nodes[i+2]
                    hn=cnode-b
                    line=add(qmul(q[i+1],cnode-n,hn),qmul(q[i+2],n-b,hn))
                    bg=sub(add(qmul(cap_h,cnode-n,hn),qmul(right_h,n-b,hn)),curved_background(a,t))
                    low_candidates.append(add(line,bg))
                low=maximum(low_candidates)
            assert low[1]<=u[0] or t==0
            eu=qmul(positive_square(u),1,n*n)
            el=qmul(positive_square(low),1,n*n)
            ep=qmul(positive_square(add(f,p)),1,n*n)
            ef=qmul(positive_square(f),1,n*n)
            cell_upper=add(cell_upper,eu)
            cell_lower=add(cell_lower,el)
            cap_energy=add(cap_energy,eu)
            lower_energy=add(lower_energy,el)
            parabolic_energy=add(parabolic_energy,ep)
            interp_energy=add(interp_energy,ef)
            cap_square=add(cap_square,qmul(positive_square(c),1,n*n))
            direct_cross=add(direct_cross,sub(eu,ef))
            counts['closed_integer_outputs']+=1
            if u[0]>0:
                counts['positive_cap_outputs']+=1
                positive_n.append(n)
            elif u[1]<=0:
                counts['nonpositive_cap_outputs']+=1
            else:
                counts['undecided_cap_outputs']+=1
            counts['positive_lower_outputs']+=low[0]>0
        cells.append({'left':a,'right':b,'counted_integer_range':[a,b-1],
                      'upper_envelope_energy':record(cell_upper),
                      'neighbor_lower_energy':record(cell_lower),
                      'strict_positive_upper_range':None if not positive_n else [positive_n[0],positive_n[-1]]})
    n=nodes[-1]
    endpoint=qmul(positive_square(q[-1]),1,n*n)
    cap_energy=add(cap_energy,endpoint)
    lower_energy=add(lower_energy,endpoint)
    parabolic_energy=add(parabolic_energy,endpoint)
    interp_energy=add(interp_energy,endpoint)
    counts['closed_integer_outputs']+=1
    counts['positive_cap_outputs']+=q[-1][0]>0
    counts['nonpositive_cap_outputs']+=q[-1][1]<=0
    counts['undecided_cap_outputs']+=q[-1][0]<=0<q[-1][1]
    counts['positive_lower_outputs']+=q[-1][0]>0
    assert cap_energy[1]<parabolic_energy[0]
    old_upper=decode(row['actual_full_energy_upper'])
    assert parabolic_energy[1]<old_upper[0]
    assert lower_energy[0]>0
    old_interp=decode(row['sparse_interpolant_energy'])
    assert max(interp_energy[0],old_interp[0])<=min(interp_energy[1],old_interp[1])
    counts['rational_background_evaluations']=curved_background.cache_info().currsize
    counts['terms_per_nonzero_background']=EVEN_ORDER
    reduction=(S-ceildiv(cap_energy[1]*S,old_upper[0]),
               S-cap_energy[0]*S//old_upper[1])
    out={'schema':'EM_CONVEX_FIBER_ENERGY_CERTIFICATE_V1','date':'2026-11-30',
         'status':'PASS','source_scope':'Nonnegative complete integer sources; actual data are archived q* values only.',
         'input':{'path_in_previous':str(inp.relative_to(args.previous)),
                  'sha256':hashlib.sha256(inp.read_bytes()).hexdigest(),
                  'X':nodes[0],'Y':nodes[-1],'nodes':nodes,
                  'q_star_intervals':[v['q_star'] for v in row['nodes']]},
         'arithmetic':'80-digit outward integer intervals; rational alternating terms2..65; no transcendental routine',
         'geometric_checks':geometric_checks(),'counts':counts,
         'new_actual_energy_interval':{'lower':record(lower_energy)['lower'],
                                       'upper':record(cap_energy)['upper']},
         'exact_cap_envelope_energy':record(cap_energy),
         'neighbor_secant_lower_energy':record(lower_energy),
         'pointwise_parabolic_envelope_energy':record(parabolic_energy),
         'old_minkowski_upper_energy':row['actual_full_energy_upper'],
         'upper_fractional_reduction':record(reduction),
         'old_interpolant_energy_reuse_check':record(interp_energy),
         'exact_cap_square_energy':record(cap_square),
         'signed_support_preserving_energy_increment':record(direct_cross),
         'cells':cells,
         'scope':'The exact-data logarithmic cap is the attained maximum over the nonnegative-source observation fiber, including unchanged full exterior road. The neighboring-secant lower is valid, not claimed jointly attainable. Finite computation does not prove an unbounded prime estimate.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'new_actual_energy_interval':out['new_actual_energy_interval'],
                      'pointwise_parabolic':out['pointwise_parabolic_envelope_energy'],
                      'counts':counts,'geometric_checks':out['geometric_checks']},ensure_ascii=False))


if __name__=='__main__':
    main()
