"""Actual class division via branch conditions and the extreme twist."""
from collections import defaultdict
from curve import Curve, Fn


class Divider(Curve):
    def strip(self, a, H):
        count = 0
        while True:
            b, rem = self.quot(a, H)
            if rem:
                return count, a
            count += 1
            a = b

    def groups(self, a, b):
        remaining = self.F
        for u, sign in ((a, 1), (b, -1)):
            current = self.gcd(remaining, u)
            remaining = self.exact(remaining, current)
            order = sign
            while current != self.one:
                u = self.exact(u, current)
                nxt = self.gcd(u, current)
                H = self.exact(current, nxt)
                if H != self.one:
                    yield H, order
                current = nxt
                order += sign
        if remaining != self.one:
            yield remaining, 0

    def scaled_residue(self, a, b, n, H):
        if n < 0:
            b = self.product(b, self.power(self.F, -n))
        elif n > 0:
            a = self.product(a, self.power(self.F, n))
        return self.residue(a, b, H)

    def local_norm(self, D, x):
        top, bottom = self.push(D)
        factor = (self.neg(x), 1)
        w = self.strip(top, factor)[0]-self.strip(bottom, factor)[0]
        r = self.scaled_residue(top, bottom, -w, factor)
        assert len(r) == 1
        c = self.inv(r[0])
        top = self.scale(top, c)
        branch = []
        for H, w in self.groups(top, bottom):
            unit = self.scaled_residue(top, bottom, -w, H)
            root = self.root(unit, H)
            branch.append((H, w, root))
        assert sum(len(H)-1 for H, _, _ in branch) == self.N
        return top, bottom, c, branch

    def branch_image(self, row, den, b, H, w, root):
        # Matrix of F*c_b*V^b over (k[X]/H)[Y]/Y^3, acting on 1,Y,Y^2.
        out = {}
        for a, P in enumerate(row):
            if not P:
                continue
            f, r = divmod(a+b*w, 3)
            v = self.scaled_residue(P, den, 1+f, H)
            v = self.product(v, self.power(root, b, H), H)
            for l in range(3-r):
                c = pow(self.zeta, (b*l+w*b*(b-1)//2) % 3, self.p)
                out[(l, r+l)] = self.scale(v, c)
        return out

    def blocks(self, D, branch, scalar):
        Db = self.zero
        blocks = []
        for b in range(3):
            rows, den, basis = self.reduced_basis(Db, ramified=True)
            for row, (weight, lead, _) in zip(rows, basis):
                local = [self.branch_image(row, den, b, H, w, r) for H, w, r in branch]
                ev = {}
                for j, x in enumerate(lead):
                    factor = scalar if 0 in [(j+l) % 3 for l in range(b)] else 1
                    ev[3*j+(j+b) % 3] = self.mul(x, factor)
                blocks.append((b, row, den, weight, local, ev))
            Db = self.sum_D(Db, self.rho(D, b))
        return blocks

    def section(self, blocks, branch, s):
        columns = []
        for i, (_, _, _, weight, _, _) in enumerate(blocks):
            for t in range(s-weight+1):
                columns.append((i, t))
        n = len(columns)
        equations = defaultdict(lambda: [0]*n)
        evaluations = [[0]*n for _ in range(9)]
        for col, (i, t) in enumerate(columns):
            b, row, den, weight, local, ev = blocks[i]
            for j, (H, _, _) in enumerate(branch):
                u = self.power(self.X, t, H)
                for (l, r), v in local[j].items():
                    for h, x in enumerate(self.product(v, u, H)):
                        equations[j, l, r, h][col] = x
            if weight+t == s:
                for idx, x in ev.items():
                    evaluations[idx][col] = x
        basis = self.kernel(equations.values(), n)
        return columns, equations, evaluations, basis

    def rank_one(self, D, branch, c):
        blocks = self.blocks(D, branch, c)
        lo, hi = -self.N-1, 0
        dimensions = {}
        while hi-lo > 1:
            s = (lo+hi)//2
            dimensions[s] = len(self.section(blocks, branch, s)[-1])
            if dimensions[s]:
                hi = s
            else:
                lo = s
        columns, equations, ev, basis = self.section(blocks, branch, hi)
        dimensions[hi] = len(basis)
        assert basis and (lo == -self.N-1 or dimensions[lo] == 0)
        mats = [self.apply(ev, v) for v in basis]
        assert not self.kernel(zip(*mats), len(mats))
        M = self.apply(zip(*mats), list(range(1, len(mats)+1)))
        i, j = divmod(next(i for i, x in enumerate(M) if x), 3)
        T = [self.mul(M[3*k+j], M[3*i+l]) for k in range(3) for l in range(3)]
        aug = [list(row)+[t] for row, t in zip(zip(*mats), T)]
        ker = self.kernel(aug, len(basis)+1)
        assert len(ker) == 1 and ker[0][-1]
        coeff = [self.mul(x, self.neg(self.inv(ker[0][-1]))) for x in ker[0][:-1]]
        v = self.apply(zip(*basis), coeff)
        assert self.apply(ev, v) == T and not any(self.apply(equations.values(), v))
        C = [[(), (), ()] for _ in range(3)]
        for (idx, shift), scalar in zip(columns, v):
            b, row = blocks[idx][:2]
            for a, Z in enumerate(row):
                C[b][a] = self.plus(C[b][a], Z, scalar, shift)
        C = [self.normalize_function(row, blocks[3*b][2]) for b, row in enumerate(C)]
        info = dict(twist=hi, dimensions=sorted(dimensions.items()), columns=len(columns),
                    equations=len(equations), weights=[entry[3] for entry in blocks],
                    initial_rank=3-len(self.kernel([M[i:i+3] for i in range(0, 9, 3)], 3)),
                    final_rank=3-len(self.kernel([T[i:i+3] for i in range(0, 9, 3)], 3)))
        assert info["final_rank"] == 1
        return self.fn_ratio(Fn(self.shift_row(C[0].row, 1), C[0].den), C[1]), info

    def divide(self, D, x):
        assert self.degree_D(D) == 0 and self.abs_D(D) <= 2*self.g
        top, bottom, c, groups = self.local_norm(D, x)
        h, info = self.rank_one(D, groups, c)
        assert self.product(self.norm_row(h.row), bottom) == self.product(self.power(h.den, 3), top)
        divh = self.principal(h)
        B = self.sum_D(D, self.opposite(divh))
        first = B
        second = self.sum_D(first, self.rho(B, -1))
        assert self.sum_D(second, self.rho(B, -2)) == self.zero
        V = self.max_D(self.zero, self.max_D(first, second))
        assert self.lam(V) == B
        a = self.degree_D(V)
        U = self.add_branch(V, x, -a)
        assert self.lam(U) == B
        result, u = self.reduce_D(U)
        # lambda result = D - div(h) + lambda div(u)
        assert self.lam(result) == self.sum_D(B, self.lam(self.principal(u)))
        pos, neg = self.push(result)
        assert neg == self.one
        away = pos
        while (g := self.gcd(away, self.F)) != self.one:
            away = self.exact(away, g)
        info.update(G=self.encode((top, bottom)),
                    branch=[dict(H=self.encode(H), w=w, root=self.encode(r)) for H, w, r in groups],
                    norm_solution=self.encode(h), divisor_h_abs=self.abs_D(divh), max_degree=a,
                    unramified_degree=len(away)-1, reducing_function=self.encode(u),
                    result=self.div_obj(result))
        return result, info

    def div_obj(self, D):
        return dict(rows=self.encode(D.mat), denominator=self.encode(D.den), infinity=list(D.inf))
