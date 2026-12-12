"""Sharp stability of all 139 minimizing rows under nested point changes."""
from fractions import Fraction as F
import json
from math import gcd

from geometry import Model, Section, dot, primitive, support_lines
from rebuild import HERE
from solve import cap, compare, digest, direction_order, enumerate_chart, last_integer, polygon


def scaled(root, add, divisor):
    """Root multiplied by 1 + add/divisor."""
    d, b, a = root
    return d * divisor**2, b * divisor * (divisor + add), a * (divisor + add)**2


def run():
    report = json.loads((HERE / "results.json").read_bytes())
    m = Model()
    section = Section(m)
    pts = section.verify(report["states"])
    lines, records = support_lines(m, pts)
    assert digest(lines) == report["summary"]["line_sha256"]
    weights, strong = [], []
    for (c, x, y, a, b), (n, _) in zip(lines, records):
        # Scale of the old point-error support in the cleared integer cut.
        k = F(x, dot(n, m.A[:2])) if x else F(y, dot(n, m.B[:2]))
        e = k * sum(abs(t) * r for t, r in zip(n, m.e[:2]))
        assert e > 0
        weights.append(e)
        strong.append(primitive((c + 2 * e, x, y, a, b)))

    def margin(row, T):
        q, p, h = row
        vals = []
        for i, (c, x, y, a, b) in enumerate(lines):
            r = F(a + b * T, T**2) if T else F(0)
            vals.append(((r - F(c * q + x * p + y * h, q)) / weights[i] - 1, i))
        R, edge = min(vals)
        assert R > 1 and R.denominator > 1
        return dict(edge=edge, floor=R.numerator // R.denominator,
                    fraction_sha256=digest([R.numerator, R.denominator]))

    # Replay the complete charts without running any reduction search.
    order = direction_order(lines)
    seen, margins = set(), []
    stages = report["stages"]
    assert [g["power"] for g in stages] == [None, *range(34, -1, -1)]
    Q = 2 * 10**141
    for g in stages:
        power = g["power"]
        T = 10**power if power is not None else 0
        cuts, points = polygon(lines, order, T)
        rows, box = enumerate_chart(cuts, points, Q, g["chart"])
        rows = [row for row in rows if gcd(*row) == 1]
        assert g["Q"] == Q and digest(box) == digest(g["box"])
        assert digest(rows) == g["rows_sha256"] and list(rows[0]) == g["minimum"]
        margins.append(dict(power=power, **margin(rows[0], T)))
        seen.update(rows)
        Q = rows[0][0]
    assert len(seen) == len({v[0] for v in seen}) == 383
    assert min(m["floor"] for m in margins) == 366193424227

    # Each discarded original row expires no later than its preceding
    # retained row under the strongest point erosion. For each retained
    # row, the eroded cap lies strictly above the previous original cap.
    i = skipped = 0
    bands = report["bands"]
    last_old = last_strong = None
    finite = []
    for row in sorted(seen):
        old, edge = cap(row, lines)
        if list(row) != bands[i]["triple"]:
            assert i and old and compare(old, last_strong) <= 0
            skipped += 1
            continue
        robust, j = cap(row, strong)
        assert edge == bands[i]["edge"]
        if old is None:
            assert robust is None and list(row) == stages[0]["minimum"] and i + 1 == len(bands)
            break
        assert old and robust and compare(old, robust) > 0
        assert last_integer(old) == bands[i]["last_integer"]
        assert last_old is None or compare(robust, last_old) > 0
        finite.append(dict(index=i, sharp_edge=j, guaranteed_through=last_integer(robust)))
        # The last finite band is uniquely worst. No decimals enter the test.
        if i == 137:
            assert compare(scaled(robust, 11246, 10**15), old) < 0
            assert compare(scaled(robust, 11247, 10**15), old) > 0
        else:
            assert compare(scaled(robust, 11246, 10**15), old) > 0
        i += 1
        last_old, last_strong = old, robust
    else:
        raise AssertionError("no terminal row")
    assert i == 138 and skipped == 242
    return dict(sharp_band=i - 1, upper_numerator=11247, lower_numerator=11246,
                divisor=10**15, skipped=skipped, margins=margins,
                strong_lines_sha256=digest(strong), finite=finite)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
