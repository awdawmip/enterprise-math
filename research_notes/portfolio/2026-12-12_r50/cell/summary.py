"""Registered three-region representation. No native dynamics or full-X6 codec."""
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
ROOT = Path(__file__).resolve().parents[4]
PINS = {
    "tests/test_cell_address_contract.py":
        "519ab8e8fd9576bba2fbc0aabd29fc79a7b6070e1757a3049af92d903b58ca48",
    "src/enterprise_math/cell_address.py":
        "b0ec81867994146ad69e81f73c74cfe58071c361150a84749be7a852536f1329",
    "src/enterprise_math/_cell_slice_codec.py":
        "9eb64264a59e23402c51d8aa20ff9a21ff37dec5f8bd80a97da2f54bbb48a70b",
    "coordinate_address_contract.json":
        "7e276582c73705e0659206fd7dab7c4b590d09ff2da8ce5c88173e04ae6d873a",
}
for name, expected in PINS.items():
    assert sha256((ROOT / name).read_bytes()).hexdigest() == expected
sys.path.insert(0, str(ROOT / "src"))

from enterprise_math.cell_address import FinalCellAddress, encode_raw_slice, decode_raw_slice, step_cell

DIRS = {"E1_FORWARD": (1, 0), "E1_REVERSE": (-1, 0),
        "E2_FORWARD": (0, 1), "E2_REVERSE": (0, -1)}
CODES = "RLUD"
ZERO = (0, 0, 0)
UNIT = (0, 0, 0, 0, 0, 0, 22, 22)


def address(u):
    return FinalCellAddress(tuple(u) + ZERO)


def wire(a, b):
    return tuple(t - s for s, t in zip(a.coordinates[:3], b.coordinates[:3]))


def alphabet():
    # Every branch of code_step only tests equality with zero or with 1.
    out = {}
    for u in product(range(3), repeat=3):
        if u.count(0) != 1:
            continue
        a = address(u)
        for name, label in zip(DIRS, CODES):
            d = wire(a, step_cell(a, name))
            assert out.setdefault(d, label) == label
    assert Counter(out.values()) == {label: 4 for label in CODES}
    return dict(sorted(out.items()))


LABEL = alphabet()


def check_word(word):
    if type(word) not in (tuple, list):
        raise TypeError("finite word required")
    if any(type(d) is not tuple or len(d) != 3 or any(type(x) is not int for x in d)
           for d in word):
        raise TypeError("three exact signed fields per difference")


def scan(word):
    check_word(word)
    prefixes = [ZERO]
    for d in word:
        prefixes.append(tuple(x + v for x, v in zip(prefixes[-1], d)))
    m = tuple(min(col) for col in zip(*prefixes))
    F = P = 0
    for J in range(1, 8):
        u = tuple(-v + int(not (J >> i & 1)) for i, v in enumerate(m))
        points = [tuple(x + v for x, v in zip(u, s)) for s in prefixes]
        if any(x.count(0) != 1 for x in points):
            continue
        F |= 1 << J
        p = [decode_raw_slice(address(x)) for x in points]
        if all((b[0] - a[0], b[1] - a[1]) in DIRS.values() for a, b in zip(p, p[1:])):
            P |= 1 << J
    return (*prefixes[-1], *m, F, P)


# Pull back a family of local tight masks to a family of global tight masks.
PULL = [[sum(1 << J for J in range(1, 8) if X >> (J & L) & 1)
         for X in range(256)] for L in range(8)]


def compose(A, B):
    x, y, z, a, b, c, F, P = A
    u, v, w, i, j, k, G, Q = B
    i += x
    j += y
    k += z
    L = (a <= i) | ((b <= j) << 1) | ((c <= k) << 2)
    R = (i <= a) | ((j <= b) << 1) | ((k <= c) << 2)
    return (x + u, y + v, z + w, min(a, i), min(b, j), min(c, k),
            PULL[L][F] & PULL[R][G], PULL[L][P] & PULL[R][Q])


LEAF = {d: scan([d]) for d in LABEL}
assert scan([]) == UNIT


def fold(word):
    check_word(word)
    state = UNIT
    for d in word:
        state = compose(state, LEAF[d])
    return state


def compatible(state, start):
    if type(start) is not FinalCellAddress:
        raise TypeError('registered address required')
    J = 0
    for i, (x, y) in enumerate(zip(start.coordinates[:3], state[3:6])):
        if x + y < 0:
            return False
        if x + y == 0:
            J |= 1 << i
    return bool(state[7] >> J & 1)


def trajectory(raw, labels):
    named = dict(zip(CODES, DIRS))
    a = encode_raw_slice(raw)
    result = []
    for lab in labels:
        b = step_cell(a, named[lab])
        result.append(wire(a, b))
        a = b
    return tuple(result)


def layers(H):
    tables = [{UNIT: 1}]
    for _ in range(H):
        out = {}
        for s, n in tables[-1].items():
            for leaf in LEAF.values():
                t = compose(s, leaf)
                if t[7]:
                    out[t] = out.get(t, 0) + n
        tables.append(out)
    return tables


class Rank:
    """Lexicographic rank in a fixed nonempty (H, M) fibre."""

    def __init__(self, tables, target):
        assert target in tables[-1]
        self.H = len(tables) - 1
        self.target = target
        self.count = tables[-1][target]
        B = [{target: 1}]
        for states in reversed(tables[:-1]):
            nxt = B[-1]
            row = {}
            for s in states:
                val = sum(nxt.get(compose(s, leaf), 0) for leaf in LEAF.values())
                if val:
                    row[s] = val
            B.append(row)
        assert B[-1] == {UNIT: self.count}
        self.B = B[::-1]

    def rank(self, word):
        check_word(word)
        if len(word) != self.H:
            raise ValueError("wrong length")
        state = UNIT
        out = 0
        for d, tails in zip(word, self.B[1:]):
            for key, leaf in LEAF.items():
                t = compose(state, leaf)
                if key == d:
                    if t not in tails:
                        raise ValueError("wrong summary")
                    state = t
                    break
                out += tails.get(t, 0)
            else:
                raise ValueError("unknown wire step")
        assert state == self.target and out < self.count
        return out

    def unrank(self, rank):
        if type(rank) is not int or not 0 <= rank < self.count:
            raise ValueError("invalid rank")
        state = UNIT
        word = []
        for tails in self.B[1:]:
            for key, leaf in LEAF.items():
                t = compose(state, leaf)
                n = tails.get(t, 0)
                if rank < n:
                    word.append(key)
                    state = t
                    break
                rank -= n
            else:
                raise AssertionError("missing continuation")
        assert not rank and state == self.target
        return tuple(word)
