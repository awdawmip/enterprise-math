#!/usr/bin/env python3
"""Check the symbolic finite-quotient and degree-obstruction certificates.

Uses the symbolic parameter a != 0. The integer counterexample family is a=t^3
for nonzero integer t. All polynomial and matrix checks are exact over Q(a).
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sympy as sp

x, y, z = sp.symbols("x y z")
a = sp.symbols("a", nonzero=True)
F, G, H = x*x-a*x, x*z-y*y, y*z-a
generators = [F, G, H]
A, B, C, K = x-a, y*y-a*z, z*z-y, z**3-a


def zero(expr):
    return sp.cancel(expr) == 0


def check_representation(target, coefficients, generators):
    assert zero(sum(c*f for c, f in zip(coefficients, generators))-target)
    return {
        "target": str(target), "coefficients": list(map(str, coefficients)),
        "max_total_degree_of_summands": max(
            (sp.Poly(sp.expand(c*f), x, y, z).total_degree()
             for c, f in zip(coefficients, generators) if c != 0), default=0),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("family_certificate_result.json"))
    args = parser.parse_args()
    rep_A = [z**3/a**2, -A*z*z/a**2, -A*(y*z+a)/a**2]
    rep_B = [z*c for c in rep_A]
    rep_B[1] -= 1
    rep_C = [-z*z*c/a for c in rep_A]
    rep_C[1] += z/a
    rep_C[2] += y/a
    rep_K = [z*c for c in rep_C]
    rep_K[2] += 1
    representations = [check_representation(t, r, generators)
                       for t, r in ((A, rep_A), (B, rep_B), (C, rep_C), (K, rep_K))]
    # I=(A,C,K), both inclusions by explicit polynomial combinations.
    reverse_representations = [check_representation(t, r, [A, C, K])
                               for t, r in ((F, [x, 0, 0]),
                                            (G, [z, y+z*z, -z]),
                                            (H, [0, -z, 1]))]

    # Coordinate multiplication acts on COLUMN coefficient vectors in B=(1,y,z).
    basis = [sp.Integer(1), y, z]
    Mx = a*sp.eye(3)
    My = sp.Matrix([[0, 0, a], [1, 0, 0], [0, a, 0]])
    Mz = sp.Matrix([[0, a, 0], [0, 0, 1], [1, 0, 0]])
    mats = [Mx, My, Mz]
    assert Mz**2 == My and Mz**3 == a*sp.eye(3)
    assert all(U*V == V*U for U in mats for V in mats)
    assert Mx**2-a*Mx == sp.zeros(3)
    assert Mx*Mz-My**2 == sp.zeros(3)
    assert My*Mz-a*sp.eye(3) == sp.zeros(3)
    e = sp.Matrix([1, 0, 0])
    assert sp.Matrix.hstack(e, My*e, Mz*e) == sp.eye(3)
    rep_zero = [sp.Integer(0)]*3
    rep_H = [sp.Integer(0), sp.Integer(0), sp.Integer(1)]
    boundary_reps = [[rep_A, [y*c for c in rep_A], [z*c for c in rep_A]],
                     [rep_zero, rep_B, rep_H],
                     [rep_zero, rep_H, rep_C]]
    boundaries = []
    for coord, matrix, reps in zip([x, y, z], mats, boundary_reps):
        for j, (basis_monomial, rep) in enumerate(zip(basis, reps)):
            target = coord*basis_monomial-sum(matrix[k, j]*basis[k] for k in range(3))
            boundaries.append(check_representation(target, rep, generators))

    # This dual functional separates C from the degree-6 Macaulay row span.
    # For degree <= 6, ell(p)=[z^2]p+a[yz^3]p+a^2[xz^5]p+a^2[y^2z^4]p.
    support = {(0, 0, 2): 1, (0, 1, 3): a,
               (1, 0, 5): a*a, (0, 2, 4): a*a}
    def ell(poly):
        pp = sp.Poly(poly, x, y, z)
        return sp.expand(sum(weight*pp.coeff_monomial(mon) for mon, weight in support.items()))
    shifts = [x**i*y**j*z**(degree-i-j)
              for degree in range(5) for i in range(degree+1) for j in range(degree-i+1)]
    assert len(shifts) == 35
    assert all(ell(mon*f) == 0 for f in generators for mon in shifts)
    assert ell(C) == 1
    assert sp.gcd(sp.Poly(z**3-a, z), sp.Poly(3*z*z, z)).as_expr() == 1
    payload = {
        "coefficient_field": "Q(a), a != 0; integer family a=t^3, t in Z\\{0}",
        "variables": ["x", "y", "z"], "input_generators": list(map(str, generators)),
        "equivalent_ideal_generators": list(map(str, [A, C, K])),
        "ideal_inclusion_certificates": representations,
        "reverse_ideal_inclusion_certificates": reverse_representations,
        "quotient_basis": list(map(str, basis)),
        "quotient_isomorphism": "Q(a)[x,y,z]/I == Q(a)[z]/(z^3-a), x=a, y=z^2",
        "multiplication_matrix_convention": "column j gives coefficients of coordinate*basis[j]",
        "multiplication_matrices": {str(v): [[str(entry) for entry in row] for row in M.tolist()]
                                    for v, M in zip([x, y, z], mats)},
        "boundary_original_ideal_certificates": boundaries,
        "degree6_obstruction": {
            "functional_support": [{"monomial_exponents": list(mon), "coefficient": str(w)}
                                   for mon, w in support.items()],
            "shifted_original_rows_annihilated": len(shifts)*len(generators),
            "functional_on_z2_minus_y": 1,
            "consequence": "z^2-y is outside the original-generator Macaulay row span at D<=6",
        },
        "integer_solution_when_a_is_t3": ["t^3", "t^2", "t"],
        "checks_passed": True,
    }
    args.output.write_text(json.dumps(payload, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"result_file": str(args.output), "symbolic_checks_passed": True,
                      "boundary_certificates": len(boundaries), "dual_rows_verified": 105}))


if __name__ == "__main__":
    main()
