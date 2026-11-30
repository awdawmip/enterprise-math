"""Load selected, unmodified POWER definitions after verifying Git blob bytes.

Usage from another local audit::

    from original_power_solver import load_original_power
    power = load_original_power()  # or power_root=Path("/pinned/POWER")
    result = power.solve_saturated_multivariate_veronese_scheme(...)

The fallback source_bundle.json is a temporary, read-only copy obtained through
the GitHub connector at PIN. No POWER package, LLL, or factoring pipeline runs.
Definitions are selected as whole AST nodes, with their original source lines.
"""
from __future__ import annotations

import ast
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json
import math
from math import gcd, isqrt
from pathlib import Path
import random
import sys
from types import ModuleType

PIN = "2937bc216e6ade1645d9581d783b8b1e51587604"
SOURCES = {
    "src/power/weapons/macaulay_stickelberger_veronese_lipschitz_zeta16_and_r880.py":
        "31b8976f281978ef5db8293a8699f62713a30360",
    "src/power/weapons/saturated_macaulay_veronese_frobenius_zeta16_and_cyclotomic_suyama.py":
        "df25d504b4c70abac0a647dac60bcd2271c97dd5",
}
R81_NODES = {
    "_graded_monomials", "_rref_fraction_canonical_primitive_int",
    "_univ_strip", "_univ_prim", "_univ_add", "_univ_mul", "_univ_div_exact",
    "_univ_gcd_z", "_biv_dict_to_xy_polys", "_xy_polys_to_biv_dict",
    "_biv_prim_and_content_y", "_biv_gcd_zxy", "_biv_exact_div_zxy",
    "_charpoly_faddeev_leverrier", "_exact_integer_roots_of_q_poly",
}
R82_NODES = {
    "graded_multivariate_monomials", "_nullspace_fraction_matrix",
    "SaturatedMacaulayVeroneseResult",
    "solve_saturated_multivariate_veronese_scheme",
}


def load_original_power(power_root=None, bundle_path=None):
    """Return an importable module containing exact selected original nodes."""
    if power_root is not None:
        raw_sources = {p: (Path(power_root) / p).read_bytes() for p in SOURCES}
    else:
        path = Path(bundle_path) if bundle_path else Path(__file__).with_name("source_bundle.json")
        bundle = json.loads(path.read_text(encoding="utf-8"))
        if bundle["pin"] != PIN:
            raise ValueError("Source bundle pin mismatch")
        raw_sources = {p: bundle["sources"][p]["content"].encode("utf-8") for p in SOURCES}

    module = ModuleType("_power85_original_ast")
    sys.modules[module.__name__] = module
    ns = module.__dict__
    ns.update(Fraction=Fraction, dataclass=dataclass, gcd=gcd, isqrt=isqrt,
              math=math, random=random)
    loaded, verified = [], []
    for path, expected_blob in SOURCES.items():
        raw = raw_sources[path]
        actual_blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        if actual_blob != expected_blob:
            raise ValueError((path, "Git blob mismatch", actual_blob, expected_blob))
        src = raw.decode("utf-8")
        tree = ast.parse(src, filename=path)
        wanted = R82_NODES if "saturated_" in path else R81_NODES
        nodes = [n for n in tree.body
                 if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in wanted]
        if {n.name for n in nodes} != wanted:
            raise ValueError((path, "Missing selected source definitions"))
        ast_module = ast.Module(body=[ast.ImportFrom(module="__future__",
            names=[ast.alias(name="annotations")], level=0)] + nodes, type_ignores=[])
        ast.fix_missing_locations(ast_module)
        exec(compile(ast_module, path, "exec"), ns)
        loaded.extend({"path": path, "name": n.name, "line": n.lineno,
                       "end_line": n.end_lineno} for n in nodes)
        verified.append({"path": path, "git_blob": actual_blob, "bytes": len(raw),
                         "sha256": hashlib.sha256(raw).hexdigest()})
    module.PIN = PIN
    module.VERIFIED_SOURCES = verified
    module.LOADED_NODES = loaded
    return module
