"""Replay abstract deck enumeration and signed path coefficients at the C6 witnesses."""

from hashlib import sha1
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run without -O")

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
V3 = ROOT / "experiments/x6_rotation_path_dagger_jet_20260909"
SRC = ROOT / "src"
BASE = "beb4bcdd81b44b5deebc72510e23305f323b7965"
PINS = {
    V3 / "check_rotation_path_dagger_jet.py": "51a567303d2d6da37c82dda418b82c5d90a1e4a9",
    SRC / "enterprise_math/brc_weighted.py": "3f205696709e847909958a153f8fe10d3f6b70f0",
    SRC / "enterprise_math/brc_logarithm.py": "4732e5fc381ce613d240c4381ccbef03c27a69c7",
    SRC / "enterprise_math/exact_arithmetic.py": "35ea95b0916494b83a92386e3e313928362dd79e",
}
for path, digest in PINS.items():
    raw = path.read_bytes()
    assert sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == digest
sys.path[:0] = [str(HERE), str(V3), str(SRC)]
from decks import census, deck, leading_word, separation, weight
from check_rotation_path_dagger_jet import path_steps, step_letter, reverse_steps
from enterprise_math.brc_weighted import CWM_ONE, CWM_ZERO, cwm_propagate, cwm_recoalesce

A, B = "100000", "000100"
AXES = ((0, 1), (1, -1), (2, 1), (0, -1), (1, 1), (2, -1))


def lift(cycles):
    """Keep order, phase and I/O labels via the original cycle inputs."""
    assert all(len(c) == 6 and set(c) <= set("01") for c in cycles)
    return tuple(step for c in cycles for step in path_steps(tuple(map(int, c))))


def signed_counts(steps, letters):
    """Unit branches, split by sign parity before positive recoalescence.

    At prefix length k of the observer word, state 0 means product sign +1.
    Omit is the identity transition. Select is a fresh unit transition from
    the preceding prefix, visited in reverse length order to avoid reuse.
    """
    states = [[CWM_ZERO, CWM_ZERO] for _ in range(len(letters) + 1)]
    states[0][0] = CWM_ONE
    for step in steps:
        axis, sign = step_letter(step)
        for k in reversed(range(len(letters))):
            index, ref_sign = letters[k]
            if axis == index:
                for parity in (0, 1):
                    j = parity ^ int(sign != ref_sign)
                    extra = cwm_propagate(states[k][parity], CWM_ONE)
                    states[k+1][j] = cwm_recoalesce(states[k+1][j], extra)
    pos, neg = states[-1]
    assert pos.count == pos.total and neg.count == neg.total
    return pos.count, neg.count


def signed(steps, letters):
    x, y = signed_counts(steps, letters)
    return x-y


def projection():
    """Check the leading forms E,H,D separately in each of three charts."""
    forms = {}
    for r in range(3):
        def steps(a, b):
            bits = ["0"] * 6
            bits[r], bits[r+3] = str(a), str(b)
            return lift(["".join(bits)])

        base, first, second = steps(0, 0), steps(1, 0), steps(0, 1)
        E, H, D = {}, {}, {}
        for k in (1, 2, 3):
            for binary in product((0, 1), repeat=k):
                letters = [AXES[r+j] for j in binary]
                label = "".join("TU"[j] for j in binary)
                z, x, y = (signed(seq, letters) for seq in (base, first, second))
                if k <= 2 and z:
                    E[label] = z
                if k <= 2 and y-z:
                    H[label] = y-z
                if x-y:
                    D[label] = x-y
        assert E == {"TT": -2, "UU": -2}
        assert H == {"TU": 1, "UT": -1}
        assert D == {"TTU": 2, "TUT": -2, "TUU": -2, "UTU": 2}
        forms[r] = {"E2": E, "H2": H, "D3": D}
    return forms


def witness(u, v, degree):
    """Verify a separating coordinate on actual signed primitive lifts."""
    assert len(u) == len(v) and u[0] != v[0]
    d, word, delta = separation(u, v, degree)
    assert d == degree
    # Each E or D has unit mass. Only the eligible letters are extended.
    da, db = [deck(bits, d, one=CWM_ONE, add=cwm_recoalesce) for bits in (u, v)]
    values = {w: da.get(w, CWM_ZERO).count - db.get(w, CWM_ZERO).count
              for w in set(da) | set(db)}
    assert all(not z for w, z in values.items() if weight(w) < degree)
    assert values[word] == delta
    target = leading_word(word).translate(str.maketrans("10", "TU"))
    assert len(target) == d
    letters = [AXES["TU".index(x)] for x in target]
    paths = [lift([A if b == "1" else B for b in bits]) for bits in (u, v)]
    forward = [signed_counts(seq, letters) for seq in paths]
    backward = [signed_counts(reverse_steps(seq), letters[::-1]) for seq in paths]
    for z, w in zip(forward, backward):
        assert w == (z[::-1] if degree % 2 else z)
    actual = forward[0][0] - forward[0][1] - forward[1][0] + forward[1][1]
    assert actual == delta * (-2)**word.count("E") * 2**word.count("D")
    return {"cycles": len(u), "grade": 12*len(u),
            "left": u, "right": v, "deck_word": word, "deck_delta": delta,
            "tensor_word": target, "tensor_delta": actual,
            "forward_positive_negative": forward, "dagger_positive_negative": backward}


def mixed():
    """The separate projected jets are not the full jet below recovery."""
    u = ["110000", B]
    v = ["010100", A]
    x, y = lift(u), lift(v)
    trace = {}
    for d in range(1, 5):
        for word in product(range(3), repeat=d):
            letters = [AXES[k] for k in word]
            diff = signed(x, letters) - signed(y, letters)
            if diff:
                assert d == 4 and len(set(word)) == 3
                trace["".join("TUV"[i] for i in word)] = diff
    assert trace["TUUV"] == 1 and len(trace) == 8
    return {"left": u, "right": v, "all_changes_through_4": trace}


def summary():
    table, witnesses = census()
    table.update({
        "kernel_pin": BASE,
        "git_blobs": {str(p.relative_to(ROOT)): v for p, v in PINS.items()},
        "unit_branch_api": ["path_steps", "step_letter", "reverse_steps",
                            "cwm_propagate", "cwm_recoalesce"],
        "population": {"frame": ["X", "-Y", "Z", "-X", "Y", "-Z"],
                       "cycle_one": A, "cycle_zero": B, "bit_one_is_outer": True,
                       "axes_TUV": ["X", "-Y", "Z"]},
        "leading_forms": projection(),
        "witnesses_by_first_degree": {
            d: witness(u, v, d) for d, (u, v) in witnesses.items()},
        "mixed_counterexample": mixed()})
    return table


if __name__ == "__main__":
    print(json.dumps(summary(), indent=2, sort_keys=True))
