"""A necessary formula when only halt and stay-at-q have no exit at either pivot."""
from itertools import combinations
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[1] / "sixteen"
sys.path.insert(0, str(BASE))
from endmodel import EndModel, TRUE, FALSE


PARTS = ("14-13", "13-13")
BLOCKS = (0,) + tuple(range(4, 16))
HIT_BOTH = (7, 11, 15)


class NoDoubleZero(EndModel):
    def __init__(self, part):
        if part not in PARTS + ("13-12",):
            raise ValueError("unknown part")
        n, self.k = map(int, part.split("-"))
        self.state_count = n
        self.tight = self.k == n - 1
        # All unpaired names contribute two rows each to blocks 7,11,15.
        self.max_unpaired = (6 + 2 * n + 1 - 2 * self.k) // 2
        # Use the right-exit trajectory and adaptive answer encodings.
        super().__init__("right15")

    def allowed(self, i):
        if not i:
            return (12, 15), (0,)
        choices = set(range(i + 3, min(16, 17 - self.n + self.max_unpaired + i)))
        if i >= self.n - self.max_unpaired:
            choices.update(HIT_BOTH)
        if self.tight and i == self.n - 1:
            return HIT_BOTH, HIT_BOTH
        return range(4, 16), tuple(sorted(choices))

    def classes(self):
        # Bypass the usual (H,A) order. Put the paired names first.
        self.free = self.n
        super().classes()
        self.free = 1
        self.add(*self.F)
        A, H, U, V = self.A, self.H, self.U, self.V
        paired = self.paired = [TRUE]
        for i in range(1, self.n):
            self.add(-U[i][i], -V[i][i])
            u = self.hit(U[i], self.F)
            v = self.hit(V[i], self.F)
            same = self.any((-self.F[i], self.both(u, v)))
            paired.append(same)
            self.add(-same, paired[i-1])
            if i < self.n - self.max_unpaired:
                self.add(same)
            if self.tight and i == self.n - 1:
                self.add(-same)
            for g in range(4, 16):
                self.add(-A[i][g], -same, self.G[g][i])
                if g not in HIT_BOTH:
                    self.add(-A[i][g], same)
                    self.add(-A[i][g], -self.F[i])
                    self.add(-H[i][g], -self.F[i])
                else:
                    self.add(-A[i][g], -same, u)
                    self.add(-A[i][g], -same, v)
                if g < i + 3:
                    self.add(-A[i][g], -same)
            if i == 1:
                continue
            for g in range(4, 16):
                self.add(-same, -A[i][g], *A[i-1][:g])
                self.add(-same, -A[i-1][g], *A[i][g+1:])
            for g in HIT_BOTH:
                self.add(paired[i-1], -A[i][g], *A[i-1][:g+1])
                for h in HIT_BOTH:
                    self.add(paired[i-1], -A[i-1][g], -A[i][g], -H[i][h], *H[i-1][:h+1])
        for i, j in combinations(range(1, self.n), 2):
            for g in range(4, 16):
                self.add(-paired[j], -A[i][g], -A[j][g])

    def gap_panel(self):
        large, gap = self.big, self.gaps
        big = {g: large[g] for g in BLOCKS}
        self.add(-gap[0])
        self.add(-big[0])
        for g in (1, 2, 3):
            self.add(gap[g])
        if self.k == 12:
            self.add(*(gap[g] for g in range(4, 16)))
            for g, h in combinations(range(4, 16), 2):
                self.add(-gap[g], -gap[h])
        else:
            for g in range(4, 16):
                self.add(-gap[g])
        if not self.tight:
            self.allow_one_saving(big)
            self.triple_after_pair(big)
            return

        # One saving would contradict f=n. Apply the three-/four-row lemma.
        edges = {g: [] for g in BLOCKS}
        for g, h in combinations(BLOCKS, 2):
            co = self.co(g, h)
            self.add(big[g], big[h], gap[g], gap[h], -co)
            edges[g].append(self.both(co, self.both(-big[h], -gap[h])))
            edges[h].append(self.both(co, self.both(-big[g], -gap[g])))
        for g in range(4, 16):
            at1 = at2 = FALSE
            for x in edges[g]:
                self.add(gap[g], -at2, -x)
                self.add(gap[g], self.four[g], -at1, -x)
                at2 = self.any((at2, self.both(at1, x)))
                at1 = self.any((at1, x))
            self.add(gap[g], self.four[g], -at1, -self.leftout[g])
            self.add(gap[g], -at2, -self.leftout[g])
        for g in range(4, 16):
            for h in BLOCKS:
                if h != g:
                    self.add(-big[g], big[h], gap[h], -self.sep(*self.duos[h], self.G[g]))
        for large in combinations(big, 4):
            self.add(*(-big[g] for g in large))

    def allow_one_saving(self, big):
        # 13 states, 13 pending blocks. Only one block has three rows.
        dy = self.dy
        for g, h in combinations(big, 2):
            self.add(-big[g], -big[h])
        self.edges = edges = {}
        for g, h in combinations(big, 2):
            co = self.co(g, h)
            if g:
                both = self.copro([dy[g][0]], [dy[h][0]])
                self.add(big[g], big[h], dy[g][0][1][0], dy[h][0][1][0], -both)
            edges[g, h] = self.both(co, self.both(-big[g], -big[h]))
        for u, v in combinations(edges, 2):
            if set(u).isdisjoint(v):
                self.add(-edges[u], -edges[v])
        for g in BLOCKS:
            for h in BLOCKS:
                if g == h:
                    continue
                hits = self.sep(*self.duos[h], self.G[g])
                meets = self.both(big[g], self.both(-big[h], hits))
                for e, z in edges.items():
                    if h not in e and g not in e:
                        self.add(-meets, -z)

    def triple_after_pair(self, big):
        for g in BLOCKS:
            self.add(-self.leftout[g])
        rows = [(self.mask(), self.mask()) for _ in range(3)]
        none, one = TRUE, FALSE
        for col, row in zip(self.cols, self.rows):
            take = self.any(self.both(col[g], big[g]) for g in BLOCKS)
            at = (none, one, self.both(-none, -one))
            for x, vs in zip(at, rows):
                for a, b in zip(vs, row):
                    self.same(self.both(take, x), a, b)
            one = self.any((self.both(none, take), self.both(one, -take)))
            none = self.both(none, -take)
        helpful = []
        for a, b in combinations(rows, 2):
            t = self.parts(a, b)
            helpful.append({h: self.both(-big[h], self.copro(self.dy[h], t)) for h in BLOCKS})
        active = {h: self.any(row[h] for row in helpful) for h in BLOCKS}
        for e, flag in self.edges.items():
            remain = [h for h in BLOCKS if h not in e]
            conditions = [self.any(row[h] for h in remain) for row in helpful]
            used = FALSE
            for h in remain:
                self.add(-flag, *[-v for v in conditions], -used, -active[h])
                used = self.any((used, active[h]))
        # A singleton cannot resolve three binary blocks.
        for i in self.R:
            masks = []
            for h in BLOCKS:
                m = self.any(d[i] for d, a in self.dy[h])
                masks.append(self.both(m, -big[h]))
            for triple in combinations(masks, 3):
                self.add(*[-x for x in triple])

    def gap_sources(self):
        if self.tight:
            super().gap_sources()
        else:
            for i in range(1, self.n):
                for g, w in ((4, 8), (5, 10)):
                    self.add(-self.H[i][g], -self.X[i][0])
                    self.add(-self.A[i][g], -self.U[i][i], self.H[i][w])
                    self.add(-self.A[i][g], self.U[i][i], self.edges[0, g])
            self.orientation()
        missing = self.any((self.gaps[4], self.gaps[5]))
        for g in (4, 5):
            self.add(missing, *(a[g] for a in self.A))
            self.add(missing, -self.big[g])
            for i, j in combinations(self.R, 2):
                self.add(missing, -self.H[i][g], -self.H[j][g])
        for g in (8, 10):
            self.add(missing, *(a[g] for a in self.A))
        for i in self.R:
            for g in (8, 10):
                self.add(missing, -self.A[i][g], self.H[i][4], self.H[i][5])
            if i:
                self.add(missing, -self.H[i][12], self.T[i])

    def gap_redundancies(self):
        if self.tight:
            super().gap_redundancies()
        A, H, U, V = self.A, self.H, self.U, self.V
        binary = [TRUE]
        paired = self.paired
        for i in range(1, self.n):
            for edge in self.choices[i]:
                j = self.transitions[edge]
                if j is None:
                    self.add(-edge, -paired[i])
                elif j < self.n:
                    self.add(-edge, -paired[i], -paired[j])
                else:
                    for g in range(4, 16):
                        self.add(-edge, -paired[i], -A[i][g], H[j-self.n][g])
            for g in range(4, 16):
                self.add(-A[i][g], -paired[i], -self.gaps[g])
            binary.append(self.both(paired[i], self.any(
                self.both(A[i][g], -self.big[g]) for g in range(4, 16))))
        if self.tight:
            for i, j in combinations(self.R, 2):
                for u in (U[i], V[i]):
                    for v in (U[j], V[j]):
                        self.add(-binary[i], -binary[j], u[i], u[j], v[i], v[j])
        if self.n == 13 and self.k == 12:
            self.cross_triples()

    def cross_triples(self):
        big, gap = self.big, self.gaps
        self.whole = full = {}
        useful, multiple = {}, {}
        for g in BLOCKS[1:]:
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
            for h in BLOCKS:
                binary = self.both(-big[h], -gap[h])
                works = self.copro(full[g], self.dy[h])
                u = useful[g][h] = self.both(binary, works)
                two = self.any((two, self.both(seen, u)))
                seen = self.any((seen, u))
            multiple[g] = two
        for g, h in combinations(BLOCKS[1:], 2):
            forbid = [-self.leftout[g], -self.leftout[h], self.four[g], self.four[h],
                      -self.co(g, h)]
            self.add(*forbid, -multiple[g], -multiple[h])
            for v in BLOCKS:
                others = self.any(u for j, u in useful[h].items() if j != v)
                self.add(*forbid, -useful[g][v], -others)
