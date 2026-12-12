"""Reproduce the Q transfer checks. Requires Python 3.10+ and Regina 7.4.1."""
from collections import Counter
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations, product
from pathlib import Path
import argparse
import json

from model import (Closed, D, E, EXT, F, OLD, SINGLE, STAR, V, W, arithmetic,
                   blocks, compression, dot, edge, indices, integral_basis,
                   opposite, pullback, reconstruct, unit)

if not __debug__:
    raise RuntimeError("Use Python without -O.")

prior_file = (Path(__file__).resolve().parents[3] /
              "portable_direct/20261118_fair_queue_6b0fba/ninth/pachner_check.py")
digest = sha256(prior_file.read_bytes()).hexdigest()
assert digest == "0886cd80fd1b6fc8ca12e2df79044cc0f836b846e49dbbf221578b3239f6494f"
spec = spec_from_file_location("p3r_ninth", prior_file)
prior = module_from_spec(spec)
spec.loader.exec_module(prior)


def restrict(row, cols):
    return tuple(row[j] for j in cols)


def rank2(rows):
    pivot = {}
    for row in rows:
        mask = sum((x & 1) << j for j, x in enumerate(row))
        while mask and mask.bit_length() in pivot:
            mask ^= pivot[mask.bit_length()]
        if mask:
            pivot[mask.bit_length()] = mask
    return len(pivot)


def local_masks():
    old, new = blocks(OLD), blocks(STAR)
    center = [new[i, W] for i in V]
    assert all(sorted(abs(row[j]) for row in center) == [0, 0, 1, 1] for j in range(12))
    shapes, full = Counter(), Counter()
    dims, comparisons = Counter(), 0
    for masks in product(range(8), repeat=4):
        cols = indices(masks)
        dim = len(cols)-rank2(restrict(row, cols) for row in center)
        for r in V:
            data = tuple(compression(masks, r))
            dims[dim] += 1
            assert dim == len(data) == rank2(p for p, _, _ in data)
            for p, c, correction in data:
                assert all(x == 0 or j in cols for j, x in enumerate(p))
                assert all(dot(y, p) == 0 for y in center)
                assert all(dot(new[e], p) == dot(old[e], c) for e in E)
                z, L = reconstruct(dict(zip(D, p)), r)
                assert pullback(z, L) == (c, correction)
                comparisons += 1
            key = min(tuple(sorted(restrict(c, perm) for _, c, _ in data))
                      for perm in permutations(range(3)))
            shapes[key] += 1
            if all(x in SINGLE for x in masks):
                full[key] += 1
    return dict(rooted_masks=sum(dims.values()), compression_columns=comparisons,
                dimension_counts=dims, total_shapes=len(shapes),
                single_column_shapes=[dict(columns=k, count=v) for k, v in sorted(full.items())])


def gauges(old, new):
    basis = tuple(integral_basis(new.B.values()))
    assert len(basis) == 16
    assert len(tuple(integral_basis(old.B.values()))) == 10
    base = {i: v[0] for i, v in old.gauges.items()}
    checks = 0
    roots_list = tuple(product(*(new.gauges[j] for j in range(5))))
    disagreed = set()
    for r in V:
        roots = {i: v[0] for i, v in new.gauges.items()}
        roots[W] = r
        for q in basis:
            assert all(dot(w, q) == 0 for w in new.B.values())
            z, L = reconstruct(dict(zip(D, q)), r)
            c, corrections = pullback(z, L)
            Q = c+q[12:]
            assert all(dot(w, Q) == 0 for w in old.B.values())
            chi0, t0 = old.read(Q, base)
            chi, tri = new.read(q, roots)
            assert all(tri[i, W] == z[i] for i in V)
            for tau in roots_list:
                actual = chi-2*sum(tri[i, j] for j, i in enumerate(tau))
                previous = chi0-2*sum(t0[0 if i < 4 else i-3, j] for j, i in enumerate(tau))
                offset = sum(corrections[i, j] for j, i in enumerate(tau) if i < 4)
                assert actual == previous + 2*offset
                if offset:
                    disagreed.add((r, tau))
                checks += 1
    return dict(new_roots=4*len(roots_list), basis_vectors=len(basis), tests=checks,
                uncorrected_fails_on_some_basis=len(disagreed))


def witness(A, d, p):
    basis = {}
    for i, row in enumerate(A):
        z = list(row)+list(unit(len(A), i))
        for j, w in basis.items():
            z = [(a-z[j]*b) % p for a, b in zip(z, w)]
        j = next((j for j in range(len(d)) if z[j] % p), None)
        if j is not None:
            basis[j] = [(x*pow(z[j], -1, p)) % p for x in z]
    z = list(d)+[0]*len(A)
    for j, w in basis.items():
        z = [(a-z[j]*b) % p for a, b in zip(z, w)]
    lam = tuple((-x) % p for x in z[len(d):])
    assert all((dot(lam, col)-x) % p == 0 for col, x in zip(zip(*A), d))
    return lam


