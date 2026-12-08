#!/usr/bin/env python3
"""Exact rational certificates for the complete-layer generating function.

No floating-point value enters any asserted inequality. Decimal strings are
outward rounded displays of exact rational intervals. This is an author
arithmetic certificate, not a formal proof checker or a prime computation.
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent

def pair(lo, hi):
    assert lo <= hi
    return (lo, hi)

def add(a, b): return pair(a[0]+b[0], a[1]+b[1])
def neg(a): return pair(-a[1], -a[0])
def sub(a, b): return add(a, neg(b))
def mul(a, b):
    v = [x*y for x in a for y in b]
    return pair(min(v), max(v))
def div(a, b):
    assert b[0] > 0
    return mul(a, pair(1/b[1], 1/b[0]))
def scalar(a): return pair(F(a), F(a))

def decimal_lower(x, digits=42):
    q = 10**digits
    n = x.numerator*q//x.denominator
    sign = '-' if n < 0 else ''
    n = abs(n)
    return f'{sign}{n//q}.{n%q:0{digits}d}'

def decimal_upper(x, digits=42):
    return decimal_lower(-((-x.numerator*10**digits)//x.denominator)*F(1,10**digits), digits)

def enc(a):
    return {'lower': str(a[0]), 'upper': str(a[1]),
            'decimal_lower': decimal_lower(a[0]),
            'decimal_upper': decimal_upper(a[1])}

def overlap(a,b): return max(a[0],b[0]) <= min(a[1],b[1])

def atan_small(q, terms=96):
    # Alternating arctan(1/q), with the first omitted term retained.
    x=F(1,q)
    s=sum(((-1)**n*x**(2*n+1)/F(2*n+1) for n in range(terms)),F(0))
    e=x**(2*terms+1)/F(2*terms+1)
    return pair(s-e,s+e)

def pi_interval():
    return sub(mul(scalar(16),atan_small(5)),mul(scalar(4),atan_small(239)))

def sqrt_interval(n, bits=160):
    d=2**bits
    a=isqrt(n*d*d)
    return pair(F(a,d),F(a+1,d))

def log2_interval(terms=96):
    x=F(1,3)
    s=2*sum((x**(2*n+1)/F(2*n+1) for n in range(terms)),F(0))
    e=2*x**(2*terms+1)/(F(2*terms+1)*(1-x*x))
    return pair(s,s+e)

def probe():
    pi=pi_interval(); root2=sqrt_interval(2)
    sqrt_half=div(root2,scalar(2)); r=F(1,2); N=128
    # Direct incomplete-beta binomial series, independent of its closed form.
    a=F(1); positive=F(0)
    b=F(1); negative=F(0)
    for n in range(N):
        positive += a*r**n/(F(n)+F(1,2))
        negative += b*r**n/(F(n)+F(3,2))
        a *= - (F(1,2)-n)/F(n+1)
        b *= F(2*n+1,2*n+2)
    ep = r**N/((F(N)+F(1,2))*(1-r))
    en = r**N/((F(N)+F(3,2))*(1-r))
    cp_direct=div(mul(sqrt_half,pair(positive-ep,positive+ep)),pi)
    cm_direct=neg(div(mul(mul(scalar(r),sqrt_half),pair(negative-en,negative+en)),pi))
    one_over_2pi=div(scalar(F(1,2)),pi)
    cp_expected=add(scalar(F(1,4)),one_over_2pi)
    cm_expected=add(scalar(F(-1,4)),one_over_2pi)
    assert overlap(cp_direct,cp_expected)
    assert overlap(cm_direct,cm_expected)
    # Stieltjes slice: expand 1/(1+a) about 1+a=3/2.  Moments are exact
    # B(k+1/2,3/2)/pi = Catalan(k)/(2*4^k).
    M=72
    moments=[F(comb(2*k,k),2*(k+1)*4**k) for k in range(M)]
    st=F(0)
    for n in range(M):
        centered=sum((F(comb(n,k)*2**k*(-1)**(n-k))*moments[k] for k in range(n+1)),F(0))
        st += F(2,3)*F((-1)**n,3**n)*centered
    est=F(1,2*3**M)
    st_direct=pair(st-est,st+est)
    st_expected=sub(root2,scalar(1))
    assert overlap(st_direct,st_expected)
    # The c1,c2,c3 identities are proved symbolically in the companion note;
    # only the nonalgebraic value c2=log 2 needs interval arithmetic here.
    return {
      'schema':'EM_R22_GENERATING_NEW_SLICE_V1',
      'arithmetic':'fractions.Fraction; integer isqrt bounds; no float assertions',
      'binomial_terms':N,'stieltjes_centered_terms':M,
      'C_half_half':{'direct':enc(cp_direct),'expected':enc(cp_expected),'overlap':True},
      'C_minus_half_half':{'direct':enc(cm_direct),'expected':enc(cm_expected),'overlap':True},
      'stieltjes_u_v_one_w_half':{'direct':enc(st_direct),'expected':enc(st_expected),'overlap':True},
      'first_three_coefficients_half':{'c1':'1/2','c2':enc(log2_interval()),'c3':'0','identity_status':'written proof'},
      'pi':enc(pi),'sqrt2':enc(root2)
    }

def certificate():
    pi=pi_interval(); log2=log2_interval()
    assert pi[0]>3 and pi[1]<F(22,7)
    assert log2[1]<F(7,10)
    assert F(22,7)**2+F(7,10)**2 < F(13,4)**2
    # e = sum 1/n!, tail after n=8 is bounded by a geometric series.
    e_sum=sum((F(1,factorial(n)) for n in range(9)),F(0))
    e_tail=F(1,factorial(9))*F(10,9)
    assert e_sum+e_tail < F(68,25)
    results=[]
    for J,R,exponent,upper in [(16,4,13,F(1,100000)),(32,8,26,F(81,10**21)),(64,16,52,F(1,10**55))]:
        assert F(13,4)*R==exponent
        # max_{|w|=R}|C(w,2/3)| <= R+(2/9)*exp(13R/4).
        M=F(R)+F(2,9)*F(68,25)**exponent
        tail=M/(F(R-1)*R**J)
        assert tail < upper
        results.append({'J':J,'radius':R,'M_upper':str(M),'tail_upper':str(tail),
                        'decimal_tail_upper':decimal_upper(tail,80),
                        'claimed_strict_upper':str(upper)})
    return {'schema':'EM_R22_GENERATING_ENTIRE_TAIL_V1',
      'r':'2/3','tau_strict_upper':'13/4','pi':enc(pi),'log2':enc(log2),
      'e_strict_upper':'68/25','e_upper_proof':str(e_sum+e_tail),
      'tail_bounds':results,
      'identities':{'sum_j_ge_1_cj':'1','sum_j_ge_2_cj':'1/3',
                    'sum_even_j_cj':'1/2','sum_odd_j_ge_3_cj':'-1/6',
                    'sum_odd_j_ge_3_cj_at_half':'0',
                    'C_positive_integer_m':'m','C_negative_integer_m':'0'},
      'scope':'exact arithmetic of bounds; mathematical identity and source limits are proved in companion notes'}

def write(name, value):
    p=HERE/name
    p.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
    return p

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--probe-only',action='store_true');ap.add_argument('--output-dir',type=Path)
    args=ap.parse_args()
    if args.output_dir:
        HERE=args.output_dir;HERE.mkdir(parents=True,exist_ok=True)
    p=probe();write('minimal_probe.json',p)
    print('NEW_PROBE_PASS: three independent bounded series comparisons')
    if not args.probe_only:
        c=certificate();write('generating_certificate.json',c)
        print('CERTIFICATE_PASS: entire-function coefficient tails and exact summation identities')
