"""R11 finite BRC replay via the public field kernel, plus observer cross-checks."""
import argparse
from collections import Counter
from dataclasses import dataclass, replace
import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import sys
import time
from types import SimpleNamespace

if not __debug__:
    raise RuntimeError("assertions required")

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PRIOR = "research_notes/portable_direct/20261118_fair_queue_6b0fba/"
DIGESTS = {
    "research_checks/r11_delay_atlas/verify.py":
        "fdec88bfc7c4cdfeccd360085f031efc2a89a268fc4c19fee59dee5b3bad7133",
    "research_checks/r11_delay_atlas/INPUT_MANIFEST.json":
        "b6e1e9a0a277ba81c8fe91ba52c54dc9c3f0a2b327fb78fa13648a06aaf66efe",
    PRIOR + "fiftyeighth/delay_local.py":
        "21257ae2289545b0fb6894cbbe98c7355ccab40a9df52e0ce647f85e0fd10a3b",
    PRIOR + "sixtyfifth/feedback_check.py":
        "38fec2dc8443238c3c67f0aab110936d4a3c82a45a87380ea8cbf1d529f8bd79",
    "src/enterprise_math/brc_weighted_recurrent.py":
        "7520822074b8f29e1c54f57b9543c043202db8bd7c6e27f3f1d6176028ac4a26",
}


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, file)
    obj = importlib.util.module_from_spec(spec)
    sys.modules[name] = obj
    spec.loader.exec_module(obj)
    return obj


def cap(kind, n):
    # Inherit a stricter cap if present.
    soft, hard = resource.getrlimit(kind)
    if soft == resource.RLIM_INFINITY or soft > n:
        resource.setrlimit(kind, (n, hard))


start = time.perf_counter()
cap(resource.RLIMIT_AS, 1 << 30)
cap(resource.RLIMIT_CPU, 1800)
for path, dig in DIGESTS.items():
    assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == dig
cert = load("r11_orbit", ROOT / "research_checks/r11_delay_atlas/verify.py")
cert.check_manifest(json.loads((ROOT / "research_checks/r11_delay_atlas/INPUT_MANIFEST.json").read_bytes()))
local = load("r11_field", ROOT / PRIOR / "fiftyeighth/delay_local.py")
fb = load("r10_burst", ROOT / PRIOR / "sixtyfifth/feedback_check.py")
core = load("r11_mass", ROOT / "src/enterprise_math/brc_weighted_recurrent.py")
cal = load("r11_analytical", HERE / "calendar_jump.py")


class Arithmetic(fb.Positive):
    def __init__(self):
        super().__init__(core)
        self.cache = {}
        self.max_bits = 0

    def add(self, a, b):
        assert type(a) is type(b) is int and min(a, b) >= 0
        if (a, b) in self.cache:
            self.calls["cached"] += 1
        else:
            out = super().add(a, b)
            self.cache[a, b] = out
            self.max_bits = max(self.max_bits, a.bit_length(), b.bit_length(), out.bit_length())
        return self.cache[a, b]

    def gap(self, old, n):
        self.calls["inverse_add_checked"] += 1
        return super().gap(old, n)


@dataclass
class State:
    t: int
    q: tuple
    pending: dict
    wall: tuple
    b: tuple

    def fields(self):
        return self.q, self.pending, self.wall, self.b


class Model:
    gates = ((0,),) * 8
    feedback = ((1, 2, 0),) * 8
    delays = (1, 2, 3)
    locations = cert.MATERIAL

    def __init__(self):
        self.a = Arithmetic()

    def target(self, v, j):
        return v ^ (4 >> j)

    def put(self, p, k, n):
        assert n > 0
        if k in p:
            p[k] = self.a.add(p[k], n)
            self.a.calls["merged"] += 1
        else:
            p[k] = n
            self.a.calls["direct_slot"] += 1


def event_flow(a, rows):
    out = {}
    for row in rows:
        if row[0] == "handoff":
            _, t, v, j, role, n, w = row
            assert j == role and w == (v ^ (4 >> j))
            label = f"handoff:{v}:{j}:{role}"
            assert label not in out
            out[label] = n
        else:
            key, t, v, done, phase, after, hist = row
            assert (key, done, phase, after, hist) == ("feedback-release", 1, 0, 1, [1, 0, 0])
            assert f"groups:{v}:0" not in out
            out[f"groups:{v}:0"] = done
            for j in range(3):
                out[f"commit:{v}:{j}:{j}"] = hist[phase]
    return out


