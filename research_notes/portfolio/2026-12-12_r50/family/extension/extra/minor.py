"""Other N responses may be occupied, each by at most one action."""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nodoublezero import NoDoubleZero, BLOCKS, PARTS


class Minor(NoDoubleZero):
    def __init__(self, part):
        if part not in PARTS:
            raise ValueError("unknown part")
        super().__init__(part)

    def allowed(self, i):
        if not i:
            return (3, 12, 15), (0,)
        h, a = super().allowed(i)
        extra = (3,) if i >= self.n - self.max_unpaired else ()
        return (2, 3) + tuple(h), extra + tuple(a)

    def classes(self):
        super().classes()
        self.add(*(c[g] for c in self.H + self.A for g in (2, 3)))
        for i in range(1, self.n):
            # A singleton A_i is unpaired, hence i belongs to F.
            self.add(-self.A[i][3], -self.paired[i], self.F[i])
            self.add(-self.A[i][3], -self.paired[i])
        for i in range(2, self.n):
            self.add(self.paired[i-1], -self.A[i][3], self.A[i-1][3])

    def triple_after_pair(self, big):
        # 27 active rows minus a singleton leave exactly thirteen binary blocks.
        for g in BLOCKS:
            self.add(-big[g])
        for i in self.R:
            works = [self.any(d[i] for d, a in self.dy[h]) for h in BLOCKS]
            for u, v, w in combinations(works, 3):
                self.add(-u, -v, -w)
