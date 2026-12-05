#!/usr/bin/env python3
"""Exact fixed original-kernel moments and joint projection identities."""
import argparse
import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


def build_certificate():
    v, s = sp.symbols("v s", positive=True)
    b = sp.log(2)
    expected = [2*b, 5*b**2-2*b, sp.Rational(26, 3)*b**3-10*b**2+4*b]
    observed = []
    for j in range(3):
        direct = sp.integrate((2-2/v)*sp.log(v)**j, (v, 1, 2))
        direct += sp.integrate((4/v-1)*sp.log(v)**j, (v, 2, 4))
        direct = sp.expand_log(sp.expand(direct), force=True)
        assert sp.simplify(direct-expected[j]) == 0
        observed.append(sp.sstr(direct))
    direct_mellin = (3*2**(s+1)-4**(s+1)-2)/(s+1)
    direct_mellin += (4*4**s-6*2**s+2)/s
    factored = 2*(2**s-1)*(2**(s+1)-1)/(s*(s+1))
    assert sp.simplify(direct_mellin-factored) == 0
    series = sp.series(factored, s, 0, 3).removeO().expand()
    for j in range(3):
        assert sp.simplify(series.coeff(s, j)*sp.factorial(j)-expected[j]) == 0
    u, vpf, w = sp.symbols("u vpf w", real=True)
    ea = w-2*vpf+u
    pa = vpf-u
    defect = sp.cancel(ea-pa**2/u)
    assert sp.cancel(defect-(w-vpf**2/u)) == 0
    assert sp.cancel(vpf**2/u+defect-w) == 0
    h = sp.symbols("h", real=True)
    m1 = expected[0]*h+expected[1]
    c = sp.symbols("c", real=True)
    p1 = sp.expand(c*expected[0]-sp.Rational(2, 3)*m1)
    assert sp.simplify(p1.coeff(h)+sp.Rational(4, 3)*b) == 0
    return {
        "status": "PASS",
        "input": "original omega(v)=2-2/v on[1,2],4/v-1 on[2,4]",
        "moments": observed,
        "moment_generator": sp.sstr(factored),
        "moment_generator_series": sp.sstr(series),
        "first_shape_coefficient": sp.sstr(p1),
        "orthogonal_defect": sp.sstr(defect),
        "checks": {"direct_piece_moments": 3,"generator_coefficients": 3,
                   "generator_identity": True,"first_coefficient_slope": True,
                   "projection_identities": 2},
        "costs": {"symbolic_definite_integrals": 6,"new_prime_sieves": 0,
                  "new_original_G_queries": 0,"new_zero_queries": 0,
                  "old_main_programs_executed": 0,"certified_prime_logarithms": 0},
        "runtime": {"python": platform.python_version(), "sympy": sp.__version__},
        "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "Finite symbolic checks; infinite-parameter statements are proved separately."
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = build_certificate()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True)+"\n")
    print(json.dumps({"status": result["status"], "output": str(args.output)}, sort_keys=True))


if __name__ == "__main__":
    main()
