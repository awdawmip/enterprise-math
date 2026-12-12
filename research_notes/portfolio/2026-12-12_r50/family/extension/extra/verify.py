"""Generate and/or replay the certificates of the unresolved N only at 0 cases."""
from pathlib import Path

from minor import PARTS, Minor
from verify16 import main


if __name__ == "__main__":
    main(PARTS, Minor, Path(__file__).with_name("produce.py"))
