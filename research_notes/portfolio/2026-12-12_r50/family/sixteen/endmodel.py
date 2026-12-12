"""Necessary conditions for 16 states, one public exit and f=16 at adaptive depth two."""
from itertools import combinations
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent.parent / "eleven"
sys.path.insert(0, str(BASE))
from cnf import Circuit, TRUE, FALSE, include


PARTS = ("left16", "right16", "right15")
SOURCES = (1, 4, 5)
TARGETS = (2, 8, 10)
DIRECT = (1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14)
# Possible A blocks of a non-q state given its H block.
OPTIONS = {
    1: (2, 8, 10),
    2: (1, 3, 9, 11),
    3: (1, 2, 3, 8, 9, 10, 11),
    4: (2, 8, 10),
    5: (2, 8, 10),
    6: (1, 3, 9, 11),
    7: (1, 3, 9, 11),
    8: (4, 6, 12, 14),
    9: (4, 6, 12, 14),
    10: (5, 7, 13, 15),
    11: (5, 7, 13, 15),
    12: (2, 8, 10, 4, 6, 12, 14),
    13: (4, 6, 12, 14),
    14: (1, 3, 9, 11, 5, 7, 13, 15),
    15: (1, 2, 3, 8, 9, 10, 11, 5, 7, 13, 15),
}


