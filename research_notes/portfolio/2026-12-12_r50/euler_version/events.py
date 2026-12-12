"""R50 Euler: all V-L-P-W-Q-D / H-U-C shuffles with pinned public CWM."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha1, sha256
from itertools import combinations, product
import json
from pathlib import Path
import resource
import runpy
import sys
import time

if not __debug__:
    raise RuntimeError("assertions required")

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PRIOR = ROOT / "research_notes/portable_direct/20261118_fair_queue_6b0fba"
TIMESTAMP = PRIOR / "hundredtwentyeighth/timestamp_check.py"
TIMESHA = "2e1e5891cf4755d9c72d981a5bc7e028dac1469e37c4ffbf4466aa37671a704b"
PINS = {
    "research_tasks/RS-EULER-RECORDER-A02-FINITE-DURATION-20261012_G2.md":
        "b6c31ea25b82f3410bc60d042a71c131643accf8",
    "research_tasks/RS-EULER-RR-20261012-02.md":
        "9ec8f79bffd0583e1f2bb8d875fb0efa38c00b99",
}


def source():
    for path, pin in PINS.items():
        data = (ROOT / path).read_bytes()
        assert sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest() == pin
    assert sha256(TIMESTAMP.read_bytes()).hexdigest() == TIMESHA
    old = runpy.run_path(str(TIMESTAMP))
    return old["originals"](ROOT)


def atom_space():
    return tuple(product(range(3), range(2), range(8), range(4), range(2)))


def interleavings():
    for indices in combinations(range(9), 3):
        left, right = iter("HUC"), iter("VLPWQD")
        yield "".join(next(left) if i in indices else next(right) for i in range(9))


def release_raw(j, s, a, sign, z, b):
    # Signed inverse label then one transposition. A permutation on 3 x 2.
    u = ((1 - 2 * s) * (j - a - sign * z)) % 3
    if (u, b) == (1, 0):
        return 0, 1
    if (u, b) == (0, 1):
        return 1, 0
    return u, b


def reversible_tables():
    counts = Counter()
    for j, a, sign in product(range(3), range(3), (-1, 1)):
        d = sign * (j - a) % 3
        triple, pair = tuple(product(range(3), repeat=2)), tuple(product(range(3), range(2)))
        for key, domain, op in [
                ("sample_trit", triple, lambda r, z: (r, (z + d) % 3)),
                ("first", triple, lambda r, z: ((r + sign * int(z != 0)) % 3, z)),
                ("second", triple, lambda r, z: ((r + sign * int(z == 2)) % 3, z)),
                ("release_trit", triple, lambda r, z: (r, (z - sign * (r - a)) % 3)),
                ("sample_contact", pair, lambda r, z:
                    ((r + sign * int(d != 0)) % 3, z ^ int(d == 2))),
                ("second_bit", pair, lambda r, z: ((r + sign * z) % 3, z)),
                ("release_bit", pair, lambda r, z: (r, z ^ int(sign * (r - a) % 3 == 2)))]:
            assert {op(*p) for p in domain} == set(domain)
            counts[key] += 1
        for s in range(2):
            assert {release_raw(j, s, a, sign, z, b) for z, b in pair} == set(pair)
            counts["release_to_saved_bit"] += 1
    return counts


def run(mode, orders, K, step, macro, contact):
    atoms = atom_space()
    rows, stamps, example = [], Counter(), []
    total = len(orders) * len(atoms) * 3 * 3 * 2
    weight = Fraction(1, total)
    bins = defaultdict(lambda: K.CWM_ZERO)
    ctr = Counter()
    for word in orders:
        table = Counter()
        pos = {event: i + 1 for i, event in enumerate(word)}
        end_before_sample = pos["C"] < pos["L"]
        end_inside = pos["L"] < pos["C"] < pos["D"]
        end_during_action = pos["L"] < pos["C"] < pos["Q"]
        stamps["C_before_L" if end_before_sample else "C_between_L_D" if end_inside
               else "C_after_D"] += 1
        stamps["C_between_L_Q"] += int(end_during_action)
        for x, a, r0, sign in product(atoms, range(3), range(3), (-1, 1)):
            final = macro(x)
            ports = [x[0], a, r0]
            old, z = x, 0
            probability = K.cwm_edge(weight)
            ctr["worlds"] += 1
            keep = (x == (0, 0, 0, 1, 0) and a == r0 == sign == 1 and
                    word in ("HUCVLPWQD", "HUVLCPWQD", "VLPWQDHUC"))
            if keep:
                log = []
            for event in word:
                shift = None
                if event in "HUC":
                    old = step(old, event)
                    ports[0] = old[0]
                    ctr["source"] += 1
                elif event == "V":
                    assert a == ports[1]
                elif event == "L":
                    jL = old[0]
                    dL = sign * (jL - a) % 3
                    if mode == "split":
                        z = (z + dL) % 3
                    else:
                        shift = int(dL != 0)
                        if mode == "fused":
                            z ^= int(dL == 2)
                elif event == "P":
                    if mode == "split":
                        shift = int(z != 0)
                elif event == "W":
                    pass
                elif event == "Q":
                    dQ = sign * (old[0] - a) % 3
                    shift = int(z == 2) if mode == "split" else z if mode == "fused" else int(dQ == 2)
                elif event == "D":
                    jD = old[0]
                    if mode == "split":
                        alt = release_raw(jD, old[1], a, sign, z, 0)
                        assert alt == (0, int(end_inside))
                        z = (z - sign * (ports[2] - a)) % 3
                        assert z == sign * (a - r0) % 3
                    if mode == "fused":
                        z ^= int(sign * (ports[2] - a) % 3 == 2)
                    if r0 == a:
                        assert z == 0
                else:
                    raise AssertionError(event)
                if shift is None:
                    probability = K.cwm_propagate(probability, K.CWM_ONE)
                    ctr["other_unit_edges"] += 1
                else:
                    probability = contact(ports, 2, sign * shift, (1, sign), probability, K, ctr)
                assert ports[0] == old[0] and ports[1] == a
                if keep:
                    log.append([event, *old, a, ports[2], z])
            assert old == final and probability.total == weight
            assert (jL == final[0]) == end_before_sample and (jL != jD) == end_inside
            inferred = (ports[2] - r0 + a) % 3
            kind = "old" if inferred == x[0] else "final" if inferred == final[0] else "neither"
            table[kind] += 1
            if mode != "live":
                assert inferred == jL
                # Equality of phase exponents, before averaging over worlds.
                assert (ports[2] - jL) % 3 == (r0 - a) % 3
            else:
                assert (kind == "neither") == (end_during_action and {dL, dQ} == {0, 2})
            bins[kind] = K.cwm_recoalesce(bins[kind], probability)
            if keep:
                example.append(dict(order=word, kind=kind, trace=log))
        assert sum(table.values()) == len(atoms) * 18
        rows.append(dict(word=word, times=pos, classes=table))
    assert len(rows) == 84
    assert stamps == {"C_before_L": 4, "C_between_L_D": 52, "C_after_D": 28, "C_between_L_Q": 31}
    assert sum(x.total for x in bins.values()) == 1
    assert bins["neither"].total == (Fraction(31, 252) if mode == "live" else 0)
    assert ctr["hold"] + ctr["channel_contact"] == 2 * total
    assert ctr["other_unit_edges"] == 7 * total and ctr["source"] == 3 * total
    assert len(example) == 3
    return dict(cwm={k: [v.count, str(v.total), str(v.dominant)] for k, v in bins.items()},
                positive_input_per_world=str(weight), calls=ctr, clocks=stamps, examples=example, rows=rows)


def main():
    start = time.perf_counter()
    parser = ArgumentParser()
    parser.add_argument("--timing", type=Path)
    args = parser.parse_args()
    K, step, macro, contact = source()
    orders = tuple(interleavings())
    assert len(orders) == len(set(orders)) == 84
    report = dict(reversible_tables=reversible_tables())
    for mode in ("split", "fused", "live"):
        report[mode] = run(mode, orders, K, step, macro, contact)
        print(mode, report[mode]["cwm"], file=sys.stderr, flush=True)
    raw = json.dumps(report, indent=2, sort_keys=True) + "\n"
    sys.stdout.write(raw)
    sys.stdout.flush()
    if args.timing:
        cost = dict(cpu_s=time.process_time(), wall_s=time.perf_counter() - start,
                    peak_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                    python=sys.version.split()[0], output_bytes=len(raw.encode()))
        args.timing.write_text(json.dumps(cost, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
