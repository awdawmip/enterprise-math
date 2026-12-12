"""Natural action pairs, with or without one replacement H_y,A_y."""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sixteen"))
from endmodel import EndModel, TRUE, SOURCES


CASES = ("x", "y", "x0", "y0")
PARTS = tuple(str(n) for n in range(13, 18)) + tuple(
    f"{n}-{case}" for n in range(14, 18) for case in CASES
)


class Pairs(EndModel):
    def __init__(self, part):
        count, _, case = part.partition("-")
        self.state_count = n = int(count)
        if case and case not in CASES:
            raise ValueError("unknown replacement")
        self.replaced = bool(case)
        self.limit = n - 1
        self.x = self.y = None
        if self.replaced:
            self.x = 0 if case == "x0" else n - 1 if case == "y0" else n - 2
            self.y = 0 if case == "y0" else n - 1
            self.cut_y = case in ("x0", "y")
            if self.x and self.y:
                self.limit -= 1
        self.regular = range(1, self.limit)
        # Reuse supports, rows, arcs, per-block queries and the public cycle checker.
        super().__init__("right15")

    def allowed(self, i):
        if i in self.regular:
            return range(1, 16), range(i, min(16, 17 - self.limit + i))
        if i == self.y:
            if not i:
                return (3,), (0,)
            if self.cut_y:
                return (3, 15), (3, 15)
            return (1, 2, 3, 12, 13, 14, 15), (1, 2, 3, 12, 13, 14, 15)
        if i == self.x and i and not self.cut_y:
            return (3, 7, 11, 15), (3, 7, 11, 15)
        return super().allowed(i)

    def classes(self):
        # Skip the inherited ordering by (H,A). Order the regular names by A.
        self.free = self.n
        super().classes()
        self.free = 1
        x, y = self.x, self.y
        A, U, V, H = self.A, self.U, self.V, self.H
        if self.replaced:
            self.add(self.F[y if self.cut_y else x])
        else:
            self.add(*self.F)
        for i in range(1, self.n):
            self.add(-U[i][i], -V[i][i])
        for i in self.regular:
            for g in range(1, 16):
                self.add(-A[i][g], self.G[g][i])
                self.add(-A[i][g], *A[i-1][:g])
                self.add(-A[i-1][g], *A[i][g+1:])
            self.add(-self.F[i], self.hit(U[i], self.F))
            self.add(-self.F[i], self.hit(V[i], self.F))
        for i, j in combinations(self.regular, 2):
            for g in range(1, 16):
                self.add(-A[i][g], -A[j][g])
        if self.replaced:
            if self.cut_y:
                self.same(TRUE, H[y], A[y])
                self.add(-self.hit(U[y], self.F), -self.hit(V[y], self.F))
            else:
                self.add(-self.F[y], self.hit(U[y], self.F))
                self.add(-self.F[y], self.hit(V[y], self.F))
            for g in range(16):
                self.add(-A[y][g], self.G[g][x if self.cut_y else y])
                for i in self.regular:
                    self.add(-A[y][g], -A[i][g])
                if not self.cut_y:
                    self.add(-A[y][g], -H[y][g])
                    self.add(-A[y][g], *H[y][4*(g//4):4*(g//4)+4])
        natural = [i for i in self.R if i != x]
        for i, j in combinations(natural, 2):
            for a in (U[i], V[i]):
                for b in (U[j], V[j]):
                    self.add(a[i], a[j], b[i], b[j])
        if self.replaced:
            # H_y and A_y may differ in one or both fields at x, nowhere else.
            diffs = []
            for p, q in zip(self.rows[y], self.rows[self.n+y]):
                d = self.xor(p[x], q[x])
                diffs.append(d)
                for i in natural:
                    self.eq_if(TRUE, p[i], q[i])
                    for a in (U[i], V[i]):
                        self.add(-d, p[i], a[i], a[x])
            self.add(*diffs)

    def gap_count(self):
        # No need to prescribe the number of pending blocks.
        pass

    def gap_panel(self):
        pass

    def gap_sources(self):
        self.orientation()
        for i in self.R:
            for g in SOURCES:
                self.add(-self.H[i][g], -self.X[i][0])

    def gap_redundancies(self):
        for i in self.regular:
            for e in self.choices[i]:
                j = self.transitions[e]
                if j is None or j == 0 or j in self.regular:
                    self.add(-e)
                else:
                    target = self.A[j] if j < self.n else self.H[j-self.n]
                    self.same(e, self.A[i], target)
