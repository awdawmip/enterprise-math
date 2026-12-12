"""Small finite checks for the partition lemma; no SAT solver or machine code."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
import json


def partitions(n):
    """Each split mask is one equivalence relation, by restricted growth words."""
    edges = list(combinations(range(n), 2))
    ranks = {}

    def extend(word):
        if len(word) == n:
            sep = sum(1 << k for k, (i, j) in enumerate(edges) if word[i] != word[j])
            if sep in ranks:
                raise ValueError("duplicate partition")
            ranks[sep] = n - 1 - max(word)
            return
        for label in range(max(word) + 2):
            extend(word + (label,))
    extend((0,))
    return ranks


def union(masks):
    result = 0
    for mask in masks:
        result |= mask
    return result


def menus(cuts, n):
    # Discarding a redundant cut preserves all activity counts.
    for k in range(1, n):
        for menu in combinations(cuts, k):
            total = union(menu)
            if all(total != union(menu[:i] + menu[i+1:]) for i in range(k)):
                yield menu


def exercise(n):
    ranks = partitions(n)
    all_pairs = max(ranks)
    if all_pairs != (1 << (n * (n - 1) // 2)) - 1:
        raise ValueError("missing discrete partition")
    table = list(menus(sorted(set(ranks) - {0}), n))
    profile = [union(menu) for menu in table]
    if not set(profile) <= set(ranks):
        raise ValueError("invalid common refinement")
    by_count = []
    for b in range(n):
        count = Counter()
        for ids in combinations_with_replacement(range(len(table)), b):
            count["families"] += 1
            activity = {p: sum(bool(profile[j] & ~p) for j in ids) for p in ranks}
            reachable = {0}
            for j in ids:
                reachable = {s | t for s in reachable for t in table[j]}
            for initial, deficit in ranks.items():
                count["initial_partitions_tested"] += 1
                safe = all(activity[q] >= k for q, k in ranks.items()
                           if initial & ~q == 0)
                solved = any((initial | r) == all_pairs for r in reachable)
                if safe and not solved:
                    raise ValueError("partition lemma", n, ids, initial)
                if safe:
                    count["condition_met"] += 1
                if solved and not safe:
                    count["solved_outside_condition"] += 1
                if deficit and activity[initial] >= deficit:
                    degree = min(activity[all_pairs ^ (1 << j)]
                                 for j in range(all_pairs.bit_length())
                                 if not initial & (1 << j))
                    if degree >= deficit - 1:
                        count["pair_bound_met"] += 1
                        if not safe:
                            raise ValueError("pair corollary", n, ids, initial)
        by_count.append(dict(helpers=b, **count))
    return dict(rows=n, partitions=len(ranks), menus_by_size=dict(Counter(map(len, table))),
                results=by_count)


if __name__ == "__main__":
    reports = [exercise(n) for n in range(2, 5)]
    print(json.dumps(reports, indent=2, sort_keys=True))
