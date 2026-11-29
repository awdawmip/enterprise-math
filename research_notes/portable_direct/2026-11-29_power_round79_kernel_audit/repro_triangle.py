#!/usr/bin/env python3
"""Minimal exact audit of the Round 79-pinned Round 75 2-variable kernel routine.
No POWER repository is modified. Only source AST function/class nodes are loaded;
no package imports, factoring runs, or LLL experiments are performed.
"""
from __future__ import annotations
import ast
import argparse
import hashlib
import json
import math
from dataclasses import asdict, dataclass
from fractions import Fraction
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
EXPECTED_PIN = "d7f56a620a22e80c87abba8eacc90ec524e5d6fd"
EXPECTED_BLOBS = {
    "src/power/weapons/bivariate_coppersmith_implicit.py": "5f049a02d14a009e780eb0a221d29b1ef9f70f2f",
    "src/power/weapons/joint_arsenal_unification.py": "341df5ca8a9e23ec36fed51d05d0251645a30a44",
    "src/power/weapons/bareiss_frustum_10d_veronese_kantorovich_zeta8_and_r856.py": "a70711e7da7ebb15a8f8dfb9f81fb181d02dfd6e",
}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--power-root", type=Path,
                    help="Read the three source files from this POWER checkout; their Git blobs must match the pinned snapshot.")
args = parser.parse_args()
if args.power_root is None:
    bundle = json.loads((HERE / "source_bundle.json").read_text())
    assert bundle["pin"] == EXPECTED_PIN, "Wrong source bundle pin"
else:
    bundle = {"pin": EXPECTED_PIN, "sources": {}}

verified_blobs = {}
for path, expected in EXPECTED_BLOBS.items():
    if args.power_root is None:
        source_bytes = bundle["sources"][path]["content"].encode("utf-8")
    else:
        source_bytes = (args.power_root / path).read_bytes()
    actual_blob = hashlib.sha1(
        b"blob " + str(len(source_bytes)).encode("ascii") + b"\0" + source_bytes
    ).hexdigest()
    assert actual_blob == expected, f"Source Git blob mismatch for {path}: {actual_blob} != {expected}"
    verified_blobs[path] = actual_blob
    bundle["sources"][path] = {"blob_sha": actual_blob, "content": source_bytes.decode("utf-8")}
namespace = {
    "__name__": "__main__", "Fraction": Fraction, "dataclass": dataclass,
    "math": math, "isqrt": math.isqrt, "MERSENNE_61": (1 << 61) - 1,
}

selections = {
    "src/power/weapons/bivariate_coppersmith_implicit.py":
        ["_biv_trim", "_biv_subst_x", "_bareiss_det_int"],
    "src/power/weapons/joint_arsenal_unification.py":
        ["_scalar_bezout_det_int", "_scalar_bezout_det_mod_p",
         "_forward_diff_interpolate_int_poly", "bezout_forward_diff_resultant_y"],
    "src/power/weapons/bareiss_frustum_10d_veronese_kantorovich_zeta8_and_r856.py":
        ["VeroneseHigherKernelResult", "_exact_rational_rref_and_nullspace",
         "_poly_gcd_fraction", "_rational_roots_deg_le_2",
         "intersect_2v_veronese_certified_kernel"],
}
loaded_nodes = []
for path, wanted in selections.items():
    src = bundle["sources"][path]["content"]
    tree = ast.parse(src, filename=path)
    nodes = [node for node in tree.body
             if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in wanted]
    assert {node.name for node in nodes} == set(wanted)
    mod = ast.Module(
        body=[ast.ImportFrom(module="__future__", names=[ast.alias(name="annotations")], level=0)] + nodes,
        type_ignores=[],
    )
    ast.fix_missing_locations(mod)
    exec(compile(mod, path, "exec"), namespace)
    loaded_nodes.extend({"source": path, "name": node.name,
                         "line": node.lineno, "end_line": node.end_lineno}
                        for node in nodes)

x, y = sp.symbols("x y")
lines = [x, x + y, x + 2*y - 2]
conics = [sp.expand(lines[0]*lines[1]), sp.expand(lines[0]*lines[2]),
          sp.expand(lines[1]*lines[2])]
