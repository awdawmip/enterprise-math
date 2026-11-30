#!/usr/bin/env python3
"""Focused exact regression and symbolic identities for the POWER task return."""
from __future__ import annotations
import argparse
import json
from dataclasses import replace
from pathlib import Path
import sympy as sp
from certified_quotient import adaptive_quotient, integer_points, verify_certificate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("quotient_verification.json"))
    args = parser.parse_args()
    x, y, z, a = sp.symbols("x y z a")
    F, G, H = x*x-a*x, x*z-y*y, y*z-a
    A, B, C, K = x-a, y*y-a*z, z*z-y, z**3-a
    identities = {
        "a2A": a*a*A-(z**3*F-A*z*z*G-A*(y*z+a)*H),
        "B": B-(z*A-G),
        "aC": a*C-(z*G+y*H-z*z*A),
        "K": K-(z*C+H),
        "F_reverse": F-x*A,
        "G_reverse": G-(z*A+(y+z*z)*C-z*K),
        "H_reverse": H-(K-z*C),
        "unit_ideal": 1-(z**6*x*x-(x*z**3+1)*z*z*G-(x*z**3+1)*(y*z+1)*(y*z-1)),
    }
    assert all(sp.expand(v) == 0 for v in identities.values())
    cases = []
    for t in (1, 2, -2, 17):
        fs = [x*x-t**3*x, x*z-y*y, y*z-t**3]
        cert, history = adaptive_quotient(fs, (x,y,z), start_degree=5, max_degree=7)
        assert [h["status"] for h in history] == ["INCOMPLETE_AT_DEGREE", "INCOMPLETE_AT_DEGREE", "FINITE_CERTIFIED"]
        assert cert.basis == (1,y,z)
        expected = [(t**3,t*t,t)]
        roots = integer_points(cert)
        assert roots == expected
        assert integer_points(cert, bounds=[(-abs(t**3)-1,abs(t**3)+1),(-t*t-1,t*t+1),(-abs(t)-1,abs(t)+1)],
                              congruences=[(z,7,t % 7)]) == expected
        assert integer_points(cert, congruences=[(z,7,(t+1) % 7)]) == []
        assert integer_points(cert, bounds=[(t**3+1,t**3+2),(-1000,1000),(-1000,1000)]) == []
        cases.append({"name":f"family_t{t}", "history":history, "integer_points":roots,
                      "certificate":cert.as_json()})
        if t == 1:
            original = cert
            matrix = sp.Matrix([[1,2,0],[0,1,3],[0,0,1]])
            transformed = list(matrix*sp.Matrix(fs))
            other, other_history = adaptive_quotient(transformed,(x,y,z),start_degree=5,max_degree=7)
            assert other.basis == cert.basis and other.matrices == cert.matrices
            assert integer_points(other) == roots
            cases.append({"name":"invertible_row_basis", "row_matrix":matrix.tolist(),
                          "history":other_history,"integer_points":roots,"certificate":other.as_json()})
    empty, history = adaptive_quotient([x*x,x*z-y*y,y*z-1], (x,y,z), start_degree=5,max_degree=8)
    assert [h["status"] for h in history] == ["INCOMPLETE_AT_DEGREE"]*3+["EMPTY_CERTIFIED"]
    assert integer_points(empty) == []
    cases.append({"name":"empty_unit_ideal","history":history,"certificate":empty.as_json()})
    triangle, history = adaptive_quotient([x*(x+y),x*(x+2*y-2),(x+y)*(x+2*y-2)],
                                         (x,y),start_degree=6,max_degree=6)
    assert integer_points(triangle) == [(-2,2),(0,0),(0,1)]
    cases.append({"name":"previous_triangle_regression","history":history,
                  "integer_points":integer_points(triangle),"certificate":triangle.as_json()})
    doubled, history = adaptive_quotient([x*x,y-x],(x,y),start_degree=4,max_degree=4)
    assert len(doubled.basis) == 2 and integer_points(doubled) == [(0,0)]
    cases.append({"name":"nonreduced_double_point","history":history,
                  "integer_points":integer_points(doubled),"certificate":doubled.as_json()})
    curve, history = adaptive_quotient([x*y],(x,y),start_degree=4,max_degree=5)
    assert curve.status == "INCOMPLETE_AT_DEGREE"
    assert curve.as_json()["positive_dimensional_component"] is None
    cases.append({"name":"dimension_undecided_without_certificate","history":history})
    wrong = [m.copy() for m in original.matrices]
    wrong[0][0,0] += 1
    try:
        verify_certificate(replace(original, matrices=tuple(wrong)))
    except ValueError as error:
        rejected = str(error)
    else:
        raise AssertionError("incorrect multiplication certificate was accepted")
    result = {"sympy_version":sp.__version__,"symbolic_identity_count":len(identities),
              "symbolic_identities_zero":True,"cases":cases,"bad_border_rejected":rejected,
              "all_assertions_passed":True,
              "scope":"Exact certificate soundness and the declared examples; no claim of a uniform degree bound or general finite termination of the candidate selector."}
    args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False,default=str)+"\n")
    print(json.dumps({"cases":len(cases),"symbolic_identities":len(identities),
                      "all_assertions_passed":True,"output":str(args.output)}))


if __name__ == "__main__":
    main()
