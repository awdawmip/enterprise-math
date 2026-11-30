#!/usr/bin/env python3
"""Exact finite-quotient certificates for a truncated Macaulay computation.

This is a research reference, not a patch to POWER.  SymPy supplies exact
polynomial/matrix arithmetic.  A failed truncation returns INCOMPLETE, never a
positive-dimensional claim.  Matrices use COLUMNS for multiplication on B.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from typing import Sequence

import sympy as sp


def monomials(n: int, degree: int) -> list[tuple[int, ...]]:
    def exact(k, d):
        if k == 1:
            yield (d,)
        else:
            for first in range(d, -1, -1):
                for tail in exact(k - 1, d - first):
                    yield (first,) + tail
    return [m for d in range(degree + 1) for m in exact(n, d)]


def term(exponents, variables):
    return sp.prod(x**a for x, a in zip(variables, exponents))


def _sparse_rref(rows, polynomial_columns):
    """RREF the polynomial columns, carrying source-combination columns."""
    rows = [dict(r) for r in rows]
    pivot_rows = {}
    active = 0
    # Highest-degree terms are eliminated first, preserving a possible unit
    # in the low-degree quotient basis (the same order as POWER's R81/82).
    for col in range(polynomial_columns-1, -1, -1):
        found = next((i for i in range(active, len(rows)) if rows[i].get(col)), None)
        if found is None:
            continue
        rows[active], rows[found] = rows[found], rows[active]
        pivot = rows[active]
        scale = pivot[col]
        pivot = {j: a / scale for j, a in pivot.items()}
        rows[active] = pivot
        for i, row in enumerate(rows):
            if i == active or not row.get(col):
                continue
            scale = row[col]
            for j, a in pivot.items():
                value = row.get(j, Fraction(0)) - scale * a
                if value:
                    row[j] = value
                else:
                    row.pop(j, None)
        pivot_rows[col] = active
        active += 1
        if active == len(rows):
            break
    return rows, pivot_rows


@dataclass
class Certificate:
    variables: tuple
    generators: tuple
    degree: int
    status: str
    basis: tuple = ()
    matrices: tuple = ()
    # Each tuple (i,j,h) certifies x_i*b_j - M_i[:,j]*B = sum h_l*f_l.
    border: tuple = ()
    unit_witness: tuple = ()
    reason: str = ""

    def as_json(self):
        return {
            "status": self.status, "degree": self.degree,
            "variables": list(map(str, self.variables)),
            "generators": list(map(str, self.generators)),
            "basis": list(map(str, self.basis)),
            "dimension": len(self.basis) if self.status != "INCOMPLETE_AT_DEGREE" else None,
            "matrix_convention": "columns: x_i*b_j = sum_k M_i[k,j]*b_k",
            "multiplication_matrices": [[[str(a) for a in row] for row in m.tolist()]
                                         for m in self.matrices],
            "border_certificates": [{"variable": i, "basis_index": j,
                                     "generator_multipliers": list(map(str, h))}
                                    for i, j, h in self.border],
            "unit_witness": list(map(str, self.unit_witness)),
            "positive_dimensional_component": None if self.status == "INCOMPLETE_AT_DEGREE" else False,
            "reason": self.reason,
        }


def _poly_matrix_value(poly, variables, matrices):
    mu = matrices[0].rows
    out = sp.zeros(mu)
    for exponents, coeff in sp.Poly(poly, *variables, domain=sp.QQ).terms():
        value = sp.eye(mu)
        for matrix, exponent in zip(matrices, exponents):
            value = value * matrix**exponent
        out += coeff * value
    return out


def verify_certificate(cert: Certificate) -> None:
    """Check the mathematical certificate; raise ValueError on a failed claim."""
    fs, xs = cert.generators, cert.variables
    def require(condition, message):
        if not condition:
            raise ValueError(message)
    if cert.status == "EMPTY_CERTIFIED":
        require(len(cert.unit_witness) == len(fs), "unit witness length")
        require(sp.expand(sum(h*f for h, f in zip(cert.unit_witness, fs)) - 1) == 0,
                "unit ideal identity")
        return
    require(cert.status == "FINITE_CERTIFIED", "no completeness certificate")
    bs, ms = cert.basis, cert.matrices
    mu = len(bs)
    require(mu > 0 and bs[0] == 1, "basis must start with 1")
    require(len(ms) == len(xs) and all(m.shape == (mu, mu) for m in ms),
            "multiplication matrix dimensions")
    require({(i, j) for i, j, _ in cert.border} ==
            {(i, j) for i in range(len(xs)) for j in range(mu)}, "full border coverage")
    for i, j, h in cert.border:
        require(len(h) == len(fs), "border witness length")
        residue = xs[i]*bs[j] - sum(ms[i][k, j]*bs[k] for k in range(mu))
        require(sp.expand(residue - sum(a*f for a, f in zip(h, fs))) == 0,
                f"border ideal membership ({i},{j})")
    for i, j in combinations(range(len(xs)), 2):
        require(ms[i]*ms[j] == ms[j]*ms[i], f"commutation ({i},{j})")
    e = sp.eye(mu)[:, 0]
    for f in fs:
        require(_poly_matrix_value(f, xs, ms)*e == sp.zeros(mu, 1), "generator annihilation")
    for j, b in enumerate(bs):
        require(_poly_matrix_value(b, xs, ms)*e == sp.eye(mu)[:, j], "cyclic normalization")


def quotient_at_degree(generators: Sequence, variables: Sequence, degree: int) -> Certificate:
    xs = tuple(variables)
    fs = tuple(sp.Poly(f, *xs, domain=sp.QQ).as_expr() for f in generators)
    d = max((sp.Poly(f, *xs).total_degree() for f in fs), default=0)
    if degree < max(1, d):
        raise ValueError("degree must cover all input generators and a multiplication step")
    mons = monomials(len(xs), degree)
    index = {m: i for i, m in enumerate(mons)}
    columns = len(mons)
    shifts = monomials(len(xs), degree-d)
    provenance = [(j, a) for j in range(len(fs)) for a in shifts]
    rows = []
    for row_id, (j, shift) in enumerate(provenance):
        row = {}
        for exponent, coefficient in sp.Poly(fs[j], *xs).terms():
            if coefficient:
                k = index[tuple(a+b for a, b in zip(exponent, shift))]
                row[k] = Fraction(coefficient)
        row[columns + row_id] = Fraction(1)
        rows.append(row)
    rows, pivots = _sparse_rref(rows, columns)

    def combination(row):
        result = [sp.S.Zero] * len(fs)
        for col, coefficient in row.items():
            if col >= columns:
                generator, shift = provenance[col-columns]
                result[generator] += sp.Rational(coefficient.numerator, coefficient.denominator) * term(shift, xs)
        return tuple(sp.expand(h) for h in result)

    def normal(col):
        if col not in pivots:
            return {col: Fraction(1)}, (sp.S.Zero,)*len(fs)
        row = rows[pivots[col]]
        # monomial = -nonpivot entries + the original-generator combination.
        return {k: -a for k, a in row.items() if k < columns and k != col}, combination(row)

    zero = (0,) * len(xs)
    nf_one, h_one = normal(index[zero])
    if not nf_one:
        cert = Certificate(xs, fs, degree, "EMPTY_CERTIFIED", unit_witness=h_one)
        verify_certificate(cert)
        return cert
    candidates = {i for i, m in enumerate(mons) if sum(m) < degree and i not in pivots}
    border_nf = {}
    for j in candidates:
        for i in range(len(xs)):
            m = list(mons[j]); m[i] += 1
            border_nf[i, j] = normal(index[tuple(m)])
    while True:
        smaller = {j for j in candidates if all(set(border_nf[i, j][0]) <= candidates
                                                for i in range(len(xs)))}
        if smaller == candidates:
            break
        candidates = smaller
    if index[zero] not in candidates:
        return Certificate(xs, fs, degree, "INCOMPLETE_AT_DEGREE",
                           reason="The retained monomials do not contain a closed unital basis; dimension is undecided.")
    keep = sorted(candidates)
    positions = {j: k for k, j in enumerate(keep)}
    basis = tuple(term(mons[j], xs) for j in keep)
    matrices = [sp.zeros(len(keep)) for _ in xs]
    witnesses = []
    for i in range(len(xs)):
        for basis_j, column in enumerate(keep):
            nf, h = border_nf[i, column]
            for k, a in nf.items():
                matrices[i][positions[k], basis_j] = sp.Rational(a.numerator, a.denominator)
            witnesses.append((i, basis_j, h))
    cert = Certificate(xs, fs, degree, "FINITE_CERTIFIED", basis, tuple(matrices), tuple(witnesses))
    try:
        verify_certificate(cert)
    except ValueError as error:
        return Certificate(xs, fs, degree, "INCOMPLETE_AT_DEGREE", reason=str(error))
    return cert


def adaptive_quotient(generators, variables, *, start_degree, max_degree):
    """Stop at a verified certificate or the caller's explicit degree budget."""
    if max_degree < start_degree:
        raise ValueError("max_degree must be at least start_degree")
    history = []
    for degree in range(start_degree, max_degree+1):
        cert = quotient_at_degree(generators, variables, degree)
        history.append({"degree": degree, "status": cert.status, "reason": cert.reason})
        if cert.status != "INCOMPLETE_AT_DEGREE":
            return cert, history
    return cert, history