rotation = ((0, 1, 2), (1, 2, 0), (2, 0, 1))
R = SimpleNamespace(State=State, event_flow=event_flow,
                    R10=SimpleNamespace(ROT=rotation, burst_unit=fb.burst))


def setup(c, extra, m):
    q, pending, wall, b = cert.orbit_field(c.phase)
    p = {}
    for v, j, role, r, n in pending:
        assert role == j and n == 1
        m.put(p, (v, j, role, m.a.add(r, extra.get((v, j, r), 0))), n)
    return State(c.phase + 1, q, p, wall, b)


def full_step(m, s):
    # Comparison-only marker. A distinct b in all 8 positions forces recomputation.
    mask = list(s.b)
    for loc in m.locations:
        mask[loc] = rotation[1][mask[loc]]
    marker = replace(s, b=tuple(mask))
    # The physical exterior advances everywhere, with no release on those sites.
    exterior = replace(s, b=tuple(rotation[1][x] for x in s.b))
    after, inc, size = local.repair_one(R, m, s, marker, exterior, {})
    assert size == 8
    return after, inc


def families():
    yield "upper", 1, {(0, 2, 1): 2, (1, 2, 1): 5, (1, 2, 3): 3}
    yield "upper_reflected", 5, {(4, 2, 1): 2, (5, 2, 1): 5, (5, 2, 3): 3}
    yield "lower", 3, {(v, j, r): 9 for v, j, role, r in cal.received_slots(3, {})}
    yield "same_field_deficit_9", 1, {(v, j, r): 18 for v, j, role, r in
                                     cal.received_slots(1, {}) if j == 2}
    yield "one_way_zero", 3, {(0, 2, 1): 184, (0, 2, 3): 182}
    for M in range(24, 31):
        yield f"seven_{M}", 1, {(0, 2, r): M - r for r in (1, 3)}
    yield "two_way_block", 5, {(v, 2, r): 85 for v in (2, 3) for r in (1, 3)}
    yield "zero_to_one", 1, {(1, 2, 1): 157, (1, 2, 3): 155, (0, 2, 3): 151}
    yield "one_to_one", 1, {(v, 2, 3): 129 for v in (4, 5)}
    yield "zero_crossing_square", 5, {(v, 2, r): 105 for v in (1, 2) for r in (1, 3)} | {
        (0, 1, 2): 105, (3, 1, 2): 105}
    yield "A_late_pair", 0, {(0, 2, 2): 163, (1, 2, 2): 163}
    yield "A_slow_link", 2, {(2, 1, 1): 42}
    for p in range(6):
        # Fixed nonuniform delays. Never sample or trim by outcome.
        yield f"mixed_{p}", p, {(v, j, r): (31 * v + 47 * j + 53 * r + 17 * p) % 71
                              for v, j, role, r in cal.received_slots(p, {})}


    for p, v, j, role, r in sorted(cert.expected_labels()):
        assert role == j
        yield f"atlas11_{p}_{v}_{j}_{r}", p, {(v, j, r): 11}
    for p, r in ((0, 2), (1, 1), (1, 3)):
        for d in (2, 10, 12, 19, 20):
            yield f"edge_{p}_{r}_{d}", p, {(0, 2, r): d}


def case(name, phase, extra):
    return cal.Case(name, phase, cal.received_slots(phase, extra))