class EndModel(Circuit):
    # The state count may change in subclasses. There are always 16 answer codes.
    state_count = 16

    def __init__(self, part):
        if part not in PARTS:
            raise ValueError("unknown part")
        super().__init__()
        self.left = part == "left16"
        self.gap = part == "right15"
        self.n = self.state_count
        self.R = range(self.n)
        self.q = (TRUE,) + (FALSE,) * (self.n - 1)
        self.empty = (FALSE,) * self.n
        self.direct = tuple(g for g in DIRECT if g != 12 or not self.left)
        self.free = 1 if self.gap else 8 if self.left else 7
        self.supports()
        self.classes()
        if self.left:
            self.left_sources()
        self.arcs()
        self.adaptive()
        if self.gap:
            self.gap_count()
        else:
            self.count()
        if self.left:
            self.left_panel()
        elif self.gap:
            self.gap_panel()
            self.gap_sources()
            self.gap_redundancies()
        else:
            self.right_panel()
            self.right_sources()

    def supports(self):
        R = self.R
        self.F = self.mask()
        self.add(-self.F[0])
        if self.left:
            self.add(-self.F[1])
        self.P = P = self.mask()
        self.T = T = self.mask()
        self.D = D = self.mask()
        self.xq = xq = self.mask()
        self.yq = yq = self.mask()
        self.X = X = [self.mask() for _ in R]
        self.Y = Y = [self.mask() for _ in R]
        self.S = S = [self.union(X[i], tuple(self.both(xq[i], y) for y in Y[i])) for i in R]
        # U and V are the fields before adjoining i to form A_i.
        self.U = U = [self.mask() if i else self.empty for i in R]
        self.V = V = [self.mask() if i else self.q for i in R]
        self.M = M = [include(U[i], i) for i in R]
        self.I = I = [include(V[i], i) for i in R]
        for lit in (-D[0], -T[0], xq[0]):
            self.add(lit)
        self.same(TRUE, X[0], self.q)
        for i in R:
            self.add(X[i][i])
            self.add(Y[i][i])
            self.add(V[i][0])
            self.add(-xq[i], X[i][0])
            self.add(-yq[i], Y[i][0])
            self.add(-T[i], -xq[i])
            self.add(-P[i], -yq[i])
            self.same(TRUE, I[i], include(X[i], 0))
        for i in R:
            for path, escapes in ((X[i], T[i]), (Y[i], P[i])):
                if self.left:
                    self.add(-escapes, path[1])
                for j in R:
                    self.add(-escapes, -path[j], T[j], P[j])
                    self.add(escapes, -path[j], -T[j], -P[j])
                    if i == j:
                        continue
                    for b, other, field in ((T[j], P[j], X[j]), (P[j], T[j], Y[j])):
                        # A name with one escaping cell has a forced suffix.
                        fixed = self.both(-self.xor(escapes, b), self.xor(b, other))
                        self.subset(self.both(path[j], fixed), field, path)
        self.rows = [(S[i], include(Y[i], 0)) for i in R] + list(zip(M, I))
        self.rows.append((self.empty, self.q))
        if self.left:
            self.rows.append((self.empty, include(self.q, 1)))
        self.E = [-self.both(-T[i], -self.both(xq[i], P[i])) for i in R]

    def label(self, bits):
        result = []
        for g in range(16):
            x = self.new()
            result.append(x)
            terms = [v if g & (8 >> k) else -v for k, v in enumerate(bits)]
            self.add(x, *(-v for v in terms))
            for v in terms:
                self.add(-x, v)
        self.add(*result)
        return result

    def allowed(self, i):
        if not i:
            return ((3, 15) if self.left else (3, 12, 15)), (0,)
        if self.gap:
            return range(1, 16), range(1, 16)
        if self.left and i == 1:
            return (8, 9, 13), (12,)
        # In the full parts order the six named states u,p0,p1,r,t0,t1.
        if i < self.free:
            index = i - 1 - int(self.left)
            choices = (
                (1,), (4,), (5,), (2, 3, 6, 7, 14, 15),
                (8, 9, 13) if self.left else (8, 9, 12, 13), (10, 11, 14, 15),
            )
            return choices[index], (8, 2, 10) if index < 3 else (SOURCES[index - 3],)
        rest = tuple(g for g in range(1, 16) if g not in SOURCES
                     and (g != 12 or not self.left))
        return rest, tuple(g for g in rest if g not in TARGETS)

    def classes(self):
        R, F = self.R, self.F
        self.G = G = [self.mask() for _ in range(16)]
        self.add(G[0][0])
        if self.left:
            self.add(G[12][1])
        self.H = H = []
        self.A = A = []
        for i in R:
            hb = (self.E[i], self.P[i], self.hit(self.S[i], F), self.hit(self.Y[i], F))
            ab = (self.D[i], self.T[i], self.hit(self.M[i], F), self.hit(self.I[i], F))
            h, a = self.label(hb), self.label(ab)
            H.append(h)
            A.append(a)
            possible_h, possible_a = self.allowed(i)
            self.add(*(h[g] for g in possible_h))
            self.add(*(a[g] for g in possible_a))
            for g in range(16):
                if g not in possible_h:
                    self.add(-h[g])
                if g not in possible_a:
                    self.add(-a[g])
            if i:
                for g in possible_h:
                    self.add(-h[g], *(a[v] for v in OPTIONS[g]))
                if self.gap:
                    for g in possible_a:
                        self.add(-a[g], *(h[v] for v in possible_h if g in OPTIONS[v]))
            if i <= self.free:
                continue
            if self.gap:  # (H,A) order
                for g in possible_h:
                    self.add(-h[g], *H[i - 1][:g + 1])
                for g in range(1, 16):
                    self.add(-H[i - 1][g], *h[g:])
                for g in possible_h:
                    for b in OPTIONS[g]:
                        self.add(-H[i - 1][g], -h[g], -a[b], *A[i - 1][:b + 1])
            else:  # (A,H) order
                for g in possible_a:
                    self.add(-a[g], *A[i - 1][:g + 1])
                for g in range(1, 16):
                    self.add(-A[i - 1][g], *a[g:])
                for g in (3, 7, 11, 15):
                    for b in possible_h:
                        self.add(-A[i - 1][g], -a[g], -h[b], *H[i - 1][:b + 1])
        for g in self.direct:
            for i in R:
                self.add(-A[i][g], G[g][i])
                self.add(-A[i][g], *(H[j][g] for j in R))
            for i, j in combinations(R, 2):
                self.add(-A[i][g], -A[j][g])
        if not self.gap:
            for g in SOURCES:
                for i, j in combinations(R, 2):
                    self.add(-H[i][g], -H[j][g])
            for g in TARGETS:
                self.add(*(A[i][g] for i in range(self.free - 6, self.free - 3)))
        self.add(*self.P)

    def arcs(self):
        n, R = len(self.R), self.R
        self.choices = [[] for _ in range(2 * n)]
        self.origins, self.transitions = {}, {}

        def arc(i, j):
            g = self.new()
            self.origins[g] = i
            self.transitions[g] = j
            self.choices[i].append(g)
            return g

        def ordinary(i, j, advance):
            g = arc(i, n + j if advance else j)
            m, b = self.rows[j if advance else n + j]
            self.same(g, self.U[i], m)
            self.same(g, self.V[i], b)
            self.same(g, self.X[i], include(self.Y[j] if advance else self.X[j], i))
            self.eq_if(g, self.xq[i], self.yq[j] if advance else self.xq[j])
            self.eq_if(g, self.D[i], self.E[j] if advance else self.D[j])
            self.eq_if(g, self.T[i], self.P[j] if advance else self.T[j])
            if advance:
                for k in self.direct:
                    self.add(-g, -self.A[i][k], self.H[j][k])
            else:
                self.add(-g, *(self.A[i][k] for k in (3, 7, 11, 15)))

        for i in range(1, n):
            if self.left and (i == 1 or i >= self.free):
                # Public a move to the left reaches state z=1 at position 0.
                g = arc(i, None)
                self.add(-g, self.A[i][12 if i == 1 else 15])
                self.same(g, self.U[i], self.empty)
                self.same(g, self.V[i], include(self.q, 1))
                self.same(g, self.X[i], include(include(self.empty, 1), i))
                self.add(-g, -self.xq[i])
                if i == 1:
                    continue
            if i >= self.free:
                g = arc(i, None)
                self.add(-g, self.A[i][3])
                self.add(-g, -self.xq[i])
                self.same(g, self.X[i], include(self.empty, i))
                self.same(g, self.U[i], self.empty)
                self.same(g, self.V[i], self.q)
            for j in R:
                if j == i:
                    continue
                if i >= self.free:
                    ordinary(i, j, False)
                if not self.gap and self.free - 3 <= i < self.free and j != i - 3:
                    continue
                ordinary(i, j, True)
        for i in R:
            # A terminal b move is a halt, or a right escape in the right parts.
            g = arc(i + n, None)
            if self.left:
                self.add(-g, -self.P[i])
            self.same(g, self.Y[i], include(self.empty, i))
            self.add(-g, -self.yq[i])
            for j in R:
                if i != j:
                    g = arc(i + n, j + n)
                    self.same(g, self.Y[i], include(self.Y[j], i))
                    self.eq_if(g, self.yq[i], self.yq[j])
                    self.eq_if(g, self.P[i], self.P[j])
                g = arc(i + n, j)
                self.same(g, self.Y[i], include(self.X[j], i))
                self.eq_if(g, self.yq[i], self.xq[j])
                self.eq_if(g, self.P[i], self.T[j])
        for options in self.choices[1:]:
            self.add(*options)
            for g, h in combinations(options, 2):
                self.add(-g, -h)

    def adaptive(self):
        self.cols = self.H + self.A + [(TRUE,) + (FALSE,) * 15]
        if self.left:
            self.cols.append((FALSE,) * 12 + (TRUE,) + (FALSE,) * 3)
        probes = [self.mask() for _ in self.rows]
        output = []
        for (m, i), col, chosen in zip(self.rows, self.cols, probes):
            for g, flag in enumerate(col):
                self.same(flag, chosen, self.G[g])
            output.append((self.hit(m, chosen), self.hit(i, chosen)))
        for i, j in combinations(range(len(self.rows)), 2):
            diff = self.diff(output[i], output[j])
            for x, y in zip(self.cols[i], self.cols[j]):
                self.add(-x, -y, *diff)

    def count(self):
        # Track counts equal to 0, 1, 2. Save the first two rows for binary blocks.
        self.big, self.duos, self.gaps, self.dy = {}, {}, {}, {}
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
                plus = self.both(none, x)
                two = -self.both(-self.both(one, x), -self.both(two, -x))
                one = -self.both(-plus, -self.both(one, -x))
                none = self.both(none, -x)
            self.add(-none)
            self.add(-one)
            if g in (0, 1, 4, 5) or (self.left and g == 12):
                self.add(two)
            if self.left and g in (0, 12):
                continue
            self.big[g] = -two
            self.duos[g] = row0, row1
            self.dy[g] = self.parts(row0, row1)

    def co(self, g, h):
        if g:
            return self.copro(self.dy[g], self.dy[h])
        d, a = self.dy[h][0]
        return self.any((d[0], self.both(-a[0], self.any(d))))

    def left_panel(self):
        # Blocks 0 and 12 can always be resolved together. Forbid a second saving.
        big = self.big
        for g, h, j in combinations(big, 3):
            self.add(-big[g], -big[h], -big[j])

        def works(g, r):
            return self.any(self.any((d[r], self.both(-a[r], self.any(d))))
                            for d, a in self.dy[g])

        q = {g: works(g, 0) for g in big}
        z = {g: works(g, 1) for g in big}
        for g, (a, b) in self.duos.items():
            for u, v in zip(a, b):
                qu = self.any(u[:2])
                qv = self.any(v[:2])
                self.add(big[g], -self.xor(qu, qv))
                self.add(big[g], qu, -self.any(self.diff(u, v)))
        for g, h in combinations(big, 2):
            self.add(big[g], big[h], -q[g], -z[h])
            self.add(big[g], big[h], -z[g], -q[h])
            self.add(big[g], big[h], -self.co(g, h))

    def right_panel(self):
        big, dy = self.big, self.dy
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
        for g in range(16):
            for h in range(16):
                if g == h:
                    continue
                hits = self.sep(*self.duos[h], self.G[g])
                meets = self.both(big[g], self.both(-big[h], hits))
                for e, z in edges.items():
                    if h not in e and g not in e:
                        self.add(-meets, -z)

    def gap_count(self):
        # Keep an existentially selected pair or all members in each non-gap block.
        self.big, self.duos, self.gaps, self.dy, self.four = {}, {}, {}, {}, {}
        self.leftout, self.skip = {}, {}
        for g in range(16):
            row0 = self.mask(), self.mask()
            row1 = self.mask(), self.mask()
            none, one, two, three = TRUE, FALSE, FALSE, FALSE
            vacant, single = TRUE, FALSE
            large = self.new()
            chosen = []
            leave = []
            for col, row in zip(self.cols, self.rows):
                x = col[g]
                skip = self.new()
                self.add(-skip, large)
                self.add(-skip, x)
                take = self.both(x, -skip)
                chosen.append(take)
                leave.append(skip)
                for phase, target in ((vacant, row0), (single, row1)):
                    guard = self.both(phase, take)
                    for lhs, rhs in zip(row, target):
                        self.same(guard, lhs, rhs)
                single = -self.both(-self.both(vacant, take), -self.both(single, -take))
                vacant = self.both(vacant, -take)
                three = -self.both(-self.both(two, x), -self.both(three, -x))
                two = -self.both(-self.both(one, x), -self.both(two, -x))
                one = -self.both(-self.both(none, x), -self.both(one, -x))
                none = self.both(none, -x)
            self.gaps[g] = self.any((none, one))
            self.big[g] = self.both(-two, -self.gaps[g])
            self.eq_if(TRUE, self.big[g], large)
            self.four[g] = self.both(-three, large)
            self.add(self.gaps[g], -vacant)
            self.add(self.gaps[g], -single)
            self.duos[g] = row0, row1
            # Track possible differences on all retained rows, allowing harmless extras.
            self.leftout[g] = self.any(leave)
            self.skip[g] = leave
            fields = []
            for t in range(2):
                d = self.mask()
                for take, row in zip(chosen, self.rows):
                    for b, x, y in zip(d, row0[t], row[t]):
                        self.add(-take, b, -x, y)
                        self.add(-take, b, x, -y)
                fields.append((d, self.union(d, row0[t])))
            self.dy[g] = fields

    def gap_panel(self):
        big, gap = self.big, self.gaps
        self.add(-gap[0])
        self.add(-big[0])
        self.add(*gap.values())
        edges = {g: [] for g in range(16)}
        for g, h in combinations(big, 2):
            self.add(-gap[g], -gap[h])
            co = self.co(g, h)
            self.add(big[g], big[h], gap[g], gap[h], -co)
            edges[g].append(self.both(co, self.both(-big[h], -gap[h])))
            edges[h].append(self.both(co, self.both(-big[g], -gap[g])))
        for g in range(1, 16):
            # At most m-2 helpers on all rows, m-3 when any row is skipped.
            at1 = at2 = FALSE
            for x in edges[g]:
                self.add(gap[g], -at2, -x)
                self.add(gap[g], self.four[g], -at1, -x)
                at2 = self.any((at2, self.both(at1, x)))
                at1 = self.any((at1, x))
            self.add(self.gaps[g], self.four[g], -at1, -self.leftout[g])
            self.add(self.gaps[g], -at2, -self.leftout[g])
        for g in range(1, 16):
            for h in range(16):
                if h != g:
                    self.add(-big[g], big[h], gap[h], -self.sep(*self.duos[h], self.G[g]))
        for large in combinations(big, 4):
            self.add(*(-big[g] for g in large))

    def gap_redundancies(self):
        A, H, U, V = self.A, self.H, self.U, self.V
        active = [TRUE]
        for i in range(1, self.n):
            active.append(self.any(self.both(A[i][g], -self.big[g]) for g in self.direct))
        for i, j in combinations(self.R, 2):
            for u in (U[i], V[i]):
                for v in (U[j], V[j]):
                    self.add(-active[i], -active[j], u[i], u[j], v[j], v[i])
        for g in self.direct:
            self.add(self.gaps[g], *(h[g] for h in H))
            for i in self.R:
                self.add(-self.gaps[g], -A[i][g])
            for i, j in combinations(self.R, 2):
                both = self.both(H[i][g], H[j][g])
                self.add(-both, -self.gaps[g])
                self.add(-both, self.big[g], -self.S[i][0], self.S[j][0])
                self.add(-both, self.big[g], self.S[i][0], -self.S[j][0])
                if g in (8, 9, 10):
                    self.add(-both, self.big[g], self.P[0])
        # Apply the full three-source count only if all sources are pending.
        missing_source = self.any(self.gaps[g] for g in SOURCES)
        for g in SOURCES:
            self.add(missing_source, *(a[g] for a in A))
            self.add(missing_source, -self.big[g])
            for i, j in combinations(self.R, 2):
                self.add(missing_source, -H[i][g], -H[j][g])
        for g in TARGETS:
            self.add(missing_source, *(a[g] for a in A))
        for i in self.R:
            for g, w in zip(SOURCES, TARGETS):
                self.add(missing_source, -A[i][g], H[i][w])
                self.add(missing_source, -A[i][w], *(H[i][h] for h in SOURCES))
            if i:
                self.add(missing_source, -H[i][12], self.T[i])
            for g in (8, 9, 10):
                self.add(-A[i][g], self.big[g], self.P[0], self.P[i])
        arcs = {(i, self.transitions[g]): g for i, row in enumerate(self.choices)
                for g in row if self.transitions[g] is not None}
        for (i, j), u in arcs.items():
            if i < j and (j, i) in arcs:
                for line in self.cycle([u, arcs[j, i]]):
                    self.add(*line)

    def orientation(self):
        # On escaping paths exclude mutual ancestry only for unambiguous names.
        T, P, X, Y = self.T, self.P, self.X, self.Y
        for i in self.R:
            if not self.left and not self.gap and i:
                self.add(-self.H[i][12], T[i])
            for j in self.R:
                if i == j:
                    continue
                for ex, path in ((T[i], X[i]), (P[i], Y[i])):
                    for b, other, field in ((T[j], P[j], X[j]), (P[j], T[j], Y[j])):
                        self.add(-ex, -path[j], -b, other, -field[i], self.both(T[i], P[i]))

    def direct_difference(self, i):
        active = self.any(self.A[i][g] for g in self.direct)
        self.add(-active, -self.U[i][i], -self.V[i][i])

    def left_sources(self):
        X, Y, H, F = self.X, self.Y, self.H, self.F
        for src in (2, 3, 4):
            x = src + 3
            self.add(-X[src][0])
            self.add(X[src][x], X[src][1])
            self.add(-X[src][1], H[1][8])
            self.add(-X[src][x], H[x][TARGETS[src - 2]])
            self.add(-X[src][x], -Y[src][x])
            self.add(-X[src][x], -Y[x][0])
            self.add(-X[src][1], -Y[1][0])
        self.add(-Y[3][6])
        self.add(-Y[3][4])
        self.add(-Y[3][2])
        self.add(-Y[3][7], self.P[7])
        self.add(-Y[3][7], -self.hit(Y[7], F))
        for i in self.R:
            self.add(-self.T[i], self.hit(X[i], F), -X[i][0])
            self.add(-self.P[i], self.hit(Y[i], F), -Y[i][0])
        self.orientation()
        for i in range(1, self.n):
            self.direct_difference(i)
        for x, y in combinations((5, 6, 7), 2):
            for u in (self.U[x], self.V[x]):
                for v in (self.U[y], self.V[y]):
                    self.add(u[x], u[y], v[x], v[y])

    def right_sources(self):
        X, Y, H = self.X, self.Y, self.H
        for x, v, w in ((1, 4, 2), (2, 5, 8), (3, 6, 10)):
            self.add(-X[x][0])
            self.add(-X[x][v], H[v][w])
            self.add(-X[x][v], -Y[x][v])
            self.add(-X[x][v], -Y[v][0])
            self.add(X[x][v], self.edges[0, SOURCES[x - 1]])
        self.orientation()
        for i in range(1, self.n):
            self.direct_difference(i)
        marker = {0: 0, 1: 4, 4: 5, 5: 6}
        for g, h in combinations(marker, 2):
            x, y = marker[g], marker[h]
            for u in (self.U[x], self.V[x]):
                for v in (self.U[y], self.V[y]):
                    self.add(self.edges[g, h], u[x], u[y], v[x], v[y])

    def gap_sources(self):
        for i in range(1, self.n):
            self.direct_difference(i)
            for g, w in zip(SOURCES, TARGETS):
                self.add(-self.H[i][g], -self.X[i][0])
                self.add(-self.A[i][g], self.big[g], self.H[i][w])
                self.add(-self.A[i][g], self.big[g], self.U[i][i])
                self.add(-self.A[i][g], self.big[g], -self.V[i][i])
                self.add(-self.A[i][g], self.big[g], -self.Y[i][0])
        self.orientation()

    def cycle(self, edges):
        """Return only restrictions justified by the named closed orbit."""
        if not edges or any(type(e) != int or e not in self.origins for e in edges):
            raise ValueError("bad edge choice")
        nodes = [self.origins[g] for g in edges]
        if len(nodes) != len(set(nodes)):
            raise ValueError("repeated cycle vertex")
        if [self.transitions[g] for g in edges] != nodes[1:] + nodes[:1]:
            raise ValueError("edges do not form a cycle")
        j = nodes[0]
        prefix = [-e for e in edges]
        yield prefix + [-(self.T + self.P)[j]]
        yield prefix + [-(self.xq + self.yq)[j]]
        labels = {k % self.n for k in nodes}
        for k, b in enumerate((self.X + self.Y)[j]):
            if k not in labels:
                yield prefix + [-b]
