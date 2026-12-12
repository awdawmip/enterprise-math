"""Emit one text proof and optional clause-expiry hints for the left exit."""
from argparse import ArgumentParser
from pathlib import Path

from left import PARTS, LeftFifteen
from produce16 import produce


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("part", choices=PARTS)
    parser.add_argument("proof", type=Path)
    args = parser.parse_args()
    produce(args.part, args.proof, model=LeftFifteen, hint=True)
