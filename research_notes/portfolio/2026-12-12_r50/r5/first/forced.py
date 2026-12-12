"""First-action values for R5. Callback and bit numbering follow ../policy.py."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from policy import A, B, LOW, NIBBLE, X, XB, _high, _tail, cost, identify


def bounds(f, k):
    assert type(f) is int and f >= 0 and type(k) is int and 214 <= k <= 314
    T = 735 + 950 * f
    if k == 214:
        val = T + 213 - (208 * f + 215) // 46009
    elif k == 215:
        val = T + max(0, 213 - f) - max(0, (208 * f - 215) // 46009)
    elif 216 <= k <= 218:
        val = cost(f) + k - 216
    elif 219 <= k <= 221:
        return cost(f) + k - 216, cost(f) + k
    elif 223 <= k <= 290:
        val = cost(f) + k - 223
    elif 296 <= k <= 312:
        val = cost(f) + k - 296
    else:
        val = cost(f) + k
    return val, val


def first_choices(f):
    extra = [215] if f >= 213 and 208 * f % 46009 >= 215 else []
    return extra + [216, 223, 296]


def identify_first(f, k, read):
    """Meet bounds(f,k)[1]. For 219..221 this upper bound discards the reply."""
    limit = bounds(f, k)[1]
    paid = 0

    def ask(price):
        nonlocal paid
        paid += price
        assert paid <= limit
        return read(price)

    initial = ask(k)
    if k >= 216:
        # Commute one observation to the front. It is used exactly once.
        delayed = (216 if k <= 218 else 223 if 223 <= k <= 290 else
                   296 if 296 <= k <= 312 else None)
        if delayed is None:
            return identify(f, ask)

        def restore(price):
            nonlocal delayed
            if delayed == price:
                delayed = None
                return initial
            return ask(price)

        answer = identify(f, restore)
        assert delayed is None
        return answer

    j, e = _high(ask, 296, f)
    if e:
        # Repeat only the two lower stages of the original policy. The
        # already known j value can be supplied at zero further expense.
        group = sum(1 << h for h in range(256) if h >> 4 & 3 == j)
        return identify(f - e, lambda p: group if p == 296 else ask(p))

    a_first = k == 214
    d = (1 + (208 * f + 215) // 46009 if a_first else
         max(0, (208 * f - 215) // 46009))
    small = d <= int(a_first)
    w = 0 if small else 213 * (d - 1) if a_first else 213 * d + 1
    n = max(0, w - d)
    threshold = (d + 7) // 8
    counts = [[0] * 16 for _ in range(4)]
    used = 0
    waiting = not a_first

    def ask_b():
        nonlocal waiting
        if waiting:
            waiting = False
            return initial
        return ask(215)

    def record(mask):
        nonlocal used
        used += 1
        for g in range(4):
            hit = (mask >> (64 * g + 16 * j)) & NIBBLE
            assert hit.bit_count() <= 1
            if hit:
                counts[g][hit.bit_length() - 1] += 1

    def more_p(number):
        z = 0
        for _ in range(number):
            mask = ask(216)
            z += bool(mask & LOW[A])
            record(mask)
        return z

    z = more_p(n)
    switch = not small and z >= threshold
    if switch:
        singles = shared = 0
        while singles + 8 * shared < d:
            mask = ask_b()
            if mask & XB:
                shared += 1
            else:
                singles += 1
                record(mask)
        guaranteed = shared
    else:
        z += more_p(w - n)
        guaranteed = z
    g, t = _high(ask, 223, f - guaranteed)
    R, base = f + 1 - t, 64 * g + 16 * j
    if not small and (switch or R <= w or 208 * t + 223 * z >= d + 215 * int(waiting)):
        more_p(max(0, R - used))
        credits = [max(0, R - used + v) for v in counts[g]]
        return _tail(ask, base, credits, R - 1)

    b_total = 1 if small else d
    assert R - b_total >= used
    more_p(R - b_total - used)
    credits = counts[g][:]
    both = 0
    for _ in range(b_total):
        hit = (ask_b() >> base) & NIBBLE
        both += hit.bit_count() == 2
        for i in range(16):
            credits[i] += hit >> i & 1
    if a_first:
        for i in range(16):
            if not (initial >> (base + i)) & 1:
                credits[i] = max(0, credits[i] - 1)
        both = max(0, both - 1)
    if small and both:
        live = {i for i, v in enumerate(credits) if v}
        if live == {X, B}:
            return _tail(ask, base, credits, R - 1, 1, 1 + 208 * t + max(0, 213 - f))
        assert len(live) >= 3
        hit = ask(216) >> base
        for i in live:
            if not (hit >> i) & 1:
                credits[i] -= 1
        return _tail(ask, base, credits, R - 2)
    return _tail(ask, base, credits, R - 1, both, z)
