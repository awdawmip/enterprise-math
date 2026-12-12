"""Probe savings needed when all 12 first-response blocks are unresolved."""
from itertools import combinations
from cnf import Formula


class FullFormula(Formula):
    def panel_constraints(self):
        rows, blocks, pairs = self.rows, self.blocks, self.pairs
        binary = [tuple(ids) for ids in blocks if len(ids) == 2]
        [triple] = [ids for ids in blocks if len(ids) == 3]
        if len(binary) != 11 or self.groups[binary[0][0]] != 0:
            raise ValueError("unexpected block structure")

        G = self.mask()
        self.add(-G[0])
        triple_pairs = list(combinations(triple, 2))
        for i, j in triple_pairs:
            self.add(self.sep(rows[i], rows[j], G))
        solves = [self.sep(rows[i], rows[j], G) for i, j in binary]
        edges = {
            (i, j): self.copro(pairs[binary[i]], pairs[binary[j]])
            for i, j in combinations(range(11), 2)
        }
        for u, v in combinations(edges, 2):
            if set(u).isdisjoint(v):
                self.add(-edges[u], -edges[v])
        for x, y in combinations(solves, 2):
            self.add(-x, -y)

        matrix = [
            [self.copro(pairs[b], pairs[p]) for p in triple_pairs] for b in binary
        ]
        split = [self.any(row) for row in matrix]
        for edge, active in edges.items():
            other = [i for i in range(11) if i not in edge]
            for i in other:
                self.add(-active, -solves[i])
            fixed = self.any(-self.any(matrix[i][p] for i in other) for p in range(3))
            for i, j in combinations(other, 2):
                self.add(-active, fixed, -split[i], -split[j])

        # A simultaneous physical separation survives adjoining q here.
        for i, j in combinations(range(1, 11), 2):
            if all(self.groups[binary[t][0]] in (1, 4, 5, 8, 9, 10, 11) for t in (i, j)):
                self.add(-self.copro([pairs[binary[i]][0]], [pairs[binary[j]][0]]))
