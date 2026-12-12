"""Small read-only Git interface. Never use the worktree for evidence."""
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import subprocess


START = "228446b2d797372b2d18503116f612ba03701184"
MIDDLE = "c95d2767f0d6f24977db46c24990a27319199021"
DECEMBER = "f5491e84a84004c258c4bb430b68f12d9700d75b"
SOURCE = "16264d4cce08968c01c9597d3821ef59fc22a922"
RR = "research_result_records"
DR = "research_result_reviews"
HERE = Path(__file__).resolve().parent


def git(*args):
    return subprocess.check_output(["git", "--no-replace-objects", *args])


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def digest(obj):
    return sha(json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode())


def listing(revision, *dirs):
    assert git("rev-parse", revision + "^{commit}").decode().strip() == revision
    rows = {}
    for entry in git("ls-tree", "--full-tree", "-r", "-z", revision, "--", *dirs).split(b"\0"):
        if not entry:
            continue
        metadata, name = entry.split(b"\t", 1)
        path = name.decode("utf8")
        mode, kind, oid = metadata.decode().split()
        assert path not in rows and kind == "blob", (path, kind)
        rows[path] = oid
    return rows


class Frozen:
    def __init__(self, revision=SOURCE):
        self.rev = revision
        self.tree = listing(revision)
        self.process = None
        self.pins = {}

    def __enter__(self):
        self.process = subprocess.Popen(["git", "--no-replace-objects", "cat-file", "--batch"],
                                        stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        return self

    def __exit__(self, *args):
        self.process.stdin.close()
        self.process.stdout.close()
        assert self.process.wait() == 0

    @lru_cache(None)
    def read(self, path):
        oid = self.tree[path]
        self.process.stdin.write(oid.encode() + b"\n")
        self.process.stdin.flush()
        stream = self.process.stdout
        name, kind, length = stream.readline().decode().split()
        assert (name, kind) == (oid, "blob")
        data = stream.read(int(length))
        assert len(data) == int(length) and stream.read(1) == b"\n"
        assert hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() == oid
        self.pins[path] = (oid, sha(data))
        return data

    def obj(self, path):
        return json.loads(self.read(path))

    def groups(self, directory, key):
        out = {}
        for path in sorted(self.tree):
            if path.startswith(directory + "/") and path.endswith(".json"):
                assert path.count("/") == directory.count("/") + 2, path
                row = self.obj(path)
                ident = row[key]
                assert Path(path).stem == ident and ident not in out, path
                out[ident] = (path, row)
        return out

    def pin(self, path, blob, checksum=None):
        data = self.read(path)
        assert blob.removeprefix("sha1:") == self.tree[path], (path, blob)
        if checksum is not None:
            assert checksum.removeprefix("sha256:") == sha(data), path
        return self.tree[path]

    def bound(self, path):
        self.read(path)
        oid, h = self.pins[path]
        return dict(path=path, blob=oid, sha256=h)


def tree_heads():
    out = {}
    for rev in (START, MIDDLE, DECEMBER, SOURCE):
        out[rev] = {k: git("rev-parse", rev + ":" + k).decode().strip() for k in (RR, DR)}
    assert out[SOURCE] == {
        RR: "c9678f428fa7302f7d86d0af107b9426c3d659eb",
        DR: "c49130fda3abd19e87ea02b52b6c32a2bf1b192f",
    }
    return out


def changes(db):
    base = listing(START, RR, DR)
    now = {path: oid for path, oid in db.tree.items() if path.split("/")[0] in {RR, DR}}
    assert all(base[p] == now[p] for p in base.keys() & now.keys())
    new = sorted(now.keys() - base.keys())
    gone = sorted(base.keys() - now.keys())
    assert len(gone) == 1 and gone[0].endswith("/DR-6D2A91F4C8E3057B1246.json")
    old = json.loads(git("cat-file", "blob", base[gone[0]]))
    assert old["result_id"] == "RR-985AEE277DE45AFCC9D8" and old["disposition"] == "ACCEPTED"
    diffs = {directory: [Path(p).stem for p in new if p.startswith(directory + "/")]
             for directory in (RR, DR)}
    assert [len(diffs[d]) for d in (RR, DR)] == [86, 91]
    diffs["withdrawn_only"] = {gone[0]: base[gone[0]]}
    return diffs
