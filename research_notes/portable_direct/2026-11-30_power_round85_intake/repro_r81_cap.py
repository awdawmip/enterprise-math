#!/usr/bin/env python3
"""One exact mathematical witness against the unchanged R81 enumeration cap.
Run with --power-root /path/to/power at the recorded immutable pin, or use the
temporary source_bundle.json obtained through the authorized GitHub connector.
No factoring or LLL runs; only original AST functions and standard arithmetic.
"""
from __future__ import annotations
import argparse, ast, hashlib, itertools, json, math
from dataclasses import asdict, dataclass
from decimal import Decimal, localcontext
from pathlib import Path

HERE=Path(__file__).resolve().parent
PIN="2937bc216e6ade1645d9581d783b8b1e51587604"
SOURCES={
"src/power/weapons/kubert79_weierstrass_2lp_cubic_veronese_and_r873.py":
("eb7420b5ee186b007c0591fbc8308fa5b59b7391", ["zeta16_mul"]),
"src/power/weapons/macaulay_stickelberger_veronese_lipschitz_zeta16_and_r880.py":
("31b8976f281978ef5db8293a8699f62713a30360", ["Zeta16PreimageSheetAudit", "_zeta16_embed_tables_decimal", "certify_zeta16_lipschitz_preimage_sheets"])
}
parser=argparse.ArgumentParser()
parser.add_argument("--power-root",type=Path)
args=parser.parse_args()
bundle=None if args.power_root else json.loads((HERE/"source_bundle.json").read_text())
ns={"__name__":"__main__","math":math,"itertools":itertools,"Decimal":Decimal,
    "localcontext":localcontext,"dataclass":dataclass,"_ZETA16_EMBED_CACHE":{}}
observed={}
for path,(sha,wanted) in SOURCES.items():
    b=(args.power_root/path).read_bytes() if args.power_root else bundle["sources"][path]["content"].encode()
    actual=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
    assert actual==sha,(path,actual,sha)
    observed[path]=actual
    tree=ast.parse(b.decode(),filename=path)
    nodes=[n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and n.name in wanted]
    assert {n.name for n in nodes}==set(wanted)
    unit=ast.Module(body=[ast.ImportFrom(module="__future__",names=[ast.alias(name="annotations")],level=0)]+nodes,type_ignores=[])
    ast.fix_missing_locations(unit)
    exec(compile(unit,path,"exec"),ns)
u,v,k=3,5,6
h=(1<<k)-1
z0=(u*v,0,0,0,0,0,0,0)
s1=(u*u+v*v,0,0,0,0,0,0,0)
s2=(u**4+v**4,0,0,0,0,0,0,0)
lower=tuple(c & ~h for c in s2)
sq=ns["zeta16_mul"](s1,s1)
zsq=ns["zeta16_mul"](z0,z0)
assert all(0<=sq[j]-2*zsq[j]-lower[j]<=h for j in range(8))
# W_true=(u^2+v^2)^2 and every coefficient perturbation from the midpoint
# is <= h/2, hence |sigma(W_mid)| >= W_true - 4h > 4h.
w=s1[0]**2
delta=4*h
assert w-delta>delta
audits,candidates,rho=ns["certify_zeta16_lipschitz_preimage_sheets"](z0,lower,k)
assert len(audits)==8 and not candidates
assert all(a.integer_box_cardinality>16384 for a in audits)
result={"power_pin":PIN,"verified_source_blob_shas":observed,
        "input":{"u0":u,"v0":v,"z0":z0,"true_s1":s1,"true_s2":s2,"s2_lower":lower,"erased_bits":k},
        "exact_observation_membership":True,
        "exact_branch_disk_proof":{"W_true":w,"Delta_W":delta,
          "lower_bound_all_center_moduli":w-delta,"strictly_above_Delta_W":True},
        "actual_return":{"admissible_candidates":list(candidates),"certified_radius":rho,
          "sheet_audits":[asdict(a) for a in audits]},
        "conclusion":"Known admissible preimage omitted: every nonempty sheet box is skipped by the 16384 cardinality guard; returned survivor counts are zero and no incomplete field exists.",
        "scope":"Exact declared observation-box witness for R81 helper at this pin; not a counterexample to the ideal Lipschitz covering theorem or to the later R82 slicer."}
(HERE/"r81_cap_witness.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(result,ensure_ascii=False,indent=2))

