"""R11 phase and port restrictions. Replay all separating and period witnesses."""
import hashlib
import importlib.util
import json
from math import lcm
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


def twin(x, y):
    return "22" + str(x) + "22" + str(y) + "222222"


# Name: permitted ports, P, prime, d, final stock m, extra delay of one selected slot.
# The label for the extra delay is (target 0, port 2, last rank), except B02_32.
SPLITS = {
    "A2_9":   ("2",   9,  3, 70, twin(1, 2) * 2, 1),
    "A2_5":   ("2",   5,  5, 70, twin(1, 1) * 2, 1),
    "A12_16": ("12", 16,  2, 73, "221222212221" * 2, 1),
    "A12_7":  ("12",  7,  7, 70, "221212212221" * 2, 1),
    "B2_8":   ("2",   8,  2, 70, twin(0, 1) * 2, 3),
    "B2_7":   ("2",   7,  7, 71, twin(0, 2) * 2, 3),
    "B2_9":   ("2",   9,  3, 73, twin(1, 2) * 2, 1),
    "B2_5":   ("2",   5,  5, 73, twin(1, 1) * 2, 1),
    "B12_16": ("12", 16,  2, 76, "221222212221" * 2, 1),
    "B02_26": ("02", 26, 13, 84, "221222122220122220220222", 0),
    "B02_32": ("02", 32,  2, 81, "221222122221122221221222", 1),
}
# Additional least-period witnesses. (ports, P, stock, prefix length, held receipt).
EXTRA = {
    "A12_14": ("12", 14, "221212212221222222222222", 2, (1, 2)),
    "B2_3":   ("2",   3, "220220222222222222222222", 0, None),
    "B2_10":  ("2",  10, "221221222222222222222222", 3, (0, 2)),
    "B12_12": ("12", 12, "220222212220222222222222", 0, None),
    "B12_14": ("12", 14, "221212212221222222222222", 3, (0, 2)),
    "B02_12": ("02", 12, "220122222222122221222222", 0, None),
    "B02_14": ("02", 14, "221122222222122221222222", 3, (0, 2)),
    "B02_16": ("02", 16, "221222122221122221221222", 0, None),
    "B02_24": ("02", 24, "220222122220122220220222", 6, (1, 0)),
}


def make(tag, ports, stock, gap, stagger, width=0, held=None):
    phase = int(tag.startswith("B"))
    first = 2 + phase
    special = (0, 0) if tag == "B02_32" else (1, 2)
    dates = []
    for u, j, r in a.labels(phase):
        v = a.other(u, j)
        m = int(stock[3 * v + j])
        rank = 1 if phase and j == 2 and r == 1 else 2
        if str(j) not in ports:
            date = r
        elif rank <= m:
            date = first + (width if held == (v, j) and rank == m else 0)
        else:
            date = first + width + gap + (stagger if (u, j) == special and rank == 2 else 0)
        dates.append(date)
    c = a.Case(phase, dates)
    m = a.receipts(c, first + width)
    assert "".join(str(x) for line in m for x in line) == stock
    changed = {j for (_, j, r), t in zip(a.labels(phase), dates) if t != r}
    assert changed <= set(map(int, ports))
    assert c.M == first + width + gap + stagger
    return c, first + width


def main():
    model = replay.public.Model()
    original = [replay.public.setup(replay.public.case("base", i, {}), {}, model).fields()
                for i in range(6)]
    records = []
    evidence = []

    def test(tag, P, c, start, d):
        normalized, _ = a.sample(c, start - 1)
        tau, period, gain = a.Block(normalized, a.receipts(c, start)).cycle
        assert period == P and d >= tau + 3
        # replay.check starts testing repeats at elapsed time row[2] + 2.
        got = replay.check(f"{tag}_{d}", c, (gain, P, start - 3), model, original)
        assert got["repeat_tau_P_p"] == (tau, P, gain)
        tail, _ = a.sample(c, c.M - 1)
        assert a.Block(tail, a.receipts(c, c.M)).cycle[1:] == (2, 1)
        records.append(got)
        x, y = got["levels"]
        return d, got["H"] - got["M"], x - y

    for tag, (ports, P, prime, d, stock, shift) in SPLITS.items():
        width, held = (3, (0, 2)) if tag == "B02_32" else (0, None)
        pair = []
        for gap in (d, d + P // prime):
            c, start = make(tag, ports, stock, gap, shift, width, held)
            pair.append(test(tag, P, c, start, gap))
        assert pair[0][1] != pair[1][1] and (pair[0][2] == 0) != (pair[1][2] == 0)
        evidence.append({"tag": tag, "stock": stock, "P": P, "prime": prime,
                         "d_E_S": pair, "stagger": shift})
    for tag, (ports, P, stock, width, held) in EXTRA.items():
        c, start = make(tag, ports, stock, 87, 0, width, held)
        test(tag, P, c, start, 87)

    bounds = {}
    for scope in ("A2", "A12", "B2", "B12", "B02"):
        def allowed(key):
            return key[0] == scope[0] and set(key.split("_")[0][1:]) <= set(scope[1:])

        possible = {row["repeat_tau_P_p"][1] for row in records if allowed(row["name"])}
        bound = 1
        for row in evidence:
            if allowed(row["tag"]):
                prime, P = row["prime"], row["P"]
                power = 1
                while P % (prime * power) == 0:
                    power *= prime
                bound = lcm(bound, power)
        assert lcm(*possible) == bound
        bounds[scope] = dict(including_terminal=sorted(possible | {2}), least_universal=bound)
    ticks = sum(r["ticks"] for r in records)
    print(json.dumps(dict(pins=PINS, scopes=bounds, separation=evidence, runs=records,
                          public_ticks=ticks, material_rows=8 * ticks,
                          full_observations=ticks + len(records), positive_calls=dict(model.a.calls),
                          max_bits=model.a.max_bits), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
