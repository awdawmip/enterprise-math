"""A triple of actions, with ordinary natural demands except at q and x."""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fifteen" / "right"))
from right15 import RightFifteen, TRUE, FALSE, SOURCES, TARGETS, HITS


PARTS = tuple(str(n) for n in range(11, 18))


class Triad(RightFifteen):
    def __init__(self, part):
        if part not in ("10", *PARTS):
            raise ValueError("invalid number of states")
        self.state_count = int(part)
        self.x = self.state_count - 1
        self.ordinary = range(1, self.x)
        super().__init__("src")  # Public-right trajectories. No gap count used.
        self.part = part

    def allowed(self, i):
        if i == self.x:
            return HITS, HITS
        if i in self.ordinary:
            return range(1, 16), range(i, 17 - self.x + i)
        return super().allowed(i)

    def classes(self):
        self.free = self.n
        super().classes()
        self.free = 1
        self.add(self.F[self.x])
        for i in self.ordinary:
            self.add(self.mark[i])
            for g in range(1, 16):
                self.add(-self.A[i][g], *self.A[i-1][:g])
                self.add(-self.A[i-1][g], *self.A[i][g+1:])
        for i, j in combinations(self.ordinary, 2):
            for p in (self.U[i], self.V[i]):
                for q in (self.U[j], self.V[j]):
                    self.add(p[i], p[j], q[i], q[j])
        # At least s-1 pending blocks leave at most three extra action rows.
        at = [FALSE] * 5
        for f in self.F:
            self.add(-at[-1], -f)
            for j in range(4, 0, -1):
                at[j] = self.any((at[j], self.both(at[j-1], f)))
            at[0] = self.any((at[0], f))

    def choose(self, pending, col):
        take = [self.new() for _ in self.rows]
        value = self.mask(), self.mask()
        self.add(*take)
        for u, v in combinations(take, 2):
            self.add(-u, -v)
        for t, row, c in zip(take, self.rows, self.cols):
            self.same(t, col, c)
            for p, q in zip(row, value):
                self.same(t, p, q)
        if pending:
            # Neither unresolved triple row may be an ordinary action
            # or its public a rule interpreted as an action.
            for i in self.ordinary:
                self.add(-take[self.n + i])
                for e in self.choices[i]:
                    j = self.transitions[e]
                    if j is not None:
                        self.add(-e, -take[(j + self.n) % (2 * self.n)])
        return take, value

    def gap_count(self):
        # This entry point follows the construction of all row labels.
        # No cardinality of the individual pending blocks is prescribed.
        group = [self.new() for _ in range(16)]
        solo = [self.new() for _ in range(16)]
        self.add(*group)
        self.add(*solo)
        for g in range(16):
            a = 4 * (g // 4)
            self.add(-group[g], -solo[g])
            self.add(-group[g], *solo[a:a+4])
            self.add(-solo[g], *group[a:a+4])
            self.add(-group[g], self.G[g][0])
            for i in self.ordinary:
                self.add(-group[g], -self.A[i][g])
        u, (mx, ix) = self.choose(False, solo)
        v, (my, iy) = self.choose(True, group)
        w, (mz, iz) = self.choose(True, group)
        self.selected = u, v, w
        self.fields = (mx, ix), (my, iy), (mz, iz)
        for p, q in combinations(self.selected, 2):
            for x, y in zip(p, q):
                self.add(-x, -y)
        self.add(-mz[0])
        self.add(-mz[self.x])
        self.add(mx[self.x])
        self.add(my[0])
        self.same(TRUE, mx[:self.x], mz[:self.x])
        self.same(TRUE, my[1:], mz[1:])
        self.same(TRUE, ix[:self.x], iz[:self.x])
        self.same(TRUE, iy, iz)
        for i, j in combinations(range(1, self.n), 2):
            for p, q in combinations(self.selected, 2):
                if self.x in (i, j) and u in (p, q):
                    continue
                self.add(-p[i], -q[j], *group[:4])
                self.add(-q[i], -p[j], *group[:4])

    def gap_panel(self):
        (mx, ix), (my, iy), (mz, iz) = self.fields
        inner = self.xor(ix[self.x], iz[self.x])
        for i in self.ordinary:
            for p in (self.U[i], self.V[i]):
                self.add(mz[i], p[i], p[0])
                self.add(mz[i], p[i], p[self.x])
                self.add(-inner, iz[i], p[i], p[self.x])

    def gap_sources(self):
        self.orientation()
        for i in range(1, self.n):
            for g, h in zip(SOURCES, TARGETS):
                self.add(-self.H[i][g], -self.X[i][0])
                self.add(-self.A[i][g], -self.U[i][i], self.H[i][h])
                self.add(-self.A[i][g], -self.U[i][i], -self.Y[i][0])
                self.add(-self.A[i][g], -self.U[i][i], -self.P[i])

    def gap_redundancies(self):
        for i in range(1, self.n):
            for e in self.choices[i]:
                j = self.transitions[e]
                on = self.both(self.mark[i], e)
                if j is None:
                    self.add(-on)
                elif j < self.n:
                    self.add(-on, -self.mark[j])
                    self.same(on, self.A[i], self.A[j])
                else:
                    self.same(on, self.A[i], self.H[j-self.n])
        arcs = {(i, self.transitions[e]): e for i, choices in enumerate(self.choices)
                for e in choices if self.transitions[e] is not None}
        for (i, j), u in arcs.items():
            if i < j and (j, i) in arcs:
                for line in self.cycle([u, arcs[j, i]]):
                    self.add(*line)
