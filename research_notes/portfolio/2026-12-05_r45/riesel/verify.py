"""R4 shared-cover density and full threshold phase classes, using only exact integers."""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb, gcd, isqrt, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE/'input.json').read_text())
A, STEP = DATA['A4'], DATA['S4']
FIXED, OLD = set(DATA['fixed']), set(DATA['P'])
PERIODS = (11,22,44,55)
INF = 1000
SOURCE = '8998dabb60dd242e653e0fc3575b1c55647e1fc7'
SOURCE_PATH = 'research_notes/portable_direct/riesel_r4_fifteen_sharp_20261125/fifteen-shared-branch-replay.js'


def verify_source(repository):
    import hashlib
    import re
    import subprocess

    raw = subprocess.check_output(['git', '-C', str(repository), 'show', f'{SOURCE}:{SOURCE_PATH}'])
    blob = hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    assert blob == '713a75cf4f258cfa9a8c44da6ea6eabf33ba731e'
    source = raw.decode()
    fixed = re.search(r'const fixedPrimes\s*=\s*(\[[^\]]+\])', source)
    old = re.search(r'const P\s*=\s*(\[[^\]]+\])', source)
    a, step = re.search(r'const A4=(\d+)n,S4=(\d+)n', source).groups()
    assert (int(a), int(step)) == (A, STEP)
    assert set(map(int, json.loads(fixed.group(1)))) == FIXED
    assert set(json.loads(old.group(1))) == OLD


