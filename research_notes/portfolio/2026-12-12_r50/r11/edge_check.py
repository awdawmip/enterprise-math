"""Analytical cross-check only. Neither branch runs a physical tick."""
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("assertions required")
path = Path(__file__).with_name("calendar_jump.py")
assert hashlib.sha256(path.read_bytes()).hexdigest() == (
    "30ec5e6ed6d6b33ff42f78afaae3a3aa646d6c24fae94ed0cd6a355090fa9d98")
spec = importlib.util.spec_from_file_location("r11_calendar", path)
cal = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = cal
spec.loader.exec_module(cal)


def formula(A, B, x, v, k):
    if k < 1:
        return None
    Q = (A + 4) // 7
    N = (B + 2 * Q + 4) // 9
    i = k - 2 * (v ^ x).bit_count()
    value = min(N, (i + 1) // 2, (i + 1 + Q) // 3)
    return 2 * k + 3 * max(0, value - int((v ^ x) >= 4))


def selection(t, u):
    c = cal.Case("two", 1, cal.received_slots(1, {(0, 2, 1): t - 1, (0, 2, 3): u - 3}))
    A, B = sorted((t, u))
    Q = (A + 4) // 7
    N = (B + 2 * Q + 4) // 9
    assert Q <= N
    assert cal.levels(c)[0] == (N, max(0, N - 1))
    if N:
        H = 9 * N - 5 - 2 * Q + 12 + int(N >= 2)
    else:
        H = max(t if t != 1 else 0, u if u != 3 else 0)
    # The previous time is not on the eventual orbit. The direct theorem
    # covers all earlier times by determinism once these two tests succeed.
    assert cal.observation(c, H)[0] == cal.observation(c, H + 18)[0]
    if H:
        assert cal.observation(c, H - 1)[0] != cal.observation(c, H + 17)[0]
    visits = 0
    for h in sorted({0, A - 1, A, A + 1, B - 1, B, B + 1, max(0, H - 1), H, H + 6}):
        g, last = cal.history(c, h)
        for v in range(8):
            stamps = tuple(formula(A, B, 1, v, k)
                           for k in range(max(1, g[v] - 1), g[v] + 1))
            assert last[v] == stamps and all(a <= h for a in stamps)
            assert formula(A, B, 1, v, g[v] + 1) > h
        visits += 1
    return Q, N, H - B, visits


def main():
    bins = Counter()
    regimes = Counter()
    offsets = Counter()
    visits = 0
    for t in range(1, 37):
        for u in range(3, 37):
            Q, N, gap, count = selection(t, u)
            visits += count
            bins[f"{Q},{N}"] += 1
            regimes["normal" if N == 0 else "seven" if Q == N else
                    "nine" if not Q else "both"] += 1
            offsets[gap] += 1
    assert sum(regimes.values()) == 36 * 34 and len(regimes) == 4
    print(json.dumps(dict(first_slot_deadlines=[1, 36], second_slot_deadlines=[3, 36],
                          physical_ticks=0, deadline_pairs=sum(bins.values()), Q_N=bins,
                          regimes=regimes, entry_minus_last=offsets,
                          exact_count_and_last_two_comparisons=8 * visits),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
