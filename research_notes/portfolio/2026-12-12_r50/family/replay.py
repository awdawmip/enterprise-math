"""Bind each proof file to one model, branch and pinned digest before replay."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
# A common branch name or variable count is not sufficient to identify a model.
MODELS = {
    "extension": ("verify.py", "certificate.json"),
    "extension/extra": ("verify.py", "certificate.json"),
    "sixteen": ("verify16.py", "certificate.json"),
    "fifteen": ("verify_left.py", "left.json"),
    "fifteen/right": ("verify.py", "certificate.json"),
    "anchors": ("verify.py", "certificate.json"),
    "single": ("verify.py", "certificate.json"),
    "fourteen/left": ("verify.py", "certificate.json"),
    "triad": ("verify.py", "certificate.json"),
}


def content_digest(path):
    h = sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def bind(model, folder):
    driver, report = MODELS[model]
    base = ROOT / model
    raw = (base / report).read_bytes()
    records = json.loads(raw)
    for name, item in records.items():
        path = folder / f"proof-{name}.rup"
        try:
            digest = content_digest(path)
        except OSError as e:
            raise ValueError(f"{model}/{name} requires {path}") from e
        expected = item["proof_sha256"]
        if digest != expected:
            raise ValueError(f"{model}/{name} wrong proof {path}: got {digest}, expected {expected}")
    return base / driver, raw, len(records)


def run(model, folder, mode):
    if mode == "save":
        driver, _ = MODELS[model]
        # Delegate generation and full proof validation to the existing model.
        output = subprocess.check_output(
            [sys.executable, "-B", ROOT / model / driver, "--save", folder])
    driver, expected, n = bind(model, folder)
    if mode == "read":
        output = subprocess.check_output([sys.executable, "-B", driver, "--read", folder])
    if mode != "hash" and output != expected:
        raise ValueError(f"{model} replay did not reproduce its own certificate")
    print(model, mode, n, sha256(expected).hexdigest(), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", choices=[*MODELS, "all"])
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--save", type=Path, help="new proof root, divided by model")
    group.add_argument("--read", type=Path, help="saved proof root for a full RUP replay")
    group.add_argument("--hash", type=Path, help="check digests only, no proof validation")
    parser.add_argument("--flat", action="store_true",
                        help="single model only, read an existing direct proof directory")
    args = parser.parse_args()
    mode = "read" if args.read else "save" if args.save else "hash"
    path = (args.read or args.save or args.hash).resolve()
    if args.flat and (args.model == "all" or mode == "save"):
        parser.error("use --flat only with one model and --hash or --read")
    if mode == "save" and (path == ROOT or ROOT in path.parents):
        parser.error("save proofs outside the research source directory")
    models = list(MODELS) if args.model == "all" else [args.model]
    for model in models:
        folder = path if args.flat else path / model
        if mode == "save" and folder.exists() and any(folder.glob("proof-*")):
            parser.error(f"existing proof files for {model} in {folder}")
        run(model, folder, mode)


if __name__ == "__main__":
    main()
