#!/usr/bin/env python3
"""Exact checks for the Gaussian packet argument, not zeta-zero data.

Checks symbolic exponent identities, elementary constant inputs, and a declared
non-zeta two-frequency example with an exact Gram lower bound.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import hashlib
import json


class Poly:
    def __init__(self, data=0):
        if isinstance(data, Poly):
            self.d=dict(data.d)
        elif isinstance(data,dict):
            self.d={k:F(v) for k,v in data.items() if v}
        else:
            self.d={} if data==0 else {(0,0,0,0):F(data)}
    def __add__(self, other):
        out=dict(self.d)
        for k,v in Poly(other).d.items():
            out[k]=out.get(k,F(0))+v
        return Poly(out)
    __radd__=__add__
    def __neg__(self):
        return Poly({k:-v for k,v in self.d.items()})
    def __sub__(self, other): return self+-Poly(other)
    def __rsub__(self, other): return Poly(other)+-self
    def __mul__(self, other):
        out={}
        for a,x in self.d.items():
            for b,y in Poly(other).d.items():
                k=tuple(ai+bi for ai,bi in zip(a,b))
                out[k]=out.get(k,F(0))+x*y
        return Poly(out)
    __rmul__=__mul__
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        out=Poly(1)
        for _ in range(n): out=out*self
        return out
    def is_zero(self): return not self.d


def var(i):
    k=[0]*4
    k[i]=1
    return Poly({tuple(k):1})


def log_lower(q, terms=10):
    q=F(q)
    assert q>1
    z=(q-1)/(q+1)
    return 2*sum((z**(2*j+1)/F(2*j+1) for j in range(terms)),F(0))


def exp_lower(q, degree=40):
    q=F(q)
    assert q>=0
    return sum((q**j/F(factorial(j)) for j in range(degree+1)),F(0))


def main():
    # Four symbolic identities; coefficients are exact rationals.
    y,b=var(0),var(1)
    assert ((y+b)*(y+1)-((y+b)**2+y*(1-4*b))-b*(3*y+1-b)).is_zero()
    w1,w2,h=var(0),var(1),var(2)
    assert (w1+h*w1**2-w2-h*w2**2-(w1-w2)*(1+h*(w1+w2))).is_zero()
    b0,bc,h=var(0),var(1),var(2)
    sigma=(b0+F(1,2))*F(1,2)
    r=bc-sigma+h*(bc-sigma)**2
    ks=2*sigma-1
    assert (2*r+ks-F(1,2)*h*ks**2-(2*bc-1+2*h*(bc-F(1,2))*(bc-b0))).is_zero()
    u,t,h,b=var(0),var(1),var(2),var(3)
    assert (-(u-t)**2+4*h*t*b*u-(-(u-t-2*h*t*b)**2+4*h*t*(b*t+h*b*b*t))).is_zero()

    # Elementary finite certificate C_* = 2+gamma_E-log(4*pi) < 1/16.
    # Machin's identity follows from the rational tangent addition check.
    tan4=F(120,119)
    tan_sub=(tan4-F(1,239))/(1+tan4*F(1,239))
    assert tan_sub==1
    pi_lower=16*(F(1,5)-F(1,5)**3/3)-4*F(1,239)
    assert pi_lower>F(25,8)
    l2=log_lower(F(2),10)
    l54=log_lower(F(5,4),10)
    log100_lower=2*(3*l2+l54)
    log25over2_lower=3*l2+2*l54
    H100=sum((F(1,n) for n in range(1,101)),F(0))
    assert log100_lower>F(23,5)
    assert H100-F(23,5)<F(47,80)
    assert log25over2_lower>F(101,40)
    cstar_upper=2+H100-log100_lower-log25over2_lower
    assert cstar_upper<F(1,16)
    assert 12*F(16,15)*F(1,16)==F(4,5)

    # Uniform numerical budgets in the proof.
    assert F(1,2)+F(1,16)*F(1,4)==F(33,64)
    assert F(33,64)-1==-F(31,64)
    assert F(1,4)<F(31,64)
    assert (F(7,8)-F(1,4))/2-F(1,16)==F(1,4)
    assert 129*F(283,200)+81<264 and F(283,200)**2>2

    # Declared non-zeta model: H(x)=.02*x^(3/4)*cos(4 log x)+.5*sqrt(x).
    # It only checks the finite algebra and budgets. It is not a prime G query.
    beta0=F(3,4)
    gamma0=F(4)
    sigma=F(5,8)
    eps=F(1,2)
    h=eps**2/16
    q=sigma-F(1,2)-h*(sigma-F(1,2))**2
    r=beta0-sigma+h*(beta0-sigma)**2
    z1_re=r
    z2_re=beta0-sigma+h*((beta0-sigma)**2-8**2)
    z2_im=-8*(1+2*h*(beta0-sigma))
    assert (z1_re,z2_re,z2_im)==(F(513,4096),-F(3583,4096),-F(257,32))
    assert 1<-2*z2_re<F(7,4)
    # Thus G_22 > (1/2)/(7/4)=2/7, while |G_12|<2/(257/32).
    off_upper=2/abs(z2_im)
    gram_lower=F(1,28)
    assert off_upper<F(1,4)
    assert min(1-off_upper,F(2,7)-off_upper)>gram_lower
    B0=F(1,600)  # (1/100)/sqrt(28) > 1/600.
    assert F(1,100)**2*gram_lower>B0**2
    M0=64
    assert (r+q)*M0==16
    assert 15*h*M0==15
    assert (r+3)*M0>16
    e16=exp_lower(16)
    e15=exp_lower(15)
    assert e16>656/B0
    assert e15>24/B0
    assert e16>2592/B0
    assert (r+sigma*(1-eps))*M0>16
    assert e16>192/B0
    ks=2*sigma-1
    assert 2*r+ks-h*ks**2/2==2*beta0-1==F(1,2)

    cert={
      'status':'PASS_EXACT_RATIONAL',
      'scope':'Gaussian packet proof constants and declared non-zeta model; no actual off-line zero or spectral packet computed',
      'scientific_predecessor':'enterprise-math@c613a8406ae602098475ec5e7b92d95db848271c',
      'arithmetic':'Python int and fractions.Fraction; exact sparse polynomial identities',
      'symbolic_identities_checked':4,
      'C_star_check':{
        'definition':'2+gamma_E-log(4*pi)',
        'strict_rational_upper':str(cstar_upper),
        'declared_simpler_upper':'1/16',
        'pi_lower':str(pi_lower),
        'harmonic_number_terms':100,
        'positive_log_series':[{'argument':'2','terms':10},{'argument':'5/4','terms':10}],
        'derived_gamma_squared_strict_lower':'15',
        'derived_absolute_a_mass_strict_upper':'4/5'
      },
      'uniform_budget_constants':{
        'P_over_sqrt_x_upper':'80',
        'G_over_x_Theta_upper':'81',
        'half_line_spectral_error':'81 exp(-q t)',
        'modulated_error':'82 exp(-q t)',
        'two_physical_tails':'162 exp(-3t)',
        'M0_log_numerators':[656,24,2592],
        'integer_cumulative_root_error_strict_upper':264
      },
      'non_zeta_example':{
        'definition':'H(x)=(1/50)x^(3/4)cos(4 log x)+(1/2)sqrt(x)',
        'beta0':str(beta0),'gamma0':str(gamma0),'sigma':str(sigma),'epsilon':str(eps),'h':str(h),
        'z_values':[[str(z1_re),'0'],[str(z2_re),str(z2_im)]],
        'Gram_strict_lower':str(gram_lower),'B0_safe_lower':str(B0),'M0_safe_upper':M0,
        'energy_exponent_exact':str(2*beta0-1),
        'positive_exp_polynomials':[{'argument':16,'degree':40},{'argument':15,'degree':40}],
        'integer_rounding_threshold_also_paid':True
      },
      'new_source_prefix_prime_logarithms':0,'constant_logarithm_series':2,
      'new_G_queries':0,'new_zeta_zero_queries':0,
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'formal_status':'Author proof and finite exact check; not an independent Formal Review or new formal Result'
    }
    out=Path(__file__).with_name('gaussian_packet_certificate.json')
    out.write_text(json.dumps(cert,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'status':cert['status'],'symbolic_identities':4,'toy_Gram_lower':str(gram_lower),'toy_M0':M0,'certificate_sha256':hashlib.sha256(out.read_bytes()).hexdigest()}))


if __name__=='__main__':
    main()