mons = [1, x, y, x*x, x*y, y*y]
rows = [[int(sp.Poly(q, x, y).coeff_monomial(m)) for m in mons] for q in conics]
matrix = sp.Matrix(rows)
common_gcd = sp.gcd(sp.gcd(conics[0], conics[1]), conics[2])
roots = sorted((int(a), int(b)) for a, b in sp.solve_poly_system(conics, x, y))
expected = [(-2, 2), (0, 0), (0, 1)]
assert roots == expected
assert matrix.rank() == 3 and common_gcd == 1

pair_data = []
mons_exp = [(0,0), (1,0), (0,1), (2,0), (1,1), (0,2)]
for i in range(3):
    for j in range(i + 1, 3):
        exact_res = sp.resultant(conics[i], conics[j], x)
        dict_i = {(ey, ex): c for (ex, ey), c in zip(mons_exp, rows[i]) if c}
        dict_j = {(ey, ex): c for (ex, ey), c in zip(mons_exp, rows[j]) if c}
        actual_helper_res = namespace["bezout_forward_diff_resultant_y"](dict_i, dict_j)
        assert exact_res == 0 and not any(actual_helper_res)
        pair_data.append({
            "pair": [i + 1, j + 1],
            "gcd": str(sp.factor(sp.gcd(conics[i], conics[j]))),
            "sympy_resultant_eliminate_x": str(exact_res),
            "original_helper_result": actual_helper_res,
        })

actual = namespace["intersect_2v_veronese_certified_kernel"](rows, 3, 3)
actual_dict = asdict(actual)
assert actual.kernel_dim == 3
assert actual.positive_dim_degeneracy is True
assert actual.roots == ()
assert actual.solver_branch == "DKER3_REDUCIBLE_COMMON_LINE_DEGENERACY"

# A unimodular row change leaves the common zero set and linear kernel unchanged,
# but produces a pair with nonzero exact resultant.
row_change = sp.Matrix([[1,0,0], [0,1,1], [0,0,1]])
changed = list(row_change * sp.Matrix(conics))
basis_change_res = sp.factor(sp.resultant(changed[0], changed[1], x))
assert row_change.det() == 1 and basis_change_res != 0
assert sp.groebner(changed, x, y) == sp.groebner(conics, x, y)

result = {
    "power_pin": bundle["pin"],
    "sympy_version": sp.__version__,
    "source_blob_shas": {p: v["blob_sha"] for p,v in bundle["sources"].items()},
    "source_git_blobs_verified": verified_blobs,
    "loaded_original_nodes": loaded_nodes,
    "conics": [str(q) for q in conics],
    "coefficient_rows_order_1_x_y_x2_xy_y2": rows,
    "rank_Q": int(matrix.rank()),
    "kernel_dim_Q": 6 - int(matrix.rank()),
    "quadratic_minor_det": int(matrix[:,3:6].det()),
    "global_polynomial_gcd": str(common_gcd),
    "groebner_basis": [str(p.as_expr()) for p in sp.groebner(conics, x, y).polys],
    "exact_all_roots": [list(p) for p in roots],
    "pairwise_resultants": pair_data,
    "original_function_actual_return": actual_dict,
    "unimodular_row_change": [list(map(int,row_change.row(i))) for i in range(3)],
    "changed_pair_nonzero_resultant": str(basis_change_res),
    "conclusion": "False positive-dimensional classification: joint zero set has exactly three integer points.",
    "scope": "One exact conic-net counterexample, actual function path reproduced; not an exhaustive solver audit.",
}
(HERE / "triangle_result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({
    "pin": result["power_pin"],
    "rank_Q": result["rank_Q"], "kernel_dim_Q": result["kernel_dim_Q"],
    "common_gcd": result["global_polynomial_gcd"], "roots": result["exact_all_roots"],
    "actual_return": actual_dict,
    "changed_pair_resultant": str(basis_change_res),
    "result_file": str(HERE / "triangle_result.json"),
}, indent=2))

