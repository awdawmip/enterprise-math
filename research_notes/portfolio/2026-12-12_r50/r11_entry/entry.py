"""Exact full-field entry from count vectors and fixed-date reachability witnesses."""
import hashlib
import importlib.util
import json
from collections import Counter
from pathlib import Path


if not __debug__:
    raise RuntimeError("the inherited physical kernel requires assertions")
BASE = Path(__file__).resolve().parent.parent / "r11_affine"
PINS = {
    "affine.py": "fcb80b892542f1eaaa6db2ce7f9260cae3ffd2e316edfdec8421330d48c80272",
    "profiles.py": "94e3a16af824c5ce340ccb0c252e169aa12ee7ea7c248dae4d02f25445776737",
    "replay.py": "9736e38810a752ab993cb9bf27883688d227171333c7ac7fe87b1c0e874d19b0",
}
for name, digest in PINS.items():
    assert hashlib.sha256((BASE / name).read_bytes()).hexdigest() == digest
spec = importlib.util.spec_from_file_location("r11_tables", BASE / "replay.py")
replay = importlib.util.module_from_spec(spec)
spec.loader.exec_module(replay)
a = replay.a


def entry(c):
    """Calls to a count-only oracle. Negative times are free and have zero counts."""
    calls = {}

    def counts(h):
        if h < 0:
            return a.ZERO
        if h not in calls:
            state, offset = a.sample(c, h)
            calls[h] = tuple(x + offset for x in state[1])
        return calls[h]

    m = c.M
    g = counts(m + 1)
    b = [(m + 2 - c.base(1 + min(g[i:i + 4])) + 2) // 3 for i in (0, 4)]
    levels = tuple(max(b[i], b[1 - i] - 1) for i in (0, 1))

    def hit(h):
        row = counts(h)
        truth = tuple(1 + (h - c.alpha - 3 * levels[v // 4]) // 2 for v in a.V)
        assert all(x >= y for x, y in zip(row, truth))
        return tuple(x == y for x, y in zip(row, truth))

    def binary(low, high):
        while low < high:
            h = (low + high) // 2
            if all(hit(h - 3)):
                high = h
            else:
                low = h + 1
        return low

    if not all(hit(m + 1)):
        first = binary(m + 5, m + 12)
    elif not all(hit(m - 3)):
        first = binary(m + 1, m + 4)
    else:
        left, back = hit(m - 5), hit(m - 6)
        known = Counter((u, j, date) for u, j, _, date in c.slots)
        virtual = Counter()
        for u in a.V:
            if not left[u]:
                d = m - 3 - (m - 3 - c.alpha - levels[u // 4]) % 2
            elif not back[u]:
                d = m - 5
            else:
                continue
            for j in a.PORTS:
                virtual[u, j, d + j + 1] += 1
            virtual[u, 2, d + 1] += 1
        mismatch = (known - virtual) + (virtual - known)
        first = max([0, m - 3] + [date for u, j, date in mismatch])
    assert len(calls) <= 4
    return first, levels, tuple(calls)


def pairs(phase, enabled, m):
    """All attainable (E,S) in the theorem, at exact last date m."""
    assert m >= 36 and set(enabled) <= set("012")
    if "2" not in enabled:
        if any(str(j) in enabled for _, j, _ in a.labels(phase)):
            yield 0, 0
        return
    start = -2 if "1" in enabled else -1
    if phase % 2 and set(enabled) == set("012"):
        start = -3
    for sign in (-1, 0, 1):
        for e in range(start, 12 + int(sign != 0)):
            yield e, sign


def witness(phase, m, e, sign, enabled="012"):
    """Explicit valid input, with branch name, at the requested exact m >= 36."""
    assert (e, sign) in pairs(phase, enabled, m)
    alpha = 1 + phase % 2
    ids = a.labels(phase)
    if "2" not in enabled:
        dates = [m if str(j) in enabled else r for u, j, r in ids]
        return a.Case(phase, dates), "fixed"
    if e == -3:
        n = 1 + (m - 1) % 3
        base = m - 3 - 7 * n
        assert base >= 0 and base % 3 == 0
        dates = [r + base + 7 * n * (u % 2 == 0 and sign * (2 * (u // 4) - 1) <= 0)
                 for u, j, r in ids]
        return a.Case(phase, dates), "all"

    single = e >= 4
    shift = ((5 + int(sign != 0) - e) if single else
             (1 if e < 0 else 2 if e == 0 else 1 - e))
    x = m - alpha - shift
    # Positive q reduces to the range 1..5 by subtracting 5 multiples of 9.
    q = 1 + (4 * x - 1) % 5
    p = (x - 9 * q) // 5
    if p < 0:
        assert x in (35, 40)
        if shift >= -2:
            p, q, branch = x // 5, 0, "two-way"
        elif sign == 0:
            assert x == 40
            dates = [(m if u == 0 else alpha + 30 if u >= 4 else r)
                     if j == 2 and r >= 2 else r for u, j, r in ids]
            return a.Case(phase, dates), "cross"
        elif e < 12:
            assert x == 40
            p, q, shift, branch = 1, 4, shift - 1, "two-active"
        else:
            assert alpha == 2 and m == 36
            p, q, branch = 2, 3, "late-start"
    else:
        branch = "regular"

    s = alpha + 5 * p + 9 * q
    dates = []
    for u, j, r in ids:
        minor = int(sign * (2 * (u // 4) - 1) > 0)
        active = not single or (u % 4 < 2 and (not minor or branch == "two-active"))
        local = s - (9 if q else 5) * minor
        date = r
        if active and j == 2 and r >= 2:
            date = local + shift if not q or u % 2 == 0 else alpha + 5 * p + 2
        if j == 1 and e == -2 and (not q or u % 2 == 0):
            date = local
        if branch == "late-start" and j == 2:
            date += 3
        dates.append(date)
    return a.Case(phase, dates), branch

def verify(c, stats):
    h, levels, schedule = entry(c)
    assert (h, levels) == a.terminal(c)[:2]
    stats[len(schedule)] += 1
    return h, levels[0] - levels[1]


def examples():
    for ph in (0, 1):
        for m in list(range(36, 51)) + [10**120 + 13]:
            for e, sign in pairs(ph, "012", m):
                enabled = "012" if e == -3 else "12" if e == -2 else "2"
                c, branch = witness(ph, m, e, sign, enabled)
                yield m, e, sign, enabled, c, branch
            for enabled in (("0", "1", "01") if ph else ("1",)):
                c, branch = witness(ph, m, 0, 0, enabled)
                yield m, 0, 0, enabled, c, branch


def public_cases():
    for n in (1, 2, 3):
        for sign in (0, 1):
            ids = a.labels(1)
            c = a.Case(1, [r + 7 * n * (u % 2 == 0 and sign * (2 * (u // 4) - 1) <= 0)
                           for u, j, r in ids])
            yield f"start_{n}_{sign}", c, (-3, sign)
    for ph, m, e, sign in (
            (0, 36, 12, 1), (3, 36, 12, -1), (4, 36, 11, 1), (0, 38, 9, -1),
            (2, 37, 9, 0), (5, 36, 11, 0), (2, 36, -2, -1), (1, 38, -3, -1),
            (3, 39, 0, 0), (1, 37, -1, 1), (4, 37, 3, 1), (3, 37, 4, 0),
            (1, 41, 5, 1), (0, 41, 5, 0), (2, 50, -2, 0), (1, 46, 11, -1)):
        c, branch = witness(ph, m, e, sign)
        yield f"{branch}_{ph}_{m}_{e}_{sign}", c, (e, sign)


def controls():
    """Deterministic supplementary tests, including early dates and coincident slots."""
    for ph in range(6):
        ids = a.labels(ph)
        yield a.Case(ph, [r for _, _, r in ids])
        for i in range(70):
            span = (2, 3, 4, 6, 13, 31, 97)[i % 7]
            seed = f"r11/{ph}/{i}".encode("ascii")
            draws = hashlib.shake_256(seed).digest(len(ids))
            yield a.Case(ph, [r + y % span for y, (_, _, r) in zip(draws, ids)])


def main():
    by, queries, extras = Counter(), Counter(), Counter()
    for m, e, sign, enabled, c, branch in examples():
        assert m == c.M and all(t == r or str(j) in enabled
                                for t, (_, j, r) in zip(c.dates, a.labels(c.phase)))
        assert verify(c, queries) == (m + e, sign)
        by[branch] += 1
    for c in controls():
        verify(c, extras)
    model = replay.public.Model()
    originals = [replay.public.setup(replay.public.case("base", ph, {}), {}, model).fields()
                 for ph in range(6)]
    rows = []
    for name, c, wanted in public_cases():
        h, levels, dates = entry(c)
        assert wanted == (h - c.M, levels[0] - levels[1])
        result = replay.check(name, c, None, model, originals)
        assert h == result["H"] and levels == result["levels"]
        rows.append(dict(name=name, phase=c.phase, dates=c.dates, M=c.M, H=h,
                         levels=levels, count_dates=dates, ticks=result["ticks"]))
    ticks = sum(row["ticks"] for row in rows)
    result = dict(public_inputs=PINS, branch_checks=by, witness_calls=queries,
                  control_calls=extras, public_ticks=ticks, full_observations=ticks + len(rows),
                  material_rows=8 * ticks, positive_calls=dict(model.a.calls),
                  max_bits=model.a.max_bits, public_cases=rows)
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
