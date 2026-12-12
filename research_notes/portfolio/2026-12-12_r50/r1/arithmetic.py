"""Integral algebra, formal evaluations and elementary prime mass bounds."""
from fractions import Fraction as F
from math import comb, isqrt


class Poly(dict):
    """Small bivariate integer polynomial, keys (degree_q, degree_d)."""

    @staticmethod
    def coerce(x):
        return x if isinstance(x, Poly) else Poly({(0, 0): x})

    def __add__(self, other):
        result = Poly(self)
        for k, v in self.coerce(other).items():
            result[k] = result.get(k, 0)+v
        return Poly({k: v for k, v in result.items() if v})

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        result = Poly()
        for (i, j), a in self.items():
            for (k, h), b in self.coerce(other).items():
                key = i+k, j+h
                result[key] = result.get(key, 0)+a*b
        return Poly({k: v for k, v in result.items() if v})

    __rmul__ = __mul__

    def __pow__(self, n):
        z = self.coerce(1)
        for _ in range(n):
            z = z*self
        return z


def obstruction(q, d):
    S, J = 3*q+2*d+2, d+2
    H, L, D = S-J+1, S-1, S+J
    V = 2*J**2-S
    Q = D*(2*(J-1)**2-S)
    A = D*(2*d**2+4*d+3-3*q)
    Z = q*H*A+2*L*(Q+H*V)
    return 3*q*(4*q+3*d+1)**2*L*A*Q-16*Z**2


def polynomial():
    q, d = Poly({(1, 0): 1}), Poly({(0, 1): 1})
    S, J = 3*q+2*d+2, d+2
    assert ((2*J**2-S+1)*(S-J)+(2*(J-1)**2-S+1)*(S+J-1)
            == (2*S-3)*(2*d**2+4*d+3-3*q))
    N = obstruction(q, d)
    top = Poly({(i, j): v for (i, j), v in N.items() if 2*i+j == 15})
    assert top == 648*q**5*d*(3*q-2*d**2)*(13*q-6*d**2)
    assert max(2*i+j for i, j in N) == 15
    absolute, negative = [F(0)]*16, [F(0)]*16
    for (i, j), v in N.items():
        index = 2*i+j
        t = v*F(4, 3)**i
        absolute[index] += abs(t)
        negative[index] += max(0, -t)
    assert absolute[15] < 383000 and negative[14] < 1100000
    assert max(absolute[:15]) < 8000000
    low = 648*F(4, 5)**5*F(2, 5)*F(22, 5)
    assert low > 370
    assert low-sum(negative[j]/5000**(15-j) for j in range(15)) > 140
    assert sum(absolute[j]/5000**(15-j) for j in range(16)) < 400000
    assert F(4, 5)**9*5000**3 > 400000
    return {"monomials": len(N), "weighted_degree": 15, "lower_constant": 140,
            "upper_constant": 400000, "negative_weight14_ceiling": 1100000}


def original(q, d):
    def R(n):
        terms = [F(1)]
        for k in range(d):
            terms.append(terms[-1]*(n-k)/(n+k+3))
        return terms

    u, m = q+d, 2*q+d
    U, M = R(u), R(m)
    V = Q = A = F(0)
    for k in range(d+1):
        l = d-k
        a = (k+1)*(l+1)*U[k]*M[l]
        b = (k+1)*l*U[k]*M[l-1] if l else 0
        V += a
        Q += b
        A += F((u-k)*(u+k+2), 2*u*(2*u+1))*(a+b)
    E = U[d]*q*(2*d+3)*(m+2)/(2*(2*u+1)*(4*m+2))
    C = 3*q*(4*q+3*d+1)**2*(A+E)*Q-32*(3*q+d+1)*(q*A+Q+V)**2
    return V, Q, A, E, C


def formal(q, d):
    a, b = q+d+1, 2*q+d+1
    S, J = a+b, d+2
    H, L, D, R = S-J+1, S-1, S+J, S*(2*S-1)
    B = F(a*b*comb(2*S, D), comb(2*a, a-1)*comb(2*b, b-1))
    V = B*(2*J**2-S)/R
    Q = B*D*(2*(J-1)**2-S)/(H*R)
    A = B*D*(2*d*d+4*d+3-3*q)/(2*L*R)
    C = B*B*obstruction(q, d)/(2*H*L*L*R*R)
    return V, Q, A, 0, C


def formal_checks():
    count = 0
    for d in range(3, 81):
        for r in range(1, d//3+1):
            assert formal(-r, d) == original(-r, d)
            count += 1
    return count


def log_constants():
    # log(2) = 2*atanh(1/3). The tail is dominated by a geometric series.
    lo, hi = F(69314, 100000), F(69315, 100000)
    t = sum(2*F(1, 3)**k/k for k in range(1, 20, 2))
    assert lo < t < t+2*F(1, 3)**21/(1-F(1, 9)) < hi

    def bounds(n):
        u = (n**4096).bit_length()
        return (u-1)*lo/4096, u*hi/4096

    assert bounds(3200000)[0] > F(1495, 100)
    assert bounds(20000000)[0] > F(168, 10) and bounds(20000000)[1] < 17
    assert bounds(6)[0] > 1
    a = sum(bounds(j)[1]/j for j in (2, 3, 5))-bounds(30)[0]/30
    assert a < F(922, 1000)
    assert 6*a/5+5*18*18*F(1, 20000000) < F(111, 100)
    # The valuation excess from prime powers of exponent at least three.
    d = 800000
    assert F(1334, 1000)*d*d < 2**40
    assert F(111, 100)**3 > F(1334, 1000) and F(108, 100)**4 > F(1334, 1000)
    assert 92**3 <= d and 894**2 <= d
    assert F(111, 100)*(F(111, 9200)+40*F(108, 89400)) < F(7, 100)
    assert 2*bounds(4*d)[1]+2 < F(d, 1000)
    assert bounds(400000)[1]+15*bounds(d)[1] < F(d, 1000)
    assert F(116, 100)**2 > F(4, 3)
    for n, c in [(800000, F(101, 100)), (5000000, F(111, 100))]:
        assert (bounds(4*n)[0]+1)/3-c*F(516, 100) > F(1, 10)


def theta():
    # theta(x) <= 1.01 x on the entire finite range. It suffices to check
    # each jump. bit_length(p^16) is a strict upper bound for 16*log_2(p).
    bound = 20000004
    sieve = bytearray([1])*(bound+1)
    for p in range(2, isqrt(bound)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((bound-p*p)//p+1)
    total = count = 0
    for p in range(2, bound+1):
        if sieve[p]:
            total += (p**16).bit_length()
            count += 1
            assert total*69315 <= 101*p*16000
    return {"limit": bound, "jumps": count, "sum_bitlengths": total}


def arithmetic():
    result = polynomial()
    result["formal_checks"] = formal_checks()
    log_constants()
    result["theta"] = theta()
    return result


if __name__ == "__main__":
    print(arithmetic())
