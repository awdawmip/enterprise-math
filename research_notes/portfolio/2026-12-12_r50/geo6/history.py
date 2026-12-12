"""Audit the first-parent integration history of the evidence streams."""
from collections import Counter
from pathlib import Path
import json

from store import START, MIDDLE, DECEMBER, SOURCE, RR, DR, git, listing, sha, digest


STREAMS = (RR, DR,
           "research_result_control_replacements", "research_review_syntheses",
           "research_review_intakes", "research_review_reference_passes",
           "research_result_authority_quarantines.json",
           "research_result_review_audit_quarantines.json",
           "research_result_record_quarantines.json",
           "research_result_review_binding_quarantines.json",
           "research_driver_review_authority_quarantines.json",
           "control_plane/driver_review_authority_quarantine_addendum_20260904.json",
           "research_result_record_compatibility.json",
           "control_plane/continuation_record_cutover.json")


def integrated(db):
    assert db.rev == SOURCE
    chain = git("rev-list", "--first-parent", "--reverse", START + ".." + SOURCE).decode().splitlines()
    assert git("rev-parse", chain[0] + "^1").decode().strip() == START
    positions = {v: i for i, v in enumerate(chain, 1)}
    assert [positions[v] for v in (MIDDLE, DECEMBER, SOURCE)] == [52, 22732, 24136]
    baseline = listing(START, *STREAMS)
    rows = dict(baseline)
    present = listing(SOURCE, *STREAMS)
    # A deletion/addition within an integrated merge is represented only by
    # its resulting change relative to the previous first-parent tree.
    history = git("log", "--first-parent", "--diff-merges=first-parent", "--reverse",
                  "--raw", "--no-abbrev", "--format=%H", "--no-renames",
                  START + ".." + SOURCE, "--", *[":(top,literal)" + p for p in STREAMS])
    last = 0
    commits, actions = [], []
    zero = "0" * 40
    for line in history.decode().splitlines():
        if not line:
            continue
        if not line.startswith(":"):
            assert len(line) == 40 and positions[line] > last
            last = positions[line]
            commits.append(line)
            continue
        header, path = line.split("\t")
        old_mode, new_mode, before, after, change = header[1:].split()
        assert old_mode in ("100644", "000000") and new_mode in ("100644", "000000")
        assert before == rows.get(path, zero)
        assert change == ("A" if before == zero else ("D" if after == zero else "M"))
        if after == zero:
            del rows[path]
        else:
            rows[path] = after
        actions.append([commits[-1], change, path, before, after])
    assert rows == present and all(db.tree[k] == v for k, v in rows.items())
    assert len(commits) == 189 and len(actions) == 242
    assert Counter(row[1] for row in actions) == dict(A=225, M=13, D=4)
    counts = {name: Counter(op for _, op, path, _, _ in actions
                            if path == name or path.startswith(name + "/")) for name in STREAMS}
    assert counts[RR] == dict(A=89, D=3) and counts[DR] == dict(A=91, D=1)
    reviews = set()
    for _, op, path, old, new in actions:
        if path.startswith(DR + "/"):
            data = db.read(path) if op == "A" else git("cat-file", "blob", old)
            row = json.loads(data)
            assert Path(path).stem == row["review_id"] and Path(path).parent.name == row["result_id"]
            reviews.add(row["result_id"])
    reviews.update(Path(p).parent.name for p in baseline if p.startswith(DR + "/"))
    lost = {}
    for removal, op, path, old, _ in actions:
        if not (op == "D" and path.startswith(RR + "/")):
            continue
        data = git("cat-file", "blob", old)
        item = json.loads(data)
        ident = Path(path).stem
        assert ident == item["result_id"] and ident not in reviews and path not in baseline
        born, = [c for c, op, p, _, oid in actions if op == "A" and p == path and oid == old]
        assert positions[born] < positions[removal]
        lost[ident] = dict(added=born, removed=removal, path=path, blob=old, sha256=sha(data))
    assert set(lost) == {"RR-25000691E640F031C27A", "RR-D741B99E19BC3EFA844A",
                         "RR-D277A62E967320225132"}
    return dict(first_parent_commits=len(chain), first_parent_chain_digest=digest(chain),
                changed_commits=len(commits), transitions=len(actions),
                changes_digest=digest(actions), counts=counts, transient_without_review=lost,
                withdrawal=next(c for c, op, p, _, _ in actions if op == "D" and p.startswith(DR + "/")))
