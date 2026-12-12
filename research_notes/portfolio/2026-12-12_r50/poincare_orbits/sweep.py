"""Regina controls. Uses the frozen raw matrices and independent checks of the repair rows."""
from collections import Counter
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from math import gcd
from pathlib import Path
import json

import regina as R
from arithmetic import complete, killed, signature, valuation
from group import cyclic_prediction, elementary, reduce_certificate

SOURCE = Path(__file__).resolve().parents[3]/"portable_direct/20261118_fair_queue_6b0fba/sixth"
PROGRAM = SOURCE/"normal_check.py"
ARCHIVE = SOURCE/"normal_census.json"
DIGEST = sha256(PROGRAM.read_bytes()).hexdigest()
assert DIGEST == "f5b0db0cb0e14659ce0ce0803b6b66e25c2374aae6f5257a8b75cbc894ea5d2a"
assert sha256(ARCHIVE.read_bytes()).hexdigest() == "e800688564fc44c0946e3d07f5a9248af573a0f78ad033ccfb592173bdb10d9f"
spec = spec_from_file_location("p3r_sixth", PROGRAM)
base = module_from_spec(spec)
spec.loader.exec_module(base)
expected = json.loads(ARCHIVE.read_text())
if not __debug__:
    raise RuntimeError("Run without -O.")


def orbits(t, b, d, e):
    n = t.size()
    cols = [7*i+j for i in range(n) for j in (4, 5, 6)]
    raw = base.entries(R.makeMatchingEquations(t, R.NS_STANDARD))
    graph = [{i} for i in range(3*n)]
    for row in raw:
        nz = [i for i, j in enumerate(cols) if row[j]]
        if not nz:
            continue
        i, j = nz
        assert row[cols[i]] == -row[cols[j]] and abs(row[cols[i]]) == 1
        merged = graph[i] | graph[j]
        for k in merged:
            graph[k] = merged
    parts = sorted(set(map(frozenset, graph)), key=min)
    result = []
    for O in parts:
        v = [int(i in O) for i in range(3*n)]
        assert all(base.dot(v, row) == 0 for row in b)
        chi = sum(e[cols[i]] for i in O)
        assert set(base.dot(v, row) for row in d) == {chi}
        assert all(sum(v[3*i:3*i+3])*n == len(O) for i in range(n))
        result.append(dict(columns=sorted(O), chi=chi))
    return result


def solve(B, D, cols):
    n = len(cols)
    A = R.MatrixInt(base.restrict(B, cols))
    V, Vi, U, Ui = (R.MatrixInt(1) for _ in range(4))
    R.smithNormalForm(A, V, Vi, U, Ui)
    diag = tuple(A.entry(i, i).pythonValue() for i in range(min(n, len(B))))
    nonunit = tuple(i for i, a in enumerate(diag) if a > 1)
    torsion = tuple(diag[i] for i in nonunit)
    rank = sum(map(bool, diag))
    if rank == n and not torsion:
        return torsion, rank, ((0, (), (-2,)),)*len(D)
    transform = R.MatrixInt(base.restrict(D, cols))*V
    states = []
    for j in range(len(D)):
        g = gcd(*(transform.entry(j, i).pythonValue() for i in range(rank, n)))
        w = tuple(transform.entry(j, i).pythonValue() for i in nonunit)
        states.append((g, w, signature(torsion, w, g)))
    return torsion, rank, tuple(states)


def check_group(B, D, cols, h, gstar, r, torsion, states):
    rank2 = r-sum(int(a % 2 == 0) for a in torsion)
    g, w, _ = states[0]
    inc = int(g % 2 == 1 or any(a % 2 == 0 and b % 2 for a, b in zip(torsion, w)))
    free, cyclic = cyclic_prediction(len(cols), h, gstar, rank2, inc)
    stack = R.MatrixInt(base.restrict(B+D, cols))
    R.smithNormalForm(stack)
    actual = [stack.entry(i, i).pythonValue() for i in range(len(cols))]
    assert actual.count(0) == free
    assert elementary(x for x in actual if x > 1) == elementary(cyclic)


