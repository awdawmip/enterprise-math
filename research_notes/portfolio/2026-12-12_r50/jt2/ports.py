"""Numerical crosswalk for the fixed JT2 plus classes, including the old cutoff."""
from math import comb, isqrt
import json


def evaluate(p):
    assert p % 24 in (13, 19) and all(p % d for d in range(2, isqrt(p)+1))
    m, n, M = (p-1)//6, (p-1)//3, p**3
    # Raw, weighted and original W216 computed from distinct formulas.
    coeff = 1
    g = h = W = 0
    for k in range(p):
        g = (g+coeff) % M
        h = (h+(12*k+1)*coeff) % M
        W = (W+(6*k+1)*comb(2*k, k)**2*comb(3*k, k)*pow(216, -k, M)) % M
        if k < p-1:
            coeff = coeff*(6*k+1)*(3*k+1)*pow(36*(k+1)**2, -1, M) % M
    # Taylor in x-m through degree 2, cutoff fixed at p-1.
    terms = [1, 0, 0]
    phi, psi = [0]*3, [0]*3
    for k in range(p):
        for j in range(3):
            phi[j] = (phi[j]+terms[j]) % M
            psi[j] = (psi[j]+(12*k+1)*terms[j]) % M
        if k < p-1:
            a, b = k-m, k-2*m
            P = [a*b, -2*a-b, 2]
            terms = [sum(terms[j-t]*P[t] for t in range(j+1))
                     * pow(2*(k+1)**2, -1, M) % M for j in range(3)]
    # The Legendre coefficients come from the exact integer binomial expansion.
    Q = [(-1)**(m-i)*comb(n, m-i)*comb(2*m+2*i, n)*pow(2, -n, M) % M
         for i in range(m+1)]
    val = sum(a*pow(2, -i, M) for i, a in enumerate(Q)) % M
    slope = sum(i*a*pow(2, 1-i, p) for i, a in enumerate(Q)) % p
    assert val % p == g % p == phi[0] % p == 0 and slope
    norm = sum((Q[i] % p)*(Q[j] % p)*pow(2, -i-j, p)*pow(2*i+2*j+1, -1, p)
               for i in range(m+1) for j in range(m+1)) % p
    residual = (18*(val//p)*slope - 2*norm - 3) % p
    # Frozen R from factorial products, retaining both signed indices.
    B, C, R = 1, pow(10, -1, p), 0
    prefix, moment = 0, 0
    for i in range(1, m+1):
        B = B*(6*i-5)*(3*i-2)*pow(36*i*i, -1, p) % p
        prefix = (prefix+C) % p
        moment = (moment+i*C) % p
        R = (R+2*B*((6*i+1)*prefix-6*moment)) % p
        if i < m:
            C = C*36*i*i*pow((6*i+5)*(3*i+2), -1, p) % p
    assert W == p
    assert (g*h-W-p*p*R) % M == 0
    G = g//p
    upstream = (phi[0]//p-phi[1]*pow(6, -1, M)+p*phi[2]*pow(36, -1, M)) % (p*p)
    downstream = (psi[0]-p*psi[1]*pow(6, -1, M)) % (p*p)
    assert G == upstream and h % (p*p) == downstream
    assert h % p == (-6*slope) % p
    assert (upstream*downstream-1-p*R) % (p*p) == 0
    assert (G*h-1) % p == 0 and (G*h-1)//p % p == R
    assert residual == (3*(1+6*G*slope)) % p == 0
    return {"p": p, "W_mod_p3": W, "G_mod_p2": G, "h_mod_p2": h % (p*p),
            "phi_xx_mod_p": 2*phi[2] % p, "R": R, "Delta": (G*h-1)//p % p,
            "Legendre_value_divided": (val//p) % p, "Q_slope": slope,
            "I_div_t": norm, "norm_jet_residual": residual}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O. Assertions are required.")
    print(json.dumps({"samples": [evaluate(p) for p in (13, 19, 61, 67, 373, 379, 1171)]},
                     sort_keys=True, indent=2))
