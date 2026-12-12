"""Finite exact tests on the repository's positive weighted BRC kernel."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("Use Python without -O.")

ROOT = Path(__file__).resolve().parents[4]
KERNEL = ROOT / "src/enterprise_math/brc_weighted.py"
DIGEST = "4f3e356227a1c964d33a3ddae94922463ba28097a43b8d1b8f6cd9ca5615fc9f"
assert sha256(KERNEL.read_bytes()).hexdigest() == DIGEST
sys.path.insert(0, str(ROOT / "src"))
from enterprise_math import brc_weighted as brc

assert Path(brc.__file__).resolve() == KERNEL
LAMBDA = Q(1, 2)
work = Counter()


def lift(v):
    return brc.cwm_edge(v) if v else brc.CWM_ZERO


def part(state, w):
    if not state.live or not w:
        return brc.CWM_ZERO
    work["positive_edge_products"] += 1
    return brc.cwm_propagate(state, brc.cwm_edge(w))


@lru_cache(None)
def receive(here, left, lam):
    """One site, all incoming branch weights read before updating anything."""
    stay = part(here, 1-lam*here.total/2)
    incoming = part(left, lam*left.total/2)
    work["distinct_local_recoalescences"] += 1
    z = brc.cwm_recoalesce(stay, incoming)
    assert 0 <= z.total <= 1
    return z


def path(u, T, lam=LAMBDA):
    v = tuple(map(lift, u))
    out = [tuple(u)]
    for _ in range(T):
        v = tuple(receive(cur, v[i-1], lam) for i, cur in enumerate(v))
        y = tuple(z.total for z in v)
        assert sum(y) == sum(u)
        out.append(y)
        work["ring_steps"] += 1
        work["site_updates"] += len(y)
    return out


@lru_cache(None)
def boundary(word, lam):
    # Rightmost symbol first. Evaluate exactly the backward dependency cone.
    if len(word) == 1:
        return lift(word[0])
    return receive(boundary(word[:-1], lam), boundary(word[1:], lam), lam)


def test_alphabet(alphabet, s, lam=LAMBDA):
    out = []
    values = tuple(map(Q, alphabet))
    for d in range(s):
        seen = {}
        for p in product(values, repeat=d):
            squares = [boundary(p+(a,), lam).total**2 for a in values]
            for i, j in product(range(len(values)), repeat=2):
                if i == j:
                    continue
                delta = squares[i]-squares[j]
                assert delta != 0
                triple = (p, values[i], values[j])
                if delta in seen:
                    return dict(accepted=False, width=s, depth=d, left=seen[delta],
                                right=triple, delta=delta)
                seen[delta] = triple
        assert len(seen) == len(values)**(d+1)*(len(values)-1)
        out.append(len(seen))
    return dict(accepted=True, width=s, count=out)


def means(u, s):
    return tuple(sum(u[j:j+s], Q(0))/s for j in range(0, len(u), s))


def diff(u, v):
    return tuple(x-y for x, y in zip(u, v))


def blocks(u, s):
    return tuple(u[j:j+s] for j in range(0, len(u), s))


def profile(u, s):
    return tuple(tuple(sorted(b)) for b in blocks(u, s))


def trace(u, s, T, lam=LAMBDA):
    return tuple(means(v, s) for v in path(u, T, lam))


def energy(u):
    mu = sum(u)/len(u)
    return sum((x-mu)**2 for x in u)


def kappa(n, mu, lam):
    return 16*lam*mu*(1-lam*mu)/(9*(n*n-1))


def energy_check(u, v, lam):
    mu = sum(u)/len(u)
    a, b = energy(u), energy(v)
    assert b <= (1-kappa(len(u), mu, lam))*a
    h = lam/2
    diss = 0
    for i, x in enumerate(u):
        y = u[i-1]
        z = (x+y)/2
        B = 2*(x+2*y)/3-h*(x+y)**2
        assert B >= 2*z*(1-lam*z)/3
        diss += h*(x-y)**2*B
    assert a-b == diss
    work["energy_certificates"] += 1


@lru_cache(None)
def suffix_words(multiset, T):
    if not T:
        return ((),)
    out = []
    for i, a in enumerate(multiset):
        if i and a == multiset[i-1]:
            continue
        rest = multiset[:i]+multiset[i+1:]
        out.extend((a,)+w for w in suffix_words(rest, T-1))
    return tuple(out)


def word_count(multiset, T):
    table = [1]+[0]*T
    for count in Counter(multiset).values():
        new = [0]*(T+1)
        for t, v in enumerate(table):
            for i in range(min(T-t, count)+1):
                new[t+i] += v*comb(t+i, i)
        table = new
    return table[T]


@lru_cache(None)
def images(multiset, T, lam):
    words = suffix_words(multiset, T)
    assert len(words) == word_count(multiset, T)
    vectors = tuple(tuple(boundary(w[:i+1], lam).total**2 for i in range(T))
                    for w in words)
    assert len(set(vectors)) == len(words)
    return vectors


@lru_cache(None)
def local_shifts(V):
    return tuple(frozenset(diff(u, v) for u in V) for v in V)


def anchored_count(key, T, lam):
    # The first block is the anchor. The later allowed shift sets are intersected.
    sets = [images(b, T, lam) for b in key]
    A, rest = sets[0], [local_shifts(V) for V in sets[1:]]
    count = 0
    for i, a in enumerate(A):
        earlier = frozenset(diff(b, a) for b in A[:i])
        dp = Counter({earlier: 1})
        for shifts in rest:
            new = Counter()
            for E, v in dp.items():
                for S in shifts:
                    new[E & S] += v
            dp = new
        count += dp[frozenset()]
    return count


def separated_count(key, T):
    total = 1
    common = Counter(key[0])
    for b in key:
        total *= word_count(b, T)
        common &= Counter(b)
    return total-max(0, word_count(tuple(common.elements()), T)-1)


def paid(trajectory, s, lam):
    total = [Q(0)]*(len(trajectory[0])//s)
    out = []
    for v in trajectory[:-1]:
        for j, r in enumerate(v[s-1::s]):
            total[j] += lam*r*r/2
        out.append(tuple(total))
    return out


def compare_radius(key, s, lam, full):
    plus = tuple(x for b in key for x in b)
    minus = tuple(x for b in key for x in reversed(b))
    paths = [path(u, s, lam) for u in (plus, minus)]
    Xp, Xm = [paid(v, s, lam) for v in paths]
    for t in range(s):
        width = diff(Xp[t], Xm[t])
        assert min(width) >= 0
        a, b = [means(v[t+1], s) for v in paths]
        for j in range(len(key)):
            center = (a[j]+b[j])/2
            rad = (width[j-1]+width[j])/(2*s)
            values = [obs[t][j] for obs in full]
            assert min(values) == center-rad and max(values) == center+rad
            work["exact_coordinate_intervals"] += 1


def classify(n, s, alphabet, lam, separated):
    by_profile = defaultdict(set)
    for u in product(alphabet, repeat=n):
        rows = path(u, s, lam)
        key = profile(u, s)
        observed = tuple(means(v, s) for v in rows[1:])
        by_profile[key].add(observed)
        for t in range(s):
            for j, block in enumerate(blocks(u, s)):
                z = boundary(block[::-1][:t+1], lam).total
                assert z == rows[t][(j+1)*s-1]
                work["suffix_equalities"] += 1
    stats = []
    for T in range(1, s+1):
        histories = failures = incorrect = 0
        for key, full in by_profile.items():
            got = len({obs[:T] for obs in full})
            assert got == anchored_count(key, T, lam)
            expected = separated_count(key, T)
            if expected != got:
                assert not separated and expected > got
                failures += 1
                incorrect += expected-got
            histories += got
            if T == s:
                compare_radius(key, s, lam, full)
        stats.append(dict(steps=T, conditional_classes=histories,
                          nonseparated_formula_failures=failures, overcount=incorrect))
    return dict(n=n, s=s, alphabet=alphabet, lam=lam, separated=separated,
                states=len(alphabet)**n, profiles=len(by_profile), horizons=stats)


def witnesses():
    a, b = (tuple(map(Q, z)) for z in ((1, 0, 0, 1), (0, 1, 1, 0)))
    p, q = trace(a, 2, 1), trace(b, 2, 1)
    assert p[0] == q[0]
    assert p[1] == (Q(5, 8), Q(3, 8)) and q[1] == p[1][::-1]
    eight = []
    for T in (1, 2, 3):
        u = tuple(Q(i == 4-T) for i in range(8))
        v = tuple(Q(i == 3-T) for i in range(8))
        r, z = trace(u, 4, T), trace(v, 4, T)
        assert r[:T] == z[:T]
        gap = (LAMBDA/2)**(2**T-1)/4
        assert diff(r[T], z[T]) == (-gap, gap)
        eight.append(gap)
    # Width three with repetitions. Equal through two steps, different at three.
    u = tuple(map(Q, (0, 1, 0, 1, 1, 0)*2))
    v = tuple(map(Q, (0, 0, 1, 1, 0, 1)*2))
    assert profile(u, 3) == profile(v, 3)
    A, B = trace(u, 3, 3), trace(v, 3, 3)
    assert A[:3] == B[:3] and A[3] != B[3]
    # Unseparated three-letter example. Nonconstant tails agree at horizon two.
    x = tuple(Q(i, 2) for i in (2, 1, 0, 1, 0, 1)*2)
    y = tuple(Q(i, 2) for i in (1, 2, 0, 0, 1, 1)*2)
    assert profile(x, 3) == profile(y, 3)
    X, Y = trace(x, 3, 3), trace(y, 3, 3)
    assert X[:3] == Y[:3] and X[3] != Y[3]
    return dict(four=[p, q], eight=eight, delayed_to_three=[A, B],
                unseparated=[X, Y])


def quantize(u, s, b):
    out = []
    for v in blocks(u, s):
        for j in range(0, s, b):
            p = v[j:j+b]
            out.extend([sum(p)/len(p)]*len(p))
    return tuple(out)


def stability():
    counts = Counter()
    for n in (4, 8, 12, 16):
        for u in (tuple(Q(i % 2) for i in range(n)),
                  tuple(Q((i*i+3*i+1) % 17, 16) for i in range(n)),
                  tuple(Q(i == 1) for i in range(n)),
                  tuple(Q(1, 2)+Q(min(i, n-i)-n//4, n*n) for i in range(n))):
            for lam in (Q(1, 8), Q(1, 2), Q(1)):
                T = 6
                fine = path(u, T, lam)
                for a, b in zip(fine, fine[1:]):
                    energy_check(a, b, lam)
                for a, b in zip(fine, fine[1:]):
                    f2 = path(means(a, 2), 1, lam/2)[-1]
                    f4 = path(means(a, 4), 1, lam/4)[-1]
                    d1 = diff(means(b, 2), f2)
                    d2 = diff(means(f2, 2), f4)
                    assert diff(means(b, 4), f4) == tuple(x+y for x, y in zip(means(d1, 2), d2))
                    assert sum(d1) == sum(d2) == 0
                    counts["two_levels"] += 1
                for s in range(2, n//2+1):
                    if n % s:
                        continue
                    m = n//s
                    mu = sum(u)/n
                    U = means(u, s)
                    coarse = path(U, T, lam/s)
                    for t, (a, b) in enumerate(zip(fine, coarse)):
                        x, y = means(a, s), b
                        A = Q(n-s, n*s)*(1-kappa(n, mu, lam))**t*energy(u)
                        B = Q(m-1, m)*(1-kappa(m, mu, lam/s))**t*energy(U)
                        assert all((v-mu)**2 <= A for v in x)
                        assert all((v-mu)**2 <= B for v in y)
                        # Equivalent to the square-root bound, using rational comparisons.
                        gap = max((v-w)**2 for v, w in zip(x, y))-A-B
                        assert gap <= 0 or gap**2 <= 4*A*B
                        counts["fine_coarse"] += 1
                    for width in range(1, s+1):
                        v = quantize(u, s, width)
                        assert means(v, s) == U
                        for a, b in zip(fine, path(v, T, lam)):
                            assert max(map(abs, diff(means(a, s), means(b, s)))) <= Q(width, 2*s)
                            counts["restart"] += 1
    return counts


def main():
    binary = tuple(map(Q, (0, 1)))
    ternary = (Q(0), Q(1, 2), Q(1))
    alphabet_checks = []
    for alpha, s, lam, ok in (
            (binary, 11, LAMBDA, True), (binary, 6, Q(1), True),
            (ternary, 7, LAMBDA, False), (ternary, 6, Q(1), True),
            (tuple(Q(i, 5) for i in (1, 2, 3, 4)), 5, LAMBDA, False),
            (tuple(Q(i, 9) for i in (1, 2, 5, 7)), 5, LAMBDA, False),
            (tuple(Q(i, 16) for i in (2, 5, 9, 14)), 5, LAMBDA, True),
            (tuple(Q(i, 25) for i in (1, 5, 11, 23)), 5, LAMBDA, True)):
        result = test_alphabet(alpha, s, lam)
        assert result["accepted"] == ok
        alphabet_checks.append(dict(alphabet=alpha, step=lam, **result))
    tests = [classify(*args) for args in (
        (12, 3, binary, LAMBDA, True), (12, 6, binary, LAMBDA, True),
        (8, 4, ternary, Q(1), True), (8, 4, ternary, LAMBDA, False))]
    data = dict(kernel_sha256=DIGEST, alphabets=alphabet_checks, classes=tests,
                witnesses=witnesses(), propagation=stability(), work=work)
    print(json.dumps(data, indent=2, default=str, sort_keys=True))


if __name__ == "__main__":
    main()