def record(tag, word, B, D, cols, selected):
    matrix = base.restrict(B, cols)
    d = base.restrict([D[i] for i in selected], cols)
    A = R.MatrixInt(matrix)
    V, Vi, U, Ui = (R.MatrixInt(1) for _ in range(4))
    R.smithNormalForm(A, V, Vi, U, Ui)
    rank = sum(bool(A.entry(j, j).pythonValue()) for j in range(len(cols)))
    rec = dict(tag=tag, word=word, roots=selected, matrix=matrix, euler=d,
               left_rows=base.entries(U)[:rank], right_basis=base.entries(V))
    diag, rows = reduce_certificate(rec)
    rec["nonzero_diagonal"] = diag
    rec["transformed_euler"] = rows
    return rec


def stats(tag, all_root, all_leaf, seen, proofs):
    name, par = base.CASES[tag]
    t = R.Triangulation3.fromIsoSig(*par) if name == "fromIsoSig" else getattr(R.Example3, name)(*par)
    ref = expected[tag]
    assert t.isoSig() == ref["sig"]
    n = t.size()
    b, d, e = base.build(t)
    parts = orbits(t, b, d, e)
    pure = {tuple(O["columns"]): O["chi"] for O in parts if len(O["columns"]) == n}
    counts, roots, leaves = Counter(), Counter(), Counter()
    signatures = {}
    examples = {}
    for label in product(range(3), repeat=n):
        word = "".join(map(str, label))
        cols = tuple(3*i+x for i, x in enumerate(label))
        torsion, rank, states = solve(b, d, cols)
        h, gstar = int(cols in pure), abs(pure.get(cols, 0))
        assert n-rank >= h
        check_group(b, d, cols, h, gstar, rank, torsion, states)
        sigs = [s for g, w, s in states]
        keys = set(sigs)
        for g, w, sig in set(states):
            assert bool(sig) == (g not in (1, 2))
            seen.add((torsion, w, g))
            if sig:
                signatures.setdefault(sig, (word, sigs.index(sig)))
        for val in (16, 9, 5, -60):
            if str(val) not in proofs and (val,) in keys and (val != -60 or () not in keys):
                proofs[str(val)] = record(tag, word, b, d, cols, [sigs.index((val,))])
        if tag == 'Weeks-B' and word in ('101220001', '121220001'):
            proofs[word] = record(tag, word, b, d, cols, list(range(4*n)))
        counts["leaves"] += 1
        counts["rooted"] += len(states)
        counts["full_rank"] += rank == n
        counts["exact_dead"] += () not in keys
        counts["legacy_mod_dead"] += all(any(killed(sig, p) for p in (3, 5, 7)) for sig in keys)
        roots.update(sigs)
        if () not in keys:
            leaves.update(sigs)
            if rank < n:
                examples[word] = dict(signature_set=sorted(keys), free_gcd=[x[0] for x in states],
                                      pure=bool(h), torsion=torsion)
        for p in (2, 3, 5, 7):
            powers = tuple(valuation(a, p) for a in torsion)
            top = max(powers, default=0)
            cond = n-rank == h and gstar % (4 if p == 2 else p) == 0
            if p == 2:
                g0, w0, _ = states[0]
                top_odd = max((a for a, v in zip(powers, w0) if v % 2), default=-1)
                bound = max(2, 1+top, 2+top_odd)
            else:
                bound = 1+top
            assert (not cond or all(killed(sig, p**bound) for sig in keys))
            if cond and bound > 1:
                assert not all(killed(sig, p**(bound-1)) for sig in keys)
            if not cond:
                assert not all(killed(sig, p**(top+2)) for sig in keys)
            first = all(killed(sig, p) for sig in keys)
            assert first == (cond and bound == 1)
            counts[f"all_at_{p}"] += first
            counts[f"all_at_some_{p}_power"] += cond
            if cond:
                counts[f"min_k_{p}_{bound}"] += 1
    assert counts["leaves"] == 3**n
    assert counts["exact_dead"] == ref["stats"]["exact"]["mass"]
    assert counts["legacy_mod_dead"] == ref["stats"]["mod"]["mass"]
    all_root.update(roots)
    all_leaf.update(leaves)
    return dict(sig=t.isoSig(), n=n, pure_orbits=parts, counts=counts, nonfull_dead=examples,
                rooted_criterion=complete(roots), whole_criterion=complete(leaves),
                representatives=[dict(sig=k, leaf=v[0], root=v[1], count=roots[k],
                                      among_dead_leaves=leaves[k]) for k, v in sorted(signatures.items())])