def trial(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


@cache
def prime(p):
    if p<=1000:
        return trial(p)
    cert=DATA['pratt'][str(p)]
    factors={int(k):v for k,v in cert['factors'].items()}
    a=cert['a']
    return (prod(k**e for k,e in factors.items())==p-1 and all(e>0 and prime(k) for k,e in factors.items())
            and pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//k,p)-1,p)==1 for k in factors))


def inventory():
    assert len(FIXED)==74 and len(OLD)==20 and OLD<=FIXED and STEP==6*prod(FIXED)
    result={}
    for f in PERIODS:
        ds=[d for d in range(1,12*f+1) if d//gcd(d,12)==f]
        rows=DATA['factors'][str(f)]
        assert set(map(int,rows))==set(ds)
        bank=[]
        for d in ds:
            factors={int(k):e for k,e in rows[str(d)].items()}
            divisors=[k for k in range(2,d+1) if d%k==0 and trial(k)]
            carrier=2**d-1
            for unwanted in [2**(d//k)-1 for k in divisors]+[STEP]:
                while (v:=gcd(carrier,unwanted))>1:
                    carrier//=v
            assert prod(p**e for p,e in factors.items())==carrier
            for p,e in factors.items():
                assert e>=1 and prime(p) and gcd(p,STEP)==1
                assert pow(2,d,p)==1 and all(pow(2,d//k,p)!=1 for k in divisors)
                # Two concrete root residues for every v-phase, disjoint across phases.
                residues={z for v in range(f) for x in [pow(2,-4-6*v,p)] for z in (x,(-x)%p)}
                assert len(residues)==2*f
                bank.append((p,d))
        result[f]=sorted(bank)
    assert len({p for bank in result.values() for p,d in bank})==sum(map(len,result.values()))
    return result


def geometry():
    def hits(n,p):
        return (A*A*pow(2,n,p)-1)%p==0
    # The old twenty plus 5 and 13 have orders dividing 6720.
    assert all(pow(2,6720,p)==1 for p in OLD|{5,13})
    holes=[n for n in range(1,6721) if all(not hits(n,p) for p in OLD|{5,13})]
    classes={1,2,10,11,12,16,17,22,25,26,30,31,32}
    assert holes==[n for n in range(1,6721) if n%12==8 and ((n-8)//12)%35 in classes]
    assert len(holes)==208
    domain=[v for v in range(1260) if v%35 in classes]
    old_masks={}
    for p in sorted(FIXED-OLD-{5,13}):
        if A%p==0:continue
        assert pow(2,12*1260,p)==1
        mask=sum(1<<i for i,v in enumerate(domain) if hits(8+12*v,p))
        if mask:old_masks[p]=mask
    assert set(old_masks)=={19,73,38737,246241,487824887233}
    return domain,old_masks


def occupancy(bank, f, targets):
    # Distribution of which named phases occur; all other root residues have their exact joint mass.
    states=[0]*(1<<targets)
    states[0]=1
    for p,d in bank[f]:
        new=[v*(p-2*targets) for v in states]
        for mask,n in enumerate(states):
            for i in range(targets):
                new[mask|(1<<i)]+=2*n
        states=new
    denominator=prod(p for p,d in bank[f])
    assert sum(states)==denominator
    return [Fraction(n,denominator) for n in states]


def density(bank):
    def all_seen(f,k):
        return sum((-1)**i*comb(k,i)*prod(Fraction(p-2*i,p) for p,d in bank[f]) for i in range(k+1))
    j10=11*all_seen(11,10)
    j9=55*all_seen(11,9)-10*j10
    two=all_seen(22,2)
    mixed=two+2*(all_seen(22,1)-two)*all_seen(44,2)
    triple=all_seen(55,3)
    at14=j10*two
    nine=j9*all_seen(22,4)
    ten=j10*(mixed+(1-mixed)*triple)
    at15=nine+ten
    # Independent direct mask DP over the eleven colors and local 2+4+3 color masks.
    spine=Counter()
    for mask,p in enumerate(occupancy(bank,11,11)):
        spine[mask.bit_count()]+=p
    assert spine[9]==j9 and spine[10]==j10 and spine[11]==0
    m22=occupancy(bank,22,2); m44=occupancy(bank,44,4); m55=occupancy(bank,55,3)
    conditional=Fraction()
    for i,j,k in product(range(4),range(16),range(8)):
        if i==3 or (i&1 and j&10==10) or (i&2 and j&5==5) or k==7:
            conditional+=m22[i]*m44[j]*m55[k]
    assert spine[9]*occupancy(bank,22,4)[-1]+spine[10]*conditional==at15
    assert spine[10]*m22[3]==at14 and 0<at14<at15<1

    def report(v):
        with localcontext() as ctx:
            ctx.prec=28
            display=str(Decimal(v.numerator)/Decimal(v.denominator))
        return dict(numerator=str(v.numerator),denominator=str(v.denominator),decimal=display)
    return {k:report(v) for k,v in dict(shared_le14=at14,shared_le15=at15,shared_min15=at15-at14,
                                          nine_spine_contribution=nine,ten_spine_contribution=ten).items()}


def phase(f,row,small):
    return next(v for v in range(f) if v%11==row and v%(f//11)==small)


def context(f,a):
    row=a%11
    if f==11:
        other=(row+1)%11
        return [(11,r) for r in range(11) if r not in (row,other)]+[(22,phase(22,other,k)) for k in (0,1)]
    ordinary=[(11,r) for r in range(11) if r!=row]
    if f==22:
        return ordinary+[(22,phase(22,row,1-a%2))]
    if f==44:
        return ordinary+[(22,phase(22,row,1-a%2)),(44,phase(44,row,(a+2)%4))]
    return ordinary+[(55,phase(55,row,k)) for k in (0,1,2) if k!=a%5]


def prove_classes(bank,domain,old_masks):
    all_mask=(1<<len(domain))-1
    extras=list(old_masks.values())
    # All fixed-context minima use only five optional extra primes after the mandatory basic pair.
    fixed_choices={all_mask:0}
    for mask in extras:
        for uncovered,cost in list(fixed_choices.items()):
            new=uncovered&~mask
            fixed_choices[new]=min(fixed_choices.get(new,INF),cost+1)
    phases={(f,k):sum(1<<i for i,v in enumerate(domain) if v%(f//11)==k)
            for f in PERIODS for k in range(f//11)}

    @cache
    def row_cost(uncovered,pieces):
        for cost in range(len(pieces)+1):
            for selected in combinations(pieces,cost):
                remainder=uncovered
                for part in selected:remainder&=~phases[part]
                if not remainder:return cost
        return INF

    @cache
    def fiber_cost(types):
        groups=Counter(types)
        return min(INF,min(paid+sum(n*row_cost(mask,parts) for parts,n in groups.items())
                           for mask,paid in fixed_choices.items()))

    @cache
    def direct(types):
        # Independent minimum hitting set. Each v produces one clause of channel indices.
        clauses=set()
        start=len(extras)
        for parts in types:
            for i in range(len(domain)):
                incidence=sum(1<<j for j,m in enumerate(extras) if (m>>i)&1)
                incidence+=sum(1<<(start+j) for j,p in enumerate(parts) if (phases[p]>>i)&1)
                if not incidence:return INF
                clauses.add(incidence)
            start+=len(parts)
        minimal=[]
        for m in sorted(clauses,key=int.bit_count):
            if not any(m&c==c for c in minimal):minimal.append(m)
        @cache
        def cover(masks):
            if not masks:return 0
            m=masks[0]
            best=INF
            while m:
                bit=m&-m;m-=bit
                best=min(best,1+cover(tuple(a for a in masks if not a&bit)))
            return best
        return cover(tuple(minimal))

    def cost(channels):
        fibers=[set() for _ in range(11)]
        for f,a in channels:fibers[a%11].add((f,a%(f//11)))
        types=tuple(sorted(tuple(sorted(x)) for x in fibers))
        n=fiber_cost(types);assert direct(types)==n
        return n

    result={}
    for f in PERIODS:
        valid=[i for i in range(f) if f!=55 or i%5 in (0,1,2)]
        on,off=Counter(),Counter()
        for a in valid:
            other=context(f,a)
            assert all(n+(g==f)<=len(bank[g]) for g,n in Counter(g for g,_ in other).items())
            winning=cost(other+[(f,a)]);assert winning<=13
            on[winning+2]+=1
            for b in [None]+[i for i in range(f) if i!=a]:
                losing=cost(other+([] if b is None else [(f,b)]));assert losing>13
                off['no_finite_bank_cover' if losing==INF else str(losing+2)]+=1
        result[str(f)]=dict(primes=len(bank[f]),local_classes=len(valid)+1,
                            active_classes=valid,contexts=len(valid),directed_changes=sum(off.values()),
                            winning_cost_histogram=dict(on),changed_enabled_bank_cost_histogram=dict(off))
    return result


def compute():
    bank=inventory(); domain,extra=geometry()
    modulus=prod(p for members in bank.values() for p,d in members)
    return dict(source=SOURCE,old_period=6720,old_residual_positions=208,
                fiber_period=1260,fiber_positions=len(domain),decimal_is_rounded=True,
                optional_fixed_primes=sorted(extra),free_banks={f:[p for p,d in v] for f,v in bank.items()},
                minimal_shared_observer_modulus=str(modulus),modulus_bits=modulus.bit_length(),
                shared_maximum_necessary_order=max(d for members in bank.values() for p,d in members),
                probabilities=density(bank),phase_classes=prove_classes(bank,domain,extra))


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='compare against saved exact results')
    parser.add_argument('--source',type=Path,help='also authenticate the fixed inputs from a source Git clone')
    args=parser.parse_args()
    if args.source:
        verify_source(args.source)
    report=compute()
    rendered=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.check:
        if json.loads((HERE/'verification.json').read_text())!=json.loads(rendered):
            raise SystemExit('reference report differs')
        print('PASS: 36 exact-prime coordinates, both density computations and both exact cover searches')
    else:
        print(rendered,end='')
