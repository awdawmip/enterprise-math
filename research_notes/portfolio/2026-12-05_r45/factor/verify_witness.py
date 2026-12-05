"""Check the two finite R45 certificates. Run 'python verify_witness.py'.

For the Pocklington check let r be any prime divisor of the candidate n.
For each certified prime l dividing n-1, the checks force the order of
the corresponding base modulo r to divide n-1 but not (n-1)/l. Thus the
full l-part of n-1 divides r-1. The displayed known product F divides
r-1 for every r, and F^2>n excludes a composite n.

For distinct odd primes p<q, any square hit a*a-N=b*b, a>=ceil(sqrt(N)),
comes from a positive odd factor pair (a-b,a+b). The only pairs are
(p,q) and (1,N). The first has the smaller mean since
1+pq-p-q=(p-1)(q-1)>0. Its mean therefore gives the very first offset.
"""
import hashlib
import json
import sys
from math import gcd, isqrt
from pathlib import Path
from subprocess import check_output

HERE = Path(__file__).resolve().parent


def require(test, message):
    if not test:
        raise ValueError(message)


def certify_prime(certificate):
    n = int(certificate["prime"])
    powers = certificate["known_prime_powers"]
    bases = certificate["bases"]
    require(n > 2 and n % 2 == 1, "expected an odd prime candidate")
    require(len(powers) == len(bases) > 0, "missing Pocklington bases")
    seen = set()
    known = 1
    for (ell, exponent), base in zip(powers, bases):
        require(ell >= 2 and all(ell % d for d in range(2, isqrt(ell) + 1)),
                "nonprime supplied in known part")
        require(ell not in seen and exponent > 0, "repeated or empty prime power")
        seen.add(ell)
        known *= ell**exponent
        require(1 < base < n and pow(base, n - 1, n) == 1, "Fermat condition failed")
        require(gcd(pow(base, (n - 1) // ell, n) - 1, n) == 1,
                "order certificate failed")
    require((n - 1) % known == 0 and known * known > n,
            "known prime powers fail Pocklington size or divisibility")
    return n


def exact_offset(row, x, modulus, k):
    p, q = (certify_prime(cert) for cert in row["prime_certificates"])
    n = int(row["public_N"])
    require(p * q == n and 1 < p < q <= 2*p, "incorrect semiprime or ratio")
    require(p % (2*modulus) == q % (2*modulus) == 1, "incorrect prime classes")
    require(150*x*x <= 100*n <= 153*x*x and n.bit_length() == 2*k+1,
            "semiprime outside the stipulated common size bin")
    c = isqrt(n) + 1
    require((c-1)**2 < n < c*c and c == int(row["ceil_sqrt"]), "bad ceiling")
    require(c % modulus == n % modulus == 1, "bad public classes")
    a = (p + q) // 2
    b = (q - p) // 2
    require(a*a - n == b*b and a < (1+n)//2, "invalid first hit")
    offset = a - c
    require(offset == int(row["first_offset"]), "incorrect claimed offset")
    if row["role"] == "near":
        require(1225*x <= 1000*p < 1000*q <= 1230*x, "bad near prime intervals")
        require((q-p)**2 <= x and offset == 0, "near gap or offset failed")
    elif row["role"] == "far":
        require(100*x <= 100*p <= 101*x and 150*x <= 100*q <= 151*x,
                "bad far prime intervals")
        require(50*offset >= x and 64*offset >= c, "far offset too small")
    else:
        raise ValueError("unexpected role")
    return n, offset


def independent_trace(n):
    # CRT membership uses the two coprime local moduli. Generate successive
    # square differences by (a+1)^2-a^2=2a+1, independently of witness.py.
    local = (81, 625)
    modulus = local[0] * local[1]
    squares = [{v*v % m for v in range(m)} for m in local]
    c = isqrt(n) + 1
    value = (c*c - n) % modulus
    delta = (2*c + 1) % modulus
    out = bytearray()
    for _ in range(modulus):
        out.append(all(value % m in residues for m, residues in zip(local, squares)))
        value = (value + delta) % modulus
        delta = (delta + 2) % modulus
    return bytes(out)


def main():
    data = json.loads((HERE / "witness.json").read_text())
    require(data["schema"] == "factor-blind-growing-stage-witness-v1", "unexpected schema")
    stage = data["stage"]
    require(stage == {"k": 320, "base": 225, "exponent": 2, "modulus": 50625},
            "incorrect fixed stage")
    k, base, exponent, modulus = (stage[s] for s in ("k", "base", "exponent", "modulus"))
    x = 1 << k
    require(base**(20*exponent) <= x < base**(20*(exponent+1)) and
            modulus == base**exponent, "incorrect integer stage exponent")
    rows = data["inputs"]
    require(sorted(row["role"] for row in rows) == ["far", "near"], "expect near and far")
    result = [exact_offset(row, x, modulus, k) for row in rows]
    inputs = [n for n, _ in result]
    require(inputs[0] != inputs[1], "semiprimes must differ")
    traces = [independent_trace(n) for n in inputs]
    require(traces[0] == traces[1], "CRT traces differ")
    trace = traces[0]
    for prime in (3, 5):
        size = modulus // prime
        require(trace[:size] * prime != trace, "a shorter period exists")
    digest = hashlib.sha256(trace).hexdigest()
    expected = data["expected_trace"]
    require(expected == {"ones": sum(trace), "sha256": digest, "least_period": modulus},
            "unexpected full-period trace")
    summary = {"N_mod_M": 1, "ceil_sqrt_mod_M": 1, **expected}
    public = json.loads(check_output([sys.executable, str(HERE / "witness.py"),
                                      *(str(n) for n in inputs)], text=True))
    require(public == {"modulus": modulus, "compared_positions": modulus, "equal": True,
                       "inputs": [summary, summary]}, "public trace computation disagrees")
    print(f"k={k}, M={modulus}, {2*k+1}-bit semiprimes, four certified primes")
    print(f"Compared {modulus} positions; least period {modulus}, ones {sum(trace)}, SHA-256 {digest}")
    for row, (_, offset) in zip(rows, result):
        print(f"{row['role']} first offset = {offset}")


if __name__ == "__main__":
    main()
