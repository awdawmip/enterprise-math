"""Symbolic action supports and admissible probe constraints."""
from itertools import combinations
TRUE, FALSE = (1, -1)

def include(s, i):
    return s[:i] + (TRUE,) + s[i + 1:]

def neg(s):
    return tuple((-x for x in s))

# Signed integer literals. Gate definitions enforce both implications.
class Circuit:

    def __init__(self):
        self.top = 1
        self.clauses = [(1,)]
        self.gates = {}

    def new(self):
        self.top += 1
        return self.top

    def mask(self):
        return tuple((self.new() for _ in self.R))

    def add(self, *lits):
        if TRUE in lits:
            return
        self.clauses.append(tuple(dict.fromkeys((t for t in lits if t != FALSE))))

    def both(self, x, y):
        if x == FALSE or y == FALSE or x == -y:
            return FALSE
        if x == TRUE:
            return y
        if y == TRUE or x == y:
            return x
        k = (min(x, y), max(x, y))
        d = self.gates.get(k)
        if d is None:
            d = self.gates[k] = self.new()
            self.clauses.extend([(-d, x), (-d, y), (d, -x, -y)])
        return d

    def any(self, xs):
        xs = tuple(dict.fromkeys((t for t in xs if t != FALSE)))
        if TRUE in xs:
            return TRUE
        if not xs:
            return FALSE
        if len(xs) == 1:
            return xs[0]
        if len(xs) == 2:
            return -self.both(-xs[0], -xs[1])
        d = self.new()
        self.clauses.append((-d,) + xs)
        self.clauses.extend(((d, -x) for x in xs))
        return d

    def xor(self, x, y):
        if x == y:
            return FALSE
        if x == -y:
            return TRUE
        if x == FALSE:
            return y
        if x == TRUE:
            return -y
        if y == FALSE:
            return x
        if y == TRUE:
            return -x
        k = (0, min(x, y), max(x, y))
        d = self.gates.get(k)
        if d is None:
            d = self.gates[k] = self.new()
            self.clauses.extend([(x, y, -d), (-x, -y, -d), (x, -y, d), (-x, y, d)])
        return d

    def eq_if(self, g, x, y):
        if x == y:
            return
        self.add(-g, -x, y)
        self.add(-g, x, -y)

    def same(self, g, X, Y):
        for x, y in zip(X, Y):
            self.eq_if(g, x, y)

    def subset(self, g, X, Y):
        for x, y in zip(X, Y):
            if x != y:
                self.add(-g, -x, y)

    def union(self, X, Y):
        return tuple((-self.both(-x, -y) for x, y in zip(X, Y)))

    def diff(self, X, Y):
        return tuple((self.xor(x, y) for x, y in zip(X, Y)))

    def hit(self, X, Y):
        return self.any((self.both(x, y) for x, y in zip(X, Y)))

    def parts(self, x, y):
        return tuple(((self.diff(U, V), self.union(U, V)) for U, V in zip(x, y)))

    def sep(self, x, y, G):
        return self.any((self.xor(self.hit(U, G), self.hit(V, G)) for U, V in zip(x, y)))

    def copro(self, u, v):
        lits = []
        for p, a in u:
            for q, b in v:
                lits.append(self.hit(p, q))
                lits.append(self.both(self.hit(p, neg(b)), self.hit(q, neg(a))))
        return self.any(lits)


