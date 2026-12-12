"""Formula for the unique joint escape with a single named right exit."""
from itertools import combinations
from cnf import Circuit, Formula, include, TRUE, FALSE


class Dual(Formula):

    def __init__(self, h, a, kind):
        Circuit.__init__(self)
        self.R = R = range(len(h))
        N = len(h)
        self.kind = kind
        J = h.index(12)
        self.dual = J
        Q = (TRUE,) + (FALSE,) * (N - 1)
        EMPTY = (FALSE,) * N
        self.h, self.a = (h, a)
        self.F = F = self.mask()
        self.X = X = [self.mask() for _ in R]
        self.Y = Y = [self.mask() for _ in R]
        self.M = M = [self.mask() for _ in R]
        self.I = I = [self.mask() for _ in R]
        self.xq = xq = self.mask()
        self.yq = yq = self.mask()
        self.S = S = [self.union(X[i], tuple((self.both(xq[i], z) for z in Y[i]))) for i in R]
        self.rows = rows = [(S[i], include(Y[i], 0)) for i in R] + list(zip(M, I)) + [(EMPTY, Q)]
        # Block 12 is a single action. Its two F bits are immaterial.
        self.groups = groups = h + a + [0]
        self.blocks = blocks = [[i for i, g in enumerate(groups) if g == k] for k in range(12)]
        self.add(-F[0])
        self.same(TRUE, X[0], Q)
        self.add(xq[0])
        self.same(TRUE, M[0], Q)
        self.same(TRUE, I[0], Q)
        for i, (m, n) in enumerate(rows):
            if i == J:
                continue
            self.add(self.hit(m, F) * (1 if groups[i] & 2 else -1))
            self.add(self.hit(n, F) * (1 if groups[i] & 1 else -1))
        # The joint label J always belongs to P. Only mode C puts it in T.
        T = {i for i in R if 8 <= h[i] < 12}
        if kind == 'C':
            T.add(J)
        P = set((i for i in R if h[i] // 4 == 1))
        P.add(J)
        V = P | T
        self.add(-xq[J] if kind == 'C' else xq[J])
        self.add(-yq[J])
        VM = tuple((TRUE if i in V else FALSE for i in R))
        for i in R:
            self.add(X[i][i])
            self.add(Y[i][i])
            self.add(M[i][i])
            self.add(I[i][i])
            self.add(I[i][0])
            self.add(-xq[i], X[i][0])
            self.add(-yq[i], Y[i][0])
            if i in T:
                self.add(-xq[i])
                self.subset(TRUE, X[i], VM)
            if i in P:
                if i != J:
                    self.add(-xq[i])
                self.add(-yq[i])
                self.subset(TRUE, Y[i], VM)
        # Public cells i at position 1 and N+i at position 2.
        self.choices = choices = [[] for i in range(2 * N)]
        self.transitions = {}
        self.origins = {}

        def arc(src, dst):
            g = self.new()
            choices[src].append(g)
            self.transitions[g] = dst
            self.origins[g] = src
            return g
        # Possible public a successors. No direct advance to J.
        for i in range(1, N):
            if a[i] == 3:
                g = arc(i, None)
                self.same(g, X[i], include(EMPTY, i))
                self.add(-g, -xq[i])
                self.same(g, M[i], include(EMPTY, i))
                self.same(g, I[i], include(Q, i))
            for j in R:
                if a[i] % 4 == 3 and i != j and (a[i] // 4 == a[j] // 4):
                    g = arc(i, j)
                    self.same(g, X[i], include(X[j], i))
                    self.eq_if(g, xq[i], xq[j])
                    self.same(g, M[i], include(M[j], i))
                    self.same(g, I[i], include(I[j], i))
                if a[i] // 4 == h[j] // 4 and (a[i] % 4 == 3 or a[i] == h[j]):
                    g = arc(i, j + N)
                    self.same(g, X[i], include(Y[j], i))
                    self.eq_if(g, xq[i], yq[j])
                    self.same(g, M[i], include(S[j], i))
                    self.same(g, I[i], include(include(Y[j], 0), i))
            self.add(*choices[i])
        for i in R:
            # Possible public b successors including the terminal case.
            g = arc(i + N, None)
            self.same(g, Y[i], include(EMPTY, i))
            self.add(-g, -yq[i])
            for j in R:
                if (i in P) == (j in P) and i != j:
                    g = arc(i + N, j + N)
                    self.same(g, Y[i], include(Y[j], i))
                    self.eq_if(g, yq[i], yq[j])
                if (i in P) == (j in T):
                    g = arc(i + N, j)
                    self.same(g, Y[i], include(X[j], i))
                    self.eq_if(g, yq[i], xq[j])
            self.add(*choices[i + N])
        L = [X[i] if i in T else Y[i] for i in R]
        # Use ancestor antisymmetry only on labels with one escaping occurrence.
        unique = V - (T & P)
        for i in sorted(unique):
            for j in sorted(unique):
                if i == j:
                    continue
                self.add(-L[i][j], -L[j][i])
                self.subset(L[i][j], L[j], L[i])
        for i in R:
            for mask, escape in [(X[i], i in T), (Y[i], i in P)]:
                if escape:
                    continue
                if kind == 'C':
                    self.add(-mask[J])
                for j in sorted(unique):
                    self.subset(mask[j], Y[j] if j in T else X[j], mask)
        # Require distinct rows and a witness making every singleton essential.
        self.pairs = pairs = {}
        witnesses = [[] for i in R]
        for i, j in combinations(range(len(rows)), 2):
            if groups[i] // 4 != groups[j] // 4:
                continue
            d = pairs[i, j] = self.parts(rows[i], rows[j])
            D = self.union(d[0][0], d[1][0])
            self.add(*D)
            prefix = [FALSE]
            suffix = FALSE
            for k in R:
                prefix.append(-self.both(-prefix[-1], -D[k]))
            for k in reversed(R):
                witnesses[k].append(self.both(D[k], self.both(-prefix[k], -suffix)))
                suffix = -self.both(-suffix, -D[k])
        for wit in witnesses:
            self.add(*wit)
        # The shared panel test saves one probe. The full case must save two.
        self.K = sum((len(ids) >= 2 for ids in blocks))
        if self.K == N - 1:
            self.panel_constraints()
        elif self.K == N:
            self.panel_full()
        else:
            raise ValueError((h, a, self.K, N))

    def panel_full(self):
        B = [tuple(ids) for ids in self.blocks if len(ids) == 2]
        if len(B) != 12:
            raise ValueError('expected 12 binary blocks')
        self.G = {}
        edges = {(i, j): self.copro(self.pairs[B[i]], self.pairs[B[j]]) for i, j in combinations(range(12), 2)}
        for e, f in combinations(edges, 2):
            if set(e).isdisjoint(f):
                self.add(-edges[e], -edges[f])
        for i, j in combinations(range(1, 12), 2):
            # A shared physical split can be augmented by q only when q is absent.
            both = self.copro([self.pairs[B[i]][0]], [self.pairs[B[j]][0]])
            self.add(*[self.rows[x][0][0] for x in B[i] + B[j]], -both)

    def cycle(self, edges):
        super().cycle(edges)
        i = self.origins[edges[0]]
        n = len(self.R)
        j = i % n
        if i >= n:
            escapes = self.h[j] // 4 == 1 or j == self.dual
        else:
            escapes = self.h[j] // 4 == 2 or (j == self.dual and self.kind == 'C')
        # A cycle of cells with public right exits is impossible.
        if escapes:
            self.add(*(-e for e in edges))
