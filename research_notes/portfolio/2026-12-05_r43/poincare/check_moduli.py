"""Independent modular census and four geometric reproductions. Standard library only."""
import argparse
from collections import Counter, defaultdict, deque
from functools import cache
from itertools import combinations, permutations, product
from math import gcd, lcm, prod
from pathlib import Path
import json

PERIOD = 420
DIVISORS = tuple(d for d in range(1, PERIOD + 1) if PERIOD % d == 0)


@cache
def determinant(square):
    if not square:
        return 1
    head, *tail = square
    return sum(
        (-1)**j * entry * determinant(tuple(row[:j] + row[j+1:] for row in tail))
        for j, entry in enumerate(head) if entry
    )


@cache
def invariant_factors(matrix, width):
    previous = 1
    factors = []
    for k in range(1, min(len(matrix), width) + 1):
        divisor = 0
        for columns in combinations(range(width), k):
            selected = tuple(tuple(row[i] for i in columns) for row in matrix)
            for square in combinations(selected, k):
                divisor = gcd(divisor, determinant(square))
                if divisor == 1:
                    break
            if divisor == 1:
                break
        if divisor == 0:
            break
        assert divisor % previous == 0
        factors.append(divisor // previous)
        previous = divisor
    return tuple(factors)


def image_pair(n, rows):
    augmented = tuple(map(tuple, rows))
    matrix = tuple(row[:-1] for row in augmented)
    return invariant_factors(matrix, n), invariant_factors(augmented, n + 1)


def soluble(pair, modulus, large=False):
    a, b = pair
    if not modulus:
        return len(a) == len(b) and prod(a) == prod(b)
    if large and len(a) != len(b):
        return False
    return (prod(modulus // gcd(modulus, t) for t in a) ==
            prod(modulus // gcd(modulus, t) for t in b))


def tally(branches, forms, modulus, large=False):
    passed = [soluble(p, modulus, large) for p in forms]
    base = surviving = labeled = 0
    for (b, roots), multiplicity in branches.items():
        alive = sum(count for i, count in roots if passed[i])
        base += multiplicity * passed[b]
        surviving += multiplicity * bool(alive)
        labeled += multiplicity * alive
    return base, surviving, labeled


def geometric_system(example):
    """Build face matching and Euler rows anew with the specified root already gauged to zero."""
    glue = example['glue']
    assert sorted(face for a,b,_ in glue for face in (a,b)) == list(range(8))
    vertices = range(4)
    opposite = ((1,0,3,2), (2,3,0,1), (3,2,1,0))
    edgelinks = defaultdict(set)
    arcs = []
    euler = [1] * 20

    def incidences(t, a, b, edge=False):
        row = [0] * 20
        row[4*t+a] = 1
        if edge:
            row[4*t+b] = 1
        for k, partner in enumerate(opposite):
            joined = partner[a] == b
            row[8+3*t+k] = int(not joined if edge else joined)
            row[14+3*t+k] = 1 + int(joined) if edge else int(not joined)
        return row

    for face, other, perm in glue:
        t, f = divmod(face, 4)
        u, g = divmod(other, 4)
        assert sorted(perm) == list(vertices) and perm[f] == g
        assert sum(perm[i] > perm[j] for i,j in combinations(vertices, 2)) % 2
        side = [a for a in vertices if a != f]
        for a in side:
            left = incidences(t, a, f)
            right = incidences(u, perm[a], g)
            row = [x-y for x,y in zip(left, right)]
            arcs.append((4*t+a, 4*u+perm[a], row))
            euler = [x-y for x,y in zip(euler, left)]
        for a,b in permutations(side, 2):
            x, y = (t,a,b), (u,perm[a],perm[b])
            edgelinks[x].add(y)
            edgelinks[y].add(x)

    directed = {}
    for edge in sorted(edgelinks):
        if edge in directed:
            continue
        stack = [edge]
        while stack:
            v = stack.pop()
            if v not in directed:
                directed[v] = edge
                stack.extend(edgelinks[v])
    unoriented = {}
    for t,a,b in directed:
        direct, reverse = directed[t,a,b], directed[t,b,a]
        assert direct != reverse
        unoriented.setdefault(tuple(sorted((direct,reverse))), (t,a,b))
    for representative in unoriented.values():
        euler = [x+y for x,y in zip(euler, incidences(*representative, edge=True))]

    # Choose breadth-first face paths starting at each requested label; chord equations remain.
    moves = defaultdict(list)
    for a,b,row in arcs:
        moves[a].append((b, row[8:]))
        moves[b].append((a, [-x for x in row[8:]]))
    lifts = {}
    for root in example['labels']:
        assert root not in lifts
        lifts[root] = (0,) * 12
        queue = deque([root])
        component = []
        while queue:
            a = queue.popleft()
            component.append(a)
            for b, shift in moves[a]:
                if b not in lifts:
                    lifts[b] = tuple(x+y for x,y in zip(lifts[a], shift))
                    queue.append(b)
        assert sum(euler[i] for i in component) == 2
    assert len(lifts) == 8
    octagon = example['octagon']
    fixed = 6 + octagon
    columns = [j+(3 if octagon<3 else 0) for j in range(3) if example['quadMask'] & (1 << j)]
    rows = []
    for a,b,row in arcs:
        eq = [x+y-z for x,y,z in zip(row[8:], lifts[a], lifts[b])]
        rows.append([eq[j] for j in columns] + [-eq[fixed]])
    chi = [euler[8+j]+sum(euler[i]*lifts[i][j] for i in range(8)) for j in range(12)]
    rows.append([chi[j] for j in columns] + [2-chi[fixed]])
    return len(columns), rows


def audit(census, verification):
    data = json.loads(census.read_bytes())
    prior = json.loads(verification.read_bytes())
    profiles = [image_pair(n, rows) for n,rows in data['systems']]
    forms = sorted(set(profiles))
    lookup = {p:i for i,p in enumerate(forms)}
    ids = [lookup[p] for p in profiles]
    branches = Counter()
    rooted_ids = set()
    for positions, count in data['branches']:
        roots = tuple(sorted(Counter(ids[i] for i in positions[1:]).items()))
        branches[ids[positions[0]], roots] += count
        rooted_ids.update(positions[1:])

    # Direct substitution on every system over the smallest composite ring (and two fields).
    for nrows, pair in zip(data['systems'], profiles):
        n, rows = nrows
        for m in (2,3,4):
            brute = any(all((sum(a*b for a,b in zip(row,x))-row[-1]) % m == 0 for row in rows)
                        for x in product(range(m), repeat=n))
            assert brute == soluble(pair, m)

    free_contents = set()
    torsion = set()
    for a,b in forms:
        if len(a) == len(b):
            torsion.update(a+b)
        else:
            assert len(b) == len(a) + 1 and prod(b) % prod(a) == 0
            free_contents.add(prod(b) // prod(a))
    assert free_contents == set(range(1,13)) and lcm(*torsion) == PERIOD
    integral = tally(branches, forms, 0)
    totals = tally(branches, forms, 1)
    small = {m:tally(branches,forms,m) for m in range(1,13)}
    late = {d:tally(branches,forms,d,large=True) for d in DIVISORS}
    minimal = []
    for k, target in enumerate(integral):
        good = {d for d in DIVISORS if late[d][k] == target}
        minimal.append(sorted(d for d in good if all(d % e for e in good if e != d)))
    assert minimal == [[2],[2],[420]]
    assert integral == (40752, 29376, 156744) and totals == (122112,122112,1096704)
    assert [m for m,v in small.items() if v[0]==integral[0]] == [6,8,10,12]
    assert all(v[1]!=integral[1] and v[2]!=integral[2] for v in small.values())

    # Equal-rank, nonintegral cosets have just five distinct divisibility predicates.
    missed_factor = {}
    for i, pair in enumerate(forms):
        if len(pair[0]) != len(pair[1]) or soluble(pair, 0):
            continue
        matches = [k for k in (2,3,4,5,7)
                   if all(soluble(pair,d) == (d % k != 0) for d in DIVISORS)]
        assert len(matches) == 1
        missed_factor[i] = matches[0]
    weights = Counter()
    for (_, roots), multiplicity in branches.items():
        for i, count in roots:
            if i in missed_factor:
                weights[missed_factor[i]] += count*multiplicity
    assert weights == {2:23616, 3:9936, 4:576, 5:288, 7:72}
    for d, counts in late.items():
        estimate = sum(weight for factor,weight in weights.items() if d % factor)
        assert counts == (40752 + 9792*(d%2), 29376 + 3168*(d%2), 156744 + estimate)

    witnesses = []
    for reference in prior['necessary_factors_with_witnesses']:
        d = reference['diagonal_obstruction'][0]
        original = reference['system']
        matching = [i for i in rooted_ids if data['systems'][i] == original]
        assert len(matching) == 1 and data['examples'][str(matching[0])] == reference['geometry']
        rebuilt = image_pair(*geometric_system(reference['geometry']))
        assert rebuilt == profiles[matching[0]] and len(rebuilt[0]) == len(rebuilt[1])
        same_test = {i for i,p in enumerate(forms) if len(p[0]) == len(p[1]) and
                     all(soluble(p,m) == (m % d != 0) for m in DIVISORS)}
        assert lookup[rebuilt] in same_test and not soluble(rebuilt, 0)
        nroots = sum(c*sum(k for i,k in roots if i in same_test) for (_,roots),c in branches.items())
        witnesses.append(dict(factor=d, system_index=matching[0], smith=rebuilt, roots_by_predicate=nroots))
    assert {w['factor']:w['roots_by_predicate'] for w in witnesses} == {4:576,3:9936,5:288,7:72}
    assert tally(branches,forms,30) == (40752,29376,157392)
    return dict(systems=len(profiles), smith_pairs=len(forms), direct_system_modulus_checks=3*len(profiles),
                free_contents=sorted(free_contents), equal_rank_factors=sorted(torsion), integral=integral,
                small=small, large_divisor_generators=minimal, false_roots_by_missing_factor=weights,
                witnesses=witnesses)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('census', type=Path)
    parser.add_argument('--verification', type=Path, default=Path(__file__).with_name('verification.json'))
    args = parser.parse_args()
    print(json.dumps(audit(args.census, args.verification), ensure_ascii=False, indent=2))
