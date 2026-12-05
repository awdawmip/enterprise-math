"""Reconstruct labelled normalized cycles from addressed split responses using rational arithmetic."""
from fractions import Fraction as F
from itertools import accumulate, combinations, product
from math import isqrt
import json


def beta_resistance(edges):
    """Compute the squared Frobenius norm of the centered resistance matrix."""
    n = len(edges)
    total = sum(edges)
    points = [0, *accumulate(edges[:-1])]
    row_sums = [0] * n
    squares = 0
    for a, b in combinations(range(n), 2):
        distance = points[b] - points[a]
        entry = distance * (total - distance)
        row_sums[a] += entry
        row_sums[b] += entry
        squares += 2 * entry**2
    centered = n*n*squares - 2*n*sum(r*r for r in row_sums) + sum(row_sums)**2
    return F(2*centered, n**4 * total**4)


def beta_forest(edges):
    """Independent characteristic-coefficient oracle from cutting two or three cycle edges."""
    n = len(edges)
    total = sum(edges)
    pair_sum = sum(edges[i]*edges[j]*(j-i)*(n-j+i)
                   for i, j in combinations(range(n), 2))
    triple_sum = sum(edges[i]*edges[j]*edges[k]*(j-i)*(k-j)*(n-k+i)
                     for i, j, k in combinations(range(n), 3))
    e1 = F(pair_sum, n*total)
    e2 = F(triple_sum, n*total)
    return 8 * (e1**2 - 2*e2) / (n*total)**2


def samples(edges, address):
    """Every probe splits one original edge, with all other original edges kept."""
    out = []
    for k in range(1, 6):
        a = edges[address]
        fine = ([6*x for x in edges[:address]] + [k*a, (6-k)*a]
                + [6*x for x in edges[address+1:]])
        value = beta_forest(fine)
        assert value == beta_resistance(fine)
        out.append(value)
    return out


def top_pair(values):
    left2, left, mid, right, right2 = values
    h = F(1, 6)
    cubic = (right2 - 2*right + 2*left - left2) / (12*h**3)
    quartic = (right2 - 4*right + 6*mid - 4*left + left2) / (24*h**4)
    return cubic, quartic


def positive_fourth_root(q):
    a, b = isqrt(isqrt(q.numerator)), isqrt(isqrt(q.denominator))
    root = F(a, b)
    assert root > 0 and root**4 == q
    return root


def endpoint_observations(count, edge, coeffs):
    n, i = count+1, edge+1
    cubic, quartic = coeffs
    length = positive_fourth_root(quartic * n**4 / (8*count**2))
    center = n**4*cubic / (32*count**2 * length**3) + F(2*i-count, 2*count)
    left = center - length/2
    right = center + length/2 - int(edge == count-1)
    return {edge: left, (edge+1) % count: right}


def normalized(edges):
    total = sum(edges)
    return tuple(F(x, total) for x in edges)


def finish(count, known):
    points = dict(known)
    missing = sorted(set(range(count)) - points.keys())
    if len(missing) == 1:
        points[missing[0]] = -sum(points.values())
    if len(points) != count:
        return None
    assert sum(points.values()) == 0
    return tuple(points[(j+1) % count] - points[j] + int(j == count-1)
                 for j in range(count))


def check_cycle(edges):
    count = len(edges)
    lengths = normalized(edges)
    position = (0, *accumulate(lengths[:-1]))
    mean = sum(position) / count
    observed = []
    for j in range(count):
        coeffs = top_pair(samples(edges, j))
        endpoints = endpoint_observations(count, j, coeffs)
        assert all(value == position[a]-mean for a, value in endpoints.items())
        observed.append(endpoints)
    subsets = 0
    for size in range(count+1):
        for active in combinations(range(count), size):
            pts = {}
            for edge in active:
                pts.update(observed[edge])
            result = finish(count, pts)
            assert (result == lengths) if len(pts) >= count-1 else result is None
            subsets += 1
    active = range(0, 2*(count//2), 2)
    assert finish(count, {i: v for j in active for i, v in observed[j].items()}) == lengths
    return count, subsets


def main():
    cycles = addresses = subsets = 0
    for count in range(3, 7):
        for edges in product(range(1, 4), repeat=count):
            n, tested = check_cycle(edges)
            cycles += 1
            addresses += n
            subsets += tested
    for count in range(7, 11):
        edges = tuple(1+(19*j*j+11*j+3*count) % 17 for j in range(count))
        n, tested = check_cycle(edges)
        cycles += 1
        addresses += n
        subsets += tested
    # A positive-dimensional top-pair fibre can still differ in lower coefficients.
    # Two uncovered vertices move in opposite directions, with the original barycentre fixed.
    a, b = (5,10,10,10,5), (5,11,8,11,5)
    va, vb = samples(a, 0), samples(b, 0)
    assert va != vb and top_pair(va) == top_pair(vb)
    triangle = (2, 3, 7)
    coeffs = top_pair(samples(triangle, 2))
    assert finish(3, endpoint_observations(3, 2, coeffs)) == normalized(triangle)
    print(json.dumps({
        'cycles': cycles, 'addresses': addresses, 'interior_probes': 5*addresses,
        'address_subsets': subsets, 'triangle_last_edge_centered_cubic_quartic': list(map(str, coeffs)),
        'two_hidden_displacements_same_top_pair': list(map(str, top_pair(va))),
        'distinct_midpoint_answers': list(map(str, [va[2], vb[2]])),
    }, indent=2))


if __name__ == '__main__':
    main()
