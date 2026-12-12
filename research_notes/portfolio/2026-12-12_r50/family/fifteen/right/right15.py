"""A public right exit, fifteen states and fifteen pending blocks."""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "sixteen"))
from endmodel import EndModel, FALSE, TRUE, SOURCES, TARGETS


PARTS = ("non", "src")
HITS = (3, 7, 11, 15)


class RightFifteen(EndModel):
    state_count = 15

    def __init__(self, part):
        if part not in PARTS:
            raise ValueError("unknown right-exit part")
        self.part = part
        super().__init__("right15")

    def classes(self):
        super().classes()
        self.add(*self.F)
        A, H, U, V = self.A, self.H, self.U, self.V
        self.mark = [TRUE]
        for i in range(1, self.n):
            self.add(-U[i][i], -V[i][i])
            u, v = self.hit(U[i], self.F), self.hit(V[i], self.F)
            x = self.any((-self.F[i], self.both(u, v)))
            self.mark.append(x)
            for g in range(1, 16):
                self.add(-A[i][g], -x, self.G[g][i])
                if g not in HITS:
                    self.add(-A[i][g], x)
                    self.add(-A[i][g], -self.F[i])
                    self.add(-H[i][g], -self.F[i])
                else:
                    self.add(-A[i][g], -x, u)
                    self.add(-A[i][g], -x, v)
        for i, j in combinations(range(1, self.n), 2):
            for g in HITS:
                self.add(-self.mark[i], -self.mark[j], -A[i][g], -A[j][g])

    def gap_count(self):
        # The only possible large block is a single triple.
        self.big, self.duos, self.gaps, self.dy, self.empty_gap = {}, {}, {}, {}, {}
        self.third = self.mask(), self.mask()
        for g in range(16):
            row0 = self.mask(), self.mask()
            row1 = self.mask(), self.mask()
            none, one, two = TRUE, FALSE, FALSE
            for col, row in zip(self.cols, self.rows):
                x = col[g]
                for phase, target in ((none, row0), (one, row1)):
                    guard = self.both(phase, x)
                    for lhs, rhs in zip(row, target):
                        self.same(guard, lhs, rhs)
                for lhs, rhs in zip(row, self.third):
                    self.same(self.both(two, x), lhs, rhs)
                two = self.any((self.both(one, x), self.both(two, -x)))
                one = self.any((self.both(none, x), self.both(one, -x)))
                none = self.both(none, -x)
            self.empty_gap[g] = none
            self.gaps[g] = self.any((none, one))
            self.big[g] = self.both(-two, -self.gaps[g])
            self.duos[g] = row0, row1
            self.dy[g] = self.parts(row0, row1)

    def gap_panel(self):
        big, gap = self.big, self.gaps
        self.add(-big[0])
        self.add(-gap[0])
        self.add(*gap.values())
        for g, h in combinations(gap, 2):
            self.add(-gap[g], -gap[h])
        has_triple = self.any(big.values())
        self.eq_if(TRUE, has_triple, self.any(self.empty_gap.values()))
        if self.part == "non":
            for g in SOURCES:
                self.add(-gap[g])
        else:
            self.add(*(gap[g] for g in SOURCES))
        for i in range(1, self.n):
            self.add(-self.G[0][i])
        self.forbid_two_savings(big, gap)
        self.triple_after_edge(big, has_triple)

    def forbid_two_savings(self, big, gap):
        dy = self.dy
        edges = self.edges = {}
        self.binary = ok = {g: self.both(-big[g], -gap[g]) for g in big}
        for g, h in combinations(big, 2):
            self.add(-big[g], -big[h])
            co = self.co(g, h)
            if g:
                both = self.copro([dy[g][0]], [dy[h][0]])
                self.add(-ok[g], -ok[h], dy[g][0][1][0], dy[h][0][1][0], -both)
            edges[g, h] = self.both(co, self.both(ok[g], ok[h]))
        for u, v in combinations(edges, 2):
            if set(u).isdisjoint(v):
                self.add(-edges[u], -edges[v])
        for g in big:
            for h in big:
                if g == h:
                    continue
                hits = self.sep(*self.duos[h], self.G[g])
                meets = self.both(big[g], self.both(ok[h], hits))
                for e, z in edges.items():
                    if h not in e and g not in e:
                        self.add(-meets, -z)
        for i in self.R:
            works = [self.both(ok[h], self.any(d[i] for d, a in self.dy[h])) for h in big]
            for x, y, z in combinations(works, 3):
                self.add(-x, -y, -z)

    def triple_after_edge(self, big, has_triple):
        rows = [(self.mask(), self.mask()), (self.mask(), self.mask()), self.third]
        for g in big:
            for row, vs in zip(self.duos[g], rows):
                for x, y in zip(row, vs):
                    self.same(big[g], x, y)
        helped = []
        for x, y in combinations(rows, 2):
            d = self.parts(x, y)
            helped.append({h: self.both(self.binary[h], self.copro(self.dy[h], d)) for h in big})
        useful = {h: self.any(r[h] for r in helped) for h in big}
        for edge, flag in self.edges.items():
            rest = [h for h in big if h not in edge]
            tests = [self.any(r[h] for h in rest) for r in helped]
            used = FALSE
            for h in rest:
                self.add(-has_triple, -flag, *[-t for t in tests], -used, -useful[h])
                used = self.any((used, useful[h]))

    def gap_sources(self):
        self.orientation()
        for i in range(1, self.n):
            for g, w in zip(SOURCES, TARGETS):
                self.add(-self.H[i][g], -self.X[i][0])
                self.add(-self.A[i][g], self.big[g], -self.U[i][i], self.H[i][w])
                self.add(-self.A[i][g], self.big[g], self.U[i][i], self.edges[0, g])
                self.add(-self.A[i][g], self.big[g], -self.U[i][i], -self.Y[i][0])
        miss = self.any(self.gaps[g] for g in SOURCES)
        for g in SOURCES:
            self.add(miss, *(a[g] for a in self.A))
            self.add(miss, -self.big[g])
            for i, j in combinations(self.R, 2):
                self.add(miss, -self.H[i][g], -self.H[j][g])
        for g in TARGETS:
            self.add(miss, *(a[g] for a in self.A))
        for i in self.R:
            for g in TARGETS:
                self.add(miss, -self.A[i][g], *(self.H[i][h] for h in SOURCES))
            if i:
                self.add(miss, -self.H[i][12], self.T[i])
        A, H = self.A, self.H
        for g in self.direct:
            self.add(self.gaps[g], *(h[g] for h in H))
            for i in self.R:
                self.add(-self.gaps[g], -A[i][g])
            for i, j in combinations(self.R, 2):
                both = self.both(H[i][g], H[j][g])
                self.add(-both, -self.gaps[g])
                self.add(-both, self.big[g], self.edges[0, g], -self.S[i][0], self.S[j][0])
                self.add(-both, self.big[g], self.edges[0, g], self.S[i][0], -self.S[j][0])
                if g in (8, 9, 10):
                    self.add(-both, self.big[g], self.edges[0, g], self.P[0])
        for i in range(1, self.n):
            for g in (8, 9, 10):
                self.add(-A[i][g], self.big[g], self.edges[0, g], self.P[0], self.P[i])

    def gap_redundancies(self):
        A, H = self.A, self.H
        self.paired_binary = [TRUE]
        for i in range(1, self.n):
            x = self.mark[i]
            for e in self.choices[i]:
                j = self.transitions[e]
                if j is None:
                    self.add(-x, -e)
                elif j < self.n:
                    self.add(-x, -e, -self.mark[j])
                else:
                    for g in range(1, 16):
                        self.add(-x, -e, -A[i][g], H[j-self.n][g])
            for g in range(1, 16):
                self.add(-A[i][g], -x, -self.gaps[g])
            at_pair = self.any(self.both(A[i][g], -self.big[g]) for g in range(1, 16))
            self.paired_binary.append(self.both(x, at_pair))
        arcs = {(i, self.transitions[g]): g for i, row in enumerate(self.choices)
                for g in row if self.transitions[g] is not None}
        for (i, j), u in arcs.items():
            if i < j and (j, i) in arcs:
                for line in self.cycle([u, arcs[j, i]]):
                    self.add(*line)
        for i in range(1, self.n):
            for g in range(1, 16):
                for u in (self.U[i], self.V[i]):
                    self.add(-self.A[i][g], -self.mark[i], self.big[g], self.edges[0, g], u[0], u[i])
