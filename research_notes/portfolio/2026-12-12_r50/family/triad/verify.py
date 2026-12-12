"""Generate and/or replay the certificates for the three hard actions."""
from pathlib import Path

from triad import PARTS, Triad
from verify16 import main


if __name__ == "__main__":
    main(PARTS, Triad, Path(__file__).with_name("produce.py"))
