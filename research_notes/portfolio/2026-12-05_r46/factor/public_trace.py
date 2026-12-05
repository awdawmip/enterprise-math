"""The public input is N and the fixed modulus. Bit t is the QR marker at t."""

from functools import lru_cache
from math import isqrt


@lru_cache(maxsize=None)
def squares(modulus):
    return frozenset(x * x % modulus for x in range(modulus))


@lru_cache(maxsize=None)
def origin_mask(residue, modulus):
    residues = squares(modulus)
    return sum(1 << x for x in range(modulus) if (x*x-residue) % modulus in residues)


def trace(n, modulus):
    mask = origin_mask(n % modulus, modulus)
    offset = (isqrt(n-1) + 1) % modulus
    return (mask >> offset) | ((mask % (1 << offset)) << (modulus - offset))
