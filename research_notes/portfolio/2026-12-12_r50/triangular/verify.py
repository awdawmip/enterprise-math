"""Exact local algebra used in the triangular-window proofs. No analytic inputs."""

from fractions import Fraction as F
from math import comb, factorial
import json


def check(value):
    if not value:
        raise ArithmeticError("exact identity failed")


def add(v, w):
    return v[0] + w[0], v[1] + w[1]


def sub(v, w):
    return v[0] - w[0], v[1] - w[1]


def scale(k, v):
    return k * v[0], k * v[1]


def det(v, w):
    return v[0] * w[1] - v[1] * w[0]


def q(v):
    # Squared length in the 60-degree basis, in units of d^2.
    x, y = v
    return x * x + x * y + y * y


def normal(v):
    x, y = v
    return 2 * x + y, x + 2 * y


def linear_form(v, w):
    # 2 <v,w>, also the derivative of q at v along w.
    a, b = normal(v)
    return a * w[0] + b * w[1]


DIRECTIONS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
ZERO = (0, 0)


def quadratic_product(u, v):
    # Field Q(sqrt(3)), with rationals stored in the power basis.
    return u[0] * v[0] + 3 * u[1] * v[1], u[0] * v[1] + u[1] * v[0]


def constants():
    sqrt_lower = F(5, 3)
    sqrt_upper = F(1351, 780)
    check(sqrt_lower**2 < 3 < sqrt_upper**2)
    # a^2 = d^2/3. The pi terms cancel in the cap areas.
    a2 = (0, F(2, 9))
    cos_sin_T = (0, F(1, 4))
    cos_sin_half_T = (F(1, 4), 0)
    area = scale(6, quadratic_product(a2, cos_sin_T))
    midpoint = sub(cos_sin_half_T, scale(F(1, 2), cos_sin_T))
    check(area == (1, 0) and midpoint == (F(1, 4), F(-1, 8)))
    check(midpoint[0] + sqrt_upper * midpoint[1] > F(1, 32))
    for t in (F(9, 10), F(7, 5)):
        check(1 + t**2 - sqrt_lower * t < F(81, 100))
    check(1 / sqrt_lower < F(13, 20))
    check(1 / sqrt_lower + F(1, 100) < F(9, 10))
    # Conditional margin arithmetic only. Use the classical pi > 333/106.
    check(F(333, 106) * (2 / sqrt_upper - F(17, 50)) > F(1000, 391))
    margin = min(F(174, 1000), F(57, 1000), F(5, 100)) - F(18, 1000)
    check(margin == F(4, 125))
    check((1 - F(1, 4))**2 > F(1, 2))
    return {"cap_area": str(area[0]), "cap_chord_midpoint": "(2-sqrt(3))/8",
            "conditional_margin": str(margin)}


def explicit_bound():
    pi_lo, pi_hi = F(333, 106), F(22, 7)
    root_lo, root_hi = F(12, 7), F(1351, 780)
    check(root_lo**2 < 3 < root_hi**2)
    h = F(17, 50)
    bh_lo = root_lo * h / 2
    check(pi_lo * bh_lo > F(9, 10) and 1 / bh_lo < F(7, 2))
    check(pi_lo * (2 / root_hi - h) > F(5, 2))
    check(pi_hi * 2 / root_lo <= F(11, 3))
    check(119 * 36 / pi_lo < 1428)
    mass = 179 * (3 + F(1, 10**5)) + 119 * F(3, 10**9) + 1428 * F(6, 1000)
    check(mass < 550)
    check(550 * F(9, 2) / (F(157, 1000) * F(8, 3)) < 6000)

    q_upper = (pi_hi / 18)**2
    for i in (0, 3, 4, 7, 9, 12, 13, 16, 19, 21, 25, 27, 28, 31):
        r = min(abs(i - 1), 36 - abs(i - 1))
        x = r * pi_hi / 36
        if r == 18:
            bound = F(1)
        else:
            check(x < pi_lo / 2 and x**2 < 6)
            bound = sum((-1)**j * x**(2*j + 1) / factorial(2*j + 1) for j in range(5))
        q_upper *= (2 * bound)**2
    check(q_upper < F(1, 3))
    x = F(11, 3)
    exp_upper = sum(x**j / factorial(j) for j in range(16))
    exp_upper += x**16 / factorial(16) / (1 - x / 17)
    check(exp_upper < 40)
    check(sum(F(9**j, factorial(j)) for j in range(21)) > 6001)
    g_lower = F(4, 125) * 3 * F(5, 2) / 40
    check(g_lower == F(3, 500))
    beta = F(9, 10)
    check(pi_hi * 10 / beta < 35)
    check(8 * root_hi < 14)
    # u < sqrt(10) + sqrt(1/(4 sqrt(3))) < 3.2 + 0.4.
    check(F(16, 5)**2 > 10 and F(2, 5)**2 > 1 / (4 * root_lo))
    check(pi_hi / beta < F(19, 10)**2)
    check(F(18, 5) + F(19, 20) < F(23, 5))
    check(F(18, 5)**2 + F(18, 5)*F(19, 10) + 1/beta < 21)
    boundary = 14 * (2 * F(23, 5) + pi_hi * 21) * (
        70 + 128 * 35**2 / (49 * g_lower)) + 35 * F(23, 5)
    check(boundary < 2**30)
    return {"q1_upper_in_millionths": 1 + q_upper * 10**6 // 1,
            "short_pair_and_spectrum_coefficient": str(g_lower / 2),
            "boundary_rational_upper": str(boundary), "boundary_power_upper": 2**30}


