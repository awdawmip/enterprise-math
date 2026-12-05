"""Check positive quintic quadrature for the J=40 tail using exact rational arithmetic."""

import json
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from math import comb, isqrt, prod
from pathlib import Path


SOURCE = (
    Path("rh_joint_wheel_period_mass_three_box_20261205_e7559a")
    / "sampling"
    / "three_box_positive_cubic_certificate.json"
)
SOURCE_SHA256 = "139c1f75c5b1e742a73c56270d3aaec3d0f46c1f5a7dc536d14fe6d714848ad1"


def moments(width):
    """Return moments of orders 0 through 6 of one centered uniform box."""
    half_width = Fraction(width) / 2
    return [
        Fraction(0) if degree % 2 else half_width**degree / (degree + 1)
        for degree in range(7)
    ]


def convolve(left, right):
    """Use the binomial formula for the moments of a sum of independent variables."""
    return [
        sum(
            comb(degree, j) * left[j] * right[degree - j]
            for j in range(degree + 1)
        )
        for degree in range(7)
    ]


def batch(widths):
    combined = moments(0)
    for width in widths:
        combined = convolve(combined, moments(width))
    return combined


def quintic(box_moments):
    """Match the moments through degree 5 on two adjacent integer radii and zero."""
    variance = box_moments[2]
    if not variance:
        return {0: Fraction(1)}

    beta = box_moments[4] / variance
    if beta < 1:
        return None

    inner = isqrt(beta.numerator // beta.denominator)
    outer = inner + 1
    a, b = inner**2, outer**2
    inner_mass = variance * (b - beta) / (a * (b - a))
    outer_mass = variance * (beta - a) / (b * (b - a))
    weights = {
        0: 1 - inner_mass - outer_mass,
        -inner: inner_mass / 2,
        inner: inner_mass / 2,
        -outer: outer_mass / 2,
        outer: outer_mass / 2,
    }
    assert min(weights.values()) >= 0
    for degree in range(6):
        discrete = sum(weight * node**degree for node, weight in weights.items())
        assert discrete == box_moments[degree]
    return {node: weight for node, weight in weights.items() if weight > 0}


def sixth_moment_cost(box_moments, weights):
    discrete = sum(weight * node**6 for node, weight in weights.items())
    return (box_moments[6] + discrete) / 720


def optimal(widths):
    """Minimize the sum of block error bounds over all consecutive partitions."""
    # best[j] stores the cost and half-open blocks of the best partition of widths[:j].
    best = [None] * (len(widths) + 1)
    best[0] = (Fraction(0), [])
    for start in range(len(widths)):
        if best[start] is None:
            continue
        prefix_cost, prefix_blocks = best[start]
        block_moments = moments(0)
        for stop in range(start + 1, len(widths) + 1):
            block_moments = convolve(block_moments, moments(widths[stop - 1]))
            weights = quintic(block_moments)
            if weights is None:
                continue
            cost = prefix_cost + sixth_moment_cost(block_moments, weights)
            candidate = (cost, prefix_blocks + [(start, stop)])
            if best[stop] is None or candidate < best[stop]:
                best[stop] = candidate
    return best[-1]


def check_admissibility(widths):
    individual = []
    suffix = []
    for offset, width in enumerate(widths):
        label = offset + 4
        if quintic(moments(width)) is not None:
            individual.append(label)
        if quintic(batch(widths[offset:])) is not None:
            suffix.append(label)
    assert individual == list(range(4, 14))
    assert suffix == list(range(4, 26))
    print("Admissible individual boxes:", individual)
    print("Last admissible suffix starts at", max(suffix))
    for label in (13, 14, 25, 26):
        offset = label - 4
        tested = moments(widths[offset]) if label <= 14 else batch(widths[offset:])
        beta = tested[4] / tested[2]
        print("beta", label, f"{float(beta):.9f}")


def check_positive_support(widths, blocks, delta):
    weights = {0: Fraction(1)}
    for start, stop in blocks:
        rule = quintic(batch(widths[start:stop]))
        assert rule is not None
        combined = {}
        for node, weight in weights.items():
            for shift, probability in rule.items():
                dest = node + shift
                combined[dest] = combined.get(dest, 0) + weight * probability
        weights = combined

    assert set(weights) == set(range(-26, 27))
    assert all(weight > 0 for weight in weights.values())
    assert sum(weights.values()) == 1
    assert all(weight == weights[-node] for node, weight in weights.items())

    # widths are measured in lattice steps; phase is in the original log coordinate.
    phase = delta * sum(widths) / 2
    assert phase == Fraction(130123637383, 8796093022208)
    for node in weights:
        assert 0 <= phase + node * delta <= 2 * phase
    print("Convolution positive nodes and index radius:", len(weights), max(weights))


def check_error(widths, delta, cost, absolute_bound):
    sixth_bound = 64 * absolute_bound * prod(4 * j * (j + 1) + 1 for j in range(1, 7))
    grid_error = sixth_bound * delta**6 * cost

    width_error = Fraction(0)
    for label, width in enumerate(widths, start=7):
        x = Fraction(1, 4 * label * (label + 1))
        # Odd/even partial sums give upper/lower bounds for log(1 + x).
        upper = sum((-1)**(k + 1) * x**k / k for k in range(1, 8))
        rational_width = width * delta
        assert rational_width <= upper - x**8 / 8
        width_error += 2 * absolute_bound * 9 * (upper - rational_width)
    assert grid_error + width_error < Fraction(122, 100_000_000)
    print(
        "Certified distribution error < 0.00000122; summands",
        f"{float(grid_error):.12g}", f"{float(width_error):.12g}",
    )


def check_small_examples():
    for denominator in range(1, 11):
        for numerator in range(1, 101):
            width = Fraction(numerator, denominator)
            assert (quintic(moments(width)) is not None) == (3 * width**2 >= 20)

    for first in range(1, 15):
        for second in range(1, 15):
            x, y = Fraction(first, 4), Fraction(second, 4)
            joint = batch([x, y])
            assert joint[4] == 3 * joint[2]**2 - (x**4 + y**4) / 120
            assert (quintic(joint) is not None) == (joint[4] >= joint[2])


def main(certificate):
    raw = certificate.read_bytes()
    digest = sha256(raw).hexdigest()
    assert digest == SOURCE_SHA256, "The certificate differs from the frozen J=40 source."
    print("Source SHA256:", digest)

    data = json.loads(raw)
    case = next(case for case in data["actual_prime_G_cases"] if case["J"] == 40)
    source = next(
        table for table in data["prefix_tables"]
        if table["label"] == "original_G_y512_J40"
    )
    assert case["physical_support"] == source["physical_support"]
    delta = Fraction(case["delta"])
    widths = [Fraction(value) / delta for value in case["rational_tail_widths"]]
    assert len(widths) == 37 and delta == Fraction(1, 2048)
    check_admissibility(widths)

    # R18 supplies widths starting at box 4. Here boxes 1 through 6 stay continuous.
    tail = widths[3:]
    cost, blocks = optimal(tail)
    labels = [(7 + start, 6 + stop) for start, stop in blocks]
    assert labels == [
        (7, 7), (8, 8), (9, 9), (10, 10), (11, 11), (12, 12), (13, 13),
        (14, 15), (16, 17), (18, 21), (22, 40),
    ]
    joint = batch(tail)
    single_rule = quintic(joint)
    assert single_rule is not None
    single_cost = sixth_moment_cost(joint, single_rule)
    print("Min-cost partition (inclusive labels):", labels)
    print("Paid sixth moment sum / 720 in lattice units:", f"{float(cost):.9f}")
    print("Single block on same tail:", f"{float(single_cost):.9f}")
    check_positive_support(tail, blocks, delta)

    assert Fraction(source["local_absolute_value_upper"]) <= 17
    check_error(tail, delta, cost, absolute_bound=17)
    check_small_examples()


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--certificate", type=Path,
        default=Path(__file__).resolve().parents[3] / "portable_direct" / SOURCE,
    )
    main(parser.parse_args().certificate)
