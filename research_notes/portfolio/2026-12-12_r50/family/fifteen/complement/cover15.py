"""Require failure of the first probe together with all marked singletons."""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tight"))
from fourteen import PARTS, FourteenBlocks


class Complement(FourteenBlocks):
    def gap_redundancies(self):
        super().gap_redundancies()
        self.panel_witness()

    def panel_witness(self):
        # The first probe and all marked singletons would save one question
        # whenever two or more names are unmarked.
        more = self.any(self.both(-self.mark[i], -self.mark[j])
                        for i, j in combinations(range(1, self.n), 2))
        self.chosen = chosen = []
        for t in range(2):
            values = [self.mask(), self.mask()]
            block = [self.new() for _ in range(16)]
            take = [self.new() for _ in self.rows]
            self.add(-more, *take)
            for a, b in combinations(take, 2):
                self.add(-a, -b)
            for col, row, bit in zip(self.cols, self.rows, take):
                self.same(bit, col, block)
                for p, q in zip(row, values):
                    self.same(bit, p, q)
            chosen.append((values, block, take))
        (left, g, a), (right, h, b) = chosen
        for i, x in enumerate(a):
            for y in b[:i+1]:
                self.add(-x, -y)
        self.same(more, g, h)
        self.add(-more, -g[0])
        for p, q in zip(left, right):
            for m, x, y in zip(self.mark, p, q):
                self.eq_if(self.both(more, m), x, y)
        for i in self.R:
            for k in range(16):
                self.add(-more, -g[k], -self.A[i][k], -self.paired[i])
        self.add(-more, *self.diff(left[0], right[0]), *self.diff(left[1], right[1]))
