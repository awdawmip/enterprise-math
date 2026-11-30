#!/usr/bin/env python3
"""Exact, source-byte-bound audit of POWER's Round82 Macaulay degree cutoff.
Usage: python repro_macaulay_degree.py --power-root /path/to/POWER-checkout
Without --power-root, uses the temporary source_bundle.json beside this file.
Only selected original AST definitions are loaded; no POWER package/LLL/factoring
pipeline is executed. SymPy is used independently for exact Groebner bases.
"""
from __future__ import annotations
import argparse, json, time
from dataclasses import asdict
from pathlib import Path
import sympy as sp
from original_power_solver import PIN, SOURCES, load_original_power
HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--power-root", type=Path)
parser.add_argument("--output", type=Path, default=HERE/"macaulay_degree_result.json")
args = parser.parse_args()
power = load_original_power(power_root=args.power_root)
x,y,z = sp.symbols("x y z")
def rows_for(polys,nvars,d):
    mons = power.graded_multivariate_monomials(nvars,d)
    return [[int(sp.Poly(p,*(x,y,z)[:nvars]).coeff_monomial(m)) for m in mons] for p in polys]
cases = [
    ("quadratic_three_points", [x*x-x, x*z-y*y, y*z-1], 3, 2, [None,6,7], [(1,1,1)]),
    ("quadratic_empty", [x*x, x*z-y*y, y*z-1], 3, 2, [None,7,8], []),
    ("old_triangle", [x*(x+y),x*(x+2*y-2),(x+y)*(x+2*y-2)], 2, 2, [None], [(-2,2),(0,0),(0,1)]),
]
for t in (2,-2):
    cases.append((f"scaled_quadratic_t{t}",[x*x-t**3*x,x*z-y*y,y*z-t**3],
                  3,2,[None,6,7],[(t**3,t*t,t)]))
out = []
for name,polys,nvars,d,degrees,expected_integer_roots in cases:
    vs = (x,y,z)[:nvars]; gb = sp.groebner(polys,*vs)
    row = {"name":name,"polynomials":list(map(str,polys)),
           "groebner_basis":[str(p.as_expr()) for p in gb.polys],
           "unit_ideal":gb.polys[0].as_expr()==1,
           "expected_integer_roots":[list(p) for p in expected_integer_roots],"runs":[]}
    rr = rows_for(polys,nvars,d)
    for md in degrees:
        kw = {} if md is None else {"macaulay_degree":md}
        ts = time.monotonic()
        result = power.solve_saturated_multivariate_veronese_scheme(
            rr,num_vars=nvars,max_degree=d,coord_bounds=(16,)*nvars,**kw)
        actual = asdict(result)
        if name=="old_triangle" or md==8 or (md==7 and name!="quadratic_empty"):
            assert result.stickelberger_closed
            assert result.integer_roots == tuple(expected_integer_roots)
            assert not result.has_positive_dim_component
        else:
            assert not result.stickelberger_closed
            assert result.integer_roots == ()
            assert result.has_positive_dim_component
        row["runs"].append({"requested_macaulay_degree":md,"result":actual})
        print(json.dumps({"case":name,"requested_degree":md,"used_degree":result.macaulay_degree_used,
              "closed":result.stickelberger_closed,"positive_dim":result.has_positive_dim_component,
              "roots":result.integer_roots,"elapsed_seconds":round(time.monotonic()-ts,6)}),flush=True)
    out.append(row)
payload = {"power_pin":PIN,"sympy_version":sp.__version__,"verified_source_blob_shas":SOURCES,
           "verified_source_bytes":power.VERIFIED_SOURCES,
           "loaded_original_nodes":power.LOADED_NODES,"cases":out,
           "scope":"Exact focused source-function audit; no whole-repository, LLL or factoring benchmark."}
args.output.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"result_file":str(args.output),"cases":len(out),"assertions_passed":True}))

