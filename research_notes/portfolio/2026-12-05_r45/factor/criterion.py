"""Integer-only sufficient counts for the R45 growing-modulus theorem; no factor labels."""
import argparse
from math import isqrt


def ceil_div(n,d):
    return -(-n//d)


def modulus_at(k):
    if k<1:
        raise ValueError('k must be positive')
    x=1<<k
    m=1
    while (225*m)**20<=x:
        m*=225
    return m


def sufficient(k,prime_count):
    """prime_count is a proved lower bound for pi(1.23X)-pi(1.225X)."""
    x=1<<k
    m=modulus_at(k)
    phi=8*m//15 if m>1 else 1
    if m==1 or x<32*12800**2 or x<51200*m:
        return None
    b=(x//(25600*m)).bit_length()-1
    if b<=0:
        return None
    total=ceil_div(prime_count,phi)
    cap=3*x//(12800*phi*b)
    side1=ceil_div(total,64)
    side2=max(0,ceil_div(total-3*cap,64))
    first=49*x//40+1
    last=123*x//100
    boxes=ceil_div(last-first+1,isqrt(x))
    required_product=131072*m*(m+k+1)*x
    return dict(k=k,modulus=m,cutoff=32*m*m,phi=phi,short_boxes=boxes,
                dense_class_at_least=total,prime_cap_per_bin=cap,
                bin_A_at_least=side1,bin_B_at_least=side2,
                required_strict_product=required_product,
                passes=total>boxes and side1*side2>required_product)


def threshold(k):
    x=1<<k
    hi=123*x//100-49*x//40
    if not sufficient(k,hi) or not sufficient(k,hi)['passes']:
        return None
    lo=0
    while lo+1<hi:
        mid=(lo+hi)//2
        if sufficient(k,mid)['passes']:
            hi=mid
        else:
            lo=mid
    return hi


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--k',type=int,default=320)
    p.add_argument('--prime-count-lower',type=int)
    args=p.parse_args()
    minimum=threshold(args.k)
    print('M =',modulus_at(args.k),'H =',32*modulus_at(args.k)**2)
    print('Minimum certified interval-prime count sufficient for this criterion:',minimum)
    if minimum is not None:
        assert sufficient(args.k,minimum)['passes'] and not sufficient(args.k,minimum-1)['passes']
    if args.k>=157:
        # Dusart Thm. 5.2 at both endpoints gives pi(I) >= X/(500 log X).
        proved=(1<<args.k)//(500*args.k)
        result=sufficient(args.k,proved)
        assert result['passes']
        print('Dusart certified lower bound:',proved,'finite test passed')
        # Numerical prefactors from overlap.md. No empirical overlap is inferred.
        k=args.k
        assert (1<<k)>=25600**10
        assert (1<<(9*k))>(2000*k)**20
        assert (1<<(4*k))>(2**54*k*k*(k+2))**5
        assert 3*3000 < 2*5440
        assert 12*786432*10**6<10**13
        print('Natural-stratum polynomial bound: scale and prefactors checked')
    if args.prime_count_lower is not None:
        print(sufficient(args.k,args.prime_count_lower))
