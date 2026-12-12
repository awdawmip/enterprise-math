"""Portable constructors for the endpoint classes, including small dates."""
import importlib.util
import json
from collections import Counter
from pathlib import Path


if not __debug__:
    raise RuntimeError("the inherited physical kernel requires assertions")
spec = importlib.util.spec_from_file_location("entry", Path(__file__).resolve().with_name("entry.py"))
entry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(entry)
a = entry.a


def a_choice(m, enabled, sign):
    """Exactly one of the three normal forms, or no attainable endpoint."""
    if "2" not in enabled:
        return None
    for n in range(1 + int(sign != 0), (m + 1) // 5 + 1):
        r, left = divmod(m - 5 * n + 1, 2)
        if left or r > 2 * n - 2:
            continue
        if r % 2 == 0:
            return "even", n, n - 1 - r // 2
        if "1" in enabled:
            return "odd", n, n - 1 - (r - 1) // 2
        if r == 3 and sign == 0:
            return "cross", n, 0
    return None


def a_dates(m, sign, branch, n, p):
    dates = []
    for u, j, t in a.labels(0):
        local = u % 4
        minor = sign * (2 * (u // 4) - 1) > 0
        date = t
        if not minor:
            if branch == "cross" and u >= 4:
                if j == 2:
                    date = 1 + 5 * n
            elif local == 0 and j == 2:
                date = m
            elif branch == "even" and local == 1 and j == 2:
                date = 1 + 5 * p + 2
            elif branch == "odd" and (local == 2 or (local == 3 and j == 2)):
                date = 1 + 5 * p
        dates.append(date)
    return a.Case(0, dates)


def b_case(m, sign, enabled, early):
    if early and m == 3 and not sign:
        return "baseline", a.Case(1, [r for _, _, r in a.labels(1)])
    if "2" not in enabled:
        return None
    if not early and not sign and m == 7 and "0" in enabled:
        return "port0", a.Case(1, [7 if u == 4 and j == 0 else
                                    5 if u == 5 and j == 2 and t == 3 else t
                                    for u, j, t in a.labels(1)])
    if early and set(enabled) != set("012"):
        return None
    start = ((6, 10, 8) if sign or early else (3, 10, 5))[m % 3]
    if m < start:
        return None
    # Label pair r=1,3 in each active square, before uniform shifts.
    row = {3: ((3, 3), (1, 3)), 5: ((2, 5), (2, 4)),
           6: ((6, 6), (3, 3)), 8: ((5, 8), (5, 7)), 10: ((5, 10), (2, 7))}
    dates = []
    for u, j, t in a.labels(1):
        date = t
        if sign * (2 * (u // 4) - 1) <= 0:
            if early:
                if u % 2 == 0 or start == 6:
                    date += start - 3
                elif start == 8 and (j, t) == (2, 3):
                    date = 6
            elif u % 4 < 2 and j == 2:
                date = row[start][u % 4][int(t == 3)]
        if early or j == 2:
            date += m - start
        dates.append(date)
    family = "lower" if early else "upper"
    return f"{family}_{start}", a.Case(1, dates)


def check(c, m, sign, enabled, early):
    assert c.M == m and all(d == t or str(j) in enabled
                            for d, (_, j, t) in zip(c.dates, a.labels(c.phase)))
    h, levels, schedule = entry.entry(c)
    e = -3 if early else 11 + int(sign != 0)
    assert (h, levels) == a.terminal(c)[:2]
    assert (h - c.M, levels[0] - levels[1]) == (e, sign)
    return h, levels, schedule


def table():
    examples = Counter()
    excluded = {}
    for kind, sets in (("A", ["2", "12"]), ("B", ["2", "02"]), ("early", ["012"])):
        for enabled in sets:
            for sign in (0, 1):
                key = kind + "_" + enabled + ("_mixed" if sign else "_equal")
                excluded[key] = []
                for m in range(2 if kind == "A" else 3, 53):
                    if kind == "A":
                        recipe = a_choice(m, enabled, sign)
                        pick = (recipe[0], a_dates(m, sign, *recipe)) if recipe else None
                    else:
                        pick = b_case(m, sign, enabled, kind == "early")
                    if pick:
                        family, c = pick
                        check(c, m, sign, enabled, kind == "early")
                        examples[family] += 1
                    else:
                        excluded[key].append(m)
    return excluded, examples


def short_cases():
    for branch, n, p in (("odd", 3, 1), ("odd", 5, 4), ("odd", 5, 2),
                         ("cross", 3, 0), ("cross", 5, 0), ("even", 2, 1)):
        for sign in ((0,) if branch == "cross" else (0, -1)):
            r = (3 if branch == "cross" else
                 2 * (n - p - 1) + int(branch == "odd"))
            m = 5 * n - 1 + 2 * r
            enabled = "12" if branch == "odd" else "2"
            yield f"{branch}_{n}_{p}", m, sign, enabled, False, a_dates(m, sign, branch, n, p)
    for early in (False, True):
        for sign in (0, 1):
            starts = ((6, 8, 10) if early or sign else (3, 5, 7, 10))
            for m in starts:
                enabled = "012" if early else "02" if m == 7 else "2"
                name, c = b_case(m, sign, enabled, early)
                yield name, m, sign, enabled, early, c


def main():
    excluded, examples = table()
    replay = entry.replay
    model = replay.public.Model()
    orig = [replay.public.setup(replay.public.case("base", ph, {}), {}, model).fields()
            for ph in range(6)]
    rows = []
    for name, m, sign, enabled, early, c in short_cases():
        name = f"{name}_{sign}"
        h, levels, dates = check(c, m, sign, enabled, early)
        old = replay.check(name, c, None, model, orig)
        assert old["H"] == h and old["levels"] == levels
        rows.append(dict(name=name, phase=c.phase, dates=c.dates, M=c.M, H=h,
                         levels=levels, count_dates=dates, ticks=old["ticks"]))
    ticks = sum(x["ticks"] for x in rows)
    result = dict(excluded_through_52=excluded, branch_checks=examples,
                  public_cases=rows, public_ticks=ticks, full_observations=ticks + len(rows),
                  material_rows=8 * ticks, positive_calls=dict(model.a.calls),
                  max_bits=model.a.max_bits)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