def measure(c, extra, m, durations):
    work = Counter()
    (l0, l1), g = cal.levels(c, work)
    assert abs(l0 - l1) <= 1
    entry = cal.entry(c)
    assert max(0, c.M - 3) <= entry <= c.M + 12
    grid = c.name.startswith("atlas11_")
    H = 256 if grid else c.M + 24
    if len(extra) == 1:
        ((src, port, r), d), = extra.items()
        n = (d + 7) // 9 if port == 2 else 0
        eps = int(c.alpha == 2 and r == 1)
        if n:
            want = [n - 1, n - 1]
            want[src // 4] = n
            assert [l0, l1] == want
            assert entry == r + 1 + 9 * (n - 1) + (12 if n == 1 else 13)
        else:
            assert (l0, l1) == (0, 0) and entry == r + d
        def single_stamp(v, k, cap_n=n):
            distance = (v ^ src ^ (4 >> port)).bit_count()
            u = k - 2 * distance
            raw = min(cap_n, (u + 1 + eps) // 3) if u > 0 else 0
            return c.base(k) + 3 * max(0, raw - int((v ^ src ^ (4 >> port)) >= 4))
    assert H <= 256
    ledger = {}
    s = setup(c, extra, m)
    fields = []
    peak = 0
    checks = 0
    pre = None
    for h in range(H + 1):
        tic = time.perf_counter()
        if h:
            s, inc = full_step(m, s)
            for k, amount in inc.items():
                ledger[k] = m.a.add(ledger.get(k, 0), amount)
        durations["field_and_ledger"] += time.perf_counter() - tic
        tic = time.perf_counter()
        expected, obs = cal.observation(c, h)
        assert s.t == c.phase + 1 + h and s.fields() == expected and ledger == obs
        if h:
            step = {k: val - pre.get(k, 0) for k, val in obs.items() if val != pre.get(k, 0)}
            assert pre.keys() <= obs.keys() and step == inc
        pre = obs
        assert len(s.b) == 5832 and sum(map(sum, s.q)) + sum(s.pending.values()) == 48
        peak = max(peak, len(s.pending))
        fields.append(s.fields())
        checks += 1
        if len(extra) == 1:
            for v in range(8):
                a = ledger.get(f"groups:{v}:0", 0)
                assert (a == 0 or single_stamp(v, a) <= h) and single_stamp(v, a + 1) > h
        if h > H - 6:
            _, ref = cal.observation(case("base", c.phase, {}), h)
            assert set(ref) == set(ledger) and len(ref) == 56
            for label in ref:
                parts = label.split(":")
                lag = (l0, l1)[int(parts[1]) // 4]
                shift = 1 + int(parts[2]) if parts[0] == "handoff" else 0
                x = h - shift - c.alpha
                assert ref[label] - ledger[label] == x // 2 - (x - 3 * lag) // 2
        if h >= c.M + 12:
            for v in range(8):
                lag = (l0, l1)[v // 4]
                assert ledger.get(f"groups:{v}:0", 0) == 1 + (h - 3 * lag - c.alpha) // 2
        if c.name == "one_way_zero" or c.name.startswith("seven_"):
            n = (c.M + 4) // 7
            for v in range(8):
                reduction = (v ^ 1).bit_count() + int(v >= 4)
                k = ledger.get(f"groups:{v}:0", 0)
                def stamp(i):
                    lag = min(n - int(v >= 4), max(0, 1 + (i - 1) // 2 - reduction))
                    return 2 * i + 3 * lag
                assert (k == 0 or stamp(k) <= h) and stamp(k + 1) > h
        if h == c.M - 1:
            assert tuple(ledger.get(f"groups:{v}:0", 0) for v in range(8)) == g
        durations["observer_projection_and_check"] += time.perf_counter() - tic
    assert next(h for h in range(H - 5) if fields[h] == fields[h + 6]) == entry
    assert all(fields[h] == fields[h + 6] for h in range(entry, H - 5))
    assert all(fields[entry] != fields[entry + d] for d in range(1, 6))
    hits = [a for a in range(6) if fields[entry] == setup(case("base", a, {}), {}, m).fields()]
    assert len(hits) == int(l0 == l1)
    if c.name.startswith("upper"):
        assert entry == c.M + 12
        v = 7 if c.name == "upper" else 3
        assert (v, 2, 2, 1) not in fields[17][1] and fields[23][1][v, 2, 2, 1] == 1
    if c.name == "one_way_zero" or c.name.startswith("seven_"):
        n = (c.M + 4) // 7
        assert (l0, l1) == (n, n - 1) and entry == 7 * n + 8
        assert (6, 2, 2, 1) not in fields[entry - 1][1]
        assert fields[entry + 5][1][6, 2, 2, 1] == 1
    if c.name == "lower":
        assert entry == c.M - 3
    if c.name == "same_field_deficit_9":
        assert fields[H] == setup(case("base", (c.phase + H) % 6, {}), {}, m).fields()
        _, ref = cal.observation(case("base", c.phase, {}), H)
        assert ref.keys() == ledger.keys() and len(ref) == 56
        assert {ref[k] - ledger[k] for k in ref} == {9}
    return dict(name=c.name, phase=c.phase, M=c.M, levels=[l0, l1], g=g, ticks=H,
                max_pending_keys=peak, class_at_entry="RECOVERED" if hits else "NEW_CYCLE",
                original_indices=hits, entry=entry, period=6, checks=checks, levels_work=work)

def huge():
    """Independent formula in README §5. No native tick is charged or asserted."""
    n = 10 ** 60 + 19
    M = 7 * n + 1
    c = case("long_stock_interval", 1, {(0, 2, r): M - r for r in (1, 3)})
    work = Counter()
    ell, g = cal.levels(c, work)
    assert ell == (n, n - 1)
    assert g == tuple(2 * n + r for r in (0, 0, 1, 0, 2, 1, 3, 2))
    before = cal.history(c, M - 1)[1]
    for v in range(8):
        reduction = (v ^ 1).bit_count() + int(v >= 4)
        def stamp(k):
            return 2 * k + 3 * max(0, 1 + (k - 1) // 2 - reduction)
        assert before[v] == (stamp(g[v] - 1), stamp(g[v]))
    assert cal.entry(c) == M + 7
    return dict(M=M, n=n, levels=ell, g=g, last_two=before, entry=M + 7,
                work_until_M_minus_one=work, native_ticks=0)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--timing", type=Path)
    args = p.parse_args()
    m = Model()
    durations = Counter()
    cases = []
    for name, phase, delays in families():
        c = case(name, phase, delays)
        cases.append(measure(c, delays, m, durations))
        if len(cases) % 24 == 0:
            print("checked", len(cases), file=sys.stderr, flush=True)
    grid = [r for r in cases if r["name"].startswith("atlas11_")]
    assert len(grid) == 144 and sum(r["ticks"] for r in grid) == 36864
    assert Counter(tuple(r["levels"]) for r in grid) == {(0, 0): 72, (1, 2): 36, (2, 1): 36}
    assert len(cases) == 183 and {z["phase"] for z in cases} == set(range(6))
    work_brc = m.a.calls
    assert len(m.a.cache) == work_brc["parallel"]
    checks = sum(z["checks"] for z in cases)
    ticks = sum(z["ticks"] for z in cases)
    report = dict(cases=cases, atlas11=dict(cases=len(grid), ticks=sum(r["ticks"] for r in grid),
                                          counts=dict(Counter(r["class_at_entry"] for r in grid)),
                                          entry_histogram=dict(Counter(r["entry"] for r in grid))),
                  totals=dict(full_fields=checks, physical_ticks=ticks,
                                          all_material_row_updates=8 * ticks,
                                          all_named_increment_checks=ticks,
                                          cumulative_checks=checks,
                                          counts=dict(Counter(z["class_at_entry"] for z in cases))),
                  physical_kernel=dict(calls=work_brc, cache_entries=len(m.a.cache),
                                       largest_add_input_or_output_bits=m.a.max_bits),
                  analytical_only=huge(), pinned_files=DIGESTS)
    encoded = json.dumps(report, sort_keys=True, indent=2) + "\n"
    sys.stdout.write(encoded)
    sys.stdout.flush()
    if args.timing:
        seen = set()
        def byte_size(v):
            if id(v) in seen:
                return 0
            seen.add(id(v))
            size = sys.getsizeof(v)
            if type(v) is dict:
                size += sum(byte_size(k) + byte_size(val) for k, val in v.items())
            if type(v) is tuple:
                size += sum(byte_size(k) for k in v)
            return size
        counts = dict(python=sys.version.split()[0], output_bytes=len(encoded.encode()),
                      cache_reachable_bytes=byte_size(m.a.cache),
                      measured_intervals_wall_seconds=durations,
                      peak_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                      CPU_seconds=time.process_time(),
                      wall_seconds_from_limit_setup=time.perf_counter() - start)
        args.timing.write_text(json.dumps(counts, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
