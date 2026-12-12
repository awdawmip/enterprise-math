"""Long-date analytical checks. The independent physical replay is separate."""
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import sys


if not __debug__:
    raise RuntimeError("assertions required by the pinned calendar observer")
HERE = Path(__file__).resolve().parent
MATRIX = HERE.parent / "r11" / "calendar_jump.py"
assert hashlib.sha256(MATRIX.read_bytes()).hexdigest() == (
    "30ec5e6ed6d6b33ff42f78afaae3a3aa646d6c24fae94ed0cd6a355090fa9d98")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    return result


cal = load("old_matrix", MATRIX)
profiles = load("profiles", HERE / "profiles.py")
a = profiles.a
GROUPS = tuple(f"groups:{v}:0" for v in a.V)
NAMES = GROUPS + tuple(f"{kind}:{v}:{j}:{j}" for kind in ("commit", "handoff")
                       for v in a.V for j in a.PORTS)


def huge_cases():
    large = 1 << 16384
    for row in profiles.ROWS:
        yield f"single_gap_{row[1]}", profiles.prepare(row, large + 1373)
    for phase in range(6):
        tags = a.labels(phase)
        dates = ((1 + (5 * i + phase) % len(tags)) * large + i + 17 for i in range(len(tags)))
        yield f"permutation_{phase}", a.Case(phase, dates)


def track(c):
    first = max(0, c.M - 3)
    state, total = a.sample(c, first)
    for h in range(first, c.M + 31):
        if h > first:
            state, up = a.tick(state, a.receipts(c, h))
            total += up
        yield h, a.recover(c, h, state, total)


def compare(name, c):
    small, drop, gain, proof = a.reduce_dates(c)
    first, levels, g = a.terminal(c)
    other, adjusted, counts = a.terminal(small)
    assert small.M + drop == c.M and first == other + drop
    assert (drop - 2 * gain) % 3 == 0
    assert levels == tuple(x + (drop - 2 * gain) // 3 for x in adjusted)
    assert g == tuple(x + gain for x in counts)
    checked = 0
    for (h, (f, obs)), (t, (short, rec)) in zip(track(c), track(small), strict=True):
        assert f[:3] == short[:3] and h == t + drop
        assert f[3][728:736] == short[3][728:736]
        assert f[3][:728] + f[3][736:] == ((short[3][0] + drop) % 3,) * 5824
        assert short[3][:728] + short[3][736:] == (short[3][0],) * 5824
        assert all(obs.get(k, 0) - rec.get(k, 0) == gain for k in NAMES)
        checked += 1
    work = Counter()
    h = c.M + (1 << 16384)
    s, u = a.sample(c, h, work)
    assert all(s[1][v] + u == 1 + (h - 3 * levels[v // 4] - c.alpha) // 2 for v in a.V)
    assert work["bounded_steps"] + work["skipped_steps"] == h
    assert work["bounded_steps"] <= 33 * a.DETECT
    return {"case": name, "last_date_bits": c.M.bit_length(), "removed_bits": drop.bit_length(),
            "kept_last_date": small.M, "paired_states": checked, "gaps": len(proof),
            "query_blocks": work["blocks"], "query_scanned": work["bounded_steps"],
            "H_minus_M": first - c.M, "level_difference": levels[0] - levels[1]}


def matrix_checks():
    # Match the earlier published benchmark, then vary the stock and prefix.
    n = 10**60 + 19
    dates = (7 * n + 1 if (u, j) == (0, 2) else r for u, j, r in a.labels(1))
    benchmark = a.Case(1, dates)
    cases = [("seven", benchmark)]
    for period in (8, 9, 14, 22, 26, 30, 32):
        row = next(r for r in profiles.ROWS if r[1] == period)
        cases.append((str(period), profiles.prepare(row, (1 << 73) + period)))
    out = []
    for name, c in cases:
        work = Counter()
        expected = Counter()
        h = c.M - 1
        state, height = a.sample(c, h, work)
        g, last = cal.history(c, h, expected)
        assert g == tuple(height + x for x in state[1])
        assert a.recover(c, h, state, height) == cal.observation(c, h)
        assert a.observation(c, h + 9) == cal.observation(c, h + 9)
        first, levels, _ = a.terminal(c)
        if name == "seven":
            assert levels == (n, n - 1) and first == 7 * n + 8
            assert g == tuple(2 * n + x for x in (0, 0, 1, 0, 2, 1, 3, 2))
        for v in a.V:
            for age in range(3):
                assert int(h - age in last[v]) == state[1 + age][v] - state[2 + age][v]
        out.append({"case": name, "M_minus_one_old": dict(expected),
                    "M_minus_one_new": dict(work), "H_minus_M": first - c.M,
                    "level_difference": levels[0] - levels[1]})
    return out


def main():
    rows = [compare(name, c) for name, c in huge_cases()]
    print(json.dumps(dict(huge=rows, compared_pairs=sum(x["paired_states"] for x in rows),
                          against_matrix=matrix_checks(), physical_ticks=0),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
