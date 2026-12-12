"""Controls, two complete CRT inputs and a reproducible operational census."""
from bisect import bisect_left
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from math import gcd, isqrt, prod
from random import Random

from window import Instance, Q, RankMask, checksums, prepare, reconstruct_factors, scan, support


def digest(values):
    return sha256(json.dumps(values, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def kernel(setup, counts):
    """Declared word-operation tariff. No conversion to machine cycles."""
    d, c = Counter(setup), counts
    pairs = c["diag_pairs"] + c["scan_pairs"]
    tests = c["diag_mods"] + c["scan_mods"]
    return {
        "index": (d["zeroed_u64_slots"] + 5 * d["rank_mods_and_bit_positions"]
                  + 5 * d["subtract_compare_lookup_or_store"] + d["negative_shift_additions"]
                  + 4 * d["symmetry_equalities"] + d["symmetry_mods"]),
        "rank_bounds": 4 * c["clip_comparisons"] + 3 * c["clip_calls"],
        "pair_probes": 4 * pairs + 3 * tests,
        "word_certificates": (5 * c["pieces"] + 2 * c["phase_mods"] + 2 * c["mirrored_pieces"]
                              + 17 * c["tested_words"] + 8 * c["kept_words"]),
        "rank_decode": 10 * c["emitted_set_bits"] + 2 * c["mirrored_outputs"],
    }


def summarize(records, truth, n, method):
    bypart = {}
    costs = {}
    for part in ("full", "tail"):
        counts, stats = Counter(), Counter()
        for got, ref in zip(records, truth, strict=True):
            b, mark, detected, n_out, meter = got
            b0, _, zeros, n_ref, check = ref
            assert b == b0 and n_out == n_ref
            if (part == "full") != (len(b) == n):
                continue
            empty = n_ref == 0
            assert detected <= zeros
            assert not mark or empty
            if method in ("point", "rank", "mirror"):
                assert detected == zeros and mark == empty
            stats.update(meter)
            counts["blocks"] += 1
            counts["right_values"] += len(b)
            counts["zero_right_values"] += zeros
            counts["recognized_zero_right_values"] += detected
            counts["empty_blocks"] += empty
            counts["empty_block_values"] += empty * len(b)
            counts["recognized_blocks"] += mark
            counts["recognized_block_values"] += mark * len(b)
            counts["missed_blocks"] += empty and not mark
            counts["false_rejections"] += mark and not empty
            counts["pairs_in_empty_blocks"] += empty * check["scan_pairs"]
            counts["pairs_in_recognized_blocks"] += mark * check["scan_pairs"]
            counts["base_pairs"] += check["scan_pairs"]
            counts["outputs"] += n_out
        bypart[part] = dict(counts)
        costs[part] = stats
    return bypart, costs


def comparative(obj, block_size):
    """Finish each paid scan without passing it any other scan's answers."""
    direct = scan(obj, block_size, "direct")
    _, flow, reference, output, raw = direct
    common = Counter()
    unfiltered = checksums(raw, common, "offline_raw_sort_comparisons")
    common["offline_raw_extra_materializations"] = len(raw)
    expected = checksums(output, common, "direct_output_sort_comparisons")
    factors = reconstruct_factors(output, obj.N, common)
    sorted_ref = sorted(output)
    assert len(raw) == sum(stat["scan_pairs"] for *_, stat in reference)
    assert len(set(v for block, *_ in reference for v in block)) == flow["row_value_divmod_multiply_two_adds"]
    results = {}
    for method in ("direct", "point", "envelope", "rank", "mirror"):
        setup, flow2, records, emitted, _ = direct if method == "direct" else scan(obj, block_size, method)
        assert flow2 == flow
        assert sorted(emitted) == sorted_ref
        audit = Counter()
        assert reconstruct_factors(emitted, obj.N, audit) == factors
        assert checksums(emitted, audit, "output_sort_comparisons") == expected
        verdict, cost = summarize(records, reference, block_size, method)
        total = cost["full"] + cost["tail"]
        bill = kernel(setup, total)
        mods = (total["diag_mods"] + total["scan_mods"] + total["phase_mods"]
                + setup.get("rank_mods_and_bit_positions", 0) + setup.get("symmetry_mods", 0))
        results[method] = {
            "index_build": setup, "scan": cost, "verdict": verdict,
            "max_retained_word_records": max((s["records_in_block"] for *_, s in records), default=0),
            "kernel_meter": bill, "kernel_score": sum(bill.values()),
            "filter_mods_including_index": mods,
            "output_audit_and_discriminants": audit,
        }
    return {
        "block_size": block_size,
        "raw": unfiltered, "after_three": expected, "factors": factors,
        "common_row_flow": dict(flow),
        "ordered_right_blocks_sha256": digest([r[0] for r in reference]),
        "external_checks": dict(common),
        "methods": results,
    }


def certify_positive(obj, tests):
    assert obj.setup["four_sizes"] == [270, 216, 75, 63]
    assert len(obj.U) == 58320
    gaps = lambda xs: max(y - x for x, y in zip(xs, xs[1:] + [xs[0] + obj.M]))
    # This independent full V materialization and sort are charged as checks.
    costs = Counter()
    from window import ordered
    V = ordered([(x + y) % obj.M for x in obj.X for y in obj.Y], costs, "offline_V_sort_comparisons")
    costs["offline_V_pair_add_mod"] = len(V)
    costs["U_largest_gap"] = gaps(obj.U)
    costs["V_largest_gap"] = gaps(V)
    assert (gaps(obj.U), gaps(V)) == (2259090900, 17270967168)
    for test, expected in zip(tests, [(2331, 896), (1134, 180)], strict=True):
        full = test["methods"]["envelope"]["verdict"]["full"]
        assert (full["blocks"], full["empty_blocks"]) == expected
        assert full["recognized_blocks"] == 0
        if test["block_size"] == 2:
            assert test["methods"]["envelope"]["scan"]["full"]["diag_mods"] == 32065
        assert test["raw"]["count"] == 18398
        assert test["raw"]["sha256"] == "40f8522b3f1631382e8e2f7fb32be1694eb282e01731edddc97ec68e1661ae56"
        assert test["after_three"]["count"] == 2245
        assert test["factors"] == [(1001000010, 1000003, 1000000007)]
        assert test["common_row_flow"]["row_value_divmod_multiply_two_adds"] == 4725
        assert sum(row["zero_right_values"] for row in test["methods"]["rank"]["verdict"].values()) == 2916
    return dict(costs)


def audit_fresh(obj, groups, tests):
    # A separate whole-integer census only on the new complete-support case.
    unit = Counter()
    S = {q: support(obj.N, q, unit) for q in sum(groups, []) + list(Q)}
    values = range(obj.E + obj.c, obj.E + obj.c + obj.width)
    unit["all_integers"] = len(values)
    for q, good in S.items():
        unit["integer_channel_tests"] += len(values)
        values = [x for x in values if x % q in good]
    ref = checksums(values, unit, "output_sort_comparisons")
    for t in tests:
        assert t["after_three"] == ref
        methods = t["methods"]
        direct = methods["direct"]["kernel_score"]
        assert methods["rank"]["kernel_score"] < direct
        if obj.name == "wide35":
            b = len(obj.X) * len(obj.Y)
            assert b == 136 * 211
            assert t["raw"]["count"] >= 37 * b
            assert t["common_row_flow"]["row_value_divmod_multiply_two_adds"] <= 2 * b
            adjust = methods["rank"]["kernel_meter"]["index"]
            assert direct - methods["rank"]["kernel_score"] >= 39 * b - adjust > 0
        assert methods["envelope"]["verdict"]["full"]["missed_blocks"] > 0
        assert methods["rank"]["verdict"]["full"]["missed_blocks"] == 0
    return dict(unit)


def abstract_checks():
    N, period = 35, prod(Q)
    S = {q: support(N, q, Counter()) for q in Q}
    bits = lambda t: "".join(str(int(t % q in S[q])) for q in Q)
    assert bits(0) == "000" and bits(12) == "111"
    assert [bits(t) for t in (4, 8, 15)] == ["010", "001", "100"]
    assert [bits(t) for t in (1, 2, 3)] == ["110", "101", "011"]

    def check(U, V, E, c, W):
        fake = Instance("abstract", N, period, E, c, W, U, [], [], S, Counter())
        index = RankMask(fake, False)
        got, expect = [], []
        for v in V:
            l, r = bisect_left(U, c - v), bisect_left(U, c + W - v)
            got.extend(index.emit(index.matches(v, l, r, Counter()), Counter()))
            expect.extend(E + u + v for u in U
                          if c <= u + v < c + W and bits(E + u + v) == "111")
        assert got == expect
        return got

    assert not check([0, 12], [-12, 0], 0, 0, 1)
    assert not check([0, 100, 200], [-185, -92, 4], 0, 4, 12)
    assert not check([0, 100, 200], [-197, -98, 1], 0, 1, 3)
    assert check([0, 12], [0], 0, 0, 13) == [12]
    assert not check([0, 12], [0], 0, 0, 12)
    # Same extrema, count, even the three labeled marginal residue multisets.
    def crt(coords):
        return sum(z * (period // q) * pow(period // q, -1, q)
                   for z, q in zip(coords, Q)) % period
    # Use distinct 37/41 coordinates for a second, nonzero, all-failing tuple.
    bad = [next(t for t in range(1, q) if t not in S[q]) for q in Q]
    good = [12, 12, 12]
    x = sorted([0, crt([*good[:2], bad[2]]), crt([*bad[:2], good[2]]), period])
    y = sorted([0, crt(good), crt(bad), period])
    assert len(set(x)) == len(set(y)) == 4
    assert all(sorted(t % q for t in x) == sorted(t % q for t in y) for q in Q)
    assert not check(x, [0], 0, 0, period + 1)
    assert check(y, [0], 0, 0, period + 1) == [12]
    # For arbitrary right phases, no nonzero translation fixes the accept set.
    assert all(all({(t + shift) % q for t in S[q]} != S[q]
                   for shift in range(1, q)) for q in Q)
    rng = Random(78894)
    for _ in range(100):
        U = sorted(rng.sample(range(10000), rng.choice((1, 63, 64, 65, 127, 128, 129))))
        V = sorted(rng.sample(range(-15000, 15000), 27))
        check(U, V, rng.randrange(-10**12, 10**12), rng.randrange(-4000, 4000), rng.randrange(1, 14000))
    return {"unlabeled_marginals_empty": x, "unlabeled_marginals_hit": y,
            "mixed_rank_word_abstract_cases": 100, "translation_period": period}


def signed_crt_checks():
    cases = crossed = 0
    for N, groups in ((35, [[13], [17], [8], []]), (1, [[3], [4], [5], [7]]),
                      (11, [[3], [5], [8], [13]]), (35, [[8], [], [], []]),
                      (1, [[], [], [], []])):
        M = prod(map(prod, groups))
        for L, w in ((-2 * M - 1, 1), (-M - 3, M), (-1, M), (0, M), (M + 1, min(17, M)),
                     (10**18 * M + M - 1, M)):
            obj = prepare("control", N, groups, L, w)
            S = {q: support(N, q, Counter()) for q in sum(groups, []) + list(Q)}
            expected = [t for t in range(L, L + w) if all(t % q in x for q, x in S.items())]
            for mode in ("direct", "point", "envelope", "rank", "mirror"):
                records = scan(obj, 3, mode)
                assert sorted(records[3]) == expected
                cases += 1
            crossed += obj.c + w > M
    return {"comparison_runs": cases, "crossed_period_inputs": crossed}


def main():
    controls = {**abstract_checks(), **signed_crt_checks()}
    L = isqrt(4 * 1000003007000021 - 1) + 1
    params = (
        ("positive", 1000003007000021, [[7, 13, 29], [32, 19, 23], [11, 31], [3, 25, 17]], L, 1 << 30),
        ("full35", 35, [[127], [], [271], [421]], 12, 20 * 271 * 421),
        ("wide35", 35, [[127], [], [271], [421]], 12, 100 * 271 * 421),
    )
    results = {}
    for name, N, groups, start, width in params:
        obj = prepare(name, N, groups, start, width)
        extra = Counter()
        if name == "positive":
            # Restore the period-27 channel as a separate validation only.
            s3 = support(N, 3, extra)
            assert {x for x in range(27) if x % 3 in s3} == support(N, 27, extra)
        tests = [comparative(obj, b) for b in (2, 4)]
        assert tests[0]["raw"] == tests[1]["raw"]
        assert tests[0]["after_three"] == tests[1]["after_three"]
        audit = certify_positive(obj, tests) if name == "positive" else audit_fresh(obj, groups, tests)
        results[name] = {"N": N, "groups": groups, "L": start, "W": width, "M": obj.M,
                         "common_setup": obj.setup, "independent_checks": audit,
                         "extra_period_check": extra, "blocks": tests}
    print(json.dumps({"controls": controls, "measurements": results}, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
