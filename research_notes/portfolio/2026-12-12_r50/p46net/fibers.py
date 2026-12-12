"""Cross-check the conic net along [0:t:1:1] over F_343."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path


src = Path(__file__).resolve().parent.parent/'p46branch'/'verify.py'
digest = sha256(src.read_bytes()).hexdigest()
assert digest == '97fe6a222f7fb0ca8fc181b2aa97626b38ec796483695644470bca7ebb3c1d6c'
field = run_path(str(src))
Q, R, B, C = [field[k] for k in ('Q', 'R', 'B', 'C')]
ADD, MUL, NEG, INV = [field[k] for k in ('ADD', 'MUL', 'NEG', 'INV')]
mul, lin, gcd, derivative, divide, scale, divide_rem, monic = [
    field[k] for k in ('mul', 'lin', 'gcd', 'derivative', 'divide', 'scale',
                       'divmod_poly', 'monic')]


def exp_mod(v, n, f):
    u = [1]
    while n:
        if n & 1:
            u = divide_rem(mul(u, v), f)[1]
        v = divide_rem(mul(v, v), f)[1]
        n //= 2
    return u


def cycles(f, sign):
    g = f
    ans = []
    for i in range(1, 5):
        u = exp_mod([0, 1], Q**i, g)
        h = gcd(g, lin(u, 6, [0, 1]))
        if len(h) > 1:
            k = gcd(h, lin(exp_mod(sign, (Q**i-1)//2, h), 6, [1]))
            assert (len(k)-1) % i == (len(h)-len(k)) % i == 0
            ans.extend([i]*((len(k)-1)//i))
            ans.extend([-i]*((len(h)-len(k))//i))
            g = divide(g, h)
        if len(g) == 1:
            break
    assert sum(map(abs, ans)) == 4 and sum(x < 0 for x in ans) % 2 == 0
    return tuple(ans)


def main():
    # R denotes r in the field table. P denotes the middle conic.
    P = [0, C, B, 1]
    V = scale([MUL[36 % 7][ADD[R][NEG[6]]],
               MUL[12 % 7][ADD[MUL[R][R]][NEG[18 % 7]]],
               MUL[2][ADD[ADD[MUL[R][R]][NEG[MUL[6][R]]]][6]],
               NEG[MUL[2][R]], 6], INV[24 % 7])
    assert gcd(P, V) == [1]
    counts = Counter()
    records = {}
    bad = []
    # At t=0 the fourth point on the conic lies at infinity.
    for t in range(Q):
        f = monic(lin(P, NEG[t], V))
        assert len(f) == (4 if t == 0 else 5)
        if len(gcd(f, derivative(f))) > 1:
            bad.append(t)
            continue
        if t == 0:
            # Replace the point at infinity by a new rational root not in f.
            x = next(x for x in range(Q) if field['value'](f, x))
            shifted = mul(f, [NEG[x], 1])
            v = field['value'](V, x)
            c = MUL[ADD[V[4]][NEG[v]]][INV[field['value'](f, x)]]
            sign = lin(V, c, f)
            assert field['value'](sign, x) == V[4]
            sig = cycles(shifted, sign)
        else:
            sig = cycles(f, V)
        counts[sig] += 1
        records.setdefault(sig, t)
    assert sum(counts.values())+len(bad) == Q
    return dict(field_table_sha256=digest, P=P, V=V, repeated_root=bad,
                signed_cycles=[dict(cycle=sig, first_t=records[sig], count=counts[sig])
                               for sig in sorted(counts)])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print(json.dumps(main(), indent=2, sort_keys=True))
