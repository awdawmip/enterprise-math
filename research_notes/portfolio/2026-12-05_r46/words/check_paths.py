"""Exact regression of the coordinate majorant via the complementary jump set."""
from fractions import Fraction
from itertools import combinations
from math import factorial, prod


def coefficients(shifts):
    row = [1]
    for shift in shifts:
        after = [0]*(len(row)+1)
        for j, coefficient in enumerate(row):
            after[j] += (j+shift)*coefficient
            after[j+1] += coefficient
        row = after
    return row


def check_dimension(d):
    count = 0
    for m in range(3,d):
        intermediate = set(range(1,m))
        for h in range(1,m+1):
            for cuts in combinations(range(1,m),h-1):
                unused = intermediate.difference(cuts)
                polynomial_at_d = prod(d+shift for shift in unused)
                for j, coefficient in enumerate(coefficients(unused)[:min(m-2,d-m)]):
                    fall = factorial(d)//factorial(d-j)
                    upper = 2**(m-h+j)*d**(m-h-j)
                    assert 0<=coefficient<=Fraction(polynomial_at_d,fall)<=upper
                    count += 1
    return count


def integral(power):
    # xs-s²/2 equals x²/2 to the left of 1/2, and -1/2+2x-3x²/2 to the right.
    segments = [(0,Fraction(1,2),[0,0,Fraction(1,2)]),
                (Fraction(1,2),1,[Fraction(-1,2),2,Fraction(-3,2)])]
    return sum(Fraction(v,i+power+1)*(r**(i+power+1)-l**(i+power+1))
               for l,r,poly in segments for i,v in enumerate(poly))


if __name__ == '__main__':
    assert integral(0)==Fraction(1,12) and integral(1)==Fraction(5,96)
    total=sum(check_dimension(d) for d in range(3,16))
    assert total==61111
    print(total, 'path coefficients; integrals', integral(0), integral(1))
