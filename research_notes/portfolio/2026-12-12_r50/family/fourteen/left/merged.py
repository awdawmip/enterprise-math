"""A single public left exit on fourteen states. Keep a witness against merging q and z."""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "fifteen"))
from left import LeftFifteen, FREE
from endmodel import SOURCES, TARGETS, TRUE

PARTS = ("15", "14")


class LeftFourteen(LeftFifteen):
    state_count = 14

    def __init__(self, tag):
        if tag not in PARTS:
            raise ValueError("invalid pending-block count")
        self.pending = int(tag)
        super().__init__("left15")

    def left_panel(self):
        big, gap = self.big, self.gaps
        self.add(*self.F)
        for g in (0, 12):
            self.add(-big[g])
            self.add(-gap[g])
        holes = 16 - self.pending
        for c in combinations(FREE, len(FREE) - holes + 1):
            self.add(*(gap[g] for g in c))
        for c in combinations(FREE, holes + 1):
            self.add(*(-gap[g] for g in c))
        q, z, both = {}, {}, {}
        for g in FREE:
            q[g], z[g] = self.works(g, 0), self.works(g, 1)
            row, col = self.duos[g]
            tests = []
            for u, v in zip(row, col):
                x, y = self.any(u[:2]), self.any(v[:2])
                tests.extend([self.xor(x, y), self.both(-x, self.any(self.diff(u, v)))])
            both[g] = self.any(tests)
        if self.pending == 15:
            self.three_savings(q, z, both)
        else:
            self.two_savings(q, z, both)
        self.markers()
        self.merge_witness()

    def three_savings(self, q, z, both):
        gap = self.gaps
        for g in FREE:
            self.add(-self.big[g])
        edges = {(g, h): self.both(self.co(g, h), self.both(-gap[g], -gap[h]))
                 for g, h in combinations(FREE, 2)}
        for u, v in combinations(edges, 2):
            if set(u).isdisjoint(v):
                self.add(-edges[u], -edges[v])
        for pair, lit in edges.items():
            for g in FREE:
                if g in pair:
                    continue
                self.add(-lit, gap[g], -both[g])
                other = self.any(self.both(-gap[h], z[h]) for h in FREE if h != g and h not in pair)
                self.add(-lit, gap[g], -q[g], -other)
        for i in self.R:
            for g, w in zip(SOURCES, TARGETS):
                self.add(-self.H[i][g], -self.X[i][0])
                self.add(-self.H[i][g], -self.X[i][1], self.H[1][8])
                self.add(-self.A[i][g], -self.U[i][i], self.H[i][w])
                self.add(-self.A[i][g], -self.U[i][i], -self.V[i][i])
                self.add(-self.A[i][g], -self.U[i][i], -self.Y[i][0])
        arcs = {(i, self.transitions[g]): g for i, row in enumerate(self.choices)
                for g in row if self.transitions[g] is not None}
        for (i, j), u in arcs.items():
            if i < j and (j, i) in arcs:
                for line in self.cycle([u, arcs[j, i]]):
                    self.add(*line)

    def two_savings(self, q, z, both):
        big, gap = self.big, self.gaps
        for g, h in combinations(FREE, 2):
            self.add(big[g], big[h], gap[g], gap[h], -self.co(g, h))
        for g in FREE:
            self.add(big[g], gap[g], -both[g])
            for h in FREE:
                if g != h:
                    self.add(gap[g], gap[h], big[g], big[h], -q[g], -z[h])
        self.sources_with_gap()
        self.paired_names()
        self.helpers_with_gap()

    def markers(self):
        A, H, U, V = self.A, self.H, self.U, self.V
        mark, paired = [TRUE, TRUE], [TRUE, TRUE]
        for i in range(2, self.n):
            x = self.any((-self.F[i], self.both(self.hit(U[i], self.F), self.hit(V[i], self.F))))
            mark.append(x)
            paired.append(self.both(x, self.any(self.both(A[i][g], -self.big[g]) for g in FREE)))
            for g in FREE:
                self.add(-x, -A[i][g], self.G[g][i])
                self.add(-x, -A[i][g], -self.gaps[g])
                if g % 4 != 3:
                    self.add(-self.F[i], -A[i][g])
                    self.add(-self.F[i], -H[i][g])
                for j in range(2, i):
                    self.add(-x, -mark[j], -A[i][g], -A[j][g])
            for e in self.choices[i]:
                j = self.transitions[e]
                if j is None or j < 2:
                    self.add(-x, -e)
                elif j >= self.n:
                    self.same(self.both(x, e), A[i], H[j-self.n])
        for i in range(2, self.n):
            for e in self.choices[i]:
                j = self.transitions[e]
                if j is not None and 2 <= j < self.n:
                    self.add(-mark[i], -e, -mark[j])
        if self.pending == 14:
            for i, j in combinations(range(2, self.n), 2):
                for g in FREE:
                    if g >= 4:
                        self.add(-H[i][g], -H[j][g], self.big[g], -paired[i], -paired[j])
                    for a, b in ((i, j), (j, i)):
                        self.add(-H[i][g], -H[j][g], self.big[g], -paired[a], self.S[b][a])
                        self.add(-H[i][g], -H[j][g], self.big[g], -paired[a], self.Y[b][a])
        self.mark = mark

    def merge_witness(self):
        # All singletons except q=0, z=1, plus {q,z}, give thirteen probes.
        n = self.n
        group = [self.new() for _ in range(16)]
        for g in range(16):
            if g not in (1, 2, 3, 7, 11, 15):
                self.add(-group[g])
        self.add(*group)
        for g in FREE:
            self.add(-group[g], -self.gaps[g])
            self.add(-group[g], self.G[g][0], self.G[g][1])
            self.add(-group[g], -self.G[g][0], -self.G[g][1])
            self.add(-group[g], -self.G[g][0], -self.big[g])
        self.chosen = chosen = []
        for _ in range(2):
            take = [self.new() for _ in self.rows]
            self.add(*take)
            for u, v in combinations(take, 2):
                self.add(-u, -v)
            fields = self.mask(), self.mask()
            for col, row, bit in zip(self.cols, self.rows, take):
                self.same(bit, col, group)
                for p, q in zip(row, fields):
                    self.same(bit, p, q)
            for i in (1, n, n+1, 2*n, 2*n+1):
                self.add(-take[i])
            for i in range(2, n):
                self.add(-take[n+i], -self.mark[i])
            chosen.append((take, fields))
        (a, left), (b, right) = chosen
        for i, x in enumerate(a):
            for y in b[:i+1]:
                self.add(-x, -y)
        self.add(*a[:n])
        for p, q in zip(left, right):
            self.same(TRUE, p[2:], q[2:])
            self.eq_if(TRUE, self.any(p[:2]), self.any(q[:2]))
        self.add(*self.diff(left[0][:2], right[0][:2]), self.xor(left[1][1], right[1][1]))
        for i, j in combinations(range(2, n), 2):
            self.add(-a[i], -b[j], *group[1:4])
        for i in range(2, n):
            for j in range(2, n):
                if i != j:
                    self.add(-a[i], -b[n+j], -self.F[i])
