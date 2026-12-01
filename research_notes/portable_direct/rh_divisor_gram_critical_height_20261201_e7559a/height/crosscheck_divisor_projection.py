#!/usr/bin/env python3
"""Independent exact finite checks for the round15 divisor projection.

Uses trial factorization and the lcm Gram matrix directly. This checks finite
identities, not the analytic asymptotic proofs or any RH claim.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import hashlib
import json


def factors(n):
    out={}
    d=2
    while d*d<=n:
        while n%d==0:
            out[d]=out.get(d,0)+1
            n//=d
        d+=1
    if n>1:
        out[n]=out.get(n,0)+1
    return out


def mu(n):
    fs=factors(n)
    return 0 if any(e>1 for e in fs.values()) else (-1)**len(fs)


def phi(n):
    out=n
    for p in factors(n):
        out=out//p*(p-1)
    return out


def lcm(a,b):
    return a//gcd(a,b)*b


def check(R):
    lam=[F(0)]+[
        d*sum((F(mu(k)*mu(d*k),phi(d*k)) for k in range(1,R//d+1)),F(0))
        for d in range(1,R+1)
    ]
    h=sum((F(mu(q)**2,phi(q)) for q in range(1,R+1)),F(0))
    # Direct matrix normal equation M lambda = e_1, with M_de=1/[d,e].
    # It independently verifies the stationary point of S-2 lambda_1.
    normal=[sum((lam[e]/lcm(d,e) for e in range(1,R+1)),F(0)) for d in range(1,R+1)]
    assert normal==[F(1)]+[F(0)]*(R-1)
    assert lam[1]==h
    ys=[sum((lam[d]/d for d in range(q,R+1,q)),F(0)) for q in range(1,R+1)]
    assert ys==[F(mu(q),phi(q)) for q in range(1,R+1)]
    S=sum((lam[d]*lam[e]/lcm(d,e) for d in range(1,R+1) for e in range(1,R+1)),F(0))
    assert S==h
    W=sum(abs(z) for z in lam)
    W_alt=sum((F(mu(n)**2*sum(d for d in range(1,n+1) if n%d==0),phi(n)) for n in range(1,R+1)),F(0))
    assert W==W_alt and W<8*R
    A=sum(d*abs(lam[d]) for d in range(1,R+1))
    assert A<=R*W<8*R*R
    # A non-minimizing signed rational vector checks the full identity,
    # rather than only its value at the minimizer.
    v=[F(0)]+[F((-1)**d*(d%5+1),d+1) for d in range(1,R+1)]
    vy=[sum((v[d]/d for d in range(q,R+1,q)),F(0)) for q in range(1,R+1)]
    vs=sum((v[d]*v[e]/lcm(d,e) for d in range(1,R+1) for e in range(1,R+1)),F(0))
    squares=sum((phi(q)*(vy[q-1]-F(mu(q),phi(q)))**2 for q in range(1,R+1)),F(0))
    assert vs-2*v[1]==-h+squares
    return {'R':R,'h_R':str(h),'S':str(S),'W_R':str(W),'A_R':str(A),'matrix_normal_equations':R,'full_square_identity':'PASS'}


def main():
    ranges=list(range(1,13))+[16,24,32,48,64]
    cases=[check(R) for R in ranges]
    root_error_square_constant=F(1,4)*(1-F(1,8))/3
    assert root_error_square_constant==F(7,96)
    # e <= 1+1+1/2 + (1/6)/(1-1/4) = 49/18, with strict tail.
    assert F(49,18)**2<8
    cert={
      'status':'PASS',
      'scope':'Author-team crosscheck; finite identities independently checked against direct lcm Gram matrices; not a Formal Review',
      'arithmetic':'Python int and fractions.Fraction; trial factorization independent of author sieve',
      'cases':cases,
      'root_error_square_constant':str(root_error_square_constant),
      'matrix_equations_checked':sum(ranges),
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'new_prime_logarithms':0,
      'new_G_queries':0
    }
    output=Path(__file__).with_name('divisor_projection_crosscheck.json')
    output.write_text(json.dumps(cert,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'status':'PASS','cases':len(cases),'matrix_equations_checked':sum(ranges),'sha256':hashlib.sha256(output.read_bytes()).hexdigest()}))


if __name__=='__main__':
    main()
