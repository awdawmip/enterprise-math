#!/usr/bin/env python3
"""Q30 bounded graph replay. See README.md for input generation and limits."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from math import factorial
from pathlib import Path
from runpy import run_path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = "87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa"
PACKET = ("research_checks/P000_PHILOSOPHY_FIRST_RETURN_PROFILE_ITERATED_"
          "REFINEMENT_FRONTIER_CHECK_20260831.py")
MASS = ("research_artifacts/mcp/RS-P000-Q30-N15-FIRST-COLLISION-FRONTIER/"
        "MCP-6634360390c64e0788a1307fbc6d5fcb/95f3e4e690c012f7b2db/"
        "Q30_N15_SECTOR_COUNT_EXACT_CHECK_20261119.py")
PIN = {
    PACKET: "e0c6ce8d79fa4e725c89d0f7132c67d01ed48d47933a53c8f1aea45c3213fb14",
    MASS: "48d00c451dd79989d7f055ac9b757c4221cce1370909778daa8cc0377b8aaad8",
    "src/enterprise_math/division.py":
        "4421c6dc9acfaa61492137951e543973c010c6a127655126152cc18763cc35e9",
    "src/enterprise_math/exact_arithmetic.py":
        "f4f8feead82dc53a35e5fec495b31e46e64820f7b115c9efd6034063e68f8ad6",
    "src/enterprise_math/brc_weighted.py":
        "4f3e356227a1c964d33a3ddae94922463ba28097a43b8d1b8f6cd9ca5615fc9f",
}


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(path):
    h = sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


for filename, expected in PIN.items():
    check(digest(ROOT / filename) == expected, f"source drift: {filename}")
sys.path.insert(0, str(ROOT / "src"))
from enterprise_math.brc_weighted import (
    CWM_ZERO, CWM_ONE, cwm_edge, cwm_recoalesce, cwm_propagate,
)
from enterprise_math.exact_arithmetic import division, brc_evaluate_division


def unit_table(n):
    state = CWM_ZERO
    rows = []
    for _ in range((1 << (1 + n // 2)) - 1):
        nxt = cwm_recoalesce(state, CWM_ONE)
        rows.append(f"{state.count} {nxt.count} {nxt.count} {nxt.total} {nxt.dominant}\n")
        state = nxt
    return "".join(rows).encode("ascii")


def combine_units(k):
    """Binary union of disjoint intervals, each carrying k unit histories."""
    ans = CWM_ZERO
    block = CWM_ONE
    while k:
        if k & 1:
            ans = cwm_recoalesce(ans, block)
        k >>= 1
        if k:
            block = cwm_recoalesce(block, block)
    return ans


def cwm_dict(state):
    for weight in state.total, state.dominant:
        check(weight.denominator == 1, "integer orbit weights")
    return dict(count=state.count, total=int(state.total), dominant=int(state.dominant))


def allowed(n):
    return (16, 18) if n == 19 else tuple(range(2, n+1, 2))


def discrete_by_degree(adj):
    n = len(adj)
    colors = tuple(row.bit_count() for row in adj)
    for _ in range(n-2):
        sigs = [(c, tuple(sorted(colors[w] for w in range(n) if adj[v] >> w & 1)))
                for v, c in enumerate(colors)]
        legend = sorted(set(sigs))
        if len(legend) == n:
            return True
        if len(legend) == len(set(colors)):
            return False
        colors = tuple(legend.index(sig) for sig in sigs)
    raise ValueError("degree partition bound")


def orbit_sectors(n, hist):
    counter = run_path(str(ROOT / MASS))
    connected = counter["connected"]
    for r, known in counter["N14"].items():
        check(connected(r, 14-r) == known, "target routine regression")
    sectors = []
    overall = CWM_ZERO
    for r in allowed(n):
        normalizer = factorial(r) * factorial(n-r)
        subtotal = CWM_ZERO
        entries = []
        for (k, aut), freq in sorted(hist.items()):
            if k != r:
                continue
            trace = brc_evaluate_division(division(normalizer, aut))
            check(trace.remainder == 0 and trace.reconstruct() == normalizer
                  and trace.collapsed_numerator == normalizer, "orbit trace")
            orbit = cwm_edge(trace.quotient)
            subtotal = cwm_recoalesce(subtotal, cwm_propagate(orbit, combine_units(freq)))
            entries.append([aut, freq, trace.quotient])
        target = connected(r, n-r)
        check(subtotal.total == target, f"sector {r} mass")
        sectors.append(dict(r=r, connected_target=target, orbit_cwm=cwm_dict(subtotal),
                            aut_frequency_orbit=entries))
        overall = cwm_recoalesce(overall, subtotal)
    return sectors, cwm_dict(overall)


def decode(n, token):
    data = token.encode("ascii")
    check(data[0] == 63+n, "sample order")
    adj = [0]*n
    k = 0
    for v in range(n):
        for w in range(v):
            if data[1 + k//6] - 63 & (32 >> (k % 6)):
                adj[w] |= 1 << v
                adj[v] |= 1 << w
            k += 1
    return tuple(adj)


def encode(sig):
    old, nb = sig
    fields = bytes([old, *(j+1 for j in nb)]).ljust(4, b"\0")
    return int.from_bytes(fields, "big")


def packet_witness(frozen, adj):
    profiles, last_colors, packet, stabilization = frozen["stable_packet"](adj)
    legend0, layers, final = packet
    colors = tuple(legend0.index(p) for p in profiles)
    rows = []
    semantic = [tuple(sorted(profiles))]
    for legend in layers:
        sigs = []
        for v, row in enumerate(adj):
            neighbors = tuple(sorted(c for w, c in enumerate(colors) if row >> w & 1))
            sigs.append((colors[v], neighbors))
        check(tuple(sorted(set(sigs))) == legend, "legend")
        colors = tuple(legend.index(sig) for sig in sigs)
        rows.extend(sorted(map(encode, sigs)))
        semantic.append(tuple(sorted(sigs)))
    check(colors == last_colors and tuple(sorted(colors)) == final, "final colors")
    return [x for row in profiles for x in row] + rows, semantic, stabilization


def verify(n, stream, log):
    frozen = run_path(str(ROOT / PACKET))
    width = 2 + (n*(n-1)//2 + 5)//6
    check(stream.stat().st_size % width == 0, "graph6 file width")
    extent = stream.stat().st_size // width
    hist = {}
    projected = {}
    isolated = {}
    depths = []
    collisions = []
    samples = {}
    count = None
    with stream.open("rb") as src:
        for line in log.decode("ascii").splitlines():
            tag, *values = line.split()
            if tag == "count":
                check(count is None, "duplicate counts")
                count = tuple(map(int, values))
            elif tag == "projected":
                r, size, singleton = map(int, values)
                check(n == 19 and r in allowed(n) and r not in projected, "projected sector")
                projected[r] = size
                isolated[r] = singleton
            elif tag == "aut":
                r, aut, freq = map(int, values)
                check(r in allowed(n) and min(aut, freq) >= 1
                      and (r, aut) not in hist, "orbit histogram")
                hist[r, aut] = freq
            elif tag == "depth":
                depths.append(tuple(map(int, values)))
            elif tag == "collision":
                check(len(values) == 2, "collision row")
                collisions.append(sorted(values))
            elif tag == "sample":
                i, token, r = int(values[0]), values[1], int(values[2])
                check(0 <= i < extent, "sample index")
                src.seek(i * width)
                check(src.read(width) == (token+"\n").encode("ascii"), "sample bytes")
                adj = decode(n, token)
                check(frozen["connected"](adj), "sample connected")
                check(Counter(row.bit_count() for row in adj) == Counter({2: n-r, 3: r}),
                      "sample degrees")
                raw, semantic, stab = packet_witness(frozen, adj)
                check(raw == list(map(int, values[3:])), "frozen profiles or round signatures")
                samples[i] = (token, r, adj, semantic, stab)
            else:
                raise ValueError(f"unknown row {tag}")
    order, reps, excluded, scalar, largest, double_checked = count
    check(order == n and extent == reps + excluded and excluded == int(n != 19), "input count")
    sectors, overall = orbit_sectors(n, hist)
    check(overall["count"] == reps == sum(hist.values()), "orbit census")
    if n == 19:
        for r in allowed(n):
            check(0 < projected[r] <= hist[r, 1], "discrete count")
            sector_size = sum(freq for (s, _), freq in hist.items() if s == r)
            check(0 <= isolated[r] <= sector_size-projected[r], "degree quotient singletons")
            seen = {discrete_by_degree(s[2]) for s in samples.values() if s[1] == r}
            check(seen == {False, True}, "projected and unresolved sector samples")
    tracked = reps - sum(projected.values()) - sum(isolated.values())
    check(1 <= scalar <= tracked and largest <= double_checked <= tracked, "scalar statistics")
    check(len(depths) == n+1, "depth range")
    check({s[1] for s in samples.values()} == set(allowed(n)), "sector samples")
    first_unique = next((t for t, _, pairs, *_ in depths if not pairs), None)
    first_pair = {}
    records = []
    for t, z in enumerate(depths):
        t_read, classes, pairs, tied, maximum, a, b, *within = z
        check(t == t_read and len(within) == n//2, "layer")
        check(tied <= tracked and 1 <= maximum <= max(1, tied), "class sizes")
        check(0 <= sum(within) <= pairs and min(within) >= 0, "pair breakdown")
        check((t == 0 or sum(within) == pairs), "degrees recovered by round one")
        check(0 <= tracked-classes <= pairs and pairs*2 <= tied*(maximum-1), "pair bounds")
        check((pairs == 0) == (tied == 0) == (classes == tracked) == (maximum == 1),
              "injectivity criterion")
        if t:
            prev = depths[t-1]
            check(prev[1] <= classes and prev[2] >= pairs and prev[3] >= tied
                  and prev[4] >= maximum, "nested refinement")
        else:
            check(scalar <= classes and largest >= maximum and double_checked >= tied,
                  "moment prefilter")
        if pairs:
            check(a < b, "witness order")
            x, y = samples[a], samples[b]
            check(x[3][:t+1] == y[3][:t+1], "sample ties through stated layer")
            first_pair[t] = [a, b]
        else:
            check(a == b == 0, "no tied witness")
        if first_unique is None or t <= first_unique:
            records.append(dict(depth=t, classes=classes, pairs=pairs,
                                graphs_in_ties=tied, largest=maximum,
                                same_sector_pairs_by_ascending_r=within))
    check(depths[-1][2] == len(collisions), "final tie rows")
    zero = (0,)*n
    for ta, tb in collisions:
        a, b = decode(n, ta), decode(n, tb)
        check(frozen["stable_packet"](a)[2] == frozen["stable_packet"](b)[2], "full tie")
        check(not frozen["isomorphic"](a, b, zero, zero, zero, zero), "true collision")
    last_pair = []
    if first_unique:
        a, b = first_pair[first_unique-1]
        x, y = samples[a], samples[b]
        check(x[3][first_unique] != y[3][first_unique], "last pair separates")
        check(not frozen["isomorphic"](x[2], y[2], zero, zero, zero, zero),
              "last pair non-isomorphic")
        last_pair = [a, b]
    result = dict(
        n=n, exact_source_revision=SOURCE, source_sha256=PIN,
        entrypoint=f"python3 -B replay.py --run {n} --input n{n}.g6",
        graph6_sha256=digest(stream), graph6_bytes=extent*width,
        census_cpp_sha256=digest(HERE / "census.cpp"),
        raw_stdout_sha256=sha256(log).hexdigest(),
        cwm_table_sha256=sha256(unit_table(n)).hexdigest(),
        input_carrier="graph6, connected simple subcubic, degrees in {2,3}, r>0",
        branch_identity_and_provenance="graph6 row, vertex, cycle length and undirected cycle edge set. Orbit weights use distinct graph6 rows.",
        observer_and_future_operation_scope="root counts and n multiset refinements. Fixed-degree orbit mass by sector only.",
        operation_semantics="unit CWM union. CWM orbit weight by exact BRC division and serial propagation.",
        output_and_residual_certificate="sector mass residuals and orbit division remainders all zero. final_ties lists every R_n collision.",
        excluded_connected_cycles=excluded, overall_fixed_degree_cwm=overall,
        sectors=sectors, representatives=reps, moment_bins=scalar,
        largest_moment_bin=largest, checked_by_both_cycle_methods_before_samples=double_checked,
        depths_through_first_injective=records, first_injective=first_unique,
        checked_through_depth=n, final_ties=sorted(collisions), last_tied_pair=last_pair,
        first_tied_pair_by_depth=first_pair,
        frozen_samples=[dict(line_zero_based=i, graph6=s[0], r=s[1], stabilization=s[4])
                        for i, s in sorted(samples.items())],
    )

    if n == 19:
        result["entrypoint"] = "python3 -B replay.py --run 19 --input n19lift.g6"
        result["input_carrier"] = "graph6, connected simple subcubic, r in {16,18} only"
        result["observer_and_future_operation_scope"] = (
            "Degree refinement is a projection of Q30. All discrete representatives "
            "distinguished at depth n. Only non-discrete repeated degree rows require the full observer."
        )
        result["degree_discrete_unique_by_r"] = projected
        result["degree_non_discrete_singletons_by_r"] = isolated
        result["degree_rows_remaining_for_exact_profiles"] = tracked
        result["rechecked_inside_repeated_moment_bins"] = double_checked
        result["checked_by_both_cycle_methods_before_samples"] = tracked
        result["all_residual_profiles_crosschecked"] = True
        result["lift19_c_sha256"] = digest(HERE / "lift19.c")
        result["first_injective_residual_only"] = result.pop("first_injective")
        result["depths_residual_only"] = result.pop("depths_through_first_injective")
        result["all_representatives_unique_at_n"] = not collisions
        result["depth_scope"] = (
            "Moment bins, depth counts, tied witnesses and earliest separating layer "
            "refer only to repeated non-discrete degree rows. No minimum depth claim for n=19."
        )
    return result


def run(n, stream):
    with tempfile.TemporaryDirectory() as name:
        tmp = Path(name)
        table = tmp / "table.txt"
        table.write_bytes(unit_table(n))
        exe = tmp / "census"
        subprocess.run(["g++", "-std=c++17", "-O3", f"-DORDER={n}",
                        str(HERE / "census.cpp"), "-o", str(exe)], check=True)
        return subprocess.check_output([str(exe), str(stream), str(table)])


def marked_ring(frozen, t, extra, gap):
    m = 4*t
    edges = [(i, (i+1) % m) for i in range(m)]
    next_vertex = m
    for mark, inserted in ((0, 0), (gap, extra)):
        old = mark
        for _ in range(inserted):
            edges.append((old, next_vertex))
            old = next_vertex
            next_vertex += 1
        a = next_vertex
        edges += [(old, a), (a, a+1), (a+1, a+2), (a+2, a)]
        next_vertex += 3
    check(next_vertex == m + 6 + extra, "family order")
    return frozen["adj_from_edges"](next_vertex, edges)


def depth_examples():
    frozen = run_path(str(ROOT / PACKET))
    for t in range(1, 10):
        for extra in range(4):
            pair = [marked_ring(frozen, t, extra, gap) for gap in (2*t-1, 2*t)]
            for graph in pair:
                check(frozen["connected"](graph), "family connected")
                check(Counter(v.bit_count() for v in graph) == {3: 4, 2: len(graph)-4},
                      "family degree sector")
            a, b = [packet_witness(frozen, graph)[1] for graph in pair]
            check(a[:t+1] == b[:t+1] and a[t+1] != b[t+1], "claimed separation")
    print("36 pairs, n = 10 through 45, all first distinctions at 1 + floor((n-6)/4)")


def main():
    parser = argparse.ArgumentParser()
    action = parser.add_mutually_exclusive_group(required=True)
    for option in ("--run", "--verify", "--table"):
        action.add_argument(option, dest=option[2:], type=int, choices=(16, 17, 18, 19))
    action.add_argument("--depth", action="store_true")
    parser.add_argument("--input", type=Path)
    parser.add_argument("--log", type=Path)
    args = parser.parse_args()
    if args.depth:
        depth_examples()
        return
    if args.table:
        sys.stdout.buffer.write(unit_table(args.table))
        return
    if not args.input:
        parser.error("--input required")
    if args.verify and not args.log:
        parser.error("--log required with --verify")
    raw = run(args.run, args.input) if args.run else args.log.read_bytes()
    result = verify(args.run or args.verify, args.input, raw)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
