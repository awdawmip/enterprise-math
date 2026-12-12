"""R50 read-only parent-closure differential. Run at repository root."""
import argparse
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_source import blobs, digest, git, require
from check_forks import FULL, PENDING
import check_hj

REF = "f9ee32ce96a13bcc45d25d16c681500613830458"
PARENT = "RS-NATIVE-FILAMENT-COUPLED-SELECTION-INDEPENDENT-AUDIT"
GEN = "OG-7190F25EA3CAE970C90A"
BASE = "RS-NATIVE-FILAMENT-POSTAUDIT-HYPERBOLA-JOUKOWSKI-"
FIRST = BASE + "INDEPENDENT-REPLICATION"
SECOND = BASE + "EXTERNAL-PRIOR-ART-AUDIT"
THIRD = "RS-JOUKOWSKI-Q2S-MINUS3-SATURATION-THEOREM-EVIDENCE-ADMISSION"
OTHER = "RS-NATIVE-FILAMENT-COUPLED-SELECTION-EXTERNAL-NOVELTY-INDEPENDENT-REEXECUTION"
PIDS = {FIRST: "TP2-7022EC048DC373BFA4CB", SECOND: "TP2-0B9541A191FE5231A19B",
        THIRD: "TP2-211BAC882512A96586FE"}


def get(path):
    return json.loads(git("show", REF + ":" + path))


def public():
    check_hj.main()
    for path, checksum in check_hj.PINS:
        require(sha256(git("show", REF + ":" + path)).hexdigest() == checksum, path)
    require(check_hj.raw(check_hj.NEW) == git("show", REF + ":" + check_hj.NEW), "follow-up")
    head = get(f"research_objective_heads/{PARENT}.json")
    event = get(f"research_objective_head_events/{PARENT}/{GEN}.json")
    raw = git("show", f"{REF}:research_objective_records/{PARENT}/{GEN}.json")
    goal = json.loads(raw)
    for entry in (goal, head, event):
        require(entry["objective_generation_id"] == GEN and entry["objective_id"] == PARENT
                and entry["objective_status"] == "OPEN" and entry["generation"] == 1, "head")
    require(head["objective_record_sha256"] == event["objective_record_sha256"]
            == "sha256:" + sha256(raw).hexdigest(), "generation pin")
    instant = datetime.fromisoformat(event["selected_at"])

    index = {p.decode(): s.split()[-1].decode()
             for z in git("ls-tree", "-rz", REF, "--", "research_task_records").split(b"\0") if z
             for s, p in [z.split(b"\t", 1)] if p.endswith(b".json")}
    family = {}
    with blobs(index, {}) as read:
        for path in index:
            row = json.loads(read(path))
            if row.get("parent_objective_id") == PARENT:
                require(path == f"research_task_records/{row['task_id']}/{row['publication_id']}.json", path)
                require(row["publication_id"] not in family, "duplicate publication")
                family[row["publication_id"]] = row
    old = "TP2-39ACFC69F85D8661CFBF"
    require(set(family) == set(PIDS.values()) | {old}, "family")
    require(family[PIDS[SECOND]]["supersedes_publication_id"] == old, "supersession")
    for name, pid in PIDS.items():
        t = family[pid]
        require(t["task_id"] == name, name)
        if name == FIRST:
            require(datetime.fromisoformat(t["published_at"]) < instant, "not pre-selection")
            require(not t.get("parent_objective_generation_id"), "unexpected direct pin")
            require(not git("ls-tree", "-r", REF, "--",
                            f"research_task_objective_bindings/{name}/{pid}.json"), "sidecar exists")
        else:
            require(t["parent_objective_generation_id"] == GEN and
                    datetime.fromisoformat(t["published_at"]) >= instant, "direct pin")
    rid = "RR-3C324C54A36F6639C8F6"
    did = "DR-0253D8CB193437644D31"
    fid = "DFU-D155C718D17BC53E3F60"
    files = [
        (f"research_result_records/{THIRD}/{rid}.json",
         "598b00bb66fbba9a8f9211ac1ab6af11b4e92d50b0bb4e5db82c1e8b87d728df"),
        (f"research_result_reviews/{rid}/{did}.json",
         "b3f62aed3ee77dcdff5a65e8c082210236a1ba193a1db7edd44e57aadbb1155b"),
        (f"research_driver_followups/{did}/{fid}.json",
         "c91e24d5cc2da00769f464df1860eda71bcd3be5c23f267fd6592225a56d4d4f")]
    for path, checksum in files:
        require(sha256(git("show", REF + ":" + path)).hexdigest() == checksum, path)
    result, review, follow = [get(path) for path, _ in files]
    require(result["publication_id"] == review["publication_id"] == PIDS[THIRD] and
            result["result_id"] == review["result_id"] == follow["result_id"] == rid and
            review["review_id"] == follow["review_id"] == did and review["disposition"] == "ACCEPTED"
            and follow["packet_id"] == fid and
            follow["decision"] == "TASK_SCOPE_CLOSURE_PORTFOLIO_CONTINUATION", "third")
    q = get("research_task_semantic_integrity_quarantines.json")["quarantines"]
    other, = [x for x in q if x["task_id"] == OTHER]
    require(other["publication_id"] == "TP2-9568CDEA1071463F9532" and
            get(other["record_path"])["parent_objective_id"] != PARENT, "distinct lineage")
    print("Three children, two direct pins, one earlier publication",
          family[PIDS[FIRST]]["published_at"], event["selected_at"])
    return family[PIDS[FIRST]]


