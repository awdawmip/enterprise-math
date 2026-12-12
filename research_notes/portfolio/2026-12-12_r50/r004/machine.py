"""Exact separator compilation for a fixed R004 matrix over Z/(p^K)."""

from dataclasses import dataclass, field
from math import isqrt


def require(ok):
    if not ok:
        raise ArithmeticError("R004 certificate mismatch")


def dot(u, v):
    return sum(x*y for x, y in zip(u, v, strict=True))


class Ring:
    def __init__(self, p, depth):
        require(depth >= 1 and p >= 2 and all(p % i for i in range(2, isqrt(p)+1)))
        self.p, self.K, self.q = p, depth, p**depth

    def val(self, x):
        x %= self.q
        if not x:
            return self.K
        v = 0
        while x % self.p == 0:
            x //= self.p
            v += 1
        return v

    def basis(self, rows, n):
        """Canonical triangular rows, allowing torsion in the pivot column."""
        q = self.q
        rows = [tuple(x % q for x in r) for r in rows if any(x % q for x in r)]
        require(all(len(r) == n for r in rows))
        if not rows:
            return ()
        j = min(i for i in range(n) if any(r[i] for r in rows))
        pivot = min(rows, key=lambda r: self.val(r[j]))
        a = self.p**self.val(pivot[j])
        inv = pow(pivot[j] // a, -1, q)
        pivot = tuple(x*inv % q for x in pivot)
        tail = [tuple((x - (r[j]//a)*y) % q for x, y in zip(r, pivot)) for r in rows]
        tail.append(tuple((q//a)*x % q for x in pivot))
        basis = self.basis(tail, n)
        for r in basis:
            k = next(i for i, x in enumerate(r) if x)
            multiple = pivot[k] // r[k]
            pivot = tuple((x - multiple*y) % q for x, y in zip(pivot, r))
        return (pivot,) + basis

    def kernel(self, rows, n):
        """Smith pivots and right transformations. Returns canonical row vectors."""
        q = self.q
        matrix = [[x % q for x in r] for r in rows]
        require(all(len(r) == n for r in matrix))
        right = [[int(i == j) for j in range(n)] for i in range(n)]
        scales = [1]*n
        for k in range(min(len(matrix), n)):
            v, i, j = min((self.val(matrix[i][j]), i, j)
                          for i in range(k, len(matrix)) for j in range(k, n))
            if v == self.K:
                break
            matrix[k], matrix[i] = matrix[i], matrix[k]
            for r in matrix + right:
                r[k], r[j] = r[j], r[k]
            a = self.p**v
            scales[k] = q//a
            inv = pow(matrix[k][k] // a, -1, q)
            matrix[k] = [x*inv % q for x in matrix[k]]
            for i in range(k + 1, len(matrix)):
                c = matrix[i][k]//a
                matrix[i] = [(x - c*y) % q for x, y in zip(matrix[i], matrix[k])]
            for j in range(k + 1, n):
                c = matrix[k][j]//a
                for r in matrix + right:
                    r[j] = (r[j] - c*r[k]) % q
        return self.basis([tuple(right[i][j]*scales[j] for i in range(n))
                           for j in range(n)], n)

    def length(self, basis):
        return sum(self.K - self.val(next(x for x in r if x)) for r in basis)

    def layers(self, f, b):
        answer = []
        last = 0
        for j in range(1, self.K + 1):
            rows = list(f) + [[(k == i)*self.p**j for k in range(b)] for i in range(b)]
            value = self.K*b - self.length(self.basis(rows, b))
            answer.append(value - last)
            last = value
        return tuple(answer)


def dense(n, relations):
    """Convert columns of homogeneous forms in u,x into row matrices A,B."""
    cols = [tuple(r) for r in relations]
    require(cols and 1 <= n <= len(cols[0]))
    transpose = list(zip(*cols, strict=True))
    return tuple(transpose[n:]), tuple(tuple(-v for v in row) for row in transpose[:n])


@dataclass
class Node:
    left: int
    right: int
    border: tuple
    children: tuple = ()
    modules: list = field(default_factory=list)
    representatives: list = field(default_factory=list)
    table: dict = field(default_factory=dict)
    labels: list = field(default_factory=list)
    reduced: dict = field(default_factory=dict)

    def mask(self):
        return (1 << self.right) - (1 << self.left)

    def count(self):
        return max(self.labels) + 1


class Compiler:
    """Raw upward relations, then a downward pass for the chosen observable."""
    def __init__(self, ring, a, b, split=None):
        self.ring = ring
        self.A, self.B = tuple(a), tuple(b)
        self.b, self.n = len(b), len(b[0])
        require(self.n and all(len(r) == self.n for r in self.A + self.B))
        self.support = [tuple(i for i, t in enumerate(row) if t % ring.q)
                        for row in self.A]
        self.nodes = []
        require(split is None or 0 < split < self.n)
        self.root = self.build(0, self.n, split)

    def build(self, lo, hi, split=None):
        border = tuple(i for i, s in enumerate(self.support)
                       if any(lo <= k < hi for k in s) and any(k < lo or k >= hi for k in s))
        t = Node(lo, hi, border)
        size = self.b + len(border)
        seen = {}

        def install(key, rows, mask):
            if rows not in seen:
                seen[rows] = len(t.modules)
                t.modules.append(rows)
                t.representatives.append(mask)
            t.table[key] = seen[rows]

        if hi == lo + 1:
            p, k = self.ring.p, self.ring.K
            depth = min((self.ring.val(self.A[i][lo]) for i, s in enumerate(self.support)
                         if s == (lo,)), default=k)
            row = [-r[lo] for r in self.B] + [self.A[j][lo] for j in border]
            install(0, self.ring.kernel([], size), 0)
            install(1, self.ring.kernel([[x*p**(k-depth) for x in row]], size), 1 << lo)
        else:
            mid = split if split is not None else (lo + hi)//2
            l, r = self.build(lo, mid), self.build(mid, hi)
            t.children = l, r
            for i, x in enumerate(l.modules):
                for j, y in enumerate(r.modules):
                    rows = self.join(t, x, y)
                    install((i, j), rows, l.representatives[i] | r.representatives[j])
        self.nodes.append(t)
        return t

    def join(self, node, x, y):
        b = self.b
        l, r = node.children
        left = {v: b+i for i, v in enumerate(l.border)}
        right = {v: b+i for i, v in enumerate(r.border)}
        shared = [(i, i) for i in range(b)] + [(left[v], right[v]) for v in left if v in right]
        constraints = [tuple(g[i] for g in x) + tuple(-g[j] for g in y) for i, j in shared]
        kernel = self.ring.kernel(constraints, len(x) + len(y))
        out = []
        for c in kernel:
            def lc(i):
                return sum(c[h]*g[i] for h, g in enumerate(x))

            def rc(j):
                return sum(c[len(x)+h]*g[j] for h, g in enumerate(y))

            out.append([lc(i) for i in range(b)] +
                       [lc(left[v]) if v in left else rc(right[v]) for v in node.border])
        return self.ring.basis(out, b + len(node.border))

    def observe(self, relation, mode):
        if mode == "labeled":
            return relation
        if mode == "layers":
            return self.ring.layers(relation, self.b)
        require(mode == "delta")
        return self.b*self.ring.K - self.ring.length(relation)

    def minimize(self, mode):
        def visit(t, sigs):
            names = {}
            t.labels = [names.setdefault(key, len(names)) for key in sigs]
            t.reduced = {}
            if not t.children:
                t.reduced = {bit: t.labels[v] for bit, v in t.table.items()}
                return
            l, r = t.children
            visit(l, [tuple(t.labels[t.table[i, j]] for j in range(len(r.modules)))
                      for i in range(len(l.modules))])
            visit(r, [tuple(t.labels[t.table[i, j]] for i in range(len(l.modules)))
                      for j in range(len(r.modules))])
            for (i, j), v in t.table.items():
                key = (l.labels[i], r.labels[j])
                require(t.reduced.setdefault(key, t.labels[v]) == t.labels[v])
            require(len(t.reduced) == l.count()*r.count())

        self.outputs = [self.observe(m, mode) for m in self.root.modules]
        visit(self.root, self.outputs)
        self.decoder = dict(zip(self.root.labels, self.outputs))

    def raw_replay(self, t, mask):
        if not t.children:
            return t.table[(mask >> t.left) & 1]
        return t.table[tuple(self.raw_replay(child, mask) for child in t.children)]

    def replay(self, t, mask):
        if not t.children:
            return t.reduced[(mask >> t.left) & 1]
        return t.reduced[tuple(self.replay(child, mask) for child in t.children)]

    def distinguish(self, t, i, j):
        """Return an exterior activation mask separating two raw states, or None."""
        if t.labels[i] == t.labels[j]:
            return None
        if t is self.root:
            return 0
        parent = next(v for v in self.nodes if any(c is t for c in v.children))
        left = parent.children[0] is t
        sibling = parent.children[int(left)]
        for k, mask in enumerate(sibling.representatives):
            a = parent.table[(i, k) if left else (k, i)]
            b = parent.table[(j, k) if left else (k, j)]
            if parent.labels[a] != parent.labels[b]:
                return mask | self.distinguish(parent, a, b)
        raise ArithmeticError("missing exterior witness")

    def statistics(self):
        return {"n": self.n, "width": max(len(t.border) for t in self.nodes),
                "raw_states": sum(len(t.modules) for t in self.nodes),
                "states": sum(t.count() for t in self.nodes),
                "raw_transitions": sum(len(t.table) for t in self.nodes),
                "transitions": sum(len(t.reduced) for t in self.nodes),
                "raw_bits": sum((len(t.modules)-1).bit_length() for t in self.nodes),
                "bits": sum((t.count()-1).bit_length() for t in self.nodes),
                "table_bits": sum(len(t.reduced)*(t.count()-1).bit_length()
                                  for t in self.nodes)}


class Cursor:
    """One compiled output. Keep the partition fixed for this cursor's lifetime."""
    def __init__(self, machine):
        self.machine = machine
        self.bits = [0]*machine.n
        self.leaves = [None]*machine.n
        self.parents = {}
        self.values = {}
        self.lookups = 0
        for v in machine.nodes:
            if v.children:
                for child in v.children:
                    self.parents[id(child)] = v
            else:
                self.leaves[v.left] = v
            self.refresh(v)

    def refresh(self, v):
        key = (tuple(self.values[id(c)] for c in v.children)
               if v.children else self.bits[v.left])
        self.values[id(v)] = v.reduced[key]
        self.lookups += 1

    def output(self):
        return self.machine.decoder[self.values[id(self.machine.root)]]

    def toggle(self, i):
        self.bits[i] ^= 1
        v = self.leaves[i]
        while v is not None:
            self.refresh(v)
            v = self.parents.get(id(v))
