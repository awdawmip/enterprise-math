"""Exact replay of the fixed-base scalar invariant for the R17 Gram pair."""

from fractions import Fraction


def source_value(n, x, stock_weight):
    if x < n <= 2 * x:
        omega = 2 - Fraction(2 * x, n)
    elif 2 * x < n < 4 * x:
        omega = Fraction(4 * x, n) - 1
    else:
        omega = 0
    return stock_weight * Fraction(omega, x)


def replay():
    left = [source_value(18, x, -1) for x in range(16, 33)]
    right = [source_value(20, x, Fraction(1, 2)) for x in range(16, 33)]
    cross = sum(a * b for a, b in zip(left, right))
    diagonal = sum(b * b for b in right)
    assert sum(a * a for a in left) == Fraction(353, 1498176)
    assert cross == -Fraction(77, 332928)
    assert diagonal == Fraction(14705161, 54084153600)

    target_coefficient = Fraction(1, 4)
    curvature_ratio = diagonal / (-2 * cross)
    rate = 2 * curvature_ratio * target_coefficient
    boundary = 1 / curvature_ratio - target_coefficient
    assert rate == Fraction(14705161, 50034600) < Fraction(147, 500)
    assert boundary == Fraction(85364039, 58820644)

    def energy(coefficient):
        return sum((a + coefficient * b) ** 2 for a, b in zip(left, right))

    def update(coefficient):
        return target_coefficient + curvature_ratio * (coefficient**2 - target_coefficient**2)

    assert update(-boundary) == update(boundary) == boundary
    assert update(boundary + 1) > boundary + 1
    assert update(target_coefficient) == target_coefficient
    assert update(0) == Fraction(85364039, 400276800)

    target = energy(target_coefficient)
    for step in range(5):
        initial = Fraction(step, 16)
        coefficient, movement = initial, Fraction(0)
        for _ in range(4):
            residual = target - energy(coefficient)
            updated = coefficient + residual / (2 * cross)
            assert coefficient <= updated <= target_coefficient
            assert updated == update(coefficient)
            assert target_coefficient - updated <= rate * (target_coefficient - coefficient)
            assert abs(target - energy(updated)) <= rate * abs(residual)
            movement += abs(updated - coefficient)
            coefficient = updated
            assert movement == coefficient - initial

    print(f"PASS G_18_20={cross}, G_20_20={diagonal}")
    print(f"PASS invariant=[0, 1/4], rate={rate}, basin_boundary={boundary}")
    print("PASS exact updates and residual bounds in 20 steps from five initial points")


if __name__ == "__main__":
    replay()
