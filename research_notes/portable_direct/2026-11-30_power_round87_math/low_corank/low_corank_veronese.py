"""Complete quadratic Veronese recovery for input corank at most three.

All arithmetic is over Q.  The input corank is measured in the FULL monomial
space of degree <= 2, including the constant.  This module reuses the finite
certificate checker/point reader from the already published certified_quotient
module; no Macaulay degree search or Groebner computation is used here.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import gcd, lcm
from typing import Sequence

import sympy as sp

from certified_quotient import Certificate, integer_points as finite_integer_points, verify_certificate


@dataclass
class Relation:
    polynomial: sp.Expr
    witness: tuple  # polynomial = sum witness[j] * ORIGINAL generators[j]


@dataclass
class LowCorankResult:
    variables: tuple
    generators: tuple
    input_rank: int
    input_corank: int
    status: str
    certificate: Certificate | None = None
    parameter: sp.Symbol | None = None
    parameterization: tuple = ()
    linear_witnesses: tuple = ()
    commutator_subspace_dimension: int | None = None

    def as_json(self):
        return {
            "status": self.status,
            "variables": list(map(str, self.variables)),
            "generators": list(map(str, self.generators)),
            "input_rank": self.input_rank,
            "input_corank": self.input_corank,
            "input_space": "all monomials of total degree <= 2, including 1",
            "certificate": None if self.certificate is None else self.certificate.as_json(),
            "parameter": None if self.parameter is None else str(self.parameter),
            "parameterization": list(map(str, self.parameterization)),
            "linear_witnesses": [list(map(str, h)) for h in self.linear_witnesses],
            "commutator_subspace_dimension": self.commutator_subspace_dimension,
        }


def _add(*witnesses):
    return tuple(sp.expand(sum(values)) for values in zip(*witnesses))


def _scale(a, witness):
    return tuple(sp.expand(a*h) for h in witness)


def _monomials(variables):
    return tuple(variables[i]*variables[j]
                 for i in range(len(variables)) for j in range(i, len(variables))) + tuple(variables) + (sp.S.One,)


def _row_basis(relations, variables):
    """Rational row reduction with original-generator provenance."""
    if not relations:
        return []
    mons = _monomials(variables)
    if variables:
        rows = [[sp.Poly(r.polynomial, *variables, domain=sp.QQ).coeff_monomial(m) for m in mons]
                for r in relations]
    else:
        rows = [[sp.Rational(r.polynomial)] for r in relations]
    count, width = len(rows), len(mons)
    aug, _ = sp.Matrix(rows).row_join(sp.eye(count)).rref()
    out = []
    for i in range(count):
        if not any(aug[i, j] for j in range(width)):
            continue
        p = sp.expand(sum(aug[i, j]*m for j, m in enumerate(mons)))
        h = tuple(sp.expand(sum(aug[i, width+j]*relations[j].witness[k]
                               for j in range(count)))
                  for k in range(len(relations[0].witness)))
        out.append(Relation(p, h))
    return out


def _difference_after_substitution(poly, substitutions, witness_length):
    """Return new p and h for old p - new p = sum h_j * original f_j."""
    current, witness = sp.expand(poly), (sp.S.Zero,)*witness_length
    for variable, replacement, linear_witness in substitutions:
        new = sp.expand(current.subs(variable, replacement))
        difference = sp.expand(current-new)
        if difference:
            quotient, remainder = sp.div(difference, variable-replacement, variable)
            if sp.expand(remainder) != 0:
                raise ArithmeticError("affine substitution identity failed")
            witness = _add(witness, _scale(quotient, linear_witness))
        current = new
    return current, witness


def _witness_degree(witnesses, generators, variables):
    return max((sp.Poly(sp.expand(h*f), *variables).total_degree()
                for row in witnesses for h, f in zip(row, generators) if h*f != 0), default=0)


def solve_low_corank(generators: Sequence, variables: Sequence) -> LowCorankResult:
    xs = tuple(variables)
    if not xs or len(set(xs)) != len(xs) or not all(isinstance(x, sp.Symbol) for x in xs):
        raise ValueError("use a nonempty list of distinct variables")
    fs = tuple(sp.Poly(f, *xs, domain=sp.QQ).as_expr() for f in generators)
    if any(sp.Poly(f, *xs).total_degree() > 2 for f in fs):
        raise ValueError("the theorem requires generators of degree at most two")
    count = len(fs)
    zero = (sp.S.Zero,)*count
    rows = _row_basis([Relation(f, tuple(sp.S.One if i == j else sp.S.Zero for j in range(count)))
                       for i, f in enumerate(fs)], xs)
    rank = len(rows)
    corank = (len(xs)+1)*(len(xs)+2)//2-rank
    if corank > 3:
        raise ValueError(f"input corank {corank} is outside the proved r <= 3 scope")
    params, param_h = list(xs), [zero for _ in xs]
    free = list(xs)

    def empty(h, reason, wdim=None):
        cert = Certificate(xs, fs, _witness_degree([h], fs, xs), "EMPTY_CERTIFIED",
                           unit_witness=h, reason=reason)
        verify_certificate(cert)
        return LowCorankResult(xs, fs, rank, corank, "EMPTY_CERTIFIED", cert,
                               commutator_subspace_dimension=wdim)

    while True:
        rows = _row_basis(rows, free)
        linear = [r for r in rows if not free or sp.Poly(r.polynomial, *free).total_degree() <= 1]
        for r in linear:
            if not r.polynomial.free_symbols:
                return empty(_scale(1/r.polynomial, r.witness), "constant in the generated ideal")
        if not linear:
            break
        substitutions, eliminated = [], set()
        for r in linear:
            pivot = next(x for x in free if sp.expand(r.polynomial).coeff(x) != 0)
            coefficient = sp.expand(r.polynomial).coeff(pivot)
            normalized = sp.expand(r.polynomial/coefficient)
            substitutions.append((pivot, sp.expand(pivot-normalized), _scale(1/coefficient, r.witness)))
            eliminated.add(pivot)
        for i, p in enumerate(params):
            params[i], h = _difference_after_substitution(p, substitutions, count)
            param_h[i] = _add(param_h[i], h)
        next_rows = []
        for r in rows:
            p, difference_h = _difference_after_substitution(r.polynomial, substitutions, count)
            if p != 0:
                next_rows.append(Relation(p, _add(r.witness, _scale(-1, difference_h))))
        rows = next_rows
        free = [x for x in free if x not in eliminated]

    if len(free) > 2:
        raise ArithmeticError("corank bound failed to reduce the affine dimension")
    if len(free) == 1 and not rows:
        result = LowCorankResult(xs, fs, rank, corank, "LINE_CERTIFIED", parameter=free[0],
                                 parameterization=tuple(params), linear_witnesses=tuple(param_h))
        verify_line(result)
        return result

    bs = (sp.S.One,)+tuple(free)
    dimension = len(bs)
    provisional_matrices, provisional_witnesses = [], []
    if len(free) == 1:
        if len(rows) != 1:
            raise ArithmeticError("univariate row space should have one quadratic generator")
        s = free[0]
        q = rows[0]
        p = sp.Poly(q.polynomial, s)
        if p.degree() != 2 or p.LC() != 1:
            raise ArithmeticError("expected a monic quadratic after linear elimination")
        provisional_matrices = [sp.Matrix([[0, -p.nth(0)], [1, -p.nth(1)]])]
        provisional_witnesses = [[zero, q.witness]]
    elif len(free) == 2:
        s, t = free
        if len(rows) != 3:
            raise ArithmeticError("two-variable corank-three row space must span all quadratic leading terms")
        quadratics = (s*s, s*t, t*t)
        linear_parts, hs = [], []
        for j, r in enumerate(rows):
            p = sp.Poly(r.polynomial, s, t)
            if tuple(p.coeff_monomial(m) for m in quadratics) != tuple(int(i == j) for i in range(3)):
                raise ArithmeticError("quadratic pivot normalization failed")
            remainder = sp.Poly(sp.expand(quadratics[j]-r.polynomial), s, t)
            linear_parts.append(sp.Matrix([remainder.coeff_monomial(m) for m in bs]))
            hs.append(r.witness)
        e = sp.eye(3)
        provisional_matrices = [sp.Matrix.hstack(e[:, 1], linear_parts[0], linear_parts[1]),
                                sp.Matrix.hstack(e[:, 2], linear_parts[1], linear_parts[2])]
        provisional_witnesses = [[zero, hs[0], hs[1]], [zero, hs[1], hs[2]]]
    elif rows:
        raise ArithmeticError("unexpected nonzero relation after zero-dimensional affine elimination")

    # W is the smallest common invariant subspace containing all commutator
    # columns.  Alongside every vector, keep its identity in the original ideal.
    vectors, witnesses = [], []

    def add_relation(vector, witness):
        if vector == sp.zeros(dimension, 1):
            return
        if vectors and sp.Matrix.hstack(*vectors, vector).rank() == len(vectors):
            return
        vectors.append(vector)
        witnesses.append(witness)

    if len(free) == 2:
        s, t = free
        ms, mt = provisional_matrices
        hs, ht = provisional_witnesses
        commutator = ms*mt-mt*ms
        for j in range(dimension):
            h = _add(_scale(t, hs[j]), _scale(-s, ht[j]),
                     *[_scale(-mt[k, j], hs[k]) for k in range(dimension)],
                     *[_scale(ms[k, j], ht[k]) for k in range(dimension)])
            add_relation(commutator[:, j], h)
        cursor = 0
        while cursor < len(vectors):
            v, h = vectors[cursor], witnesses[cursor]
            for variable, matrix, border_h in zip(free, provisional_matrices, provisional_witnesses):
                next_h = _add(_scale(variable, h),
                              *[_scale(-v[k], border_h[k]) for k in range(dimension)])
                add_relation(matrix*v, next_h)
            cursor += 1

    e = sp.eye(dimension)
    if vectors and sp.Matrix.hstack(*vectors, e[:, 0]).rank() == len(vectors):
        coordinates = sp.Matrix.hstack(*vectors).gauss_jordan_solve(e[:, 0])[0]
        h = _add(*[_scale(c, witness) for c, witness in zip(coordinates, witnesses)])
        return empty(h, "unit belongs to the commutator-invariant relation space", len(vectors))

    basis_indices = []
    columns = list(vectors)
    for j in range(dimension):
        if not columns or sp.Matrix.hstack(*columns, e[:, j]).rank() > len(columns):
            basis_indices.append(j)
            columns.append(e[:, j])
    transform_inverse = sp.Matrix.hstack(*columns).inv()
    wdim, mu = len(vectors), len(basis_indices)
    quotient_basis = tuple(bs[j] for j in basis_indices)
    induced, induced_h = [], []
    for matrix, border_h in zip(provisional_matrices, provisional_witnesses):
        new_matrix, new_h = sp.zeros(mu), []
        for k, j in enumerate(basis_indices):
            coordinates = transform_inverse*matrix[:, j]
            new_matrix[:, k] = coordinates[wdim:, 0]
            h = _add(border_h[j], *[_scale(coordinates[l], witnesses[l]) for l in range(wdim)])
            new_h.append(h)
        induced.append(new_matrix)
        induced_h.append(new_h)

    original_matrices, borders = [], []
    for i, parameterization in enumerate(params):
        constant = parameterization.subs({x: 0 for x in free})
        coefficients = [sp.expand(parameterization).coeff(x) for x in free]
        matrix = constant*sp.eye(mu)
        for coefficient, induced_matrix in zip(coefficients, induced):
            matrix += coefficient*induced_matrix
        original_matrices.append(matrix)
        for j, b in enumerate(quotient_basis):
            h = _add(_scale(b, param_h[i]),
                     *[_scale(coefficients[k], induced_h[k][j]) for k in range(len(free))])
            borders.append((i, j, h))
    degree = _witness_degree([h for _, _, h in borders], fs, xs)
    cert = Certificate(xs, fs, degree, "FINITE_CERTIFIED", quotient_basis,
                       tuple(original_matrices), tuple(borders), reason="complete input-corank <= 3 reduction")
    verify_certificate(cert)
    if len(cert.basis) > corank:
        raise ArithmeticError("proved finite-length bound was violated")
    return LowCorankResult(xs, fs, rank, corank, "FINITE_CERTIFIED", cert,
                           commutator_subspace_dimension=wdim)


def verify_line(result: LowCorankResult) -> None:
    if result.status != "LINE_CERTIFIED" or result.parameter is None:
        raise ValueError("not a line certificate")
    xs, fs, parameter = result.variables, result.generators, result.parameter
    if result.input_corank != 3 or parameter not in xs:
        raise ValueError("line certificate has the wrong corank or parameter")
    if len(result.parameterization) != len(xs) or len(result.linear_witnesses) != len(xs):
        raise ValueError("line certificate must cover every original coordinate")
    if any(len(h) != len(fs) for h in result.linear_witnesses):
        raise ValueError("line certificate witness length")
    substitutions = dict(zip(xs, result.parameterization))
    if substitutions[parameter] != parameter:
        raise ValueError("line parameter must be an original coordinate")
    for x, p, witness in zip(xs, result.parameterization, result.linear_witnesses):
        if sp.Poly(p, parameter, domain=sp.QQ).degree() > 1:
            raise ValueError("nonlinear parameterization")
        if sp.expand(x-p-sum(h*f for h, f in zip(witness, fs))) != 0:
            raise ValueError("original-generator line identity failed")
    if any(sp.expand(f.subs(substitutions, simultaneous=True)) != 0 for f in fs):
        raise ValueError("original generator does not vanish on the entire line")


def _crt_pair(r, m, s, n):
    g = gcd(m, n)
    if (s-r) % g:
        return None
    q = n//g
    k = ((s-r)//g)*pow(m//g, -1, q) % q
    modulus = m*q
    return (r+m*k) % modulus, modulus


def integer_line_description(result: LowCorankResult, *, bounds=None, congruences=()):
    """Exact Z-points as base + k*step, with a closed k interval and predicates."""
    verify_line(result)
    parameter, xs = result.parameter, result.variables
    if bounds is not None and len(bounds) != len(xs):
        raise ValueError("one closed bound pair per original variable is required")
    r, modulus = 0, 1
    coefficients = []
    for p in result.parameterization:
        a, b = sp.expand(p).coeff(parameter), p.subs(parameter, 0)
        coefficients.append((a, b))
        denominator = lcm(int(sp.denom(a)), int(sp.denom(b)))
        aa, bb = int(a*denominator), int(b*denominator)
        g = gcd(aa, denominator)
        if bb % g:
            return {"status": "NO_INTEGER_POINTS", "reason": "inconsistent coordinate integrality"}
        reduced_modulus = denominator//g
        residue = (-bb//g)*pow(aa//g, -1, reduced_modulus) % reduced_modulus
        combined = _crt_pair(r, modulus, residue, reduced_modulus)
        if combined is None:
            return {"status": "NO_INTEGER_POINTS", "reason": "inconsistent integrality congruences"}
        r, modulus = combined
    base = tuple(int(a*r+b) for a, b in coefficients)
    step = tuple(int(a*modulus) for a, _ in coefficients)
    lower = upper = None
    if bounds is not None:
        for b, d, (low, high) in zip(base, step, bounds):
            if low > high:
                raise ValueError("closed box has a reversed bound")
            if d == 0:
                if not low <= b <= high:
                    return {"status": "NO_INTEGER_POINTS", "reason": "constant coordinate outside box"}
                continue
            left, right = (sp.Rational(low-b, d), sp.Rational(high-b, d))
            if d < 0:
                left, right = right, left
            low_k, high_k = int(sp.ceiling(left)), int(sp.floor(right))
            lower = low_k if lower is None else max(lower, low_k)
            upper = high_k if upper is None else min(upper, high_k)
        if lower is not None and upper is not None and lower > upper:
            return {"status": "NO_INTEGER_POINTS", "reason": "empty parameter interval"}
    k = sp.Symbol("k", integer=True)
    substitution = dict(zip(xs, [b+k*d for b, d in zip(base, step)]))
    conditions = []
    for polynomial, mod, residue in congruences:
        polynomial = sp.Poly(polynomial, *xs, domain=sp.ZZ).as_expr()
        if not isinstance(mod, int) or mod <= 0 or not isinstance(residue, int):
            raise ValueError("congruences require a positive integer modulus and integer residue")
        reduced = sp.Poly(sp.expand(polynomial.subs(substitution, simultaneous=True)), k, domain=sp.ZZ).as_expr()
        conditions.append((reduced, mod, residue % mod))
    return {"status": "INTEGER_LINE", "parameter_residue": r, "parameter_modulus": modulus,
            "base": base, "step": step, "k_bounds": (lower, upper), "congruences": conditions}


def recover_integer_points(result: LowCorankResult, *, bounds=None, congruences=()):
    if result.status != "LINE_CERTIFIED":
        return finite_integer_points(result.certificate, bounds=bounds, congruences=congruences)
    description = integer_line_description(result, bounds=bounds, congruences=congruences)
    if description["status"] == "NO_INTEGER_POINTS":
        return []
    low, high = description["k_bounds"]
    if low is None or high is None:
        raise ValueError("use integer_line_description for an unbounded line, or supply a finite box")
    k = sp.Symbol("k", integer=True)
    return sorted(tuple(b+value*d for b, d in zip(description["base"], description["step"]))
                  for value in range(low, high+1)
                  if all(int(p.subs(k, value)) % m == r for p, m, r in description["congruences"]))
