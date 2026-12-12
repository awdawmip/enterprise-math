"""Offline differential on public records. Runs the specified repository's Python."""
import argparse
from collections import Counter
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "geo6"))
import native

DATA = "73976942e7a9d60ec2c52186283063181d8c25c2"
BEFORE = "0754daff64be85d1c4035ad35f9e930ecd6944e9"
PATCHED = "1ef247c33e0271827cb22aa5df06055e897e99670c3fb2b75a8d7f53e104c25d"
OLD_VIEW = "39fc92c35179b864ec3296c84c3d96cbd852493ba861c44b5ad8c73c8c9b2ed8"
NEW_VIEW = "63f6504aec3e26ac41a0a7deb0a5be15a91eda538dcf23691f83899972761957"
EFFECTIVE = "355517150dd810bb0b2b6625946b609caca7611a73b884076404e455ebe9eaef"
EXTRA = "DR-24024547005EE2025671"
PATHS = (
    "control_plane/research_continuation_write_authority.py",
    "control_plane/research_driver_review_authority_fault_isolation.py",
    "control_plane/research_nonoperational_review_source_adapter.py",
    "control_plane/research_result_review_audit_fault_isolation.py",
    "control_plane/research_result_review_binding_fault_isolation.py",
    "research_driver_authority.py",
    "research_driver_followup_guard.py",
    "tools/research_execution_records.py",
    "tools/research_result_records.py",
)


def prepare(root, commit):
    native.SOURCE = DATA
    old = native.extract(root)
    if not commit:
        return old
    assert re.fullmatch("[a-f0-9]{40}", commit)
    assert native.git("rev-parse", commit+"^{commit}").decode().strip() == commit
    patch = native.git("-c", "core.abbrev=9", "diff", "--no-color", "--no-renames",
                       "--no-ext-diff", "--no-textconv", "--src-prefix=a/", "--dst-prefix=b/",
                       "--diff-algorithm=myers", "-U3", BEFORE, commit, "--", *PATHS)
    assert patch.count(b" from contextlib import contextmanager\n") == 1
    # Keep the existing executor's isolated post-write audit and its
    # result_reader argument. Only the import hunk has different context.
    patch = patch.replace(b" from contextlib import contextmanager\n", b"", 1)
    patch = patch.replace(b" from typing import Any, Iterator\n", b" from typing import Any\n", 1)
    subprocess.run(["git", "apply", "--recount", "-"], cwd=root, input=patch, check=True)
    old_pins = {p: oid for p, oid in native.listing(native.EXECUTION).items() if native.is_code(p)}
    new_pins = {}
    for path in root.rglob("*.py"):
        key = path.relative_to(root).as_posix()
        if native.is_code(key):
            data = path.read_bytes()
            new_pins[key] = sha1(b"blob %d\0" % len(data) + data).hexdigest()
    assert old_pins.keys() == new_pins.keys() and len(new_pins) == 164
    assert sorted(k for k in old_pins if old_pins[k] != new_pins[k]) == list(PATHS)
    assert native.digest(new_pins) == PATCHED
    return PATCHED


def indexed(items, field):
    result = {x[field]: x for x in items}
    assert len(result) == len(items)
    return result


def compare(root, pins):
    sys.path.insert(0, str(root))
    from control_plane import research_control_bootstrap as boot, research_read_view as view
    from control_plane import research_nonoperational_review_source_adapter as adapter
    from tools import research_dispatch as dispatch, research_result_records as rr
    import research_review_evidence as rev
    import research_driver_followup_guard as follow

    with view.immutable_source_view(root):
        boot.install(root)
        result = indexed(rr.iter_results(root), "result_id")
        reviews = indexed(rr.iter_reviews(root), "review_id")
        quarantine = adapter.review_rows(root)

        def visible_hash():
            obj = {"r": result, "v": reviews, "q": quarantine}
            return sha256(json.dumps(obj, sort_keys=True, indent=2).encode()).hexdigest()

        before = visible_hash()
        assert len(result) == 192 and len(quarantine) == 55
        if pins == PATCHED:
            assert before == NEW_VIEW and EXTRA not in reviews
        else:
            assert before == OLD_VIEW and len(reviews) == 160
            assert reviews[EXTRA]["result_id"] == "RR-BFB7190B3C8D391C6E9D"
        with view.read_view(root), dispatch._dispatch_result_read_snapshot(root):
            assert indexed(rr.iter_reviews(root), "review_id") == reviews
            states = {rid: rev.state(rid, root) for rid in rr.result_map(root)}
            auth = follow.authority_map(root)
        snapshot = json.dumps({"states": states, "auth": auth}, sort_keys=True,
                              ensure_ascii=False, indent=1).encode()
        assert len(snapshot) == 565997 and sha256(snapshot).hexdigest() == EFFECTIVE
        assert not any(EXTRA in row["source_review_ids"] for row in auth.values())
        if pins != PATCHED:
            del reviews[EXTRA]  # Local comparison copy only.
        assert visible_hash() == NEW_VIEW and len(reviews) == 159
        assert Counter(r for s in states.values() for r in s["review_ids"]) == Counter(reviews.keys())
        print(json.dumps({
            "source": DATA, "executor_pins": pins, "visible_sha256": before,
            "states": len(states), "effective": len(auth), "effective_sha256": EFFECTIVE,
            "extra_visible_ids": [] if pins == PATCHED else [EXTRA],
            "operational_dispositions": Counter(x["disposition"] for x in auth.values()),
        }, indent=2, sort_keys=True))


def main():
    if not __debug__:
        raise RuntimeError("run without -O")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--patch-to", help="full SHA of the public commit applying the nine code changes")
    args = parser.parse_args()
    with TemporaryDirectory(prefix="em-admission-") as tmp:
        root = Path(tmp).resolve()
        pins = prepare(root, args.patch_to)
        compare(root, pins)


if __name__ == "__main__":
    main()
