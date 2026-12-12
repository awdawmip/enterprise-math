"""All mutually exclusive natural pairs except one. Its replacement is arbitrary."""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sixteen"))
from endmodel import EndModel, SOURCES, TRUE


CASES = ("x", "x0", "y", "y0")
PARTS = tuple(f"{n}-{case}" for n in range(14, 18) for case in CASES)


class OneReplacement(EndModel):
    def __init__(self, tag):
        count, mode = tag.split("-")
        if mode not in CASES:
            raise ValueError("unknown mode")
        n = self.state_count = int(count)
        # x indexes the replaced requirement. y, if used, is a natural
        # requirement separated by the first probe. Suffix 0 denotes x=q.
        self.use_y = mode[0] == "y"
        self.x = 0 if mode.endswith("0") else n - 1 - int(self.use_y)
        self.y = n - 1 if self.use_y else None
        self.limit = n - int(self.use_y) - int(bool(self.x))
        self.regular = range(1, self.limit)
        super().__init__("right15")

    def allowed(self, i):
        if i in self.regular:
            return range(1, 16), range(i, min(16, 17 - self.limit + i))
        if i == self.y:
            return (3, 7, 11, 15), (3, 7, 11, 15)
        return super().allowed(i)

    def classes(self):
        self.free = self.n
        super().classes()
        self.free = 1
        x, y = self.x, self.y
        A, U, V = self.A, self.U, self.V
        self.add(*self.F)
        if self.use_y:
            self.add(self.F[y])
            self.add(-self.hit(U[y], self.F), -self.hit(V[y], self.F))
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
        natural = [i for i in self.R if i != x]
        for i, j in combinations(natural, 2):
            for a in (U[i], V[i]):
                for b in (U[j], V[j]):
                    self.add(a[i], a[j], b[i], b[j])

    def gap_count(self):
        # Reuse the parent's entry point immediately after the row labels.
        # There is no imposed gap count here.
        x = self.x
        sel = []
        for _ in range(2):
            flags = tuple(self.new() for _ in range(16))
            self.add(*flags)
            row = self.mask(), self.mask()
            targets = tuple(self.new() for _ in self.rows)
            self.add(*targets)
            for u, v in combinations(targets, 2):
                self.add(-u, -v)
            for choice, f, entry in zip(targets, self.cols, self.rows):
                for u, v in zip(row, entry):
                    self.same(choice, u, v)
                self.same(choice, flags, f)
            sel.append((row, flags, targets))
        (p, h, u), (q, k, v) = sel
        for i, a in enumerate(u):
            for b in v[:i+1]:
                self.add(-a, -b)
        common = self.hit(h, k)
        self.select = u, v
        if not x or self.use_y:
            self.add(common)
        else:
            self.add(common, self.F[x])
        self.same(common, h, k)
        for g in range(16):
            self.add(-h[g], *k[g//4*4:g//4*4+4])
            self.add(-k[g], *h[g//4*4:g//4*4+4])
            self.add(-h[g], -k[g], self.G[g][x])
            for j in self.regular:
                self.add(-h[g], -k[g], -self.A[j][g])
        if x:
            self.add(-common, -h[0])
        diffs = []
        for a, b in zip(p, q):
            d = self.xor(a[x], b[x])
            diffs.append(d)
            for i in self.R:
                if i == x:
                    continue
                self.eq_if(TRUE, a[i], b[i])
                for c in (self.U[i], self.V[i]):
                    self.add(-d, a[i], c[i], c[x])
        self.add(*diffs)
        n = self.n
        # Disjointness of the actions in the requirements still uncut.
        for choices in (u, v):
            if x:
                self.add(-common, -choices[n])
                self.add(-common, -choices[2*n])
            for i in self.regular:
                self.add(-common, -choices[n+i])
                for e in self.choices[i]:
                    j = self.transitions[e]
                    if j is not None:
                        self.add(-common, -e, -choices[(j+n) % (2*n)])
        # If an H,H pair has a positive endpoint, one of its two names
        # distinguishes it. It cannot have a third name as unique support.
        for i in range(1, n):
            for j in range(i+1, n):
                if x in (i, j):
                    continue
                for g in range(4, 16):
                    self.add(-self.H[i][g], -u[i], -v[j])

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
                    target = self.A[i]
                    self.same(e, target, self.A[j] if j < self.n else self.H[j-self.n])
        arcs = {(i, self.transitions[g]): g for i, row in enumerate(self.choices)
                for g in row if self.transitions[g] is not None}
        for (i, j), u in arcs.items():
            if i < j and (j, i) in arcs:
                for line in self.cycle([u, arcs[j, i]]):
                    self.add(*line)
