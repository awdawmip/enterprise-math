"""An online policy for all f in R5's fifth chamber. See README.md for the proof.

read(k) returns a 256-bit integer. Bit h says the single scalar just returned
at price k belongs to the honest closed interval for h. Zero is admissible.
These are actual masks or conservative supersets within the certified supports.
The callback has no argument exposing the true hypothesis or error locations.
"""

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def discount(f):
    return 208 * f // 46009


def cost(f):
    return 735 + 950 * f - discount(f)


X, A, B = 2, 8, 1
ALL = (1 << 256) - 1
NIBBLE = (1 << 16) - 1
HIGH = {
    223: tuple(sum(1 << h for h in range(256) if h >> 6 == g) for g in range(4)),
    296: tuple(sum(1 << h for h in range(256) if (h >> 4) & 3 == j) for j in range(4)),
}
LOW = tuple(sum(1 << h for h in range(i, 256, 16)) for i in range(16))
XB = LOW[X] | LOW[B]


def support(centers, tau, y):
    """Use exact numbers, e.g. integers or fractions.Fraction, for this adapter."""
    return sum(1 << h for h, n in enumerate(centers) if abs(y - 2 * n) <= tau)


def _high(ask, price, budget):
    counts = [0] * 4
    assert budget >= 0
    calls = 0
    while True:
        mask = ask(price)
        calls += 1
        assert sum(bool(mask & group) for group in HIGH[price]) <= 1
        for i, group in enumerate(HIGH[price]):
            if not mask & group:
                counts[i] += 1
        live = [i for i, e in enumerate(counts) if e <= budget]
        assert live, "no admissible history"
        if len(live) == 1:
            i = live[0]
            assert calls <= budget + 1 + counts[i]
            return i, counts[i]


def _tail(ask, base, credits, remaining, extra=0, slack=0):
    """Invariant: total <= remaining + 1 + extra. Available cost is
    215*remaining + slack, with an extra constraint if extra > 0.
    """
    while True:
        live = {i for i, val in enumerate(credits) if val > 0}
        assert live, "no admissible history"
        if len(live) == 1:
            return base + next(iter(live))
        assert sum(credits) <= remaining + 1 + extra
        if extra:
            assert credits[X] >= extra and credits[B] >= extra
            assert 214 * extra + credits[A] <= remaining + slack
        if extra and live == {X, B}:
            # Keep both credits until one dies. One 214 response can
            # preserve at most one of them.
            steps = credits[X] + credits[B] - 1
            assert 214 * steps <= 215 * remaining + slack
            for _ in range(steps):
                hit = ask(214) >> base
                assert not ((hit >> X) & 1 and (hit >> B) & 1)
                for i in (X, B):
                    if not (hit >> i) & 1:
                        credits[i] -= 1
                if not credits[B] or not credits[X]:
                    assert credits[B] or credits[X], "no admissible history"
                    return base + (X if credits[X] else B)
            raise AssertionError("pair did not resolve")
        if extra:
            use_b = live == {X, A, B}
        else:
            # At 215, the only non-singleton class is {X,B}.
            use_b = live != {X, B}
        price = 215 if use_b else 214
        assert remaining >= 1
        hit = ask(price) >> base
        missed = {i for i in live if not (hit >> i) & 1}
        assert missed
        for i in missed:
            credits[i] -= 1
        remaining -= 1
        if extra and len(missed) >= 2:
            extra -= 1
        elif extra:
            assert missed == {A}


def identify(f, read):
    """Return h on every allowed history. A contradicting history may abort."""
    assert type(f) is int and f >= 0
    paid = 0

    def ask(k):
        nonlocal paid
        paid += k
        assert paid <= cost(f)
        mask = read(k)
        assert type(mask) is int and 0 <= mask <= ALL
        return mask

    j, e = _high(ask, 296, f)
    r = f - e
    d = discount(r)
    m = (d + 7) // 8
    # Low hits can be collected before g is known. A low query used
    # here has at most one hit within each possible block (g,j).
    counts = [[0] * 16 for _ in range(4)]
    used = 0

    def record(mask):
        nonlocal used
        used += 1
        for g in range(4):
            h0 = 64 * g + 16 * j
            local = (mask >> h0) & NIBBLE
            assert local.bit_count() <= 1
            if local:
                counts[g][local.bit_length() - 1] += 1

    z = 0
    if d:
        for _ in range(212 * d + 1):
            mask = ask(216)
            z += bool(mask & LOW[A])
            record(mask)
    switch = d > 0 and z >= m
    if switch:
        singles = shared = 0
        while singles + 8 * shared < d:
            mask = ask(215)
            if mask & XB:
                assert not mask & LOW[A]
                shared += 1
            else:
                singles += 1
                record(mask)
        guaranteed = shared
    else:
        for _ in range(d):
            mask = ask(216)
            z += bool(mask & LOW[A])
            record(mask)
        guaranteed = z
    g, t = _high(ask, 223, r - guaranteed)
    base = 64 * g + 16 * j
    R = r + 1 - t
    if switch or 208 * t + 223 * z >= d:
        while used < R:
            record(ask(216))
        credits = [max(0, R - used + n) for n in counts[g]]
        return _tail(ask, base, credits, R - 1)
    assert d and used == 213 * d + 1 and used <= R - d
    while used < R - d:
        record(ask(216))
    credits = counts[g][:]
    both = 0
    for _ in range(d):
        local = (ask(215) >> base) & NIBBLE
        assert local.bit_count() <= 1 or local == (1 << X) | (1 << B)
        both += local.bit_count() == 2
        for i in range(16):
            credits[i] += (local >> i) & 1
    return _tail(ask, base, credits, R - 1, both, z)
