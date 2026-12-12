"""Three-stage preflight and cyclic-orbit join on finite metadata.

A has three physical bands. B has one. Each family can use k new keys in
total. No keys are identified across bands. No scientific state is loaded.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations
from math import comb, gcd, lcm

from inverse import upto


@dataclass(frozen=True)
class Plan:
    a: int
    b: int
    hidden_a: int = 0
    hidden_b: int = 0
    full: bool = False                   # exact maximal split if True
    k: int = 4

    @property
    def cross(self):
        return "BA" if self.b <= self.a else "AB"

    def visible(self, band):
        return self.a if band == "A" else self.b

    def hidden(self, band):
        return self.hidden_a if band == "A" else self.hidden_b

    def quota(self, family):
        return min(self.k, sum(self.visible(b) + self.hidden(b) for b in family))

    def allowed(self, family):
        hi = self.quota(family)
        low = hi - sum(self.hidden(b) for b in family) if self.full else 0
        return range(max(low, 0), hi + 1)

    def splits(self, family):
        a, b = map(self.visible, family)
        for i in range(min(a, self.k) + 1):
            lower = i if family == "AA" else 0
            for j in range(lower, min(b, self.k - i) + 1):
                if i + j in self.allowed(family):
                    yield i, j


def cycles(sigma):
    assert sorted(sigma) == list(range(len(sigma)))
    seen = set()
    ans = []
    for i in sigma:
        if i not in seen:
            c = 0
            while i not in seen:
                seen.add(i)
                c += 1
                i = sigma[i]
            ans.append(c)
    return ans


def fixed(lengths, r, k):
    # Cycle decomposition of sigma**r. A fixed subset is a union of cycles.
    f = [1] + [0] * k
    for t in lengths:
        g = gcd(r, t)
        d = t // g
        for _ in range(g):
            for i in range(k, d - 1, -1):
                f[i] += f[i - d]
    return f


def split_count(sigma, i, j):
    assert i <= j
    lengths = cycles(sigma)
    d = lcm(*lengths)
    total = 0
    for r in range(d):
        f = fixed(lengths, r, j)
        total += f[i] * f[j]
        if i == j:
            total += fixed(lengths, 2 * r, i)[i]
    denom = d * (2 if i == j else 1)
    assert total % denom == 0
    return total // denom


def preflight(plan, sym):
    assert 0 <= plan.k <= 4 and min(
        plan.a, plan.b, plan.hidden_a, plan.hidden_b) >= 0
    assert set(sym).issubset(plan.splits("AA"))
    assert all(len(s) == plan.a for s in sym.values())
    identity = tuple(range(plan.a))
    P = upto(plan.a, plan.k) + upto(plan.b, plan.k)
    folds = {"empty": 1}
    starts = {}
    for t in "AB":
        folds[t] = sum(comb(plan.visible(t), i) for i in plan.allowed(t))
    detail = {}
    for pair in ("AA", plan.cross):
        n, m = map(plan.visible, pair)
        active = set()
        terms = 0
        for i, j in plan.splits(pair):
            active.add(i)
            if pair == "AA":
                count = split_count(sym.get((i, j), identity), i, j)
                detail[f"{i},{j}"] = count
                terms += count
            else:
                terms += comb(n, i) * comb(m, j)
        starts[pair] = sum(comb(n, i) for i in active)
        folds[pair] = terms
    Q = sum(folds.values())
    J = Q - 1 + sum(starts.values())
    return dict(P=P, J=J, Q=Q, total=P + J + Q, AA_split=detail,
                first=starts, folds=folds)


def permute(x, sigma):
    return sum(((x >> old) & 1) << new for old, new in enumerate(sigma))


def necklaces(profiles, sigma, account):
    """Orbit lists in increasing order of their least elements."""
    output, seen = [], set()
    for x in profiles:
        account["profile_visits_for_index"] += 1
        if x in seen:
            continue
        line = []
        while x not in seen:
            seen.add(x)
            line.append(x)
            x = permute(x, sigma)
            account["permutation_index_steps"] += 1
        assert x == line[0] == min(line)
        output.append(line)
    return output


def build(plan, sym, cap=4096, multiplicity=None):
    """One record per join/fold. Abort before constructing any profile."""
    proof = preflight(plan, sym)
    if proof["total"] > cap:
        return proof, {"fallback": 1}, None
    seen = Counter(P=0, J=0, Q=1)
    terminals = [("", ())]
    profiles = {}
    for t in "AB":
        n = plan.visible(t)
        for i in range(1 + min(n, plan.k)):
            bucket = sorted(sum(1 << u for u in subset)
                            for subset in combinations(range(n), i))
            profiles[t, i] = bucket
            seen["P"] += len(bucket)
            if i in plan.allowed(t):
                for x in bucket:
                    terminals.append((t, (x,)))
                    seen.update(["J", "Q"])
    families = ("AA", plan.cross)
    for pair in families:
        admissible = defaultdict(list)
        for i, j in plan.splits(pair):
            admissible[i].append(j)
        for i in admissible:
            if pair != "AA":
                for x in profiles[pair[0], i]:
                    seen["J"] += 1
                    for j in admissible[i]:
                        seen["second_bucket_queries"] += 1
                        for y in profiles[pair[1], j]:
                            terminals.append((pair, (x, y)))
                            seen.update(["J", "Q"])
                continue
            # Prefix x is attached once across its permitted j's.
            index = defaultdict(list)
            for j in admissible[i]:
                sigma = sym.get((i, j), tuple(range(plan.a)))
                left = necklaces(profiles["A", i], sigma, seen)
                right = left if i == j else necklaces(profiles["A", j], sigma, seen)
                for r, orbit in enumerate(left):
                    index[orbit[0]].append((len(orbit), right, r if i == j else -1))
                    seen["prefix_index_entries"] += 1
            for x, lists in index.items():
                seen["J"] += 1
                for size, right, r in lists:
                    seen["second_bucket_queries"] += 1
                    for s in range(max(r, 0), len(right)):
                        seen["orbit_block_visits"] += 1
                        line = right[s]
                        stop = size // 2 + 1 if r == s else gcd(size, len(line))
                        for h in range(stop):
                            record = pair, (x, line[h])
                            if multiplicity is not None:
                                diagonal = r == s and (2 * h) % size == 0
                                multiplicity[record] = lcm(size, len(line)) * (
                                    1 if diagonal else 2)
                            terminals.append(record)
                            seen.update(["J", "Q"])
    assert seen["P"] == proof["P"] and seen["Q"] == proof["Q"]
    assert seen["J"] <= proof["J"] and len(terminals) == seen["Q"]
    assert len(set(terminals)) == len(terminals)
    return proof, dict(seen), terminals
