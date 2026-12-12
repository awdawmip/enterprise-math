"""Necessary conditions for f=15 and depth two with one public left exit."""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sixteen"))
from endmodel import EndModel, FALSE, DIRECT, SOURCES, TARGETS


PARTS = ("left16", "left15")
FREE = tuple(g for g in range(16) if g not in (0, 12))


class LeftFifteen(EndModel):
    state_count = 15

    def __init__(self, part):
        if part not in PARTS:
            raise ValueError("unknown left part")
        self.full = part == "left16"
        # Start the general one-gap counter via the parent's right15 route.
        super().__init__("left16" if self.full else "right15")

    def supports(self):
        if not self.full:
            # Before building any of the path, action or label variables.
            self.left = True
            self.free = 2
            self.direct = tuple(g for g in DIRECT if g != 12)
        super().supports()

    def allowed(self, i):
        if self.full or i < 2:
            return super().allowed(i)
        names = tuple(g for g in range(1, 16) if g != 12)
        return names, names

    def left_sources(self):
        if self.full:
            X, Y, H = self.X, self.Y, self.H
            for src in (2, 3, 4):
                v = src + 3
                self.add(-X[src][0])
                self.add(-X[src][1], H[1][8])
                self.add(-X[src][v], H[v][TARGETS[src - 2]])
                self.add(-X[src][v], -Y[src][v])
                self.add(-X[src][v], -Y[v][0])
                self.add(-X[src][1], -Y[1][0])
        for i in self.R:
            self.add(-self.T[i], self.hit(self.X[i], self.F), -self.X[i][0])
            self.add(-self.P[i], self.hit(self.Y[i], self.F), -self.Y[i][0])
            if i:
                self.add(-self.U[i][i], -self.V[i][i])
        self.orientation()

    def works(self, g, r):
        # Some legal query for the binary block g contains r.
        return self.any(self.any((d[r], self.both(-a[r], self.any(d))))
                        for d, a in self.dy[g])

    def left_panel(self):
        big, gap = self.big, self.gaps
        q, z, both = {}, {}, {}
        for g in FREE:
            q[g], z[g] = self.works(g, 0), self.works(g, 1)
            row, col = self.duos[g]
            checks = []
            for u, v in zip(row, col):
                x = self.any(u[:2])
                y = self.any(v[:2])
                checks.extend([self.xor(x, y), self.both(-x, self.any(self.diff(u, v)))])
            both[g] = self.any(checks)
        if self.full:
            for g in FREE:
                self.add(-big[g])
            edges = {(g, h): self.co(g, h) for g, h in combinations(FREE, 2)}
            for u, v in combinations(edges, 2):
                if set(u).isdisjoint(v):
                    self.add(-edges[u], -edges[v])
            for e, lit in edges.items():
                for g in FREE:
                    if g not in e:
                        self.add(-lit, -both[g])
                        self.add(-lit, -q[g], -self.any(z[h] for h in FREE if h != g and h not in e))
            return

        # One gap. The two special blocks already share a query.
        for g in (0, 12):
            self.add(-big[g])
            self.add(-gap[g])
        self.add(*(gap[g] for g in FREE))
        for g, h in combinations(FREE, 2):
            self.add(-gap[g], -gap[h])
            self.add(big[g], big[h], gap[g], gap[h], -self.co(g, h))
        for g in FREE:
            self.add(gap[g], big[g], -both[g])
            for h in FREE:
                if h != g:
                    self.add(gap[g], gap[h], big[g], big[h], -q[g], -z[h])
        self.sources_with_gap()
        self.paired_names()
        self.helpers_with_gap()

    def sources_with_gap(self):
        big, gap = self.big, self.gaps
        for i in self.R:
            for g, w in zip(SOURCES, TARGETS):
                self.add(-self.H[i][g], -self.X[i][0])
                self.add(-self.H[i][g], -self.X[i][1], self.H[1][8])
                self.add(-self.A[i][g], big[g], -self.U[i][i], self.H[i][w])
                self.add(-self.A[i][g], big[g], -self.U[i][i], -self.V[i][i])
                self.add(-self.A[i][g], big[g], -self.U[i][i], -self.Y[i][0])
                self.add(-self.A[i][g], big[g], self.U[i][i], self.U[i][1])
        self.add(*(gap[g] for g in FREE))
        misses = self.any(gap[g] for g in SOURCES)
        for g in SOURCES:
            self.add(misses, -big[g])
            self.add(misses, *(a[g] for a in self.A))
        for g in TARGETS:
            self.add(misses, *(a[g] for a in self.A))
        for i in self.R:
            for g in TARGETS:
                self.add(misses, -self.A[i][g], *(self.H[i][v] for v in SOURCES))

    def paired_names(self):
        big, gap = self.big, self.gaps
        A, U, V, H = self.A, self.U, self.V, self.H
        for g in (0, 12):
            for i in self.R:
                self.add(self.G[g][i] if i < 2 else -self.G[g][i])
        marks = {i: self.any((-self.F[i], self.both(self.hit(U[i], self.F), self.hit(V[i], self.F))))
                 for i in range(2, self.n)}
        for i, x in marks.items():
            for g in FREE:
                self.add(-x, -A[i][g], self.G[g][i])
                self.add(-x, -A[i][g], -gap[g])
            for e in self.choices[i]:
                j = self.transitions[e]
                if j is None or j < 2:
                    self.add(-x, -e)
                elif j < self.n:
                    self.add(-x, -e, -marks[j])
                else:
                    self.same(self.both(x, e), A[i], H[j - self.n])
        binary = {i: self.both(x, self.any(self.both(A[i][g], -big[g]) for g in FREE))
                  for i, x in marks.items()}
        for i, j in combinations(marks, 2):
            for g in (3, 7, 11, 15):
                self.add(-marks[i], -marks[j], -A[i][g], -A[j][g])
            for u in (U[i], V[i]):
                for v in (U[j], V[j]):
                    self.add(-binary[i], -binary[j], u[i], u[j], v[i], v[j])

    def helpers_with_gap(self):
        big, gap = self.big, self.gaps
        for g in FREE:
            self.add(gap[g], -self.G[g][0], -self.G[g][1])
            for h in FREE:
                if g == h:
                    continue
                self.add(-big[g], big[h], gap[h], -self.sep(*self.duos[h], self.G[g]))
                self.add(gap[g], big[h], gap[h], -self.G[g][0], -self.works(h, 1))
                self.add(gap[g], big[h], gap[h], -self.G[g][1], -self.works(h, 0))
        self.count_helpers()
        for u, v, w in combinations(FREE, 3):
            self.add(-big[u], -big[v], -big[w])
        arcs = {(i, self.transitions[g]): g for i, row in enumerate(self.choices)
                for g in row if self.transitions[g] is not None}
        for (i, j), a in arcs.items():
            if i < j and (j, i) in arcs:
                for c in self.cycle([a, arcs[j, i]]):
                    self.add(*c)

    def count_helpers(self):
        big, gap = self.big, self.gaps
        for g in FREE:
            acts = []
            for h in FREE:
                if g != h:
                    acts.append(self.both(self.co(g, h), self.both(-gap[h], -big[h])))
            # One further helper covers both 0 and 12. A legal probe must
            # contain 0 and 1. Test both fields on the retained rows.
            combined = []
            for t, (d, a) in enumerate(self.dy[g]):
                vals = []
                for bit in (True, False):
                    block = []
                    for col, row, skip in zip(self.cols, self.rows, self.skip[g]):
                        hit = self.any(row[t][:2])
                        block.append(self.both(self.both(col[g], -skip), hit if bit else -hit))
                    vals.append(self.any(block))
                combined.append(self.both(*vals))
                combined.append(self.both(-self.any(a[:2]), self.any(d)))
            acts.append(self.any(combined))
            at1 = at2 = FALSE
            for x in acts:
                self.add(-big[g], -at2, -x)
                self.add(-big[g], self.four[g], -at1, -x)
                at2 = self.any((at2, self.both(at1, x)))
                at1 = self.any((at1, x))
            self.add(-big[g], self.four[g], -at1, -self.leftout[g])
            self.add(-big[g], -at2, -self.leftout[g])