def integer_points(cert: Certificate, *, bounds=None, congruences=()):
    """All distinct integer points, retaining joint eigenspaces at every step.

    Bounds are closed (lower,upper) pairs.  Each congruence is (polynomial,m,r).
    Multiple roots are allowed; the returned set does not encode multiplicities.
    """
    verify_certificate(cert)
    if cert.status == "EMPTY_CERTIFIED":
        return []
    n, mu = len(cert.variables), len(cert.basis)
    if bounds is not None and len(bounds) != n:
        raise ValueError("one coordinate bound per variable is required")
    integer_congruences = []
    for f, modulus, residue in congruences:
        f = sp.Poly(f, *cert.variables, domain=sp.ZZ).as_expr()
        if not isinstance(modulus, int) or modulus <= 0 or not isinstance(residue, int):
            raise ValueError("congruences require a positive integer modulus and integer residue")
        integer_congruences.append((f, modulus, residue))
    branches = [((), sp.eye(mu))]
    t = sp.Symbol("lambda")
    for i, m in enumerate(cert.matrices):
        # Every coordinate of an integer point is an integer root of this
        # characteristic polynomial, including at nonreduced points.
        values = sorted(int(a) for a in sp.polys.polytools.ground_roots(m.charpoly(t).as_expr(), t)
                        if a.is_Integer)
        if bounds is not None:
            low, high = bounds[i]
            values = [a for a in values if low <= a <= high]
        next_branches = []
        for prefix, subspace in branches:
            for value in values:
                kernel = ((m.T-value*sp.eye(mu))*subspace).nullspace()
                if kernel:
                    next_branches.append((prefix+(value,), subspace*sp.Matrix.hstack(*kernel)))
        branches = next_branches
    answer = []
    for point, _ in branches:
        sub = dict(zip(cert.variables, point))
        if not all(sp.expand(f).subs(sub) == 0 for f in cert.generators):
            raise ValueError("joint-eigenspace point failed original equations")
        if all(int(f.subs(sub)) % modulus == residue % modulus
               for f, modulus, residue in integer_congruences):
            answer.append(point)
    return sorted(set(answer))
