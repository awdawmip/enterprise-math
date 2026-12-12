"""Check signed original-row certificates and the finite quarter-table witnesses."""
from collections import Counter
from fractions import Fraction
import json
import angle
import mean23
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Assertions required")
HERE = Path(__file__).resolve().parent


def certificate(name, B, expected, ray=False):
    rows = [tuple(map(int, line.split())) for line in (HERE / name).read_text().splitlines()]
    assert rows and all(len(t) == 5 and t[-1] != 0 for t in rows)
    assert max(abs(x) for row in rows for x in row[:4]) == B
    assert len({row[:4] for row in rows}) == len(rows)
    coeff = Counter()
    for a, b, c, d, weight in rows:
        k = a - 2 * b - c + 2 * d
        coeff[abs(a + k), b + k] += weight
        coeff[abs(c - k), d - k] += weight
        coeff[abs(a), b] -= weight
        coeff[abs(c), d] -= weight

    # Twice the contribution from fixed coordinates, then the lower floor
    # at all other coordinates with nonzero coefficients.
    fixed = 0
    free = []
    for (x, y), w in sorted(coeff.items()):
        if w == 0:
            continue
        if y == 0:
            fixed += 2 * w if x != 0 else 0
        elif (x, y) in ((2, 1), (1, -1)) or (ray and x == 2 * abs(y)):
            fixed += w
        else:
            assert w > 0
            free.append([x, y, w])
    floor = sum(w for _, _, w in free)
    cost = sum(abs(t[-1]) for t in rows)
    lower = Fraction(fixed + floor, 2 * cost)
    assert str(lower) == expected and 2 * lower > 1
    return {"file": name, "B": B, "all_ray_values_fixed": ray,
            "rows": len(rows), "absolute_weight": cost, "twice_fixed": fixed,
            "twice_free_floor": floor, "positive_free_coefficients": free,
            "minimum_lower_bound": str(lower), "above_half": str(lower - Fraction(1, 2))}


def direct(exe, B, path=None):
    args = [str(exe)]
    if path is not None:
        args += [str(B), str(path)]
    elif B != 87:
        raise ValueError("the deterministic construction uses B=87")
    data = run(args, capture_output=True, check=True, text=True)
    lines = data.stdout.splitlines()
    hist = list(map(int, lines[-1].split()[1:]))
    total = (2 * B + 1)**4
    assert lines[-1].startswith("histogram ") and len(hist) == 5
    assert sum(hist) == total and hist[0] > 0 and hist[-1] > 0
    changes = [int(line.split()[1]) for line in lines[:-1]]
    if path is None:
        assert changes[-1] == 0 and all(x > 0 for x in changes[:-1])
    return {"B": B, "original_rows": total, "histogram_minus2_to2": hist,
            "forced_updates": changes, "violations": 0}


def bounds():
    return [
        certificate("ray88.txt", 88, "89/177", ray=True),
        certificate("box392.txt", 392, "1609/3200"),
        certificate("box432.txt", 432, "2297/4574"),
        certificate("box448.txt", 448, "8429/16762"),
        certificate("box588.txt", 588, "3529/7014"),
        certificate("box1024.txt", 1024, "811/1611"),
        certificate("box2352.txt", 2352, "85733961/169155620"),
        certificate("box4704.txt", 4704, "61663427/121154116"),
        certificate("box14112.txt", 14112, "1237433367829/2417350688016"),
        certificate("box56448.txt", 56448, "1724696152143170219/3355871269740800822"),
        certificate("box225792.txt", 225792,
                    "308096295211626605334198749/598076763352471104669801263"),
    ]


def main():
    proofs = bounds()
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "witness"
        run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Wpedantic",
             str(HERE / "witness.cpp"), "-o", str(exe)], check=True)
        tables = [direct(exe, 87)]
    print(json.dumps({"lower_bounds": proofs, "tables": tables,
                      "dilations": mean23.verify(), "angular": angle.verify()}, indent=2))


if __name__ == "__main__":
    main()
