#!/usr/bin/env python3
"""New exact symbolic probe for the original positive outer-window transfer."""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path

import sympy as s


def probe():
    x = s.symbols("x", positive=True)

    def psi_transition(t):
        return 1-3*(t-1)**2+2*(t-1)**3

    # Generate from the original window and source definitions.
    chi_left = s.expand(1-psi_transition(x))
    chi_right = s.expand(psi_transition(x/2))
    omega_left = 4*x/s.Integer(4)-1
    omega_right = 2-2*x/s.Integer(4)
    q1 = s.expand(chi_left*(omega_left/x)**2)
    q2 = s.expand(chi_right*(omega_right/x)**2)
    continuous = s.simplify(
        s.integrate(q1, (x, 1, 2))+s.integrate(q2, (x, 2, 4)))
    discrete = s.simplify(
        q1.subs(x, 1)+q1.subs(x, 2)+q2.subs(x, 3)+q2.subs(x, 4))
    jump = s.simplify(s.diff(q2, x).subs(x, 2)-s.diff(q1, x).subs(x, 2))
    expected_continuous = 10*s.log(2)-s.Rational(27, 4)
    assert s.simplify(continuous-expected_continuous) == 0
    assert discrete == s.Rational(19, 72)
    assert jump == -s.Rational(3, 4)
    endpoint_values = [
        q1.subs(x, 1), s.diff(q1, x).subs(x, 1),
        q2.subs(x, 4), s.diff(q2, x).subs(x, 4)]
    assert all(s.simplify(v) == 0 for v in endpoint_values)

    smooth = s.Integer(0)
    for left, right, q in [(1, 2, q1), (2, 3, q2), (3, 4, q2)]:
        b2 = (x-left)**2-(x-left)+s.Rational(1, 6)
        smooth -= s.integrate(b2*s.diff(q, x, 2)/2, (x, left, right))
    atom = -s.Rational(1, 12)*jump
    assert atom == s.Rational(1, 16)
    assert s.simplify(smooth+atom-(discrete-continuous)) == 0
    return {
        "status": "PASS_EXACT_SYMBOLIC",
        "predeclared_input": "X=2; g(x)=Omega_x(4); original positive chi",
        "expanded_q_left": str(q1),
        "expanded_q_right": str(q2),
        "continuous_energy": str(expected_continuous),
        "integer_energy": str(discrete),
        "q_prime_jump_at_2": str(jump),
        "bernoulli_atom_contribution": str(atom),
        "smooth_bernoulli_contribution": str(s.expand_log(s.simplify(smooth))),
        "integer_minus_continuous": str(discrete-expected_continuous),
        "two_endpoint_first_jets": "ZERO",
        "bernoulli_identity": "EXACT",
        "costs": {
            "new_ordinary_prime_sources": 0,
            "old_main_executions": 0,
            "physical_sources": 1,
            "affine_kernel_pieces": 2,
            "integer_sample_positions": 4,
            "bernoulli_smooth_segments": 3,
        },
        "scope": "Single actual original-kernel source; not an actual prime G sign or energy measurement.",
    }


def fractional_bilinear_probe():
    x = s.symbols("x", positive=True)
    half = s.Rational(1, 2)
    knots = [s.Integer(1), s.Rational(5, 4), s.Rational(3, 2),
             s.Integer(2), s.Rational(5, 2), s.Integer(3), s.Integer(4)]

    def chi_piece(point):
        t = x/2
        if point < 2:
            return -16*t**3+36*t**2-24*t+5
        return 2*t**3-9*t**2+12*t-4

    def omega_piece(source, point):
        n = s.Integer(source)
        if n/4 < point < n/2:
            return 4*x/n-1
        if n/2 <= point < n:
            return 2-2*x/n
        return s.Integer(0)

    def omega_value(source, point):
        n, point = s.Integer(source), s.Integer(point)
        if point < n <= 2*point:
            return 2-2*point/n
        if 2*point < n < 4*point:
            return 4*point/n-1
        return s.Integer(0)

    pieces = [s.expand(chi_piece((a+b)/2)
                      *omega_piece(3, (a+b)/2)
                      *omega_piece(5, (a+b)/2)/x**2)
              for a, b in zip(knots, knots[1:])]
    discrete = sum((chi_piece(s.Integer(n)).subs(x, n)
                    *omega_value(3, n)*omega_value(5, n)/s.Integer(n)**2
                    for n in range(1, 5)), s.Integer(0))
    assert discrete == s.Rational(1, 10)
    continuous, smooth = s.Integer(0), s.Integer(0)
    for left, right, q in zip(knots, knots[1:], pieces):
        continuous += s.integrate(q, (x, left, right))
        frac = x-s.floor(left)
        b2half = (frac**2-frac+s.Rational(1, 6))/2
        smooth -= s.integrate(b2half*s.diff(q, x, 2), (x, left, right))
    expected_jumps = {
        s.Rational(5, 4): s.Rational(4, 75),
        s.Rational(3, 2): -s.Rational(4, 45),
        s.Rational(5, 2): -s.Rational(27, 500),
        s.Integer(3): s.Rational(4, 135),
    }
    expected_atoms = [s.Rational(1, 1800), -s.Rational(1, 270),
                      -s.Rational(9, 4000), -s.Rational(1, 405)]
    atoms = []
    for j, point in enumerate(knots[1:-1], 1):
        jump = s.simplify(
            s.diff(pieces[j], x).subs(x, point)
            -s.diff(pieces[j-1], x).subs(x, point))
        assert jump == expected_jumps.get(point, 0)
        if jump:
            frac = point-s.floor(point)
            b2half = (frac**2-frac+s.Rational(1, 6))/2
            atoms.append({
                "location": str(point), "jump": str(jump),
                "bernoulli_half": str(b2half),
                "error_contribution": str(-b2half*jump),
            })
    assert [s.sympify(a["error_contribution"]) for a in atoms] == expected_atoms
    atom_sum = sum(expected_atoms)
    assert s.simplify(smooth+atom_sum-discrete+continuous) == 0
    return {
        "status": "PASS_EXACT_SYMBOLIC",
        "input": "X=2; Omega_x(3)*Omega_x(5); original positive chi",
        "integer_pairing": str(discrete),
        "continuous_pairing": str(s.expand_log(s.simplify(continuous))),
        "integer_minus_continuous": str(s.expand_log(s.simplify(discrete-continuous))),
        "atoms": atoms, "bernoulli_identity": "EXACT",
        "endpoint_first_jets": "ZERO",
        "costs": {"physical_sources": 2, "physical_pieces": len(pieces),
                  "nonzero_physical_pieces": sum(q != 0 for q in pieces),
                  "integer_sample_positions": 4,
                  "new_ordinary_prime_sources": 0, "old_main_executions": 0},
        "scope": "Fractional breakpoints and mixed original-source pairing, not actual prime G data.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("positive_window_transfer_certificate.json"))
    args = parser.parse_args()
    result = probe()
    result["fractional_bilinear_probe"] = fractional_bilinear_probe()
    result["schema"] = "EM_R20_POSITIVE_WINDOW_TRANSFER_PROBE_V1"
    result["script_sha256"] = sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({
        "status": result["status"],
        "continuous_energy": result["continuous_energy"],
        "integer_energy": result["integer_energy"],
        "bernoulli_atom": result["bernoulli_atom_contribution"],
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
