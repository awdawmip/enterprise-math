"""Exact forced first price and an online policy on the full R5 chamber.

Use integer or exact rational tau. A read(k) callback returns the 256-bit
support of a single scalar at that price. See ../policy.py for bit order.
"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "first")]
from forced import bounds, identify_first
from policy import A, ALL, B, HIGH, LOW, NIBBLE, X, XB, _high, _tail, discount, identify


L = 25845652773852463277015040000
U = 58182461585441404127941754880
TAU_219 = 53550705027838197293383680000
TAU_221 = 50203785963598309962547200000
PAIR = (1 << X) | (1 << B)
ZERO_X = 1 | (1 << X)


def ordinary_offset(f):
    return max(214 - 2 * f, -discount(f))


def ab_offset(f):
    late = f // 24
    return max(-discount(f), 214 - 2 * f + late + int(f in (1, 2)))


def forced_value(f, k, tau):
    assert type(f) is int and f >= 0 and type(k) is int and 214 <= k <= 314
    assert L <= tau < U
    if k not in (219, 220, 221):
        return bounds(f, k)[0]
    val = k + 519 * (f + 1) + 431 * f
    if k == 219 and tau < TAU_219:
        return val - discount(f)
    if k <= 220:
        return val + ordinary_offset(f)
    change = ab_offset(f)
    if tau >= TAU_221:
        change = max(change, 213 - f)
    return val + change


def _local(mask, base):
    return mask >> base & NIBBLE


def _add(credits, hit):
    while hit:
        bit = hit & -hit
        credits[bit.bit_length() - 1] += 1
        hit -= bit


def _perfect(ask, base, number, credits):
    assert number >= 0
    for _ in range(number):
        hit = _local(ask(216), base)
        assert hit.bit_count() <= 1
        _add(credits, hit)


def _support(credits):
    return sum(1 << i for i, c in enumerate(credits) if c)


def _step(ask, base, credits, k):
    reply = _local(ask(k), base)
    for i, c in enumerate(credits):
        if c and not (reply >> i) & 1:
            credits[i] -= 1


def _separated(ask, base, credits, budget):
    """All live pairs are separated by 214, top two credits sum to <= budget+1."""
    while True:
        alive = _support(credits)
        assert alive
        if alive.bit_count() == 1:
            return base + alive.bit_length() - 1
        assert sum(sorted(credits)[-2:]) <= budget + 1
        _step(ask, base, credits, 214)
        budget -= 1


def _bonuses(ask, base, credits, anchor, budget, smaller):
    """Spend <= max(214*budget, 216+215*smaller) in an anchored endgame."""
    alive = _support(credits)
    if alive & ~anchor == 0:
        return _separated(ask, base, credits, budget)
    assert alive.bit_count() >= 3
    _step(ask, base, credits, 216)
    assert sum(credits) <= smaller + 1
    return _tail(ask, base, credits, smaller)


def _resume(ask, j, budget, stored=()):
    """Use only the two remaining levels of the unrestricted policy.

    Prepaid replies satisfy the 216 support conditions used by that policy.
    If the list exceeds its first batch, that whole batch avoided A.
    """
    group = HIGH[296][j]
    i = 0

    def feed(k):
        nonlocal i
        if k == 296:
            return group
        if i < len(stored):
            assert k == 216
            i += 1
            return stored[i - 1]
        return ask(k)

    answer = identify(budget, feed)
    assert i == len(stored)
    return answer


def _ordinary(ask, f, j, initial, selected, S):
    """Initial S avoids X,B. Every 215 reply that hits S is locally single."""
    d = discount(f)
    stored = []
    for _ in range(d):
        mask = ask(215)
        if not mask & initial:
            return _resume(ask, j, f - 1, stored)
        assert not mask & XB
        stored.append(mask)
    g, m = _high(ask, 223, f)
    base, r = 64 * g + 16 * j, f - m
    counts = [0] * 16
    for mask in stored:
        _add(counts, _local(mask, base))
    if d > r:
        credits = [max(0, r + 1 - d + x) for x in counts]
        return _tail(ask, base, credits, r)
    t = d
    if g // 2 == selected:
        while t < r:
            hit = _local(ask(215), base)
            if not hit & S:
                break
            assert hit.bit_count() == 1
            _add(counts, hit)
            t += 1
        if t == r:
            _add(counts, S)
            return _separated(ask, base, counts, r + 1)
    _perfect(ask, base, r - t, counts)
    return _tail(ask, base, counts, r - 1)


def _finish_b(ask, base, f, m, v, s, miss, d):
    """The first 215, then v perfect and s cheap replies matched B."""
    r = f - m
    if r <= v + s:
        return base + B
    # All competitors have capacity at most r-v-s. Only B has R.
    R = r + 1 - int(miss)
    count = R - (r - v - s)
    credits = [0] * 16
    credits[B] = count
    if not miss and d <= 9:
        _perfect(ask, base, R - count, credits)
        assert credits[B]
        live = _support(credits)
        if live.bit_count() <= 2:
            return _separated(ask, base, credits, r)
        _step(ask, base, credits, 216)
        return _tail(ask, base, credits, r - 2)

    need = max(0, d - 9 - 208 * m - (2 * s if miss else 0))
    if need:
        assert 213 * need + 1 <= count <= R - need
    _perfect(ask, base, R - count - need, credits)
    shared = 0
    for _ in range(need):
        hit = _local(ask(215), base)
        _add(credits, hit)
        shared += hit == PAIR
    return _tail(ask, base, credits, R - 1, shared)


def _b_path(ask, f, j, selected):
    """The initial 215 reply matched B in the selected half."""
    d = discount(f)
    votes = []
    wanted = LOW[B] & (HIGH[223][2 * selected] | HIGH[223][2 * selected + 1])
    if not d:
        # Even if one global error is later proved, at least f votes are needed.
        votes = [ask(223) for _ in range(f)]
        clear = all(v == votes[0] for v in votes) and bool(votes[0] & wanted)
        t = max(1, (216 - f - ab_offset(f)) // 2) if clear else 1
        v = 0
    elif d <= 9:
        t = v = (d + 2) // 2
    else:
        t, v = 112, 213 * (d - 9) + 1
    stored = []
    for _ in range(v):
        reply = ask(216)
        if not reply & wanted:
            return _resume(ask, j, f - 1, stored)
        assert not reply & LOW[A]
        stored.append(reply)
    s = 0
    while s < t:
        if not ask(214) & wanted:
            break
        s += 1
    miss = s < t
    take = iter(votes)
    g, m = _high(lambda k: _vote(take, ask, k), 223, f - int(miss))
    assert next(take, None) is None
    base, r = 64 * g + 16 * j, f - m
    if g // 2 != selected:
        # Discard even the 214 replies. The first two and v perfect
        # replies all reject this half, including cross-half edge cases.
        assert r >= v + 2
        R = r - v - 1
        credits = [0] * 16
        _perfect(ask, base, R, credits)
        return _tail(ask, base, credits, R - 1)
    return _finish_b(ask, base, f, m, v, s, miss, d)


def _vote(votes, ask, k):
    reply = next(votes, None)
    return ask(k) if reply is None else reply


def _ab(ask, f, j, initial, selected, S):
    """A possible 221 support with A and B, but never X."""
    first = ask(215)
    if not first & initial:
        return _resume(ask, j, f - 1)
    if first & initial & LOW[B]:
        return _b_path(ask, f, j, selected)
    assert not first & XB
    delta = ab_offset(f)
    t = max(1, 214 - f - delta, 1 - delta)
    stored = [first]
    while len(stored) < t:
        mask = ask(215)
        if not first & initial & mask:
            if discount(f - 1):
                return _resume(ask, j, f - 1, stored[1:])
            g, m = _high(ask, 223, f - 1)
            base, R = 64 * g + 16 * j, f - m
            u = len(stored) - 1
            credits = [0] * 16
            for reply in stored[1:]:
                _add(credits, _local(reply, base))
            _perfect(ask, base, max(0, R - u), credits)
            credits = [max(0, x + min(0, R - u)) for x in credits]
            return _tail(ask, base, credits, R - 1)
        assert not mask & XB
        stored.append(mask)
    g, m = _high(ask, 223, f)
    base, r = 64 * g + 16 * j, f - m
    credits = [0] * 16
    for reply in stored:
        _add(credits, _local(reply, base))
    if t > r:
        credits = [max(0, r + 1 - t + x) for x in credits]
        return _tail(ask, base, credits, r)
    _perfect(ask, base, r - t, credits)
    # Grant S even if the final half differs from the initially supported half.
    _add(credits, S)
    return _bonuses(ask, base, credits, S, r + 1, r - 1)


def _x_tail(ask, base, credits, R, extra=0, slack=0):
    """One additional unit shared between 0 and X, on top of the usual tail."""
    if sum(credits) <= R + extra:
        return _tail(ask, base, credits, R - 1, extra, slack)
    assert sum(credits) == R + 1 + extra
    alive = _support(credits)
    assert alive & ZERO_X == ZERO_X
    if not extra:
        if alive == ZERO_X:
            return _separated(ask, base, credits, R)
        q = 215 if alive == (ZERO_X | (1 << A)) else 214
        _step(ask, base, credits, q)
        return _tail(ask, base, credits, R - 2)
    assert credits[X] >= extra + 1 and credits[B] >= extra
    if alive == (ZERO_X | PAIR):
        return _separated(ask, base, credits, R + extra - 1)
    old = sum(credits)
    _step(ask, base, credits, 215)
    extra -= int(old - sum(credits) >= 3)
    return _tail(ask, base, credits, R - 2, extra, slack)


def _x_zero(ask, f, j):
    """The 221 support {0,X} occurs only in the upper subinterval."""
    d = discount(f)
    if not d:
        g, m = _high(ask, 223, f)
        base, r = 64 * g + 16 * j, f - m
        credits = [0] * 16
        _add(credits, ZERO_X)
        if not r:
            return _separated(ask, base, credits, 1)
        hit = _local(ask(215), base)
        _add(credits, hit)
        _perfect(ask, base, r - 1, credits)
        anchor = ZERO_X | (PAIR if hit == PAIR else 0)
        return _bonuses(ask, base, credits, anchor, r + 1, r - 1)

    # Use the initial double reply in place of a 216 with no A hit.
    # Conservatively grant both 0 and X in every final slice.
    stored = [LOW[0] | LOW[X]]
    z = 0
    for _ in range(212 * d):
        mask = ask(216)
        z += bool(mask & LOW[A])
        stored.append(mask)
    switch = z >= (d + 7) // 8
    if switch:
        b = c = 0
        while b + 8 * c < d:
            mask = ask(215)
            if mask & XB:
                c += 1
            else:
                b += 1
                stored.append(mask)
        guaranteed = c
    else:
        for _ in range(d):
            mask = ask(216)
            z += bool(mask & LOW[A])
            stored.append(mask)
        guaranteed = z
    g, m = _high(ask, 223, f - guaranteed)
    R, base = f + 1 - m, 64 * g + 16 * j
    credits = [0] * 16
    for mask in stored:
        _add(credits, _local(mask, base))
    used = len(stored)
    if switch or 208 * m + 223 * z >= d:
        _perfect(ask, base, max(0, R - used), credits)
        credits = [max(0, x + min(0, R - used)) for x in credits]
        return _x_tail(ask, base, credits, R)
    assert R - d >= used
    _perfect(ask, base, R - d - used, credits)
    shared = 0
    for _ in range(d):
        hit = _local(ask(215), base)
        _add(credits, hit)
        shared += hit == PAIR
    return _x_tail(ask, base, credits, R, shared, z)


def identify_forced(f, k, tau, read):
    """No access to the true label, history type or remaining true error count."""
    limit = forced_value(f, k, tau)
    if k not in (219, 220, 221):
        return identify_first(f, k, read)
    paid = 0

    def ask(q):
        nonlocal paid
        paid += q
        assert paid <= limit, (f, k, paid, limit, q)
        reply = read(q)
        assert type(reply) is int and 0 <= reply <= ALL
        return reply

    initial = ask(k)
    selected = int(bool(initial >> 128))
    S = _local(initial, 128 * selected)
    assert all(_local(initial, base) == (S if base // 128 == selected else 0)
               for base in range(0, 256, 16))
    if S.bit_count() <= 1:
        # Singletons satisfy all support properties of 216.
        waiting = True

        def restore(price):
            nonlocal waiting
            if waiting and price == 216:
                waiting = False
                return initial
            return ask(price)

        h = identify(f, restore)
        assert not waiting
        return h

    j, e = _high(ask, 296, f)
    if e:
        return _resume(ask, j, f - e)
    if f == 0 or (k == 221 and f == 1):
        g, m = _high(ask, 223, f)
        base = 64 * g + 16 * j
        credits = [0] * 16
        _add(credits, S)
        if f == m:
            return _separated(ask, base, credits, 1)
        hit = _local(ask(216), base)
        _add(credits, hit)
        if hit & ~S:
            return _one(ask, base, credits)
        return _separated(ask, base, credits, 2)
    if not S & PAIR:
        return _ordinary(ask, f, j, initial, selected, S)
    assert k == 221
    if S & (1 << X):
        assert S == ZERO_X
        return _x_zero(ask, f, j)
    assert S & (1 << B) and S & (1 << A)
    return _ab(ask, f, j, initial, selected, S)


def _one(ask, base, credits):
    assert max(credits) == 1
    _step(ask, base, credits, 216)
    return _tail(ask, base, credits, 0)
