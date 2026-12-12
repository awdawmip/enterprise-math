"""Generate and/or replay the certificates for fourteen states with a left exit."""
from pathlib import Path

from merged import PARTS, LeftFourteen
from verify16 import main


if __name__ == "__main__":
    main(PARTS, LeftFourteen, Path(__file__).with_name("produce.py"))
