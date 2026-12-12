"""Generate or replay the two left-exit certificates at fifteen states."""
from pathlib import Path

from left import PARTS, LeftFifteen
from verify16 import main


if __name__ == "__main__":
    main(PARTS, LeftFifteen, Path(__file__).with_name("produce_left.py"))
