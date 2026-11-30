"""Exact mod-4 square-sum filter and affine lattice in Z[x]/(x^8+1).

Public vectors use coefficients of 1,x,...,x^7.  Basis vectors are COLUMNS.
For an odd-norm product Z, build once from Z mod 2.  Every genuine square sum
U^2+V^2 with UV=Z belongs to offset + basis*Z^8; exact_contains retains the
strictly smaller residue set.  No floating-point arithmetic is used.
"""
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from typing import Iterable, Sequence

Vector = tuple[int, ...]


def _to_pi(a: Sequence[int], modulus: int) -> Vector:
    """Substitute x=1+pi; pi=x-1."""
    return tuple(sum(comb(i, j) * a[i] for i in range(j, 8)) % modulus
                 for j in range(8))


def _from_pi(a: Sequence[int], modulus: int | None = None) -> Vector:
    values = tuple(sum((-1) ** (i-j) * comb(i, j) * a[i]
                       for i in range(j, 8)) for j in range(8))
    return values if modulus is None else tuple(v % modulus for v in values)


def _eps_mul(a: int, b: int) -> int:
    """F2[epsilon]/epsilon^8, little-endian bit representation."""
    product = 0
    while b:
        if b & 1:
            product ^= a
        a = (a << 1) & 255
        b >>= 1
    return product


def _eps_inverse(u: int) -> int:
    delta, power, total = u ^ 1, 1, 1
    for _ in range(7):
        power = _eps_mul(power, delta)
        total ^= power
    return total


@lru_cache(maxsize=256)
def _square_pi(u: int) -> Vector:
    bits = tuple((u >> i) & 1 for i in range(8))
    coefficients = [0] * 15
    for i in range(8):
        for j in range(8):
            coefficients[i+j] += bits[i] * bits[j]
    # pi^8 = 2(1+pi^4) in characteristic 4.
    for degree in range(14, 7, -1):
        coefficients[degree-8] += 2 * coefficients[degree]
        coefficients[degree-4] += 2 * coefficients[degree]
    return tuple(value % 4 for value in coefficients[:8])


def _F_pi(z: int, u: int) -> Vector:
    v = _eps_mul(z, _eps_inverse(u))
    return tuple((a+b) % 4 for a, b in zip(_square_pi(u), _square_pi(v)))


def _basis_pi(z: Vector) -> tuple[Vector, ...]:
    columns = [[0] * 8 for _ in range(8)]
    if z[1] == 0:
        diagonal = (2, 4, 2, 4, 1, 4, 2, 4)
        for i, value in enumerate(diagonal):
            columns[i][i] = value
        columns[0][7] = 2*z[2]
        columns[2][7] = 2
        columns[4][5] = 2*((1+z[2]+z[3]) % 2)
        columns[4][6] = (1+z[2]) % 2
        columns[4][7] = 2*((1+z[2]+z[3]+z[4]+z[5]) % 2)
    else:
        diagonal = (2, 4, 2, 4, 2, 4, 1, 2)
        for i, value in enumerate(diagonal):
            columns[i][i] = value
        columns[0][5] = 2
        columns[6][5] = 2*z[2]
    return tuple(tuple(column) for column in columns)


def _affine_contains_pi(s: Vector, z: Vector) -> bool:
    _, z1, z2, z3, z4, z5, _, z7 = z
    if any(s[i] % 2 for i in (0, 1, 3, 5, 7)):
        return False
    if s[2] % 2 != z1 or s[1] != 2*z1:
        return False
    if s[3] != 2*((z3+z1*z2) % 2):
        return False
    if z1:
        return (s[4] % 2 == z2
                and (s[5]-s[0]-2*(1+z5)-2*z2*s[6]) % 4 == 0)
    return ((s[6]-z3-(1+z2)*s[4]) % 2 == 0
            and (s[5]-2*z5-2*(1+z2+z3)*s[4]) % 4 == 0
            and (s[7]-s[2]-z2*s[0]
                 -2*(z7+z5+z3*z4+z2*z3)
                 -2*(1+z2+z3+z4+z5)*s[4]) % 4 == 0)


@dataclass(frozen=True)
class Mod4SquareSumFilter:
    z_mod2: Vector
    z_eps: Vector
    offset: Vector
    basis_columns: tuple[Vector, ...]
    exact_residues: frozenset[Vector]

    @property
    def lattice_index(self) -> int:
        return 2048 if self.z_eps[1] == 0 else 1024

    @property
    def affine_cardinality(self) -> int:
        return 32 if self.z_eps[1] == 0 else 64

    def exact_contains(self, square_sum: Sequence[int]) -> bool:
        if len(square_sum) != 8:
            raise ValueError("square_sum must have eight x-basis coefficients")
        return tuple(value % 4 for value in square_sum) in self.exact_residues

    def affine_contains(self, square_sum: Sequence[int]) -> bool:
        if len(square_sum) != 8:
            raise ValueError("square_sum must have eight x-basis coefficients")
        return _affine_contains_pi(_to_pi(square_sum, 4), self.z_eps)

    def hnf_columns(self) -> tuple[Vector, ...]:
        """Optional exact column HNF, using the existing SymPy implementation."""
        from sympy import Matrix
        from sympy.matrices.normalforms import hermite_normal_form
        matrix = Matrix.hstack(*(Matrix(c) for c in self.basis_columns))
        hnf = hermite_normal_form(matrix)
        return tuple(tuple(int(hnf[i, j]) for i in range(8)) for j in range(8))

    def filter_points(self, points: Iterable[Sequence[int]]) -> list[Vector]:
        return [tuple(point) for point in points if self.exact_contains(point)]


@lru_cache(maxsize=128)
def _build(z_mod2: Vector) -> Mod4SquareSumFilter:
    z_eps = _to_pi(z_mod2, 2)
    z_bits = sum(value << i for i, value in enumerate(z_eps))
    residues = frozenset(_from_pi(_F_pi(z_bits, u), 4)
                         for u in range(1, 256, 2))
    return Mod4SquareSumFilter(
        z_mod2=z_mod2,
        z_eps=z_eps,
        offset=_from_pi(_F_pi(z_bits, 1), 4),
        basis_columns=tuple(_from_pi(column) for column in _basis_pi(z_eps)),
        exact_residues=residues,
    )


def build_square_sum_filter(product_coefficients: Sequence[int]) -> Mod4SquareSumFilter:
    """Build the exact necessary filter for an odd-norm product.

    Input: eight integer coefficients of Z in the x basis.  Only Z mod 2
    is consumed.  The unit condition here is sum(coefficients) odd.
    """
    if len(product_coefficients) != 8:
        raise ValueError("product must have eight x-basis coefficients")
    z = tuple(value % 2 for value in product_coefficients)
    if sum(z) % 2 != 1:
        raise ValueError("product must be a unit modulo 2")
    return _build(z)
