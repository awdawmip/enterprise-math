"""Reproduce the R50 public Source manifest. Optional private row files stay local."""
import argparse
from collections import Counter
from contextlib import contextmanager
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess

MAP = "research_controls/mother_problem_allocation_map.json"
ALL = "89ce7811d8282e7177002cde1d9f27b4bf881709"
PENDING = "a5a155a9bdc7e8422a12f961f5cd234fc240edf2"
PROOF = "5917ac9575795f1e89fbea87b87ef4c001b23076"
MANIFEST = "99e127c84eb339253ba213b3f837633ab5117806143580597b0d8436afe96166"
FULL_ROWS = "aafe514c9230ed117bda38342e5fb61918ee24ef509fa69f1ac4397b78bca50c"
PENDING_ROWS = "1b65bac33773bec6a3d809248d310c5eeb51b62d2aac440cb2b8ce49aa8cbe3f"


def require(test, label):
    if not test:
        raise ValueError(label)


def digest(obj):
    raw = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                     allow_nan=False).encode("utf8")
    return sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args])


@contextmanager
def blobs(tree, manifest):
    with subprocess.Popen(["git", "cat-file", "--batch"], stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE) as proc:
        def read(path):
            oid = tree[path]
            proc.stdin.write(oid.encode("ascii") + b"\n")
            proc.stdin.flush()
            found, kind, size = proc.stdout.readline().split()
            require(found.decode() == oid and kind == b"blob", path)
            data = proc.stdout.read(int(size))
            require(len(data) == int(size) and proc.stdout.read(1) == b"\n", path)
            require(sha1(b"blob " + size + b"\0" + data).hexdigest() == oid, path)
            manifest[path] = {"blob": oid, "sha256": sha256(data).hexdigest()}
            return data
        try:
            yield read
        finally:
            proc.stdin.close()
        require(proc.wait() == 0, "git cat-file")


def verify_source(rev, mapping, *, binding_count=351, formal_count=137, parent_count=70, manifest_hash=MANIFEST):
    require(git("rev-parse", "--verify", rev + "^{commit}").decode().strip() == rev, rev)
    entries = git("ls-tree", "-rz", rev, "--", "research_task_records", "research_tasks",
                  "research_objective_heads", "research_objective_records")
    tree = {}
    for entry in entries.split(b"\0"):
        if entry:
            info, path = entry.split(b"\t", 1)
            tree[path.decode()] = info.split()[-1].decode()
    manifest = {}
    groups = {g["mother_problem_id"] for g in mapping["groups"]}
    require(len(groups) == len(mapping["groups"]) == 85, "roster")
    heads, parents = {}, {}
    with blobs(tree, manifest) as read:
        for path in sorted(tree):
            if path.startswith("research_objective_heads/") and path.endswith(".json"):
                head = json.loads(read(path))
                oid, gen = head["objective_id"], head["objective_generation_id"]
                require(path == f"research_objective_heads/{oid}.json" and oid not in heads, path)
                rp = f"research_objective_records/{oid}/{gen}.json"
                record = json.loads(read(rp))
                require(head["objective_record_sha256"] == "sha256:" + manifest[rp]["sha256"], rp)
                require(all(record[k] == head[k] for k in (
                    "objective_id", "objective_generation_id", "objective_status")), rp)
                heads[oid] = head
        for task, ref in mapping["task_assignments"].items():
            pid, path = ref["publication_id"], ref["source_ref"]
            require(path == f"research_task_records/{task}/{pid}.json", task)
            require(ref["status"] == "MAPPED" and ref["mother_problem_id"] in groups, task)
            rec = json.loads(read(path))
            require((task, pid, ref["kind"], "ACTIVE") ==
                    (rec["task_id"], rec["publication_id"], rec["kind"], rec["record_state"]), task)
            book = rec["taskbook_path"]
            read(book)
            require(rec["taskbook_blob_sha1"] == "sha1:" + manifest[book]["blob"], book)
            parents[task] = rec["parent_objective_id"]
    require((len(heads), len(parents), len(set(parents.values()))) == (25, binding_count, parent_count), "roster size")
    require(sum(p in heads for p in parents.values()) == formal_count, "formal bindings")
    require(len(manifest) == 50 + 2 * binding_count and digest(manifest) == manifest_hash, "selected Source manifest")
    print(rev, len(manifest), digest(manifest))
    return manifest


def verify_native(mapping, full, pending):
    full = sorted(full, key=lambda t: t["task_id"])
    pending = sorted(pending, key=lambda t: t["task_id"])
    require(len(full) == len({r["task_id"] for r in full}) == 554, "full size")
    require(digest(full) == FULL_ROWS, "full inventory")
    require(len(pending) == 350 and digest(pending) == PENDING_ROWS, "filtered inventory")
    require(pending == [r for r in full if r["dispatch_state"] == "NEEDS_DISPATCH"], "subset")
    reg = mapping["task_assignments"]
    bindings = {r["task_id"]: (r["publication_id"], r["kind"]) for r in full
                if r["dispatch_state"] in {"NEEDS_DISPATCH", "AWAITING_REVIEW"}}
    require(bindings == {t: (r["publication_id"], r["kind"]) for t, r in reg.items()}, "joins")
    states = Counter((r["kind"], r["state"]) for r in pending)
    require(states == {("RESEARCH", "READY"): 218, ("RESEARCH", "HANDOFF_READY"): 95,
                       ("RESEARCH", "FROZEN_RETURN"): 11, ("GOVERNANCE", "READY"): 16,
                       ("GOVERNANCE", "HANDOFF_READY"): 10}, "pending state distribution")
    print("Historical native rows matched. 554 tasks, 350 pending, 351 bindings.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs=2, type=Path, metavar=("FULL", "PENDING"))
    args = parser.parse_args()
    mapping = json.loads(git("show", PROOF + ":" + MAP))
    for rev in (ALL, PENDING, PROOF):
        verify_source(rev, mapping)
    if args.rows:
        verify_native(mapping, *(json.loads(p.read_bytes()) for p in args.rows))
    else:
        print("Public Source only. Historical native rows not supplied.")


if __name__ == "__main__":
    main()
