"""Issue the prefix certificate or audit it against the full finite example."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

from certificate import (Replay, PROFILES, ZERO, CUTS, BASIS, root_upper,
                         counts, digest, table_hash)


def external_row(record):
    assert len(record["values"]) == 61 and record["den"] > 0
    return tuple(F(v, record["den"]) for v in record["values"])


def words(i):
    return ["".join(s) for s in product("01", repeat=i)]


def verify_receipts(replay):
    fields = {"": {1: BASIS}}
    examined = transitions = 0
    residual = []
    for i in range(4):
        for h in words(i):
            for b in "01":
                fields[h+b] = replay.step(fields[h], h, b)
            assert replay.inner(fields[h], fields[h]) == sum(
                replay.inner(fields[h+b], fields[h+b]) for b in "01")
            if any(any(v[2:]) for v in fields[h].values()):
                residual.append(h)
    for receipt in replay.case["prefix_evidence"]:
        h = "".join(map(str, receipt["history"]))
        o = receipt["oracle"]
        assert o["phase_bindings"] == replay.binding
        for r in o["point_rows"]:
            assert external_row(r) == fields[h[:r["depth"]]].get(r["label"], ZERO)
            examined += 1
        for item in receipt["transitions"]:
            z, w = item["candidate"], item["latent_before"]
            assert z == (replay.typed.lookup(len(h), w) if item["auxiliary_bit"] else w)
            q, x, y, sq, pos, neg, pred = replay.score(fields[h], h, z)
            assert x == external_row(item["row_x"]) and y == external_row(item["row_y"])
            assert pred == item["predecessor"] and sq == F(item["proposal_norm_sum"])
            assert pos == F(item["plus_norm"]) and neg == F(item["minus_norm"])
            assert q == F(item["bit_probability_given_proposed_label"])
            transitions += 1
    for receipt in replay.case["checks"]:
        h = "".join(map(str, receipt["history"]))
        observed = {w: F(v) for w, v in receipt["joint_label_masses"]}
        expected = {w: replay.dot(v, v) for w, v in fields[h].items()}
        assert observed == expected and sum(expected.values()) == F(receipt["raw_child_mass"])
    assert residual
    summary = dict(archived_point_rows=examined, archived_transitions=transitions,
                   checked_child_edges=len(replay.case["checks"]),
                   nonzero_parent_residual_histories=residual,
                   complete_field_sha256=digest([[h, table_hash(field)]
                                                for h, field in sorted(fields.items())]))
    return fields, summary


def law(replay, fields, reference):
    joint = {("", 1): F(1)}
    scores, fallback = {}, []
    for i in range(4):
        if reference:
            assert joint == {(h, w): replay.dot(row, row)
                             for h in words(i) for w, row in fields[h].items()}
        next_terms = defaultdict(list)
        for (h, w), mass in sorted(joint.items()):
            assert len(h) == i
            for z in (w, replay.typed.lookup(i, w)):
                if (h, z) not in scores:
                    q, x, y, sq, pos, neg, pred = replay.score(fields[h], h, z)
                    if not sq:
                        fallback.append([h, z])
                    scores[h, z] = q
                q = scores[h, z]
                for b, prob in (("0", q), ("1", 1-q)):
                    if prob:
                        next_terms[h + b, z].append((mass / 2, prob))
        joint = {key: replay.endpoints.evaluate("joint_transition", terms)
                 for key, terms in sorted(next_terms.items())}
        assert sum(joint.values()) == 1
    if reference:
        assert joint == {(h, w): replay.dot(row, row)
                         for h in words(4) for w, row in fields[h].items()}
    return joint, scores, fallback


def tv(x, y):
    return sum(abs(x.get(k, 0) - y.get(k, 0)) for k in x.keys() | y.keys()) / 2


def marginal(law):
    probs = defaultdict(F)
    for (h, _), mass in law.items():
        probs[h] += mass
    return dict(probs)


def audit_profile(replay, true, joint, cert):
    profile = cert["profile"]
    fields = {}
    aggregate = []
    active_residual = []
    for layer in cert["layers"]:
        i = layer["depth"]
        assert layer["upper"] == layer["beta"] + root_upper(layer["epsilon"])
        for h in words(i):
            fields[h] = replay.field(profile, h)
            if any(any(v[2:]) for v in fields[h].values()):
                active_residual.append(h)
        beta = eps = F(0)
        for leaf in layer["leaves"]:
            g = leaf["prefix"]
            mass = err = inner = norm = F(0)
            for s in words(i - len(g)):
                v, u = true[g+s], fields[g+s]
                d = replay.add(v, u, -1)
                mass += replay.inner(v, v)
                err += replay.inner(d, d)
                inner += replay.inner(v, u)
                norm += replay.inner(u, u)
            assert mass == leaf["mass"]
            if leaf["bad"]:
                assert err == mass and inner == norm == 0
                beta += mass
            else:
                assert err == leaf["epsilon"] and inner == leaf["inner_product"]
                assert norm == leaf["approx_energy"]
                eps += err
            aggregate.append([i, g, mass, norm, inner, err])
        assert (beta, eps) == (layer["beta"], layer["epsilon"])
    new, scores, fallback = law(replay, fields, False)
    joint_tv = tv(joint, new)
    report_tv = tv(marginal(joint), marginal(new))
    assert 0 <= report_tv <= joint_tv <= cert["tv_upper"] <= 1
    return dict(aggregate_gram_sha256=digest(aggregate),
                final_joint_tv=joint_tv, report_tv=report_tv,
                directed_upper=cert["tv_upper"], fair_fallbacks=fallback,
                parent_residual_histories=active_residual,
                final_joint_sha256=digest([[h, w, v] for (h, w), v in sorted(new.items())]),
                example_final_readout=scores["000", 1],
                residual_history_scores=[[z, scores["100", z]]
                                         for h, z in sorted(scores) if h == "100"],
                finite_joint_support=len(new))


def family_arithmetic():
    # Automaton counts only, no claim of an infinite compiled gate bank.
    out = []
    for n in (35, 45, 63, 105, 255, 513):
        eta, t = F(1, 32), 2 * n
        k = 0
        while (1 << k) * eta**2 < t*t:
            k += 1
        length = t-1-5
        assert length >= k
        # State 1 means some 1 occurred in the last k preparation letters.
        machine = ([((0, 0), (1, 1))] * (length-k) +
                   [((0, 1), (1, 1))] * k)
        omitted, kept = counts(length, machine)
        assert omitted == 1 << (length-k)
        assert omitted + kept == 1 << length
        bound = F(1, 32) + (t-1-(5+k))*root_upper(F(1, 1 << k))
        bound += root_upper(F(31, 32 << k))
        assert bound <= F(1, 32) + eta + F(t, 1 << 48)
        out.append(dict(n=n, t=t, k=k, last_suffix_omitted=omitted,
                        last_suffix_kept=kept, directed_upper=bound))
    return out


def replay_all(program, cert):
    fields, verified = verify_receipts(program)
    joint, scores, fallback = law(program, fields, True)
    assert not fallback
    assert all(q == F(1, 2) for (h, _), q in scores.items() if len(h) == 3)
    outcomes = {proof["profile"]: audit_profile(program, fields, joint, proof)
                for proof in cert["certificates"]}
    assert tuple(outcomes) == PROFILES
    a, b = outcomes["quarter"], outcomes["shift"]
    assert a["aggregate_gram_sha256"] == b["aggregate_gram_sha256"]
    assert a["final_joint_tv"] == 0 < b["final_joint_tv"]
    assert a["report_tv"] == 0 < b["report_tv"]
    assert a["example_final_readout"] == F(1, 2) and b["example_final_readout"] == F(169, 290)
    assert a["residual_history_scores"] != b["residual_history_scores"]
    return dict(receipts=verified, profiles=outcomes,
                exact_final_support=len(joint), all_stages_stats=program.stats(),
                count_only_family=family_arithmetic())


def pretty(obj):
    return json.dumps(obj, default=str, sort_keys=True, indent=2) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    group = ap.add_mutually_exclusive_group()
    group.add_argument("--issue", action="store_true")
    group.add_argument("--verify", type=Path)
    group.add_argument("--audit", type=Path)
    args = ap.parse_args()
    if not (args.issue or args.verify or args.audit):
        ap.error("choose --issue, --verify FILE, or --audit FILE")
    replay = Replay()
    proof = replay.issue()
    if args.issue:
        print(pretty(proof), end="")
        return
    expected = (args.verify or args.audit).read_text()
    if pretty(proof) != expected:
        raise ValueError("certificate differs from the declared recipe or its reconstruction")
    if args.verify:
        print("Verified all prefix certificates")
    else:
        print(pretty(replay_all(replay, proof)), end="")


if __name__ == "__main__":
    main()