def branches(old, new):
    tau = {j: 0 for j in V}
    tau[4] = 1
    d0 = old.row(tau)
    roots = {j: (j+1) % 4 for j in V}
    roots[4] = 4
    data = Counter()
    values = Counter()
    certificates = {}
    ext = tuple(product(SINGLE, repeat=4))
    for r in V:
        roots[W] = r
        d = new.row(roots)
        for masks in ext:
            P = tuple(compression(masks, r))
            local_rows = [tuple(dot(a[:3], c) for _, c, _ in P) for a in old.B.values()]
            d_base = tuple(dot(d0[:3], c) for _, c, _ in P)
            offset = tuple(2*sum(change[roots[j], j] for j in V) for _, _, change in P)
            d_shifted = tuple(x+y for x, y in zip(d_base, offset))
            for outside in ext:
                cols = indices(masks+outside)
                outer_cols = tuple(j+3 for j in indices(outside))
                A = [restrict(row, cols) for row in new.B.values()]
                row = restrict(d, cols)
                rank, null, g, kill = arithmetic(A, row)
                reduced = [b+restrict(a, outer_cols) for a, b in zip(old.B.values(), local_rows)]
                right = restrict(d0, outer_cols)
                small = arithmetic(reduced, d_shifted+right)
                assert (null, g, kill) == small[1:]
                naive = arithmetic(reduced, d_base+right) if any(offset) else small
                data["cases"] += 1
                data["changed_g_without_shift"] += naive[2] != g
                data["changed_p3_without_shift"] += naive[-1][0] != kill[0]
                data["changed_p5_without_shift"] += naive[-1][1] != kill[1]
                data["killed_p3"] += kill[0]
                data["killed_p5"] += kill[1]
                data["killed_integer"] += g == 0 or 2 % g != 0
                values[g] += 1
                for label, cond in (("unexpected_survival", naive[-1][0] and not kill[0]),
                                    ("nontrivial_null_kill", kill[0] and null > 0)):
                    if cond and label not in certificates:
                        item = dict(masks=masks+outside, roots=dict(roots), g=g, nullity=null,
                                    uncorrected_g=naive[2], edges=list(new.B),
                                    selected_columns=cols, restricted_euler=row,
                                    old_local_columns=[c for _, c, _ in P], shift=offset)
                        if kill[0]:
                            item["row_coefficients_mod3"] = witness(A, row, 3)
                        certificates[label] = item
    return dict(counts=data, g_histogram=values, examples=certificates)


def power4(new):
    masks = (1, 4, 1, 2, 2, 4, 1, 4)
    cols = indices(masks)
    roots = {j: (j+1) % 4 for j in V}
    roots.update({4: 4, W: 0})
    A = [restrict(row, cols) for row in new.B.values()]
    d = restrict(new.row(roots), cols)
    v = (0, -1, 0, -1, -1, 1, 0, 1)
    lam = (2, 2, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0)
    assert all(dot(y, v) == 0 for y in A)
    assert dot(d, v) == -4
    assert all((dot(lam, col)-x) % 4 == 0 for col, x in zip(zip(*A), d))
    assert arithmetic(A, d)[2] == 4
    return dict(masks=masks, roots=roots, edges=list(new.B), restricted_matrix=A,
                restricted_euler=d, integer_kernel=v, row_coefficients_mod4=lam)


def width_cases():
    result = []
    for tets in (OLD, STAR, OLD+EXT, STAR+EXT):
        oriented = prior.oriented([t for t, _ in tets])
        measures = {p: prior.widths(oriented, p) for p in (2, 3, 5)}
        assert measures[2] == measures[3] == measures[5]
        result.append(dict(n=len(tets), values=measures[3], primes=[2, 3, 5]))
    old = oriented[0]
    oriented = prior.oriented([(6,)+old[:i]+old[i+1:] for i in range(4)]+oriented[1:])
    result.append(dict(n=len(oriented), values=prior.widths(oriented, 3), primes=[3]))
    assert all(item["values"]["code_width"] == 4 for item in result if item["n"] >= 5)
    # Choose a lift for each of the six old edge basis vectors.
    a = blocks(OLD)
    b = blocks(STAR)
    for e in E:
        w = {k: int(k == e) for k in b}
        for j in F[0]:
            w[j, W] = w[0, j]
        w[0, W] = 0
        row = tuple(sum(w[k]*b[k][i] for k in b) for i in range(12))
        assert row[:3] == tuple(a.get(e, [0]*3))
        # In blocks 2 and 3, equal y_01 and y_03 or y_02 force the first column zero.
        assert row[6] == row[9] == 0
    # Every lambda outside plus arbitrary a_0 and a_1, subject to the two equalities.
    for e in E+((0, W), (1, W)):
        w = {k: int(k == e) for k in b}
        for j in (2, 3):
            w[j, W] = w[0, j]-w[0, 1]+w[1, W]
        row = tuple(sum(w[k]*b[k][i] for k in b) for i in range(12))
        assert row[6] == row[9] == 0 and row[:3] == tuple(a.get(e, [0]*3))
    return result


def main():
    from surfaces import census, regina_cases
    old = Closed(OLD+EXT)
    new = Closed(STAR+EXT)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--core', action='store_true', help='Verify only the standard-library part.')
    args = parser.parse_args()
    result = dict(prior_width_sha256=digest, local=local_masks(), gauges=gauges(old, new),
                  branches=branches(old, new), exact4=power4(new), widths=width_cases(),
                  embedded=census(6))
    if args.core:
        saved = json.loads(Path(__file__).with_name('verification.json').read_text())
        del saved['regina']
        assert json.loads(json.dumps(result)) == saved
        print('OK: core evidence matches; Regina integration skipped.')
        return
    result['regina'] = regina_cases(old, new)
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
