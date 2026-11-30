"""Focused exact checks of the complete corank <= 3 classifier.

Run with the published certified_quotient.py available on PYTHONPATH.
"""
from pathlib import Path
import json
import sympy as sp

from low_corank_veronese import solve_low_corank, recover_integer_points, integer_line_description


def main():
    x, y, z, w = sp.symbols("x y z w")
    cases = []

    def check(name, generators, variables, expected_status, expected_length=None, expected_points=None,
              bounds=None, congruences=()):
        result = solve_low_corank(generators, variables)
        assert result.status == expected_status, (name, result.status)
        if expected_length is not None:
            assert len(result.certificate.basis) == expected_length, name
        points = None
        if expected_points is not None:
            points = recover_integer_points(result, bounds=bounds, congruences=congruences)
            assert points == expected_points, (name, points, expected_points)
        cases.append({"name": name, "result": result.as_json(), "integer_points": points})
        return result

    triangle = [x*(x+y), x*(x+2*y-2), (x+y)*(x+2*y-2)]
    original = check("published_triangle_corank_three", triangle, (x,y), "FINITE_CERTIFIED", 3,
                     [(-2,2),(0,0),(0,1)])
    matrix = sp.Matrix([[1,2,0],[0,1,3],[0,0,1]])
    changed = check("equivalent_invertible_row_basis", list(matrix*sp.Matrix(triangle)), (x,y),
                    "FINITE_CERTIFIED", 3, [(-2,2),(0,0),(0,1)])
    assert changed.certificate.basis == original.certificate.basis
    assert changed.certificate.matrices == original.certificate.matrices
    check("nonreduced_length_three", [x*x,x*y,y*y], (x,y), "FINITE_CERTIFIED", 3, [(0,0)])
    shrunk = check("noncommuting_provisional_basis_shrinks_to_double_point",
                   [x*x-x,x*y,y*y-x], (x,y), "FINITE_CERTIFIED", 2, [(0,0)])
    assert shrunk.commutator_subspace_dimension == 1
    shrunk_one = check("noncommuting_provisional_basis_shrinks_to_one_point",
                       [x*x-x,x*y-1,y*y-1], (x,y), "FINITE_CERTIFIED", 1, [(1,1)])
    assert shrunk_one.commutator_subspace_dimension == 2
    empty = check("commutator_closure_certifies_unit_ideal", [x*x,x*y-1,y*y], (x,y),
                  "EMPTY_CERTIFIED", expected_points=[])
    assert empty.commutator_subspace_dimension == 3
    check("irrational_quadratic_points", [y,x*y,x*x-2], (x,y), "FINITE_CERTIFIED", 2, [])

    variables = (x,y,z)
    mons = [variables[i]*variables[j] for i in range(3) for j in range(i,3)]+list(variables)+[sp.S.One]
    points = [(1,2,3),(4,-1,5)]
    evaluation = sp.Matrix([[m.subs(dict(zip(variables, point))) for m in mons] for point in points])
    relations = [sp.expand(sum(c*m for c,m in zip(v,mons))) for v in evaluation.nullspace()]
    two = check("three_variables_corank_two", relations, variables, "FINITE_CERTIFIED", 2, points)
    assert two.input_corank == 2
    check("bounded_and_congruence_filtered_points", relations, variables, "FINITE_CERTIFIED", 2,
          [(1,2,3)], bounds=[(-10,10)]*3, congruences=[(x+z,3,1)])

    linear = [y-(3*x+1)/2,z-(x-2)/3]
    line_relations = [sp.expand(l*m) for l in linear for m in (1,x,y,z)]
    box = [(-20,20),(-30,30),(-10,10)]
    expected = [(a,(3*a+1)//2,(a-2)//3) for a in range(-20,21)
                if (3*a+1)%2 == 0 and (a-2)%3 == 0 and -30 <= (3*a+1)//2 <= 30 and -10 <= (a-2)//3 <= 10]
    line = check("rational_line_integrality_crt_and_box", line_relations, variables, "LINE_CERTIFIED",
                 expected_points=expected, bounds=box)
    description = integer_line_description(line, bounds=box, congruences=[(x*x+y,5,0)])
    filtered = recover_integer_points(line,bounds=box,congruences=[(x*x+y,5,0)])
    assert filtered == [p for p in expected if (p[0]*p[0]+p[1])%5 == 0]
    cases[-1]["integer_line_description"] = description
    cases[-1]["polynomial_congruence_filtered_points"] = filtered

    no_integer = [y-x/2,z-(x-1)/2]
    no_integer_relations = [sp.expand(l*m) for l in no_integer for m in (1,x,y,z)]
    no_lattice = check("line_with_inconsistent_integer_congruences",no_integer_relations,variables,
                       "LINE_CERTIFIED",expected_points=[],bounds=box)
    assert integer_line_description(no_lattice)["status"] == "NO_INTEGER_POINTS"

    variables4=(x,y,z,w)
    point4=(1,-2,3,4)
    point_relations=[sp.expand((v-a)*m) for v,a in zip(variables4,point4) for m in (1,)+variables4]
    one=check("four_variables_corank_one",point_relations,variables4,"FINITE_CERTIFIED",1,[point4])
    assert one.input_corank == 1
    check("corank_zero", [1,x,y,x*x,x*y,y*y], (x,y), "EMPTY_CERTIFIED", expected_points=[])
    whole_line=check("univariate_no_equations", [], (x,), "LINE_CERTIFIED", expected_points=[(-1,),(0,),(1,)], bounds=[(-1,1)])
    assert whole_line.input_corank == 3

    try:
        solve_low_corank([x*y,x*(x-1)],(x,y))
    except ValueError as error:
        outside_scope = str(error)
        assert "corank 4" in outside_scope
    else:
        raise AssertionError("corank-four union of line and isolated point was accepted")

    report = {"all_assertions_passed":True,"case_count":len(cases),"cases":cases,
              "outside_scope_boundary":outside_scope,"sympy_version":sp.__version__,
              "method":"exact affine reduction and invariant commutator quotient; no Groebner or Macaulay degree loop",
              "theorem_scope":"r=codimension of input row span in all polynomials of total degree <=2; r<=3"}
    path=Path(__file__).with_name("low_corank_verification.json")
    path.write_text(json.dumps(report,indent=2,ensure_ascii=False,default=str)+"\n")
    print(json.dumps({"all_assertions_passed":True,"case_count":len(cases),"output":str(path)}))


if __name__ == "__main__":
    main()
