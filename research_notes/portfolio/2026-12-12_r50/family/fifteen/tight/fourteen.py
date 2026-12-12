"""A public right exit, fifteen states and fourteen pending blocks."""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "sixteen"))
from endmodel import EndModel, FALSE, TRUE, SOURCES, TARGETS


PARTS = ("all",)
HITS = (3, 7, 11, 15)


class FourteenBlocks(EndModel):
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

    def gap_panel(self):
        big, gap = self.big, self.gaps
        self.add(-gap[0])
        self.add(-big[0])
        for i in range(1, self.n):
            self.add(-self.G[0][i])
        for c in combinations(range(1, 16), 14):
            self.add(*(gap[g] for g in c))
        for c in combinations(range(1, 16), 3):
            self.add(*(-gap[g] for g in c))
        edges = {g: [] for g in range(16)}
        for g, h in combinations(big, 2):
            co = self.co(g, h)
            self.add(big[g], big[h], gap[g], gap[h], -co)
            edges[g].append(self.both(co, self.both(-big[h], -gap[h])))
            edges[h].append(self.both(co, self.both(-big[g], -gap[g])))
        for g in range(1, 16):
            at1 = at2 = FALSE
            for x in edges[g]:
                self.add(gap[g], -at2, -x)
                self.add(gap[g], self.four[g], -at1, -x)
                at2 = self.any((at2, self.both(at1, x)))
                at1 = self.any((at1, x))
            self.add(gap[g], self.four[g], -at1, -self.leftout[g])
            self.add(gap[g], -at2, -self.leftout[g])
        for g in range(1, 16):
            for h in range(16):
                if h != g:
                    self.add(-big[g], big[h], gap[h], -self.sep(*self.duos[h], self.G[g]))
        for large in combinations(big, 4):
            self.add(*(-big[g] for g in large))

    def gap_redundancies(self):
        super().gap_redundancies()
        A, H, U, V = self.A, self.H, self.U, self.V
        binary = self.paired = [TRUE]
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
            binary.append(self.both(x, at_pair))
        for i, j in combinations(self.R, 2):
            for u in (U[i], V[i]):
                for v in (U[j], V[j]):
                    self.add(-binary[i], -binary[j], u[i], u[j], v[i], v[j])
        for i, j in combinations(range(1, self.n), 2):
            for g in range(4, 16):
                self.add(-H[i][g], -H[j][g], self.big[g], -binary[i], -binary[j])
        for i in self.R:
            for g in range(1, 16):
                for d, support in self.dy[g]:
                    self.add(-binary[i], A[i][g], self.gaps[g], self.big[g], -d[i])
        for i, j in combinations(range(1, self.n), 2):
            for g in range(1, 16):
                for a, b in ((i, j), (j, i)):
                    self.add(-H[i][g], -H[j][g], self.big[g], -binary[a], self.S[b][a])
                    self.add(-H[i][g], -H[j][g], self.big[g], -binary[a], self.Y[b][a])
        self.add(*(-x for x in self.mark[1:]))
        # At most five names in F.
        at = [FALSE] * 5
        for x in self.F[1:]:
            self.add(-at[-1], -x)
            for k in range(4, 0, -1):
                at[k] = self.any((at[k], self.both(x, at[k-1])))
            at[0] = self.any((x, at[0]))
        for g in SOURCES:
            for i in range(1, self.n):
                guard = self.both(A[i][g], -self.big[g])
                for j in range(1, self.n):
                    if i == j:
                        continue
                    hit = self.both(guard, H[j][g])
                    self.add(-hit, self.X[j][i])
                    self.add(-hit, -self.Y[j][i])
                    self.add(-hit, -self.P[i])
                    self.add(-hit, -self.hit(self.Y[i], self.F))
                    for t in range(1, self.n):
                        if t == i:
                            continue
                        for u in (self.U[t], self.V[t]):
                            self.add(-hit, -binary[t], self.Y[j][t], u[t], u[i])
        self.cross_triples()

    def cross_triples(self):
        big, gap = self.big, self.gaps
        self.whole = full = {}
        useful, multiple = {}, {}
        for g in range(1, 16):
            fields = []
            for t in range(2):
                d = self.mask()
                for col, row in zip(self.cols, self.rows):
                    for b, x, y in zip(d, self.duos[g][0][t], row[t]):
                        self.add(-col[g], b, -x, y)
                        self.add(-col[g], b, x, -y)
                fields.append((d, self.union(d, self.duos[g][0][t])))
            full[g] = fields
            useful[g] = {}
            seen = two = FALSE
            for h in range(16):
                binary = self.both(-big[h], -gap[h])
                works = self.copro(full[g], self.dy[h])
                u = useful[g][h] = self.both(binary, works)
                two = self.any((two, self.both(seen, u)))
                seen = self.any((seen, u))
            multiple[g] = two
        for g, h in combinations(range(1, 16), 2):
            forbid = [-self.leftout[g], -self.leftout[h], self.four[g], self.four[h],
                      -self.co(g, h)]
            self.add(*forbid, -multiple[g], -multiple[h])
            for v in range(16):
                others = self.any(u for j, u in useful[h].items() if j != v)
                self.add(*forbid, -useful[g][v], -others)

