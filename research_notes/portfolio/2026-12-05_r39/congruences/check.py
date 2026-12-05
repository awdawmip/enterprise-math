"""Positive congruence-class covers for the square-residue indicator. Standard library."""
from collections import Counter
from itertools import product
from math import gcd, isqrt, prod


def prime_powers(n):
    result = []
    p = 3
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            result.append((p, e))
        p += 2
    if n > 1:
        result.append((n, 1))
    return result


def lift_root(n, p, e, r):
    modulus = p
    for _ in range(1, e):
        digit = ((n-r*r)//modulus * pow(2*r, -1, p)) % p
        r += digit * modulus
        modulus *= p
    return r


def local_cover(n, p, e):
    """Each pair (a,d) represents all integers congruent to a modulo d."""
    squares = {v*v % p for v in range(1, p)}
    regular = [(x,p) for x in range(p) if (x*x-n) % p in squares]
    roots = [x for x in range(p) if (x*x-n) % p == 0]
    cover = list(regular)
    for base in roots:
        root = lift_root(n,p,e,base)
        cover.append((root,p**e))
        for v in range(2,e,2):
            scale = p**v
            modulus = scale*p
            for digit in range(1,p):
                if 2*root*digit % p in squares:
                    cover.append(((root+digit*scale) % modulus,modulus))
    expected = (p+1)//2 + (p-1)*((e-1)//2) if roots else (p-1)//2
    assert len(cover)==expected
    return cover


def canonical_cover(n, factors):
    combined = [(0,1)]
    for p,e in factors:
        merged = []
        for (a,d),(b,k) in product(combined,local_cover(n,p,e)):
            z = ((b-a)*pow(d,-1,k)) % k
            merged.append((a+d*z,d*k))
        combined = merged
    return sorted(combined)


def oracle(n, modulus, squares):
    bits = [((x*x-n) % modulus) in squares for x in range(modulus)]
    # Independent search over every subgroup coset, then remove every proper subcoset.
    all_full = []
    maximal = []
    for d in range(1,modulus+1):
        if modulus % d:
            continue
        for a in range(d):
            if all(bits[a::d]):
                all_full.append((a,d))
                if not any(d % k==0 and a % k==b for b,k in maximal):
                    maximal.append((a,d))
    return bits,sorted(maximal),all_full


def window(cover, start, length):
    return sum((start+length-1-a)//d - (start-1-a)//d for a,d in cover)


def check_modulus(modulus, inputs):
    factors = prime_powers(modulus)
    assert prod(p**e for p,e in factors)==modulus
    squares = {v*v % modulus for v in range(modulus)}
    total = 0
    for n in inputs:
        if gcd(n,modulus)!=1:
            continue
        cover = canonical_cover(n,factors)
        bits,maximal,full = oracle(n,modulus,squares)
        assert cover==maximal
        assert sum(modulus//d for _,d in cover)==sum(bits)
        assert all(sum(d % k==0 and a % k==b for b,k in cover)==1 for a,d in full)
        # Unit traces and square-indicator rows agree entry by entry.
        units = [u for u in range(modulus) if gcd(u,modulus)==1]
        traces = Counter((u+n*pow(u,-1,modulus)) % modulus for u in units)
        s = 2*n + modulus
        channel = Counter((-s*a-pow(2*a,-1,modulus)) % modulus for a in units)
        assert channel == traces
        assert all(value == (2*x % modulus in traces) for x,value in enumerate(bits))
        total += 1
    return total


def main():
    cases = sum(check_modulus(m,range(1,m)) for m in range(3,138,2))
    for m in (225,243,343,625,729,1125,2187):
        cases += check_modulus(m,(1,2,4,7,11,17,37,77,91,119,217))
    print('Unit input/modulus pairs checked:',cases)
    for n in (77,91,119,217):
        modulus = 225
        bits,_,_ = oracle(n,modulus,{v*v % modulus for v in range(modulus)})
        cover = canonical_cover(n,prime_powers(modulus))
        c = isqrt(n-1)+1
        for j in range(257):
            a = c + (43*j*j+19*j+7) % modulus
            length = 1 + (71*j+11) % modulus
            assert window(cover,a,length)==sum(bits[x%modulus] for x in range(a,a+length))
        for u in (-2*modulus-1,-1,0,modulus+1):
            for length in (0,1,modulus,2*modulus+3):
                assert window(cover,u,length)==sum(bits[x%modulus] for x in range(u,u+length))
        print(n,'classes:',len(cover),'by modulus:',sorted((d,sum(k==d for _,k in cover)) for d in {k for _,k in cover}))


if __name__=='__main__':
    main()
