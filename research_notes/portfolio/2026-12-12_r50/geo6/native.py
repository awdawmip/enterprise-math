"""Optional comparison to the frozen execution-code projection.

This executes project Python code from the named public revision. Use a
disposable, offline environment, with the dependencies of the original project.
"""
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from store import Frozen, SOURCE, git, listing, sha, digest
from reduce import reduce


EXECUTION = "877ca2d95945fa1d3a64c37a1395dd2753c8f648"


def is_code(path):
    return path.endswith(".py") and ("/" not in path or path.split("/")[0] in ("tools", "control_plane"))


def extract(root):
    expected = listing(SOURCE)
    code = {p: v for p, v in listing(EXECUTION).items() if is_code(p)}
    assert len(code) == 164 and digest(code) == "28b084347d3975a90e6309b2d489d6c1c02ab7a940aaff91000571f58aba7f88"
    for rev, paths in [(SOURCE, [".", ":(exclude,top,glob)*.py",
                                ":(exclude,glob)tools/**/*.py", ":(exclude,glob)control_plane/**/*.py"]),
                       (EXECUTION, list(code))]:
        cmd = ["git", "--no-replace-objects", "archive", rev, "--", *paths]
        repo = Path(git("rev-parse", "--show-toplevel").decode().strip())
        with subprocess.Popen(cmd, cwd=repo, stdout=subprocess.PIPE) as pipe:
            subprocess.run(["tar", "--no-same-owner", "-xf", "-", "-C", str(root)],
                           stdin=pipe.stdout, check=True)
            assert pipe.wait() == 0
    selected = {p: v for p, v in expected.items() if not is_code(p)} | code
    assert set(selected) == {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
    for path, oid in selected.items():
        data = (root / path).read_bytes()
        assert hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() == oid, path
    (root / "EM_SOURCE_BLOBS.json").write_text(json.dumps({
        "schema": "ENTERPRISE_MATH_SOURCE_BLOB_MANIFEST_V1", "source_commit": SOURCE, "blobs": expected}))
    return digest(code)


def compare(root, summary):
    sys.path.insert(0, str(root))
    from control_plane import research_control_bootstrap as boot
    from control_plane import research_read_view as view
    from tools import research_dispatch as dispatch, research_result_records as records
    import research_driver_followup_guard as follow
    import research_review_evidence as review

    with view.immutable_source_view(root):
        boot.install(root)
        with view.read_view(root), dispatch._dispatch_result_read_snapshot(root):
            states = {rid: review.state(rid, root) for rid in records.result_map(root)}
            auth = follow.authority_map(root)
            visible = [x["review_id"] for x in records.iter_reviews(root)]
    decisions = summary["decisions"]
    assert set(states) == set(decisions)
    assert {s["authority"] for s in decisions.values() if s["authority"]} == set(auth)
    for rid, row in decisions.items():
        item = states[rid]
        assert item["review_state"] == row["state"] and item["result_id"] == rid
        assert item.get("operational_disposition") == row["disposition"]
        assert item.get("intake_id") == row.get("intake")
        assert (item.get("reference_pass_count") or 0) == len(row.get("passes", []))
        assert sorted(item["review_ids"]) == row["reviews"]
        if not row["authority"]:
            continue
        result = auth[row["authority"]]
        assert result["result_id"] == rid and result["review_authority_id"] == row["authority"]
        assert sorted(result["source_review_ids"]) == row["reviews"]
        assert result["disposition"] == row["disposition"]
    paired = [i for row in decisions.values() for i in row["reviews"]]
    excess = sorted((Counter(visible) - Counter(paired)).elements())
    assert len(paired) == len(set(paired)) == 159 and len(visible) == 160
    assert excess == ["DR-24024547005EE2025671"]
    data = json.dumps(dict(states=states, auth=auth), sort_keys=True, ensure_ascii=False, indent=1).encode()
    return dict(projection_sha256=sha(data), states=len(states), authorities=len(auth), raw_view_only=excess,
                dispositions=Counter(x["disposition"] for x in auth.values()))


def main():
    with Frozen() as db:
        summary, _, _ = reduce(db)
    with TemporaryDirectory(prefix="geo6-") as folder:
        root = Path(folder)
        codeset = extract(root)
        report = compare(root, summary)
    report.update(source=SOURCE, execution=EXECUTION, code_digest=codeset)
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    main()
