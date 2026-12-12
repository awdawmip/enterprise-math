"""Alternate finite replay of (8) and of the *whole matrix* (9) at Y=0."""
from hashlib import sha256
import json
from math import comb, factorial, prod

if not __debug__:
    raise RuntimeError("Keep the assertions on.")


def strip(k, p):
    assert k > 0
    a = 0
    while k % p == 0:
        k //= p
        a += 1
    return a, k


def absolute_digit(k, exp, p):
    """Require the lower exp digits to vanish and recover the next one."""
    q, r = divmod(k, p**exp)
    assert exp >= 0 and r == 0
    return q % p


def check(p, a):
    m, e = p**a, p - 1
    n = m - 1
    w = [(-1)**i * comb(n, i) for i in range(m)]
    f, unit_n = strip(factorial(n), p)
    b, unit_b = strip(comb(2*n, n), p)
    assert b == a
    units = [strip(x, p) for x in range(1, m)]
    dig = sha256()

    # Sum j before the Cauchy layers. Expand the resulting finite polynomial
    # in (1-m^2*pi*Y), without using the Stirling expansion in the proof.
    r = []
    for c, u in units:
        step = p**(a-c)
        d = f + (2*n+1)*a - n*c
        mod = p**(d+1)
        scale = pow(u, 2*m-1, mod) * pow(unit_n*unit_b, -1, mod) % mod
        rows = []
        for s in range(m):
            den = prod(u + step*(j+m*s) for j in range(m))
            rows.append(scale*w[s]*pow(den, -1, mod) % mod)
        coeff = []
        for k in range(m):
            h, rem = divmod(k, e)
            t = sum(rows[s]*comb(s, k) for s in range(k, m))
            digit = absolute_digit(t * pow(-m*m, k, mod), d-h, p)
            coeff.append(((-1)**h * digit if rem == 0 else 0) % p)
        predicted = [0]*m
        predicted[0] = 1
        if c == 0:
            for t in range(1, a):
                predicted[p**t-1] = 1
            predicted[n] = p-1
        if p == 2 and c == a-1:
            predicted[0] ^= 1
        assert coeff == predicted
        r.append(coeff)
        dig.update(bytes(coeff))

    # Direct inverse products give unit parts of G at the actual endpoint.
    # Do not insert a predicted Schur column or replace the sum by a derivative.
    mod = p**(f+a)
    g = [[pow(prod(u+p**(a-c)*(j+m*s) for s in range(m)), -1, mod)
          for j in range(m)] for c, u in units]
    right = []
    det_val = (2*m-1)*(f + 2*n*a)
    det_unit = pow(unit_n, 2*m-1, p)
    for j in range(m):
        k, u = strip(prod(1+j+m*s for s in range(m)), p)
        den = w[-1]*pow(u, -1, mod)
        den += sum(w[i]*g[i][j]*pow(p, m*(a-c)+k, mod)
                   for i, (c, _) in enumerate(units))
        assert den % p != 0
        det_val -= m*a+k
        det_unit = det_unit*w[j]*den % p
        right.append(w[j]*pow(p, k, mod)*pow(den, -1, mod) % mod)
    # Before the outer product is divided by p^(f+d_z), check every digit.
    nonzero = []
    for i, (c, u) in enumerate(units):
        det_val += f + m*a - (2*m-1)*c
        det_unit = det_unit*w[i]*unit_n*unit_b*pow(u, -(2*m-1), p) % p
        row = [h*z % mod for h, z in zip(g[i], right)]
        t = []
        for j, (d, v) in enumerate(units):
            raw = sum(x*y for x, y in zip(row, g[j]))
            leading = absolute_digit(raw, f+d, p)
            y = leading * w[j]*pow(u, m, p)*pow(v, n, p)*pow(unit_n*unit_b, -1, p) % p
            t.append(y)
            if y:
                nonzero.append((i+1, j+1, y))
        assert (r[i][0]-t[i]) % p == 1
        dig.update(bytes(t))
    assert nonzero == ([(x, m//2, 1) for x in range(1, m)] if p == 2 else [])
    assert det_val == a*(4*n*n-1) - 2*n//e and det_unit == 1
    return dict(m=m, p=p, a=a, rows=n, r_digits=n*m, t_digits=n*n,
                nonzero_t=len(nonzero), val=det_val, unit=det_unit,
                block_sha256=dig.hexdigest())


def main():
    pairs = [(2, a) for a in range(1, 8)] + [(3, a) for a in range(1, 5)]
    pairs += [(p, a) for p in (5, 7, 11, 13, 17, 19, 23, 29, 31)
              for a in range(1, 4) if p**a <= 128]
    data = sorted((check(p, a) for p, a in pairs), key=lambda t: t["m"])
    counts = {k: sum(x[k] for x in data) for k in ("rows", "r_digits", "t_digits", "nonzero_t")}
    print(json.dumps(dict(counts=counts, examples=data), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
