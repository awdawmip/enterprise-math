"""Exhaust the rectangular response relaxation after the K=2 incidence bound."""
from itertools import product

# Rows L, M+, M- at 3. Columns b=0,b=1, high even, high odd at 5.
# F means the far layer. All entries used here have a strict decision.
TARGET = ("FFNF", "FNNF", "FNNF")
CELLS = list(product(range(3), range(4)))


def rectangle(a, b):
    return tuple(a[i] & b[j] for i, j in CELLS)


row_bits = [a for a in product((0, 1), repeat=3) if a != (0, 1, 1)]
low = sorted({rectangle(a, (x, y, z, z))
              for a in row_bits for x, y, z in product((0, 1), repeat=3)})
high = rectangle((1, 1, 1), (1, 1, 1, 0))
target = tuple(int(TARGET[i][j] == "F") for i, j in CELLS)


def solves(transcripts):
    return len(set(zip(transcripts, target))) == len(set(transcripts))


def trees():
    trials = 0
    for slot in range(3):
        for tests in product(low, repeat=2):
            t = list(tests)
            t.insert(slot, high)
            answers = [(x, t[1+x][i]) for i, x in enumerate(t[0])]
            assert not solves(answers)
            trials += 1
    first = rectangle((1,1,1), (1,0,0,0))
    second = rectangle((1,0,0), (1,1,0,0))
    assert first in low and second in low
    assert solves(list(zip(high, first, second)))
    print("strict cells", len(CELLS), "low patterns", len(low), "high patterns", 1)
    print("depth-two trees with one high node", trials, "successful", 0)
    print("three probes witness on relaxation: verified")


if __name__ == "__main__":
    trees()