class Formula(Circuit):

    def __init__(self, h, a):
        super().__init__()
        self.R = R = range(len(h))
        N = len(h)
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
        # Physical supports for right moves are X, plus Y exactly at the pivot.
        self.S = S = [self.union(X[i], tuple((self.both(xq[i], z) for z in Y[i]))) for i in R]
        self.rows = rows = [(S[i], include(Y[i], 0)) for i in R] + list(zip(M, I)) + [(EMPTY, Q)]
        self.groups = groups = h + a + [0]
        self.blocks = blocks = [[i for i, g in enumerate(groups) if g == k] for k in range(12)]
        self.add(-F[0])
        self.same(TRUE, X[0], Q)
        self.add(xq[0])
        self.same(TRUE, M[0], Q)
        self.same(TRUE, I[0], Q)
        for i, (m, n) in enumerate(rows):
            self.add(self.hit(m, F) * (1 if groups[i] & 2 else -1))
            self.add(self.hit(n, F) * (1 if groups[i] & 1 else -1))
        T = set((i for i in R if h[i] >= 8))
        P = set((i for i in R if h[i] // 4 == 1))
        V = P | T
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
                self.add(-xq[i])
                self.add(-yq[i])
                self.subset(TRUE, Y[i], VM)
        # Public cell numbers are i at position 1 and N+i at position 2.
        self.choices = choices = [[] for i in range(2 * N)]
        self.transitions = {}
        self.origins = {}

        def arc(src, dst):
            g = self.new()
            choices[src].append(g)
            self.transitions[g] = dst
            self.origins[g] = src
            return g
        # An a rule: terminal, stay, or advance.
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
            # A b rule: terminal (including right exit), stay, or left.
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
        # Ancestor containment and suffixes reached on non-escaping paths.
        L = [X[i] if i in T else Y[i] for i in R]
        for i in sorted(V):
            for j in sorted(V):
                if i == j:
                    continue
                self.add(-L[i][j], -L[j][i])
                self.subset(L[i][j], L[j], L[i])
        for i in R:
            for mask, escape in [(X[i], i in T), (Y[i], i in P)]:
                if escape:
                    continue
                for j in sorted(V):
                    self.subset(mask[j], Y[j] if j in T else X[j], mask)
        # All within-group pairs must differ. Every singleton must be essential.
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
        self.panel_constraints()

    def panel_constraints(self):
        rows, blocks, pairs = (self.rows, self.blocks, self.pairs)
        # Binary incompatibilities, per-block probes and the ternary test.
        binary = [tuple(ids) for ids in blocks if len(ids) == 2]
        for x, y in combinations(binary, 2):
            self.add(-self.copro(pairs[x], pairs[y]))
        self.G = {}
        for k, ids in enumerate(blocks):
            if len(ids) <= 2:
                continue
            G = self.G[k] = self.mask()
            self.add(-G[0])
            for i, j in combinations(ids, 2):
                self.add(self.sep(rows[i], rows[j], G))
            for i, j in binary:
                self.add(-self.sep(rows[i], rows[j], G))
            if len(ids) == 3:
                matrix = [[self.copro(pairs[u], pairs[z]) for z in combinations(ids, 2)] for u in binary]
                fixed = self.any((-self.any(col) for col in zip(*matrix)))
                for x, y in combinations([self.any(row) for row in matrix], 2):
                    self.add(fixed, -x, -y)

    def merge(self, u, v):
        if not 0 <= u < v < len(self.R):
            raise ValueError('bad merge')
        G = include(include((FALSE,) * len(self.R), u), v)
        need = []
        for (i, j), d in self.pairs.items():
            D = self.union(d[0][0], d[1][0])
            elsewhere = self.any((x for k, x in enumerate(D) if k not in (u, v)))
            need.append(self.both(-elsewhere, -self.sep(self.rows[i], self.rows[j], G)))
        self.add(*need)

    def cycle(self, edges):
        # A nonempty closed public orbit cannot reach a pivot or any other label.
        nodes = [self.origins[g] for g in edges]
        if not nodes or len(set(nodes)) != len(nodes):
            raise ValueError('non-simple cycle')
        if [self.transitions[g] for g in edges] != nodes[1:] + nodes[:1]:
            raise ValueError('bad cycle')
        n = len(self.R)
        x = nodes[0]
        labels = {v % n for v in nodes}
        support = (self.X + self.Y)[x]
        forbidden = [p for k, p in enumerate(support) if k not in labels]
        forbidden.append((self.xq + self.yq)[x])
        if all((v < n for v in nodes)):
            forbidden.extend((p for k, p in enumerate(self.M[x]) if k not in labels))
            forbidden.extend((p for k, p in enumerate(self.I[x]) if k and k not in labels))
        guard = tuple((-g for g in edges))
        self.clauses.extend((guard + (-b,) for b in forbidden))
