"""Exact integer-fibre verification. Run with Python 3.10+."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, floor


def y(M, num, weight):
    return Q(8*M*num, weight) - M


def data(M):
    groups = [((8*M,), M), ((8*M,), M+4)]
    for j in (1, 3, 2, 2):
        groups.append(((M+j, 8*M*M-M-j), M*(M+j)))
    return groups


def span(row):
    return min(row), max(row)


def cost(a, b):
    return max(a[1] - b[0], b[1] - a[0])


def rows(M, group):
    weights, total = group
    if len(weights) == 1:
        return [span([y(M, total, weights[0])])]
    m, n = weights
    left = ceil(Q(m*(M-12), 8*M))
    right = floor(Q(m*(M+16), 8*M))
    result = []
    for k in range(left, right+1):
        row = span([y(M, k, m), y(M, total-k, n)])
        if -12 <= row[0] and row[1] <= 16:
            result.append(row)
    return result


def solve(M):
    groups = data(M)
    edges = [(i,j) for i,j in combinations(range(6),2) if i//2 != j//2]
    candidates = [rows(M, group) for group in groups]
    # Real all-low rows attain at most 12, for global as well as every edge.
    # At any optimum each coordinate is within 12 of each adjacent group mean,
    # and all means are in [0,4]. Thus the complete search window is [-12,16].
    low = [span([y(M, S, ws[0])]) if len(ws)==1 else
           span([y(M,M//8,ws[0]), y(M,S-M//8,ws[1])]) for ws,S in groups]
    assert all(cost(low[i],low[j]) <= 12 for i,j in edges)
    R = max(min(cost(a,b) for a,b in product(candidates[i],candidates[j]))
            for i,j in edges)
    E = min(max(cost(choice[i], choice[j]) for i,j in edges)
            for choice in product(*candidates))
    epsilon = Q(7,3) - E/R
    assert 0 < epsilon <= Q(100, 3*M+30)
    assert R <= 3+Q(30,M) and E >= 7-Q(30,M)
    d = 3*epsilon
    if d <= Q(1,100):
        assert max(max(ws) for ws,S in groups) >= 1/(3*d*d)
        # One-sided extrema for a two-coordinate group occur at the two
        # integers straddling the equal-value point: the other integers
        # increase max and decrease min monotonically. Work from raw data.
        factor = 3/R
        lam = 8*M*factor
        cores=[]
        for ws,S in groups:
            eqnum=Q(S*ws[0],sum(ws))
            options=[]
            for k in {floor(eqnum),ceil(eqnum)}:
                a = [y(M,k,ws[0])]
                if len(ws)>1:
                    a.append(y(M,S-k,ws[1]))
                options.append(span(a))
            cores.append((factor*max(r[0] for r in options),
                          factor*min(r[1] for r in options)))
        selected=[0,2,4,3,1]
        lower_grid=[]
        for i,blocked in [(1,3),(2,4),(3,2)]:
            left,right=cores[selected[i]]
            center=(left+right)/2
            ws,S=groups[blocked]
            # All scaled grids start at -M*factor.
            origin = -M*factor
            period=lam/ws[0]
            low_y=origin+floor((center-origin)/period)*period
            high_y=low_y+period
            assert low_y < center-4+2*d and high_y > center+4-2*d
            assert i-4-6*d <= low_y <= i-4+8*d
            assert i+4-8*d <= high_y <= i+4+6*d
            lower_grid.append(low_y)
            assert cores[blocked][1]-cores[blocked][0] <= 6*d
            assert lam/ws[1] <= cores[blocked][1]-cores[blocked][0]
        assert 1-14*d <= lower_grid[1]-lower_grid[0] <= 1+14*d
    print(f"M={M:<6d}  8MR={R}  8ME={E}  E/R={E/R}  "
          f"epsilon={float(epsilon):.9f}  configurations={len(list(product(*candidates)))}"
          + ("  three grid gaps verified" if d <= Q(1,100) else ""))


if __name__ == "__main__":
    # Manually computed from original M=8, j=2: capacities (10,502), S=80.
    assert [y(8,1,10),y(8,79,502)] == [Q(-8,5),Q(520,251)]
    assert [y(8,2,10),y(8,78,502)] == [Q(24,5),Q(488,251)]
    print("M=8, j=2: raw integer rows (1,79),(2,78) matched exactly.")
    for M in (8,32,128,512,2048,8192,65536):
        solve(M)
