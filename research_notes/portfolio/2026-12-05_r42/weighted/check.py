"""Exact finite checks for the EC49 average/contrast and conductor energy identities."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json
from math import gcd, isqrt
from pathlib import Path

HERE=Path(__file__).resolve().parent
SLOPES=((3,),(0,3,4,5),(2,3,4,5),(2,3))


def admitted(h,d):
    n=d-h
    x,y=h%5,n%5
    slope=(y*pow(x,-1,5))%5 if x else 5
    return (x or y) and slope in SLOPES[2*(h%2)+n%2] and (10*d-h)%11!=0


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def totient(n):
    return sum(gcd(i,n)==1 for i in range(1,n+1))


def conductor_energies(Q,units,values):
    energy={}
    for d in divisors(Q):
        sums=defaultdict(int)
        for r in units:
            sums[r%d]+=values[r]
        cumulative=totient(d)*sum(x*x for x in sums.values())
        energy[d]=cumulative-sum(v for c,v in energy.items() if d%c==0)
        assert energy[d]>=0
    assert sum(energy.values())==len(units)*sum(x*x for x in values.values())
    return energy


def rational_components(residues,accepted,values):
    k,s=len(residues),len(accepted)
    assert 0<s<k
    p=F(s,k)
    whole=sum(values[r] for r in residues)
    chosen=sum(values[r] for r in accepted)
    centered=chosen-p*whole
    norm_low=F(whole*whole,k)
    norm_vertical=sum(values[r]**2 for r in residues)-norm_low
    norm_contrast=centered**2/(s*(1-p))
    assert 0<=norm_contrast<=norm_vertical
    # Squaring the exact average/contrast coordinates after removing radicals.
    separated=p*norm_low+(1-p)*norm_contrast+2*whole*centered/k
    assert separated==F(chosen**2,s)
    return p,norm_low,norm_vertical,norm_contrast,chosen,centered


def literal_character_check():
    # U(220) = U(4) x U(5) x U(11). Compute every individual transform and
    # its inverse character in a prime field containing the 20th roots of unity.
    prime=2013265921
    assert all(prime%trial for trial in range(2,isqrt(prime)+1))
    z=pow(31,(prime-1)//20,prime)
    assert pow(z,20,prime)==1 and pow(z,10,prime)!=1 and pow(z,4,prime)!=1
    parts=[(4,3,2),(5,2,4),(11,2,10)]
    log=[{pow(g,e,d):e for e in range(order)} for d,g,order in parts]
    units=[r for r in range(220) if gcd(r,220)==1]
    assert len(units)==80
    weights={r:((r*r+3*r+10)%31)-15 for r in units}
    coordinates={r:[log[j][r%d] for j,(d,_,_) in enumerate(parts)] for r in units}
    direct=defaultdict(int)
    for exponents in product(*(range(n) for _,_,n in parts)):
        conductor=1
        for e,(d,_,_) in zip(exponents,parts):
            if e:
                conductor*=d
        left=right=0
        for r in units:
            exponent=sum(e*v*(20//n) for e,v,(_,_,n) in zip(exponents,coordinates[r],parts))%20
            left+=weights[r]*pow(z,exponent,prime)
            right+=weights[r]*pow(z,(-exponent)%20,prime)
        direct[conductor]=(direct[conductor]+left*right)%prime
    by_class=conductor_energies(220,units,weights)
    assert sum(by_class.values())<prime
    assert all(direct[c]==n for c,n in by_class.items())
    return {"Q":220,"unit_characters":len(units),"conductor_divisors":len(by_class),"prime":prime}


def run(limit):
    families=coordinates=norm_witnesses=conductor_classes=0
    smallest=F(1);largest=F(0)
    for b in range(2,limit+1):
        Q=110*b
        units=[u for u in range(1,Q) if gcd(u,Q)==1]
        fibers=defaultdict(list)
        for u in units:
            fibers[pow(u,-1,b)].append(u)
        assert len(fibers)==totient(b)
        k=len(units)//len(fibers)
        E={r:((r*r+3*r+5*b)%31)-15 for r in units}
        low=high=0
        local=[]
        for a,r in fibers.items():
            S={d for d in r if admitted((a*d-1)//b,d)}
            p,u,v,t,chosen,h = rational_components(r,S,E)
            assert len(r)==k and F(9,20)<=p<=F(3,4)
            if (a,b) in {(2,3),(2,9)}:
                assert (k,len(S))==(40,18 if b==3 else 30)
            low+=u;high+=v
            # Constant on the fiber gives norm squared p. The centered indicator
            # (scaled by k) attains 1-p on the vertical subspace.
            scalar={d:1 for d in r}
            vertical={d:(k if d in S else 0)-len(S) for d in r}
            sl=rational_components(r,S,scalar)
            sh=rational_components(r,S,vertical)
            assert sl[2]==sl[3]==0 and F(sl[4]**2,len(S))/sl[1]==p
            assert sh[1]==0 and sh[2]==sh[3] and F(sh[4]**2,len(S))/sh[2]==1-p
            local.append(p);coordinates+=1;norm_witnesses+=2
        smallest=min(smallest,min(local)); largest=max(largest,max(local))
        energy=conductor_energies(Q,units,E)
        assert sum(v for c,v in energy.items() if b%c==0)==len(units)*low
        assert sum(v for c,v in energy.items() if b%c!=0)==len(units)*high
        conductor_classes+=len(energy);families+=1
    return dict(maximum_b=limit,denominators=families,anchor_fibers=coordinates,
                sharpness_witnesses=norm_witnesses,conductor_divisor_classes=conductor_classes,
                observed_density_min=str(smallest),observed_density_max=str(largest),literal_characters=literal_character_check())


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--write',action='store_true')
    ap.add_argument('--maximum-b',type=int,default=100)
    args=ap.parse_args()
    report=run(args.maximum_b)
    if args.write:
        assert args.maximum_b==100
        (HERE/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
    elif args.maximum_b==100:
        assert report==json.loads((HERE/'verification.json').read_text())
    print(json.dumps(report))
