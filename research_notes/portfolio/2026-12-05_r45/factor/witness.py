"""Compute both full public traces. Run with two decimal N values or use the example.

Each trace byte at index t is 0 or 1. The digest is SHA-256 over those bytes.
The public modulus is fixed at the stipulated stage. No certificate is read.
"""
import argparse
import hashlib
import json
from math import isqrt

MODULUS = 225**2
PUBLIC_INPUTS = (
    6846512451819306699973408140803999669417903718597697773275443347765815946819444476584312112519965119146776900990520635610138155860149343153126422493494012903506267645726901600530476595937280001,
    6843660926433292827961757408550436987339843004774957277040946897915242206796793032127433351615265538820475778987119277345760227046698603652247153923956189486075853061068810950252941855948800001,
)


def public_trace(n, squares):
    c = 1 + isqrt(n - 1)
    origin = c % MODULUS
    residue = n % MODULUS
    return bytes(squares[((origin + t)**2 - residue) % MODULUS] for t in range(MODULUS))


def least_period(trace):
    period = MODULUS
    for prime in (3, 5):
        while period % prime == 0:
            candidate = period // prime
            if trace != trace[:candidate] * (MODULUS // candidate):
                break
            period = candidate
    return period


def compare(inputs):
    if len(inputs) != 2 or min(inputs) < 1:
        raise ValueError("supply two positive integers")
    squares = bytearray(MODULUS)
    for v in range(MODULUS):
        squares[v*v % MODULUS] = 1
    traces = [public_trace(n, squares) for n in inputs]
    summaries = []
    for n, trace in zip(inputs, traces):
        summaries.append({
            "N_mod_M": n % MODULUS,
            "ceil_sqrt_mod_M": (isqrt(n-1) + 1) % MODULUS,
            "ones": sum(trace),
            "least_period": least_period(trace),
            "sha256": hashlib.sha256(trace).hexdigest(),
        })
    return {
        "modulus": MODULUS,
        "compared_positions": MODULUS,
        "equal": traces[0] == traces[1],
        "inputs": summaries,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("N", type=int, nargs="*", help="optionally give both public inputs")
    args = parser.parse_args()
    if len(args.N) not in (0, 2) or any(n < 1 for n in args.N):
        parser.error("supply two positive integers or omit both to run the example")
    print(json.dumps(compare(args.N or PUBLIC_INPUTS), indent=2))
