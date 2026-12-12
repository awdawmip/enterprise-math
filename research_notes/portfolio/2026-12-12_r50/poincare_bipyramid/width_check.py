"""Independent finite checks for the 13/14-facet sharp gap. Standard library."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Run without -O.")

source = (Path(__file__).resolve().parents[3]/
          "portable_direct/20261118_fair_queue_6b0fba/ninth/pachner_check.py")
digest = sha256(source.read_bytes()).hexdigest()
assert digest == "0886cd80fd1b6fc8ca12e2df79044cc0f836b846e49dbbf221578b3239f6494f"
spec = spec_from_file_location("p3r_pachner", source)
prior = module_from_spec(spec)
spec.loader.exec_module(prior)


def sharp():
    edges = [{i, (i+1) % 7} for i in range(7)]
    large = [tuple(sorted(x | y)) for x, y in combinations(edges, 2) if x.isdisjoint(y)]
    assert len(large) == len(set(large)) == 14
    patch = [t for t in large if {0, 2} <= set(t)]
    assert set(patch) == {(0, 1, 2, 3), (0, 1, 2, 6), (0, 2, 3, 6)}
    assert not any({1, 3, 6} <= set(t) for t in large)
    small = [t for t in large if t not in patch]+[(0, 1, 3, 6), (1, 2, 3, 6)]
    return small, large


def rank_bounds(tets):
    _, B = prior.blocks(prior.oriented(tets))
    columns = list(zip(*B))
    n = len(tets)
    rank = [None]*(1 << n)
    skipped = []

    def walk(i, mask, basis):
        if i == n:
            rank[mask] = len(basis)
            return
        walk(i+1, mask, basis)
        new = basis.copy()
        # Each third column is the negative sum of the first two.
        for col in columns[3*i:3*i+2]:
            for t, b in new:
                if col[t]:
                    col = tuple(x-col[t]*y for x, y in zip(col, b))
            if not any(col):
                continue
            j = next((j for j, x in enumerate(col) if abs(x) == 1), None)
            if j is None:
                # Ignoring this vector keeps a rigorous lower bound in every field.
                skipped.append([i, mask])
                continue
            if col[j] == -1:
                col = tuple(-x for x in col)
            new.append((j, col))
        walk(i+1, mask+(1 << i), new)

    walk(0, 0, [])
    return rank, skipped


def group_check(small):
    groups = []
    for e in ((0, 3), (0, 5), (2, 4), (2, 6)):
        group = [i for i, t in enumerate(small) if set(e) <= set(t)]
        assert len(group) == 3
        groups.append(group)
    assert len(set(sum(groups, []))) == 12
    central = next(i for i in range(13) if i not in sum(groups, []))
    assert small[central] == (3, 4, 5, 6)
    ranks, skipped = rank_bounds(small)
    assert not skipped
    stats = []
    for group in groups+[groups[0]+groups[1], groups[2]+groups[3]]:
        S = [small[i] for i in group]
        edges = {e for t in S for e in combinations(t, 2)}
        vertices = {i for t in S for i in t}
        bound = len(edges)-len(vertices)
        assert ranks[sum(1 << i for i in group)] == bound == len(S)+2
        stats.append(dict(blocks=group, edges=len(edges), vertices=len(vertices), rank=bound))
    return stats


def main():
    small, large = sharp()
    low, skipped = rank_bounds(large)
    balanced = {}
    for n in (5, 6, 7):
        values = [x for i, x in enumerate(low) if i.bit_count() == n]
        balanced[n] = dict(count=len(values), min_rank_bound=min(values))
        assert min(values) >= n+3
    assert low[-1] == 14
    measures = {}
    for family in (small, large):
        t = prior.oriented(family)
        rows = {p: prior.widths(t, p) for p in (2, 3, 5)}
        assert rows[2] == rows[3] == rows[5]
        assert rows[3]["code_width"] == (4 if family is small else 6)
        measures[len(t)] = rows[3]
    print(json.dumps(dict(facets_13=small, facets_14=large, groups_13=group_check(small),
                          balanced_14=balanced, skipped_nonunit_pivots=skipped,
                          primes=[2, 3, 5], widths=measures, prior_sha256=digest),
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
