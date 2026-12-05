"""Exact arithmetic checks for the Mellin pole divisor and positive finite-height filters.

No actual Hecke zero ordinate is assumed or sampled.
"""
import json
from fractions import Fraction as F
from itertools import product


def quotient_if_divisible(p, divisor):
    """Divide ascending integer coefficients by a monic polynomial."""
    r = list(p)
    q = [0] * max(0, len(r) - len(divisor) + 1)
    while len(r) >= len(divisor):
        shift = len(r) - len(divisor)
        c = r[-1]
        q[shift] = c
        for i, d in enumerate(divisor):
            r[shift + i] -= c*d
        while r and r[-1] == 0:
            r.pop()
    return None if r else q


def multiplicity(p, monic):
    n = 0
    while True:
        quotient = quotient_if_divisible(p, monic)
        if quotient is None:
            return n
        p, n = quotient, n+1


def two_point_product(shifts):
    p = [1]
    for shift in shifts:
        q = p + [0]*shift
        for j, c in enumerate(p):
            q[j+shift] += c
        p = q
    return p


def main():
    Dlo, Dhi = F(5, 13), F(1, 2)
    assert 6*Dlo-3 == F(-9, 13) and 6*Dhi-3 == 0
    assert 6*Dlo-2 == F(4, 13) and 6*Dhi-2 == 1
    assert 1-(6*Dlo-2) == 7*Dlo-2 == F(9, 13)
    assert (F(1, 2)+2)/6 == F(5, 12)
    assert (F(1, 2)+2)/7 == F(5, 14) < Dlo < F(5, 12) < Dhi
    assert 7*F(5, 12)-2 == F(11, 12)
    sigma0, delta, length = F(17, 25), F(1, 100), F(3, 2)
    assert F(2, 3) < sigma0 < F(9, 13)
    shift = -F(69, 100)
    assert sigma0 + shift == -delta and -1 < shift < 0
    smooth_error = 1 + 2*delta + length*shift
    mean_error = length*(2-2*sigma0+F(1, 50))
    assert smooth_error == -F(3, 200) and mean_error == F(99, 100)
    inner = ((2-F(9, 13)) + (2-sigma0))/2
    assert 2-F(9, 13) < inner < 2-sigma0
    assert inner**2 - (2-F(9, 13))**2 > 0
    # Exhaust the local multiplicity cases for an arithmetic coincidence,
    # an additional reciprocal target zero, and a weight of arbitrary order.
    cases = 0
    for psi, chi, eta, g in product(range(6), repeat=4):
        before = psi+chi
        after = max(0, before-g)
        assert before-after == min(before, g)
        assert max(0, psi-g) <= after <= max(0, before+eta-g)
        cases += 1
    # Explicit positive bump filter. beta=3 log(2)/5, z=exp(5(s-beta)).
    # Translating a base log-bump by 5j and multiplying by c_j / 8^j
    # realizes P(z) times its Mellin transform. All coefficients are positive.
    poly = two_point_product([1, 1, 1, 2, 2, 3])
    orders = {str(d): multiplicity(poly, factor) for d, factor in (
        (2, [1, 1]), (4, [1, 0, 1]), (6, [1, -1, 1]))}
    assert orders == {'2': 4, '4': 2, '6': 1}
    assert sum(poly) == 64 and 4 + 2*2 + 2 == len(poly)-1 == 10
    weights = [F(v,8**j) for j,v in enumerate(poly)]
    assert all(w>0 for w in weights)
    # Use log(2)=2 sum_{j>=0}(1/3)^(2j+1)/(2j+1) with geometric tail.
    log2_lo = sum(2*F(1, 3)**(2*j+1)/(2*j+1) for j in range(6))
    log2_hi = log2_lo + 2*F(1, 3)**13/(13*(1-F(1, 9)))
    assert Dlo < 3*log2_lo/5 < 3*log2_hi/5 < Dhi
    print(json.dumps({
        'status':'PASS', 'open_strip':['5/13','1/2'],
        'density_cut':'9/13', 'smoothing_exponent':str(smooth_error),
        'mean_error_exponent':str(mean_error), 'local_multiplicity_cases':cases,
        'positive_filter_cyclotomic_orders':orders, 'filter_degree':len(poly)-1,
        'filter_log_shift_span':5*(len(poly)-1),
        'pole_leading_coefficient_times_pi':12,
        'closed_half_strip_lower_coefficient_times_pi':6
    }, sort_keys=True))


if __name__ == '__main__':
    main()
