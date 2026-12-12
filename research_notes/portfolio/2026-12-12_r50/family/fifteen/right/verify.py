"""Generate and/or replay the certificates for fifteen pending blocks with a right exit."""
from pathlib import Path

from right15 import PARTS, RightFifteen
from verify16 import main


if __name__ == "__main__":
    main(PARTS, RightFifteen, Path(__file__).with_name("produce.py"))
