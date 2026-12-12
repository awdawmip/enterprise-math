"""Read all three-step translation terms and certify the joint peak jets."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

from check import HERE, PIN, STEPS, UNIT, ZERO


def run():
    counts, corrected = {}, {}
    for sign in (-1, 1):
        packet = UNIT
        for _ in range(3):
            packet = packet.then(STEPS[sign])
        table, f = Counter(), Counter()
        for x, record in packet.evaluate(ZERO).items():
            assert all(a.denominator == 1 for a in x) and sum(x) == 3 * sign
            assert record.entries == ((F(1, 216), record.count),)
            y = tuple(int(v) - int(sign > 0) for v in x)
            table[y] += record.count
            distinct = sum(v != 0 for v in x) == 3
            if distinct:
                assert record.count == 6
            f[y] += record.count - 8 * int(distinct)
        assert sum(table.values()) == 216 and len(table) == 56
        counts[sign], corrected[sign] = table, f

    support = sorted(set(counts[-1]) | set(counts[1]))
    pos = {y: counts[-1][y] + counts[1][y] for y in support}
    diff = {y: counts[-1][y] - counts[1][y] for y in support}
    assert sum(pos.values()) == 432
    for y in support:
        opposite = tuple(-1 - v for v in y)
        assert diff[y] == corrected[-1][y] - corrected[1][y]
        assert pos[opposite] == pos[y] and diff[opposite] == -diff[y]

    def moments(table, multiple):
        total = sum(table.values())
        assert total
        for i in range(5):
            assert not sum((2*y[i]+1) * a for y, a in table.items())
            for j in range(5):
                p = F(i == j) - F(1, 6)
                raw = sum((2*y[i]+1)*(2*y[j]+1) * a for y, a in table.items())
                assert F(raw, total) == multiple * p

    moments(pos, 2)
    peaks = []
    for mask in product((0, 1), repeat=5):
        table = {y: a * (-1 if sum(x*z for x, z in zip(y, mask)) % 2 else 1)
                 for y, a in diff.items()}
        total = sum(table.values())
        assert total == {1: 128, 5: -128}.get(sum(mask), 0)
        if total:
            moments(table, 3)
            peaks.append([mask, total])
    assert len(peaks) == 6
    raw = (HERE / "evidence.json").read_bytes()
    result = json.loads(raw)
    assert result["source_sha256"] == PIN
    assert result["checker_sha256"] == sha256((HERE / "check.py").read_bytes()).hexdigest()
    brackets = []
    for row in result["measurements"]:
        n = row["n"]
        if n % 3 or n < 36:
            continue
        hi = F(row["chi_upper"])
        lo = hi - F(row["orbits"], row["denominator"] * 2**180)
        scale = F(9, 4)**n * 10**8
        assert 0 < lo <= hi and int(lo * scale) == int(hi * scale)
        brackets.append([n, int(hi * scale)])
    return dict(source_sha256=PIN, signature_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                evidence_sha256=sha256(raw).hexdigest(), joint_points=len(support),
                compensated_triples=len(set(counts[-1]) & set(counts[1])),
                sign_masks=32, signed_peaks=peaks,
                positive_centered_covariance_over_P="1/2",
                signed_peak_centered_covariance_over_P="3/4",
                scaled_J_floor_1e8=brackets)


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
