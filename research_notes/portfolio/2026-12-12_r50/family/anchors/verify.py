"""Generate and/or replay the exclusive-pair certificates."""
from pathlib import Path

from orders import PARTS, Pairs
from verify16 import main


if __name__ == "__main__":
    main(PARTS, Pairs, Path(__file__).with_name("produce.py"))
