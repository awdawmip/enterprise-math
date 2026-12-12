"""Recreate the five quarantines in a disposable test source only."""
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess


ROOT = Path(__file__).resolve().parents[1]
QUARANTINE = "research_task_publication_quarantines.json"
RESOLUTIONS = "research_task_publication_resolutions.json"
AUDIT = "research_task_record_audit_quarantines.json"
FIXTURE = ROOT / "tests/fixtures/publication_forks_20260907.json"


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def historical_registry():
    data = json.loads(FIXTURE.read_bytes())
    registry = data["publication_registry"]
    if sha256(encode(registry)).hexdigest() != data["publication_registry_sha256"]:
        raise ValueError("September publication quarantine fixture drift")
    return registry


def restore_blocked_rows(directory):
    directory = Path(directory).resolve()
    if directory == ROOT or directory.is_relative_to(ROOT):
        raise ValueError("the historical fixture requires a disposable source")
    original = historical_registry()
    targets = {row["task_id"] for row in original["quarantines"]}
    fixture = json.loads(FIXTURE.read_bytes())["blocked_body"]
    current = json.loads((directory / QUARANTINE).read_bytes())
    # Preserve any unrelated quarantine added since the snapshot.
    current["quarantines"] = original["quarantines"] + [
        row for row in current["quarantines"] if row["task_id"] not in targets
    ]
    selectors = json.loads((directory / RESOLUTIONS).read_bytes())
    selectors["resolutions"] = [
        row for row in selectors["resolutions"] if row["task_id"] not in targets
    ]
    bodies = json.loads((directory / AUDIT).read_bytes())
    bodies["quarantines"] = [
        row for row in bodies["quarantines"]
        if row["quarantine_id"] != fixture["quarantine_id"]
    ] + [fixture]
    for name, data in ((QUARANTINE, current), (RESOLUTIONS, selectors), (AUDIT, bodies)):
        (directory / name).write_bytes(encode(data))


def historical_source(directory):
    directory = Path(directory)
    if directory.resolve() == ROOT or directory.resolve().is_relative_to(ROOT):
        raise ValueError("temporary fixture must be outside the repository")
    # Copy tracked source once so the real bootstrap sees every existing
    # source pin. This is a test fixture, not a replacement policy registry.
    source_head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
    ).strip()
    paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    for name in paths.decode("utf-8").split("\0"):
        if name:
            target = directory.joinpath(name)
            target.parent.mkdir(parents=True, exist_ok=True)
            if name == "tests/test_p017_mirror_cross.py" and not ROOT.joinpath(name).exists():
                # quality.yml deliberately removes this heavy test before
                # sharding. Retain its exact source bytes without running it.
                target.write_bytes(subprocess.check_output(
                    ["git", "cat-file", "blob", f"{source_head}:{name}"], cwd=ROOT
                ))
            else:
                shutil.copyfile(ROOT.joinpath(name), target)
    restore_blocked_rows(directory)
    return directory
