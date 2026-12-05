"""Joint normalized labels, cyclotomic marginal counts and finite-field output checks."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n)+1))


def order(a, modulus):
    v = a % modulus
    n = 1
    while v != 1:
        v = v*a % modulus
        n += 1
    return n


def labels(p, ell, qs):
    """Assume prime p,ell,q are supplied. Enforce the frozen eligibility conditions."""
    Q = prod(qs)
    if not qs or len(set(qs))!=len(qs) or any(q<=2 or p<=q for q in qs):
        raise ValueError('invalid target set')
    if ell==p or (ell-1) % (12*Q):
        raise ValueError('invalid shared auxiliary prime')
    lab = [-1]*ell
    elements = []
    a = 1
    while lab[a] == -1:
        lab[a] = len(elements)%Q
        elements.append(a)
        a = a*p%ell
    base = len(elements)
    if gcd((ell-1)//base,Q)!=1:
        raise ValueError('p does not orient every coordinate')
    assert a==1 and base%Q==0
    stages = []
    group_mults = base
    for seed in range(2,ell):
        if lab[seed] != -1:
            continue
        powers = []
        a = seed
        while lab[a] == -1:
            powers.append(a)
            a = a*seed%ell
            group_mults += 1
        r = len(powers)+1
        s = lab[a]*pow(r,-1,Q)%Q
        old = len(elements)
        stages.append(dict(seed=seed,old_size=old,relative_order=r,seed_label=s))
        offset = 0
        for representative in powers:
            offset = (offset+s)%Q
            for i in range(old):
                g = elements[i]
                new = representative*g%ell
                group_mults += 1
                assert lab[new]==-1
                lab[new]=(lab[g]+offset)%Q
                elements.append(new)
    assert len(elements)==ell-1 and lab[1]==0 and lab[p%ell]==1 and lab[-1]==0
    assert group_mults==ell-1+sum(row['relative_order']-1 for row in stages)
    return lab,dict(p_order=base,index=(ell-1)//base,extensions=stages,
                    modular_multiplications=group_mults)


def projection(master,qs):
    """Push each occupied cell to two proper divisor quotients until single primes."""
    if len(qs)==1:
        return {qs[0]:master}
    groups=[[],[]]
    for q in sorted(qs,reverse=True):
        side = min(groups,key=prod)
        side.append(q)
    result={}
    for group in groups:
        divisor=prod(group)
        child=Counter()
        for (a,b),count in master.items():
            child[a%divisor,b%divisor]+=count
        result.update(projection(child,group))
    return result


def legacy_labels(p,ell,q):
    h=(ell-1)//q
    step=pow(p,h,ell)
    log={pow(step,i,ell):i for i in range(q)}
    assert len(log)==q
    return [-1]+[log[pow(a,h,ell)] for a in range(1,ell)]


def histogram(lab,ell):
    return Counter((lab[x],lab[1-x]) for x in range(2,ell))


class Field:
    """Polynomial-basis F_p[X]/f with monic f, low coefficients first."""
    def __init__(self,p,modulus):
        self.p=p
        self.modulus=modulus
        self.d=len(modulus)-1
        assert modulus[-1]==1

    def reduce(self, poly):
        v=list(poly)
        for t in range(len(v)-1,self.d-1,-1):
            c=v[t]%self.p
            for j in range(self.d):
                v[t-self.d+j]-=c*self.modulus[j]
        return tuple((v[i] if i<len(v) else 0)%self.p for i in range(self.d))

    def mul(self,a,b):
        v=[0]*(2*self.d-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                v[i+j]+=x*y
        return self.reduce(v)

    def power(self,a,e):
        result=self.reduce([1])
        while e:
            if e&1:
                result=self.mul(result,a)
            a=self.mul(a,a)
            e//=2
        return result


FACTORS={
    7:{3:[3,1],5:[1,1,1,1,1]},
    11:{3:[1,1,1],5:[2,1],7:[10,4,5,1]},
    53:{3:[1,1,1],5:[1,1,1,1,1],7:[52,14,15,1]},
    107:{3:[1,1,1],5:[1,1,1,1,1],7:[106,48,49,1]},
}


def field_outputs(p,ell,q,counts,separate):
    ring=Field(p,FACTORS[p][q])
    d=order(p,q)
    one=ring.reduce([1])
    assert ring.d==d and ring.reduce([1]*q)==ring.reduce([0])
    zeta=ring.reduce([0,1])
    assert ring.power(zeta,q)==one and zeta!=one
    norm=pow(d,-1,q)
    def vector(a,b):
        result=[0]*q
        for (i,j),freq in counts.items():
            result[(-norm*(a*i+b*j))%q]+=freq
        return result

    diagonal=vector(1,1)
    acc=one
    a=1
    for bit in bin(q-1)[3:]:
        inverse=pow(a,-1,q)
        v=[diagonal[inverse*j%q] for j in range(q)]
        acc=ring.mul(ring.mul(acc,acc),ring.reduce(v))
        a*=2
        if bit=='1':
            acc=ring.mul(acc,ring.reduce(vector(a,1)))
            a+=1
    assert a==q-1
    c=ring.mul(acc,ring.reduce([ell]))

    # Use each element's independently exponentiated separate coset labels,
    # and all q-2 sequential Jacobi factors rather than the binary schedule.
    legacy=ring.reduce([ell])
    for r in range(1,q-1):
        vec=[0]*q
        for x in range(2,ell):
            vec[-norm*(r*separate[x]+separate[1-x])%q]+=1
        legacy=ring.mul(legacy,ring.reduce(vec))
    assert c==legacy
    t=p**d-1
    s=0
    while t%q==0:
        s+=1
        t//=q
    omega=ring.power(c,t)
    assert ring.power(c,(p**d-1)//q)==zeta
    assert ring.power(omega,q**(s-1))==zeta and ring.power(omega,q**s)==one
    return dict(q=q,d=d,s=s,factor=FACTORS[p][q],c=list(c),omega=list(omega))


def example(p,ell,qs):
    assert prime(ell) and prime(p) and all(map(prime,qs))
    lab,report=labels(p,ell,qs)
    master=histogram(lab,ell)
    leaves=projection(master,qs)
    assert sum(master.values())==ell-2
    outputs=[]
    for q in qs:
        single=legacy_labels(p,ell,q)
        assert all(lab[a]%q==single[a] for a in range(1,ell))
        assert histogram(single,ell)==leaves[q]
        outputs.append(field_outputs(p,ell,q,leaves[q],single))
    return dict(p=p,ell=ell,qs=qs,Q=prod(qs),master_occupied=len(master),**report,outputs=outputs)


def coverage(p,ell,qs):
    return [q for q in qs if (ell-1)%(12*q)==0 and pow(p,(ell-1)//q,ell)!=1]


def full_check():
    # An independent scan compares acceptance and labels even on partially qualified primes.
    primes=[p for p in range(3,54) if prime(p)]
    accepted=rejected=checks=0
    for pair in combinations([3,5,7,11],2):
        Q=prod(pair)
        for ell in range(12*Q+1,3001,12*Q):
            if not prime(ell):
                continue
            for p in primes:
                if p<=max(pair) or p==ell:
                    continue
                good=coverage(p,ell,pair)
                if len(good)<len(pair):
                    try:
                        labels(p,ell,pair)
                    except ValueError:
                        rejected+=1
                        continue
                    raise AssertionError('false shared eligibility')
                lab,_=labels(p,ell,pair)
                projected=projection(histogram(lab,ell),pair)
                for q in pair:
                    separate=legacy_labels(p,ell,q)
                    assert all(lab[x]%q==separate[x] for x in range(1,ell))
                    assert histogram(separate,ell)==projected[q]
                    checks+=ell-1
                accepted+=1
    cases=[(107,541,[3,5]),(107,1801,[3,5]),(7,63361,[3,5]),
           (11,6301,[3,5,7]),(53,12601,[3,5,7])]
    negative=[dict(p=p,ell=ell,p_order=order(p,ell),qualifies=coverage(p,ell,[3,5]))
              for p,ell in [(7,541),(7,1621),(107,181),(107,8641)]]
    assert [x['qualifies'] for x in negative]==[[5],[3],[5],[3]]
    return dict(pair_grid=dict(ell_max=3000,p_max=53,accepted=accepted,rejected=rejected,
                               scalar_labels_compared=checks),
                examples=[example(*case) for case in cases],nonshared=negative)

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    report=full_check()
    if args.check:
        assert report==json.loads((HERE/'verification.json').read_text())
        print('PASS shared subgroup labels, projections, Jacobi products and supplied factor fields')
    else:
        print(json.dumps(report,indent=2))
