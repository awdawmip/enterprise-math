"""Generate and/or replay the certificates for fourteen pending blocks on fifteen states with a right exit."""
from pathlib import Path

from cover15 import PARTS, Complement
from verify16 import main


if __name__ == "__main__":
    main(PARTS, Complement, Path(__file__).with_name("produce.py"))
