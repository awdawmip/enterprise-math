"""Check the publication resolution delta at a pinned revision. Native inputs are optional."""
import argparse
from collections import Counter
import json
from pathlib import Path

from check_layers import ALL_ROWS, MANIFEST, SUBSET
from check_source import MAP, digest, git, require, verify_source

BASE = "cb26d68b7701ba66eb4e60d850ee1cf67e95ed82"
FILES = "8e7024f92c325799798d19ca8b25e61c32df8e21e11c1d07fa7451a72d4d2e68"
FULL = "b599524f344eba21fd9c48580eb2ddb7ba02bd215a91fa65c0af2208410f76ff"
PENDING = "9897367b79f4f58e56bb363f9f8c86f1863a96bff5ea6bf525026ac0010465ad"
TASKS = {
    "RS-P000-L1-NATIVE-CARRIER-CONTACT-BRIDGE":
        ("TP2-FBDBDBE1C5BDF65F97A0", 54),
    "RS-P000-PHILOSOPHY-FIRST-RETURN-PROFILE-1WL-N13-COLLISION-FRONTIER":
        ("TP2-2BB590EA80230A7A7D4C", None),
    "RS-P022-OBSERVATION-HISTORY":
        ("TP2-DE338F269CA11E9BC01B", 74),
    "RS-PERFECT-PRIME-TABLE-CRITICAL-COFACTOR-ALL-M-PROOF":
        ("TP2-3EAC29B49F71ABB92BEA", 69),
    "RS-R043C4-NATIVE-INTERFACE-LINK-SEPARATOR-CLOSURE":
        ("TP2-A63015C2EB99D00F2500", None),
}


def compare_registries(rev):
    def read_pair(path):
        return [json.loads(git("show", ref + ":" + path)) for ref in (BASE, rev)]

    old, new = read_pair("research_task_publication_quarantines.json")
    q = {r["task_id"]: r for r in old["quarantines"]}
    require(set(q) == set(TASKS) and new == dict(old, quarantines=[]), "quarantines")
    old, new = read_pair("research_task_record_audit_quarantines.json")
    kept = [v for v in old["quarantines"] if
            v["quarantine_id"] != "TRAQ-P022-D78-FORK-BLOCKED-BODY-20260907"]
    require(len(kept) == len(old["quarantines"]) - 1 and new == dict(old, quarantines=kept),
            "only P022 alias suppression retired")
    old, new = read_pair("research_task_publication_resolutions.json")
    added = new["resolutions"][len(old["resolutions"]):]
    require(len(added) == 5 and new == dict(old, resolutions=old["resolutions"] + added), "add only")
    resolutions = {r["task_id"]: r for r in added}
    require(resolutions.keys() == TASKS.keys(), "resolved task set")
    count = 0
    for task, (pid, _) in TASKS.items():
        r = resolutions[task]
        heads = sorted(q[task]["publication_ids"])
        count += len(heads)
        require(pid in heads and r["operational_publication_id"] == pid, task)
        require(sorted(r["retained_parallel_publication_ids"]) == heads, task)
        path = f"research_parallel_syntheses/{task}/{r['parallel_synthesis_id']}.json"
        synthesis = json.loads(git("show", rev + ":" + path))
        require(synthesis["operational_publication_id"] == pid and
                sorted(synthesis["publication_ids"]) == heads and
                synthesis["evidence_set_sha256"] == r["evidence_set_sha256"] and
                synthesis["intake_id"] == r["parallel_intake_id"], task)
        passes = r["reference_process"]
        require(set(synthesis["reference_pass_ids"]) == {passes["pass_1_id"], passes["pass_2_id"]}
                and passes["independence_statuses"] == ["SHARED_CONTROL_CONTEXT_DISCLOSED"] * 2, task)
        for p in heads:
            path = f"research_task_records/{task}/{p}.json"
            a, b = read_pair(path)
            require(a == b, path)
            for key in (path, a["taskbook_path"]):
                require(git("rev-parse", BASE + ":" + key) == git("rev-parse", rev + ":" + key), key)
    require(count == 12, "head count")


def read_rows(paths, hashes):
    full, pending = [sorted(json.loads(p.read_bytes()), key=lambda t: t["task_id"]) for p in paths]
    require((digest(full), digest(pending)) == hashes, "inventory hashes")
    require([r for r in full if r["dispatch_state"] == "NEEDS_DISPATCH"] == pending, "subset")
    rows = {r["task_id"]: r for r in full}
    require(len(rows) == len(full) == 558, "full inventory")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", help="commit containing this resolution and its bindings")
    parser.add_argument("--rows", nargs=4, type=Path, metavar=("OLD", "OLD_PENDING", "NEW", "NEW_PENDING"))
    args = parser.parse_args()
    rev = git("rev-parse", "--verify", "--end-of-options", args.revision + "^{commit}").decode().strip()
    compare_registries(rev)
    old, new = [json.loads(git("show", ref + ":" + MAP)) for ref in (BASE, rev)]
    before = verify_source(BASE, old, binding_count=355, formal_count=139, manifest_hash=MANIFEST)
    after = verify_source(rev, new, binding_count=358, formal_count=140, parent_count=71, manifest_hash=FILES)
    require(all(after[p] == data for p, data in before.items()), "prior 760 files")
    a, b = old["task_assignments"], new["task_assignments"]
    require({t: v for t, v in b.items() if t not in TASKS} == a, "prior assignments")
    for task, (pid, index) in TASKS.items():
        if index is None:
            require(task not in b, task)
        else:
            require(b[task]["publication_id"] == pid and b[task]["kind"] == "RESEARCH" and
                    b[task]["mother_problem_id"] == new["groups"][index]["mother_problem_id"], task)
    print("Five current selections, twelve immutable heads, ten disclosed checks, three new bindings.")
    if args.rows:
        first = read_rows(args.rows[:2], (ALL_ROWS, SUBSET))
        last = read_rows(args.rows[2:], (FULL, PENDING))
        require(first.keys() == last.keys() and {t for t in first if first[t] != last[t]} == TASKS.keys(),
                "only these five rows changed")
        for task, (pid, index) in TASKS.items():
            row = last[task]
            pair = ("DONE", "COMPLETE") if index is None else ("HANDOFF_READY", "NEEDS_DISPATCH")
            require(first[task]["dispatch_state"] == "BLOCKED" and row["publication_id"] == pid
                    and (row["state"], row["dispatch_state"]) == pair and not row.get("claim_id"), task)
        require(Counter(row["dispatch_state"] for row in last.values()) == {
            "NEEDS_DISPATCH": 357, "AWAITING_REVIEW": 1, "BLOCKED": 33, "DORMANT": 20, "COMPLETE": 147},
            "dispatch counts")
        require({t: (r["publication_id"], r["kind"]) for t, r in last.items()
                 if r["dispatch_state"] in ("NEEDS_DISPATCH", "AWAITING_REVIEW")} ==
                {t: (v["publication_id"], v["kind"]) for t, v in b.items()}, "all assignment pairs")
        print("Row files match the pre-resolution read and the pinned projection. 553 unchanged rows.")


if __name__ == "__main__":
    main()
