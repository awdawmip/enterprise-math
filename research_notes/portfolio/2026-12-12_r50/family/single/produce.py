"""Emit one text proof and the optional clause-expiry hints."""
from argparse import ArgumentParser
from pathlib import Path

from replacement import PARTS, OneReplacement
from produce16 import produce


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("part", choices=PARTS)
    parser.add_argument("proof", type=Path)
    args = parser.parse_args()
    produce(args.part, args.proof, model=OneReplacement, hint=True)