def poly_mul(a, b):
    z = [0] * (len(a) + len(b) - 1)
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            z[j + k] += x * y
    return z


def rotation_moments():
    # Sum_j (2 <x,e_j>)^p as a homogeneous polynomial in both axial coordinates.
    # Equivalently these are the moments over the six rotations of x.
    all_coeffs = []
    for p in range(7):
        coeff = [sum(comb(p, i) * normal(e)[0]**(p - i) * normal(e)[1]**i
                     for e in DIRECTIONS) for i in range(p + 1)]
        if p <= 5:
            if p % 2:
                check(not any(coeff))
            else:
                expected = [6 * comb(p, p // 2)]
                for _ in range(p // 2):
                    expected = poly_mul(expected, [1, 1, 1])
                check(coeff == expected)
        all_coeffs.append(coeff)
    sixth = all_coeffs[6]
    check(27 * sixth[0] != sum(sixth))
    # Angular averages used for the determinant-one Gaussian deformation.
    angular = []
    for v in ((1, 0), (1, 1), (5, 3), (17, -9)):
        cosine = [F(linear_form(v, e)**2, 2 * q(v)) - 1 for e in DIRECTIONS]
        check(sum(cosine) == 0 and sum(c**2 for c in cosine) == 3)
        angular.append(v)
    return {"coefficients": all_coeffs, "angular_checks": len(angular)}


def intersect(u, v, rhs_u, rhs_v):
    # Intersection in axial coordinates, by Cramer's rule.
    a, b = normal(u)
    c, d = normal(v)
    disc = a * d - b * c
    check(disc > 0)
    return F(rhs_u * d - rhs_v * b, disc), F(rhs_v * a - rhs_u * c, disc)


def vertices(edges):
    points = []
    for i, u in enumerate(edges):
        v = edges[(i + 1) % 6]
        z = intersect(u, v, q(u), q(v))
        check(all(linear_form(w, z) <= q(w) for w in edges))
        check(sum(linear_form(w, z) == q(w) for w in edges) == 2)
        points.append(z)
    return points


def area(points):
    # The physical covolume of a unit axial parallelogram is exactly one.
    return sum(det(x, points[(i + 1) % 6]) for i, x in enumerate(points)) / 2


def voronoi_linearization():
    base = vertices(DIRECTIONS)
    check(area(base) == 1)
    check(all(q(x) == F(1, 3) for x in base))
    tests = 0
    for j in range(6):
        for direction in DIRECTIONS[:2]:
            steps = [ZERO] * 6
            steps[j] = direction
            tangent = []
            for i, u in enumerate(DIRECTIONS):
                v, z = DIRECTIONS[(i + 1) % 6], base[i]
                du, dv = steps[i], steps[(i + 1) % 6]
                tangent.append(intersect(
                    u, v, linear_form(u, du) - linear_form(du, z),
                    linear_form(v, dv) - linear_form(dv, z)))
            lhs = sum(det(tangent[i], base[(i + 1) % 6])
                      + det(base[i], tangent[(i + 1) % 6]) for i in range(6)) / 2
            rhs = F(sum(linear_form(u, du) for u, du in zip(DIRECTIONS, steps)), 6)
            check(lhs == rhs)
            tests += 1
    return tests


WIDTH, HEIGHT, SCALE = 5, 7, 4096
CENTERS = tuple((i, j) for i in range(WIDTH) for j in range(HEIGHT))


def deformation(x):
    # Affine part [[2,3],[-1,2]], plus a non-affine periodic field.
    i, j = x
    a, b = i % WIDTH, j % HEIGHT
    return (2 * i + 3 * j + (7 * a + 11 * b + a * b) % 9 - 4,
            -i + 2 * j + (3 * a * a + b * b + 4 * b) % 11 - 5)


def tangent(x, v):
    return sub(deformation(add(x, v)), deformation(x))


def moved(x, v):
    return add(v, scale(F(1, SCALE), tangent(x, v)))


def torus_areas():
    total = F(0)
    nearby = 0
    for x in CENTERS:
        poly = vertices([moved(x, v) for v in DIRECTIONS])
        check(max(q(z) for z in poly) < F(13, 20)**2)
        for i in range(-4, 5):
            for j in range(-4, 5):
                w = (i, j)
                if w not in DIRECTIONS and w != ZERO:
                    v = moved(x, w)
                    check(all(linear_form(v, z) < q(v) for z in poly))
                    nearby += 1
        total += area(poly)
    expected = F(len(CENTERS) * ((SCALE + 2)**2 + 3), SCALE**2)
    check(total == expected)
    return {"motif_size": len(CENTERS), "local_exclusions": nearby,
            "voronoi_area": str(total)}


def distances():
    limit = 12
    labels = [(m, k - m) for k in range(1, limit + 1) for m in range(k + 1)]
    moments = {}
    roots = [(x, j) for x in CENTERS for j in range(6)]
    # Direct linear and quadratic coefficients of the displacement square.
    for m, n in labels:
        first = second = 0
        for x, j in roots:
            v = add(scale(m, DIRECTIONS[j]), scale(n, DIRECTIONS[(j + 1) % 6]))
            dv = tangent(x, v)
            first += linear_form(v, dv)
            second += q(dv)
        moments[m, n] = first, second
    w, edge_square = moments[1, 0]
    check(w == 6 * len(CENTERS) * 4)
    axial = quad = 0
    derivative = pressure = 0
    for m, n in labels:
        first, second = moments[m, n]
        radius = q((m, n))
        check(first == radius * w)
        if m == 0:
            check(moments[m, n] == moments[n, m])
            continue
        if radius < 64:
            # Radial test on the full support of (64-s)_+^4.
            dk = -4 * (64 - radius)**3
            derivative += dk * first
            pressure -= 6 * radius * dk
        if n == 0:
            penalty = 0
            for x, j in roots:
                e = DIRECTIONS[j]
                steps = [tangent(add(x, scale(i, e)), e) for i in range(m)]
                penalty += sum(q(sub(steps[i], steps[k]))
                               for i in range(m) for k in range(i))
            check(second == m**2 * edge_square - penalty)
            axial += 1
        else:
            short = (n, m - n) if m >= n else (n - m, m)
            penalty = 0
            for x, j in roots:
                u, v = scale(m, DIRECTIONS[j]), scale(n, DIRECTIONS[(j + 1) % 6])
                defect = sub(tangent(x, add(u, v)), add(tangent(x, u), tangent(x, v)))
                penalty += q(defect)
                quad += 1
            rhs = 2 * (moments[m, 0][1] + moments[n, 0][1]) - penalty
            check(second + moments[short][1] == rhs)
    check(derivative == -pressure * 4 * len(CENTERS))
    check(F(3, 4) * (limit + 1)**2 > 64)
    return {"labels": len(labels), "oriented_lengths": len(labels) * len(roots),
            "quadrilaterals": quad, "axial_lengths": axial,
            "nearest_tangent": w, "pressure": pressure,
            "ordered_energy_tangent": derivative}


if __name__ == "__main__":
    result = {"constants": constants(), "rotations": rotation_moments(),
              "conditional_alpha_one": explicit_bound(),
              "independent_vertex_tangents": voronoi_linearization(),
              "deformed_torus": torus_areas(), "shells": distances()}
    print(json.dumps(result, sort_keys=True, indent=2))
