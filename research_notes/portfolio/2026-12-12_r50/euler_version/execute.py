"""Public positive mass execution of three optimal clean timestamp designs."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import resource
import runpy
import sys
import time

if not __debug__:
    raise RuntimeError("assertions required")

HERE = Path(__file__).resolve().parent


def contacts(mode, i, j, a, sign, delta):
    d = sign * (j - a) % 3
    if mode == "strict":
        e = int(d != 0)
    elif mode == "one_bit":
        e = int(delta[i] == 2) ^ int(sign == -1)
    elif mode == "oriented":
        e = int((sign * delta[i]) % 3 == 2)
    else:
        raise ValueError(mode)
    return e, (d - e) % 3


def execute(mode, labels, delta, atoms, f, back, K, step, contact):
    count = len(atoms) * 36 * 18
    weight = Fraction(1, count)
    bins = defaultdict(lambda: K.CWM_ZERO)
    ctr = Counter()
    for h, i, a, sign in product(range(36), range(len(atoms)), range(3), (-1, 1)):
        y = f[h][i]
        # Terminal decoder uses only the observable timestamp and old final state.
        same = back[labels[h]][y]
        j = atoms[i][0]
        first = contacts(mode, i, j, a, sign, delta)[0]
        late = contacts(mode, same, atoms[same][0], a, sign, delta)[1]
        assert late <= (1 if mode == "strict" else 2)
        d = sign * (j - a) % 3
        assert first + late == d or (d == 0 and first + late == 3)
        if mode == "strict":
            assert first + late == d
        for r in range(3):
            state = atoms[i]
            ports = [j, a, r]
            mass = K.cwm_edge(weight)
            mass = contact(ports, 2, sign * first, (1, sign), mass, K, ctr)
            for t in range(h):
                state = step(state, "HUC"[t % 3])
                mass = K.cwm_propagate(mass, K.CWM_ONE)
            ctr["source_steps"] += h
            assert state == atoms[y]
            ports[0] = state[0]
            for u in range(1 if mode == "strict" else 2):
                mass = contact(ports, 2, sign * int(late > u), (1, sign), mass, K, ctr)
            assert ports == [state[0], a, (r + j - a) % 3] and mass.total == weight
            bins[first + late] = K.cwm_recoalesce(bins[first + late], mass)
            ctr["worlds"] += 1
    assert ctr["worlds"] == count
    assert ctr["hold"] + ctr["channel_contact"] == (2 if mode == "strict" else 3) * count
    assert sum(v.total for v in bins.values()) == 1
    extra = bins[3].total
    assert extra == {"strict": 0, "one_bit": Fraction(1, 6), "oriented": Fraction(5, 48)}[mode]
    assert 1 + 3 * extra == Fraction(ctr["channel_contact"], count)
    return dict(contacts_cwm={k: (v.count, str(v.total), str(v.dominant)) for k, v in bins.items()},
                calls=ctr, input_weight=str(weight), mean_contacts=str(1 + 3 * extra),
                exported_labels=len(set(labels.values())))


def main():
    start = time.perf_counter()
    parser = ArgumentParser()
    parser.add_argument("--timing", type=Path)
    args = parser.parse_args()
    api = runpy.run_path(str(HERE / "events.py"))
    algebra = runpy.run_path(str(HERE / "labels.py"))
    K, step, macro, contact = api["source"]()
    atoms = api["atom_space"]()
    f, back = algebra["maps"](atoms, step, macro)
    strict, pairs, delta, _ = algebra["canonical_policies"](atoms, f, back)
    result = {}
    for mode in ("strict", "one_bit", "oriented"):
        lab = algebra["assignment"](strict if mode == "strict" else pairs)
        result[mode] = execute(mode, lab, delta, atoms, f, back, K, step, contact)
        print(mode, result[mode]["contacts_cwm"], file=sys.stderr, flush=True)
    raw = json.dumps(result, sort_keys=True, indent=2) + "\n"
    sys.stdout.write(raw)
    sys.stdout.flush()
    if args.timing:
        cost = dict(cpu_s=time.process_time(), wall_s=time.perf_counter() - start,
                    peak_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                    python=sys.version.split()[0], output_bytes=len(raw.encode()))
        args.timing.write_text(json.dumps(cost, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
