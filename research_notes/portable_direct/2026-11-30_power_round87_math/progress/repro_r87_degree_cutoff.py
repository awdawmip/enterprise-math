#!/usr/bin/env python3
"""Focused replay of exact R87 definitions on the already-proved finite family.

This loads original helper AST nodes from the pinned source files, and then the
two new arbitrary-dimension definitions. It does not run the factoring pipeline.
"""
from __future__ import annotations
import ast
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import time
import sympy as sp

HERE = Path(__file__).resolve().parent
from original_power_solver import load_original_power

PIN = '30e30ac81bad6472d4cbf463bbe8813327845d57'
SOURCE = 'src/power/weapons/cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py'
EXPECTED_BLOB = 'f5924da0c168b0e658500a91ee748566a49904e9'
power = load_original_power(power_root=HERE)
raw = (HERE/SOURCE).read_bytes()
blob = hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
assert blob == EXPECTED_BLOB, (blob, EXPECTED_BLOB)
tree = ast.parse(raw.decode(), filename=SOURCE)
wanted = {'graded_general_monomials', 'solve_general_saturated_veronese_scheme'}
nodes = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in wanted]
assert {n.name for n in nodes} == wanted
unit = ast.Module(body=[ast.ImportFrom(module='__future__', names=[ast.alias(name='annotations')], level=0)]+nodes, type_ignores=[])
ast.fix_missing_locations(unit)
exec(compile(unit, SOURCE, 'exec'), power.__dict__)
x,y,z,w=sp.symbols('x y z w')
polys3=[x*x-x,x*z-y*y,y*z-1]
records=[]
for variables,polys,expected in [((x,y,z),polys3,((1,1,1),)),((x,y,z,w),polys3+[w],((1,1,1,0),))]:
    n=len(variables)
    mons=power.graded_general_monomials(n,2)
    rows=[[int(sp.Poly(p,*variables).coeff_monomial(m)) for m in mons] for p in polys]
    gb=sp.groebner(polys,*variables)
    assert gb.is_zero_dimensional
    for degree in (None,6,7):
        started=time.monotonic()
        result=power.solve_general_saturated_veronese_scheme(rows,num_vars=n,max_degree=2,coord_bounds=(16,)*n,macaulay_degree=degree)
        if degree==7:
            assert result.stickelberger_closed and result.integer_roots==expected
            assert not result.has_positive_dim_component
        else:
            assert not result.stickelberger_closed and result.has_positive_dim_component
            assert not result.integer_roots
        record={'num_vars':n,'polynomials':list(map(str,polys)),'groebner_basis':[str(p.as_expr()) for p in gb.polys], 'requested_degree':degree,'expected_integer_roots':expected,'result':asdict(result),'seconds':round(time.monotonic()-started,6)}
        records.append(record)
        print(json.dumps({'num_vars':n,'degree':result.macaulay_degree_used,'mode':result.mode_used,'roots':result.integer_roots,'seconds':record['seconds']}),flush=True)
payload={'power_pin':PIN,'source':SOURCE,'source_git_blob':blob,'verified_helper_sources':power.VERIFIED_SOURCES,'loaded_new_nodes':[{'name':n.name,'line':n.lineno,'end_line':n.end_lineno} for n in nodes],'sympy_version':sp.__version__,'cases':records,'assertions_passed':True,'scope':'Focused exact source-definition replay; no full repository or factorization benchmark.'}
(HERE/'r87_degree_cutoff_result.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
