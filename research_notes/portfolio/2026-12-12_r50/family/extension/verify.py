"""Generate and/or replay the certificates of the no-extra-N cases."""
from pathlib import Path

from nodoublezero import PARTS, NoDoubleZero
from verify16 import main


if __name__ == "__main__":
    main(PARTS, NoDoubleZero, Path(__file__).with_name("produce.py"))