def native_check(root, first):
    # Extract only pinned public material. The native imports are opt-in.
    require(__debug__, "checks require Python without -O")
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "geo6"))
    import native
    native.SOURCE = REF
    native.extract(root)
    sys.path.insert(0, str(root))
    from control_plane import research_control_bootstrap as boot, research_read_view as view
    from tools import research_dispatch as dispatch
    import research_objective_authority as authority
    import research_parent_closure as closure

    with view.immutable_source_view(root):
        boot.install(root)
        with view.read_view(root), dispatch._dispatch_result_read_snapshot(root):
            d = closure.derive_objective_closure(PARENT, root)
            require(d["objective_selection_receipt_verified"] and d["objective_generation_id"] == GEN
                    and d["state"] == "OBJECTIVE_HEAD_NOT_CLOSED" and
                    not d["derived_parent_complete"], "objective state")
            require(sorted(d["active_child_task_ids"]) == sorted(PIDS) and
                    sorted(d["terminal_active_child_task_ids"]) == sorted([SECOND, THIRD]),
                    "active and terminal")
            require(d["unbound_active_children"] == [{
                "task_id": FIRST, "publication_id": PIDS[FIRST],
                "reason": "task has no canonical objective-generation authority"}], "unbound")
            try:
                authority.prove_publication_within_operational_tenure(first, PARENT, GEN, root)
            except authority.ObjectiveAuthorityError as exc:
                require(str(exc) == "task publication predates the objective generation operational selection",
                        str(exc))
            else:
                raise AssertionError("retroactive pin permitted")
            print(d["state"], "three active, two terminal, one unbound, pre-selection pin rejected")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs=2, type=Path, metavar=("FULL", "PENDING"))
    parser.add_argument("--native", action="store_true", help="execute Python from the pinned revision")
    args = parser.parse_args()
    first = public()
    if args.rows:
        from check_forks import read_rows
        rows = read_rows(args.rows, (FULL, PENDING))
        for task, pub in PIDS.items():
            r = rows[task]
            require((r["state"], r["dispatch_state"], r["publication_id"]) ==
                    ("DONE", "COMPLETE", pub), task)
        require(rows[OTHER]["state"] == rows[OTHER]["dispatch_state"] == "BLOCKED" and
                rows[OTHER]["publication_id"] is None, "semantic quarantine")
        print("Three exact publications DONE / COMPLETE in 558 rows, none pending")
    if args.native:
        with TemporaryDirectory() as td:
            native_check(Path(td).resolve(), first)


if __name__ == "__main__":
    main()
