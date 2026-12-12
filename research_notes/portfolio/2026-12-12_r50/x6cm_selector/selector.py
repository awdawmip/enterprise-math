"""Finite-prefix algorithm. The exact general rule has no practical runtime guarantee."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import count
from math import prod
from pathlib import Path

import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O.")

SOURCE = Path(__file__).resolve().parents[1]/"x6cm_global"/"verify.py"
assert sha256(SOURCE.read_bytes()).hexdigest() == "bcfabb47d51cdb982437c031adcc7c8c9f1400bede1d06a99a496c82b97c3fef"
spec = spec_from_file_location("x6cm_mixed", SOURCE)
base = module_from_spec(spec)
spec.loader.exec_module(base)
balls, flags, c, LOCKS = base.balls, base.flags, base.c, base.LOCKS


@lru_cache(None)
def factors(n):
    """Trial division. No probable-prime oracle on the unbounded selection path."""
    assert isinstance(n, int) and n >= 1
    result, d = [], 2
    while d*d <= n:
        e = 0
        while n % d == 0:
            e += 1
            n //= d
        if e:
            result.append((d, e))
        d += 1 if d == 2 else 2
    if n > 1:
        result.append((n, 1))
    return tuple(result)


def degree(p):
    """p is supplied by factors()."""
    return 1 if p == 7 else next(i for i in (1, 2, 3, 6) if pow(p, i, 7) == 1)


def tuples(p, size):
    """Lexicographic tuples without preallocating the whole range of residues."""
    if not size:
        yield ()
    else:
        for a in range(p):
            for rest in tuples(p, size-1):
                yield (a,) + rest


def projective(p, dim):
    for i in range(dim):
        for rest in tuples(p, dim-i-1):
            yield (0,)*i + (1,) + rest


def first_factor(p):
    """First monic factor in the pinned low-to-high coefficient order."""
    assert p != 7
    f = degree(p)
    if f == 6:
        return (1,)*7
    # Every factor has degree f. For f>1 the product of conjugate roots is 1.
    initial = range(1, p) if f == 1 else (((-1)**f) % p,)
    for a in initial:
        for rest in tuples(p, f-1):
            coeff = (a,) + rest + (1,)
            remainder = [1]*7
            for j in range(6-f, -1, -1):
                t = remainder[j+f]
                for i, b in enumerate(coeff):
                    remainder[j+i] = (remainder[j+i]-t*b) % p
            if not any(remainder):
                return coeff
    raise AssertionError("Missing factor of Phi_7")


@lru_cache(None)
def prime_ideal(p):
    if p == 7:
        return flags.hnf(sp.eye(6)-c.U)
    g = sum((a*c.U**i for i, a in enumerate(first_factor(p))), sp.zeros(6))
    A = flags.hnf((p*sp.eye(6)).row_join(g))
    assert A.det() == p**degree(p) and c.integral(A.inv()*c.U*A)
    return A


@lru_cache(None)
def power(p, r):
    A = sp.eye(6)
    for _ in range(r):
        A = c.ideal_product(A, prime_ideal(p))
    assert A.det() == p**(r*degree(p))
    return A


@lru_cache(None)
def block_data(p, r):
    A, B = power(p, r), power(p, r+1)
    inv = A.inv()
    U = inv*c.U*A
    Q = flags.nullspace_mod((inv*B).T, p)
    assert c.integral(U) and Q.rows == degree(p)
    return A, inv, U, Q


@lru_cache(maxsize=30000)
def reduced(p, rows):
    """Unique row echelon coordinates over F_p."""
    if not rows:
        return ()
    a = [[int(x) % p for x in row] for row in rows]
    h = 0
    for j in range(len(a[0])):
        i = next((i for i in range(h, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[h], a[i] = a[i], a[h]
        inv = pow(a[h][j], -1, p)
        a[h] = [x*inv % p for x in a[h]]
        for i in range(len(a)):
            if i != h and a[i][j]:
                t = a[i][j]
                a[i] = [(x-t*y) % p for x, y in zip(a[i], a[h])]
        h += 1
    return tuple(tuple(row) for row in a[:h])


@lru_cache(maxsize=30000)
def rows_for(z, p, r, s):
    _, inv, U, Q = block_data(p, r)
    v = inv*sp.Matrix(z)
    if not c.integral(v):
        return None
    rows = []
    for _ in range(s):
        rows.append(tuple(int(x) % p for x in Q*v))
        v = U*v
    return reduced(p, tuple(rows))


def passes(p, seed, rows):
    return all(not balls.dot(seed, row) % p for row in rows)


def max_Q(threshold):
    """Largest nonnegative integer Q with Q**3 strictly below a positive rational."""
    u = F(threshold)
    return int(sp.integer_nthroot((u.numerator-1)//u.denominator, 3)[0])


@lru_cache(None)
def forbidden(key):
    p, r = key
    f = degree(p)
    assert f > 1
    if p**(f-1) < 6**6:
        return frozenset()
    out = set()
    for s in range(1, f):
        qmax = max_Q(F(p**(r*f+s), 42**3))
        for z in balls.ball(qmax):
            rows = rows_for(z, p, r, s)
            if rows is None:
                continue
            assert len(rows) == s  # A deeper ideal cannot contain this short vector.
            kernel = flags.nullspace_mod(sp.Matrix(rows), p)
            assert kernel.shape == (f-s, f)
            basis = c.imat(kernel)
            for coefs in projective(p, f-s):
                seed = balls.tag(tuple(balls.dot(coefs, col) for col in zip(*basis)), p)
                assert passes(p, seed, rows)
                out.add(seed)
    return frozenset(out)


@lru_cache(None)
def good_size(key):
    p, _ = key
    n = balls.projective_size(p, degree(p))
    g = n-len(forbidden(key))
    assert 128*g >= 123*n
    return g


def choices(key):
    p, _ = key
    bad = forbidden(key)
    for seed in projective(p, degree(p)):
        if seed not in bad:
            yield seed


@lru_cache(maxsize=30000)
def fraction(key, rows):
    """Base mass before fixing additional prefix blocks."""
    p, _ = key
    full = balls.projective_size(p, degree(p)-len(rows))
    reject = sum(passes(p, seed, rows) for seed in forbidden(key))
    assert 0 <= full-reject <= good_size(key)
    return F(full-reject, good_size(key))


def witness(n, z):
    """One conjunction of conditions on mutable blocks, after applying all four locks."""
    event = []
    for p, j in factors(n):
        r, s = divmod(j, degree(p))
        rows = rows_for(z, p, r, s)
        if rows is None:
            return None
        if not rows:
            continue
        key = (p, r)
        if key in LOCKS:
            if not passes(p, LOCKS[key], rows):
                return None
        elif not fraction(key, rows):
            return None
        else:
            event.append((key, rows))
    return tuple(event)


@lru_cache(maxsize=30000)
def meet(first, second):
    """Intersect the actual conditions, including exclusions from each good set."""
    out = dict(first)
    for key, rows in second:
        p, _ = key
        combined = reduced(p, out[key]+rows) if key in out else rows
        if not fraction(key, combined):
            return None
        out[key] = combined
    return tuple(sorted(out.items()))


def nonzero(poly):
    return {event: coeff for event, coeff in poly.items() if coeff}


def union_poly(events):
    """Exact Boolean union via I(A union B)=I(A)+I(B)-I(A)I(B)."""
    if () in events:
        return {(): 1}
    state = {}
    for term in sorted(events):
        out = defaultdict(int, state)
        out[term] += 1
        for prior, weight in state.items():
            joint = meet(term, prior)
            if joint is not None:
                out[joint] -= weight
        state = nonzero(out)
    return state


def count_poly(k, B, u, starts=None):
    X = 2**k
    total = defaultdict(int)
    source = range(X, 2*X) if starts is None else starts
    for n in source:
        assert X <= n < 2*X
        events = set()
        for b in range(1, B+1):
            for z in balls.ball(max_Q(X*u*b)):
                event = witness(n*b, z)
                if event is not None:
                    events.add(event)
        for key, coeff in union_poly(events).items():
            total[key] += coeff
    return nonzero(total)


def mean(poly, prefix):
    """The prefix is additional to LOCKS. The latter were applied at witness creation."""
    total = F(0)
    for event, weight in poly.items():
        value = F(weight)
        for key, rows in event:
            if key in prefix:
                if not passes(key[0], prefix[key], rows):
                    value = F(0)
                    break
            else:
                value *= fraction(key, rows)
        total += value
    return total


def square_deviation(poly, y):
    # First form the conditional mean under the four-lock base, independently of
    # any later selection of large primes. Only then square and average on prefixes.
    centered = defaultdict(int, poly)
    for event, weight in poly.items():
        small = tuple((key, rows) for key, rows in event if key[0] <= y)
        mass = prod(fraction(key, rows) for key, rows in event if key[0] > y)
        centered[small] -= weight*mass
    out = defaultdict(int)
    entries = list(nonzero(centered).items())
    for i, (a, w) in enumerate(entries):
        out[a] += w*w
        for b, v in entries[:i]:
            joint = meet(a, b)
            if joint is not None:
                out[joint] += 2*v*w
    return nonzero(out)


def tail(K):
    assert K >= 1
    return F(32, 2**16-1)*(F(1, 2**(16*K))+F(1, K**93))


@lru_cache(None)
def loss_poly(K):
    total = defaultdict(int)
    for k in range(2, K+1):
        X = 2**k
        for H in range(1, K+1):
            y = k**(20*H+100)
            if 2*X <= y:
                break
            J = (k**H).bit_length()-1
            scale = F(k**(2*H+4), X**2)
            for j in range(J+1):
                for i in range(-J, J+1):
                    poly = count_poly(k, 2**j, F(2)**i)
                    for event, coeff in square_deviation(poly, y).items():
                        total[event] += scale*coeff
    return nonzero(total)


def next_blocks():
    for n in count(2):
        terms = factors(n)
        if len(terms) == 1:
            p, j = terms[0]
            f = degree(p)
            if f > 1 and j % f == 1 and (p, j//f) not in LOCKS:
                yield n, (p, j//f)


def best_choice(poly, prefix, key):
    fixed = defaultdict(int)
    for event, coeff in poly.items():
        saved = ()
        for other, rows in event:
            if other == key:
                saved = rows
            elif other in prefix:
                if not passes(other[0], prefix[other], rows):
                    coeff = F(0)
                    break
            else:
                coeff *= fraction(other, rows)
        fixed[saved] += coeff
    fixed = nonzero(fixed)
    if not any(fixed):
        return next(choices(key)), F(fixed.get((), 0))
    best, minimum = None, None
    for seed in choices(key):
        value = sum((x for rows, x in fixed.items() if passes(key[0], seed, rows)), F(0))
        if minimum is None or value < minimum:
            best, minimum = seed, value
    assert best is not None
    return best, minimum


def selection():
    """Yield the successive blocks of one computable table. No persistent state changes."""
    prefix, mass = {}, F(1)
    for t, (n, key) in enumerate(next_blocks(), 1):
        mass /= good_size(key)
        epsilon = F(1, 2**(t+2))
        K = next(j for j in count(1) if tail(j) <= epsilon*mass)
        poly = loss_poly(K)
        selected, minimum = best_choice(poly, prefix, key)
        assert 0 <= minimum <= mean(poly, prefix)
        prefix[key] = selected
        yield dict(first_index=n, key=key, seed=selected, good=good_size(key),
                   mass=mass, K=K, minimum=minimum)


def selected_lattice(n):
    """Compute the HNF lattice at a single index from the same prefix rule."""
    assert isinstance(n, int) and n > 0
    needed, parts = set(), []
    for p, j in factors(n):
        r, s = divmod(j, degree(p))
        parts.append((p, j, r, s))
        if s and (p, r) not in LOCKS:
            needed.add((p, r))
    picked = LOCKS.copy()
    stream = selection()
    while needed:
        step = next(stream)
        key = step["key"]
        picked[key] = step["seed"]
        needed.discard(key)
    ans = sp.eye(6)
    for p, j, r, s in parts:
        if s:
            A, _, U, Q = block_data(p, r)
            first = sp.Matrix([picked[p, r]])*Q
            orbit = sp.Matrix.vstack(*(first*U**i for i in range(s)))
            part = flags.hnf(A*flags.modular_kernel(orbit, p))
        else:
            part = power(p, r)
        ans = flags.intersect(ans, part)
    assert ans.det() == n
    return ans
