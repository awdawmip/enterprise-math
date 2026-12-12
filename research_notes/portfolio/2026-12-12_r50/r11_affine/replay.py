"""Use the existing public R11 full material update for all short witnesses."""
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import sys


if not __debug__:
    raise RuntimeError("assertions required by the pinned R11 kernel")
HERE = Path(__file__).resolve().parent
R11 = HERE.parent / "r11"
PINS = {"check.py": "f763d1d550246ddb325e2d0270db9a9952c6e41c7fc5f66b6d66b64ae7e16d4c",
        "calendar_jump.py": "30ec5e6ed6d6b33ff42f78afaae3a3aa646d6c24fae94ed0cd6a355090fa9d98"}
for name, expected in PINS.items():
    assert hashlib.sha256((R11 / name).read_bytes()).hexdigest() == expected


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    return result


public = load("r11_replay", R11 / "check.py")
profiles = load("r11_profiles", HERE / "profiles.py")
a = profiles.a


def cases():
    for p in profiles.ROWS:
        yield "period_" + str(p[1]), profiles.prepare(p, 90), p
    for prime, row, gap, c in profiles.lower_cases():
        yield f"factor_{prime}_{gap}", c, row
    for phase in range(6):
        # No filtering on the observed result.
        dates = [r + (43 * u + 41 * j + 37 * r + 13 * phase) % 91
                 for u, j, r in a.labels(phase)]
        yield f"spread_{phase}", a.Case(phase, dates), None


def project(c, h, history):
    base = min(history[0])
    phase = (h - c.alpha - 2 * base) % 3
    return (phase,) + tuple(tuple(x - base for x in row) for row in history), base


def check(name, c, row, model, original):
    entry, levels, before = a.terminal(c)
    small, skipped, add, _ = a.reduce_dates(c)
    small_entry, small_levels, small_before = a.terminal(small)
    assert entry == small_entry + skipped
    assert levels == tuple(x + (skipped - 2 * add) // 3 for x in small_levels)
    assert before == tuple(x + add for x in small_before)
    extra = {tag: d - tag[2] for tag, d in zip(a.labels(c.phase), c.dates)}
    s = public.setup(c, extra, model)
    hmax = c.M + 24
    assert hmax <= 256
    states, ledger = [], {}
    count_rows = (a.ZERO,) * 4
    analytic, height = a.initial(c), 0
    seen = {}
    repeated = None
    for h in range(hmax + 1):
        if h:
            s, inc = public.full_step(model, s)
            previous = dict(ledger)
            for k, amount in inc.items():
                ledger[k] = model.a.add(ledger.get(k, 0), amount)
            analytic, delta = a.tick(analytic, a.receipts(c, h))
            height += delta
        predicted, cumulative = a.recover(c, h, analytic, height)
        assert s.fields() == predicted and s.t == c.phase + 1 + h and ledger == cumulative
        if h:
            assert previous.keys() <= cumulative.keys()
            assert {k: n - previous.get(k, 0) for k, n in cumulative.items()
                    if n != previous.get(k, 0)} == inc
        states.append(s.fields())
        counts = tuple(ledger.get(f"groups:{v}:0", 0) for v in a.V)
        count_rows = (counts,) + count_rows[:3]
        observed, y = project(c, h, count_rows)
        assert (observed, y) == (analytic, height)
        if h == c.M - 1:
            assert counts == before
        if row is not None and h >= row[2] + 2 and repeated is None:
            if observed in seen:
                old, offset = seen[observed]
                repeated = old - row[2] - 2, h - old, y - offset
            else:
                seen[observed] = h, y
        if h >= c.M + 12:
            assert all(counts[v] == 1 + (h - 3 * levels[v // 4] - c.alpha) // 2
                       for v in a.V)
    assert entry == next(i for i in range(hmax - 5) if states[i] == states[i + 6])
    assert all(states[i] == states[i + 6] for i in range(entry, hmax - 5))
    assert all(states[entry] != states[entry + i] for i in range(1, 6))
    assert (states[entry] in original) == (levels[0] == levels[1])
    assert len(ledger) == 56
    if row is not None:
        assert repeated is not None and repeated == (repeated[0], row[1], row[0])
        # The first repeat must be observed before the next initial receipts.
        assert not any(row[2] + 3 < d <= row[2] + 2 + sum(repeated[:2]) for d in c.dates)
    return dict(name=name, phase=c.phase, M=c.M, H=entry, levels=levels, ticks=hmax,
                repeat_tau_P_p=repeated, removed_ticks=skipped, removed_groups=add)


def main():
    model = public.Model()
    original = [public.setup(public.case("base", i, {}), {}, model).fields() for i in range(6)]
    checked = [check(name, c, row, model, original) for name, c, row in cases()]
    ticks = sum(x["ticks"] for x in checked)
    print(json.dumps(dict(public_inputs=PINS, cases=checked, public_ticks=ticks,
                          material_rows=8 * ticks, full_observations=ticks + len(checked),
                          positive_calls=dict(model.a.calls), max_bits=model.a.max_bits),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
