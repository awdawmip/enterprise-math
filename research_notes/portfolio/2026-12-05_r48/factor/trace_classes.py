"""Count complete square-residue trace types. Python 3, standard library."""
from collections import Counter, defaultdict
from math import gcd


def local(ell, e):
    m = ell ** (2 * e)
    n_square_u = (m - m // ell) // 2
    n_unit_hits = (ell - 3) // 2 * (m // ell)
    n_deep_hits = 1 + (ell - 1) // 2 * sum(ell ** (2 * e - 2 * j - 1) for j in range(1, e))
    n_nonsquare_u = (ell - 1) // 2
    return (m * n_square_u + ell * n_nonsquare_u,
            n_square_u * (n_unit_hits + 2 * n_deep_hits) + n_nonsquare_u ** 2)


def observed(modulus):
    squares = {a*a % modulus for a in range(modulus)}
    traces = defaultdict(list)
    for u in range(modulus):
        if gcd(u, modulus) != 1:
            continue
        for v in range(modulus):
            trace = bytes(((v+t)**2-u) % modulus in squares for t in range(modulus))
            traces[trace].append((u, v))
    return traces


def check_local(ell, e):
    m = ell ** (2*e)
    classes = observed(m)
    assert (len(classes), sum(trace[0] for trace in classes)) == local(ell, e)
    squares = {i*i % ell for i in range(ell)}
    for pairs in classes.values():
        u, v = pairs[0]
        if u % ell in squares:
            assert len(pairs) == 1
        else:
            assert len(pairs) == (m//ell)**2
            assert all((a % ell, b % ell) == (u % ell, v % ell) for a,b in pairs)


def main():
    for ell, e in [(3,1),(5,1),(3,2)]:
        check_local(ell, e)
    m = 225
    traces = observed(m)
    pass_sizes = Counter(len(cells) for bits,cells in traces.items() if bits[0])
    assert (len(traces),sum(pass_sizes.values())) == (7800,518)
    assert pass_sizes == {1:420, 9:70, 25:24, 225:4}
    for e in (1,2,3):
        a, b = local(3,e), local(5,e)
        print(f'M={225**e} distinct={a[0]*b[0]} origin-pass={a[1]*b[1]}')
    print('M=225 exhaustive origin-pass fibres by fine-cell size:', dict(sorted(pass_sizes.items())))


if __name__ == '__main__':
    main()
