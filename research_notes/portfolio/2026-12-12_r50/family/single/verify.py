"""Generate and/or replay the exclusive-pair certificates."""
from pathlib import Path

from replacement import PARTS, OneReplacement
from verify16 import main


if __name__ == "__main__":
    main(PARTS, OneReplacement, Path(__file__).with_name("produce.py"))
