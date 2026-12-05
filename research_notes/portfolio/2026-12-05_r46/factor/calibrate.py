"""Exhaustive small fixed-modulus calibration, with an independent natural-layer check."""

import argparse
import csv
import io
from collections import Counter
from fractions import Fraction
from math import isqrt
from pathlib import Path

from public_trace import trace


def primes_through(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = b'\0\0'
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((limit - p*p)//p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def layer(x, p, q):
    t = (p+q)//2 - isqrt(p*q-1) - 1
    return 0 if t == 0 else 1 if t * 32 * 12800**2 >= x else None


def verifier_labels(x, low, high):
    primes = primes_through(2*x)
    labels = {}
    for i, p in enumerate(primes):
        if p == 2:
            continue
        for j in range(i+1, len(primes)):
            q = primes[j]
            n = p*q
            if q > 2*p or n > high:
                break
            if n >= low:
                labels[n] = layer(x, p, q)
    # Independent sweep: sieve least factors on the entire interval, then
    # explicitly compute the first integer A >= sqrt(N) with A²-N a square.
    first = [0] * (high-low+1)
    for p in primes:
        if p*p > high:
            break
        for n in range(max(p*p, ((low+p-1)//p)*p), high+1, p):
            i = n-low
            if not first[i]:
                first[i] = p
    ps = set(primes)
    check = {}
    for i, p in enumerate(first):
        if p < 3:
            continue
        n = low + i
        q = n//p
        if q not in ps or not p < q <= 2*p:
            continue
        a = isqrt(n-1) + 1
        offset = 0
        while True:
            residue = (a+offset)**2 - n
            if isqrt(residue)**2 == residue:
                break
            offset += 1
        check[n] = 0 if offset == 0 else 1 if offset * 32 * 12800**2 >= x else None
    assert check == labels
    return labels


def case(k, modulus):
    x = 2**k
    low, high = (3*x*x + 1)//2, 153*x*x//100
    public = {n: trace(n, modulus) for n in range(low | 1, high+1, 2)}
    labels = verifier_labels(x, low, high)
    qr = {j*j % modulus for j in range(modulus)}
    h = [Counter(), Counter()]
    for n, tag in labels.items():
        c = isqrt(n) + 1  # distinct prime product is nonsquare
        direct = sum(1 << t for t in range(modulus) if ((c+t)**2-n) % modulus in qr)
        assert direct == public[n]
        if tag is not None:
            h[tag][public[n]] += 1
    z0, z1 = [sum(freq.values()) for freq in h]
    assert z0 and z1 and z0 + z1 + sum(tag is None for tag in labels.values()) == len(labels)
    for freq, total in zip(h, (z0, z1)):
        assert sum(Fraction(count, total) for count in freq.values()) == 1
    assert all(tau & 1 for tau in h[0])
    joint = h[0].keys() & h[1].keys()
    overlap = sum(min(Fraction(h[0][tau],z0), Fraction(h[1][tau],z1)) for tau in joint)
    bit_overlap = Fraction(sum(n for t,n in h[1].items() if t & 1),z1)
    return (k,modulus,1,len(labels),z0,z1,len(h[0]),len(h[1]),len(joint),
            overlap,bit_overlap,bit_overlap-overlap)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    stream = io.StringIO()
    out = csv.writer(stream, lineterminator='\n')
    out.writerow(('k','calibration_modulus','formal_modulus','eligible','near','far','near_traces',
                  'far_traces','shared_traces','overlap','origin_bit_overlap','difference'))
    for k in (9,10,12):
        assert 2**k < 225**20
        for modulus in (1,225):
            out.writerow(case(k, modulus))
    path = Path(__file__).with_name('calibration.csv')
    if args.write:
        path.write_text(stream.getvalue())
    else:
        assert path.read_text() == stream.getvalue()
    print(stream.getvalue(), end='')


if __name__ == '__main__':
    main()
