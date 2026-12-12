"""Read an already published typed carrier and optionally bind the T5 entry."""
import importlib.util
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def history():
    f = ROOT.parent / 'w59a' / 'verify.py'
    if sha256(f.read_bytes()).hexdigest() != '622d15851e86c55b6e5c4ea5e9eefc49c647738fb600e13232894f496ea52572':
        raise ValueError("unexpected source")
    spec = importlib.util.spec_from_file_location('w59a_signed_history', f)
    carrier = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(carrier)
    return carrier
