#!/usr/bin/env python3
"""Exact constant checks for critical and zero-free finite-height transfer.

The analytic inequalities are proved in HEIGHT_TRANSFER_LOG6_AND_VK.md.
This certifies the finite rational payments and exp/log comparison constants;
it neither verifies RH at a new height nor evaluates new prime/zero data.
"""

from fractions import Fraction as F
from math import factorial
from pathlib import Path
import hashlib
import json


def decimal_interval(q, digits=48):
    q = F(q)
    scale = 10**digits
    z = q*scale
    lo = z.numerator//z.denominator
    hi = -((-z.numerator)//z.denominator)
    def fmt(n):
        sign = '-' if n < 0 else ''
        s = str(abs(n)).rjust(digits+1, '0')
        return sign+s[:-digits]+'.'+s[-digits:]
    return {'rational': str(q), 'lower': fmt(lo), 'upper': fmt(hi)}


def exp_lower(q, degree=40):
    q=F(q)
    assert q>=0
    return sum((q**j/F(factorial(j)) for j in range(degree+1)),F(0))


def main():
    alpha=F(8,3)
    delta=F('0.21997921744308347363772603210364505')
    target=F(1,50)
    sqrt2_upper=F(283,200)
    assert sqrt2_upper**2>2
    # Positive finite Taylor sums prove each logarithmic upper bound.
    logarithm_checks=[(F(7),1000),(F(7,3),10),(F(9,8),3),(F(5,2),10)]
    for bound,value in logarithm_checks:
        assert exp_lower(bound)>value

    L0=1000
    c=F(1,10**12)
    root_c=F(1,10**6)
    assert root_c**2==c
    # Conditions extend from L0 by the derivatives shown in the proof.
    critical_D_slack=F(2,15)*L0-8*7-12*F(7,3)-alpha*F(9,8)
    assert critical_D_slack>0
    assert F(2,15)-F(8,L0)>0
    assert L0-6*7-12*F(7,3)>0
    assert 1-F(6,L0)>0
    assert 1-F(15,4*L0)>F(199,200)
    assert 2-F(2,L0)>F(199,100)
    assert F(232,100)+F(6932,1000*L0)<3
    assert F(L0**3,6)>2000
    assert F(1,3)+F(3,2000)<1

    critical_main=F(30880000,199)*root_c
    critical_second=F(329600,199)*root_c/L0
    critical_baseline=F(4608,L0**3)
    critical_low=F(36,L0**2)
    square=2*sqrt2_upper/F(1280)
    background=F(2,10**7)
    critical_margin=delta-critical_main-critical_second-critical_baseline-critical_low-square-background
    assert critical_margin>F(1,20)

    # Exact Laplace-limit constant of the Ramaré continuous majorant.
    A0=F(965)
    kernel_coefficient_at_beta_one=F(12)
    laplace_constant=2*A0*kernel_coefficient_at_beta_one*4/(4-alpha)
    assert laplace_constant==69480
    sufficient_c_limit=((delta-target)/laplace_constant)**2
    assert c<sufficient_c_limit

    # Ford Theorem 5, checked in the corrected author PDF.
    ford_R=F(2877,50)
    d=F(1,25)
    height_shift=F(1,50)
    gain_threshold=2*(4-alpha)/ford_R
    assert d<gain_threshold
    near_exponent_slack=(F(33,25)*F(99,100)/ford_R)-d/2-F(1,400)
    assert near_exponent_slack>0
    assert d/2-2*height_shift==-F(1,50)
    assert F(4,3)-F(3,1000)>F(33,25)
    assert F(4000,1001)-alpha-F(3,1000)>F(6,5)
    assert F(4000,1001)>3
    assert F(1000,1001)>F(99,100)

    # The reusable coarse envelope coefficient is below 210000.
    assert F(772000,199)<3880
    assert F(20600,199)<104
    envelope_main=F(3880)*12*F(25,6)
    envelope_second=F(104)*12*F(5,3)
    assert envelope_main+envelope_second<210000

    vk_L0=10**24
    z0=10**6
    assert z0**4==vk_L0
    assert 60<z0
    assert 60<F(vk_L0,1000)
    assert F(1,10**16)<F(1,1000)
    # exp(2500) > its positive term of degree 50 > 10^81.
    assert 2500**50>10**81*factorial(50)
    vk_spectral=F(1890000)*z0**12/F(10**81)+F(7776,vk_L0**2)
    assert vk_spectral<F(1,500)
    vk_low=F(36,vk_L0**2)
    vk_margin=delta-vk_spectral-vk_low-square-background
    assert vk_margin>F(21,100)

    cert={
      'schema':'EM_HEIGHT_TRANSFER_CRITICAL_LOG6_AND_VK_V1',
      'status':'PASS',
      'scope':'Exact constant payments for analytic finite-height implications; no new RH height verification',
      'scientific_predecessor':'enterprise-math@2e2f0d345bfe2f7c7c0f56835a6a9e6cbab82e59',
      'arithmetic':'Python int and fractions.Fraction; outward decimal rounding',
      'critical_log6':{
        'assumption':'RH(H) and log H >= 1000',
        'x_upper':'10^-12 H^4 / (log H)^6',
        'global_strict_G_over_sqrt_x_lower':'1/50',
        'high_segment_lower_endpoint':'10^14',
        'high_segment_strict_lower':decimal_interval(critical_margin),
        'main_density_payment':decimal_interval(critical_main),
        'second_density_payment':decimal_interval(critical_second),
        'baseline_payment':decimal_interval(critical_baseline),
        'low_spectrum_payment':decimal_interval(critical_low),
        'square_payment':decimal_interval(square),
        'background_payment':decimal_interval(background),
        'D_slack_at_L0':decimal_interval(critical_D_slack)
      },
      'continuous_majorant_asymptotic':{
        'formula':'E_H(c H^4/(log H)^6) / sqrt(c H^4/(log H)^6) -> 69480 sqrt(c)',
        'constant':str(laplace_constant),
        'certified_sufficient_c_limit':decimal_interval(sufficient_c_limit),
        'meaning':'Critical logarithmic exponent of this particular density majorant; not a lower bound on the actual zeta tail'
      },
      'vinogradov_korobov':{
        'assumption':'RH(H) and log H >= 10^24',
        'V_definition':'(log H / log log H)^(1/3)',
        'x_upper':'H^4 exp(V/25)',
        'auxiliary_height':'K = H exp(V/50); RH(K) not assumed',
        'Ford_R':str(ford_R),
        'general_d_threshold':decimal_interval(gain_threshold),
        'near_exponent_slack':decimal_interval(near_exponent_slack),
        'coarse_spectral_upper':decimal_interval(vk_spectral),
        'high_segment_lower_endpoint':'10^14',
        'high_segment_strict_lower':decimal_interval(vk_margin),
        'global_strict_G_over_sqrt_x_lower':'1/50'
      },
      'source_urls':[
        'https://www.cs.uleth.ca/~kadiri/articles/Explicit-zero-density-for-the-Riemann-zeta-function-JMAA-May2018.pdf',
        'https://www.ford126.web.illinois.edu/wwwpapers/zeros.pdf',
        'https://www.ford126.web.illinois.edu/papers-ann.html'
      ],
      'ford_source_version':{'revision_date':'2025-02-11','date_authority':'Author papers-ann.html item 19','theorem':'Theorem 5, PDF page 3','source_access_date':'2026-12-01'},
      'costs':{'finite_positive_exp_polynomials':4,'degree_each':40,'single_exp_term_check_degree':50,'new_prime_sieves':0,'new_prime_queries':0,'new_zeta_zero_evaluations':0},
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'formal_status':'Author mathematical proof with exact constant check; no independent Review or formal Result'
    }
    target_path=Path(__file__).with_name('height_constants_certificate.json')
    target_path.write_text(json.dumps(cert,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'status':'PASS','log6_margin':decimal_interval(critical_margin)['lower'],'VK_margin':decimal_interval(vk_margin)['lower'],'c_limit':decimal_interval(sufficient_c_limit)['lower'],'Ford_d_limit':decimal_interval(gain_threshold)['lower']}))


if __name__=='__main__':
    main()
