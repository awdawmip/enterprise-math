#!/usr/bin/env python3
"""Independent small-sample algebra, enumeration and packing checks for Q18(9,9).

This does not replay any production search interval.  All arithmetic is integral.
"""
from functools import lru_cache
from itertools import product
from pathlib import Path
import hashlib
import json
import random

P, C, L, K = 13, 2331, 13**4, 13**6
MOD = tuple(13**k for k in range(1, 7))
FW = (12, 25, 38)
LEFT_MAX = C - 169*9
F = tuple(tuple(pow(pow(b, -1, m), k, m)
                for k, m in enumerate(MOD, 1)) for b in (1, 2, 3))
A = [[F[j][i+3] % L for j in range(3)] + [int(i == j) for j in range(3)]
     for i in range(3)]
for i in range(3):
    p = next(j for j in range(i, 3) if A[j][i] % 13)
    A[i], A[p] = A[p], A[i]
    u = pow(A[i][i], -1, L)
    A[i] = [u*x % L for x in A[i]]
    for j in range(3):
        if j != i:
            u = A[j][i]
            A[j] = [(x-u*y) % L for x, y in zip(A[j], A[i])]
I = tuple(tuple(row[3:]) for row in A)

def solve(s):
    return tuple(sum(I[i][j]*s[j+3] for j in range(3)) % L for i in range(3))

def norm(s):
    x = solve(s)
    return tuple((s[k]-sum(x[j]*F[j][k] for j in range(3))) % MOD[k]
                 if k < 3 else s[k] for k in range(6))

def add(s, t):
    return tuple((a+b) % m for a, b, m in zip(s, t, MOD))

def raw_from_coords(h, x, z):
    s = []
    for k in range(6):
        v = sum(x[j]*F[j][k] for j in range(3))
        if k < 3:
            v += h[k]
        elif k > 3:
            v += L*z[k-4]
        s.append(v % MOD[k])
    return tuple(s)

def coords(s):
    x = solve(s)
    zz = []
    for k in (4, 5):
        r = (s[k]-sum(x[j]*F[j][k] for j in range(3))) % MOD[k]
        assert r % L == 0
        zz.append(r//L)
    return x, tuple(zz)

def shifted(raw, delta):
    return tuple((raw[k]+sum(delta[j]*F[j][k] for j in range(3))) % MOD[k]
                 for k in range(6))

def options(xr, remr):
    return tuple(tuple([0] + ([-1] if xr[j] < LEFT_MAX//FW[j] else [])
                       + ([1] if xr[j]+remr//FW[j] >= L else []))
                 for j in range(3))

def direct(sl, reml, sr, remr):
    if sl[:3] != sr[:3]:
        return False
    d = tuple((sr[k]-sl[k]) % MOD[k] for k in range(6))
    delta = tuple(x-L if x > L//2 else x for x in solve(d))
    if sum(w*max(x, 0) for w, x in zip(FW, delta)) > reml:
        return False
    if sum(w*max(-x, 0) for w, x in zip(FW, delta)) > remr:
        return False
    return all((sum(delta[j]*F[j][k] for j in range(3))-d[k]) % MOD[k] == 0
               for k in (3, 4, 5))

def packed(sl, reml, sr, remr):
    if sl[:3] != sr[:3]:
        return False
    xl, zl = coords(sl)
    xr, zr = coords(sr)
    for eps in product(*options(xr, remr)):
        zz = tuple((zr[k]+sum(eps[j]*F[j][k+4] for j in range(3))) % (13**(k+1))
                   for k in range(2))
        if zz != zl:
            continue
        delta = tuple(xr[j]-xl[j]-L*eps[j] for j in range(3))
        if (sum(w*max(x, 0) for w, x in zip(FW, delta)) <= reml
                and sum(w*max(-x, 0) for w, x in zip(FW, delta)) <= remr):
            return True
    return False

def count_bases(q):
    rmax = C-169*q
    dp = [[0]*(rmax+1) for _ in range(q+1)]
    dp[0][0] = 1
    for b in range(4, 180):
        if b % 13 == 0:
            continue
        aq, w = b//13, 13*(b % 13)-1
        for j in range(aq, q+1):
            for r in range(w, rmax+1):
                dp[j][r] += dp[j-aq][r-w]
    return sum(dp[q])

def check_small_ranks():
    # Small, nonproduction universe using the same sorted-word order.
    q0, r0 = 2, 150
    atoms = tuple((b, b//13, 13*(b % 13)-1)
                  for b in range(4, 180) if b % 13 and b//13 <= q0)
    @lru_cache(None)
    def count(i, q, r):
        if i == len(atoms):
            return int(q == 0)
        _, aq, w = atoms[i]
        return count(i+1, q, r)+(count(i, q-aq, r-w) if q >= aq and r >= w else 0)
    words = []
    def walk(start, q, r, path):
        if q == 0:
            words.append(tuple(path))
        for i in range(start, len(atoms)):
            b, aq, w = atoms[i]
            if aq > q or w > r or (q > aq and r-w < 12):
                continue
            walk(i, q-aq, r-w, path+[b])
    walk(0, q0, r0, [])
    assert len(words) == count(0, q0, r0)
    assert words == sorted(set(words))
    def unrank(rank):
        start, q, r, path = 0, q0, r0, []
        while True:
            if q == 0:
                if rank == 0:
                    return tuple(path)
                rank -= 1
            for i in range(start, len(atoms)):
                b, aq, w = atoms[i]
                if aq > q or w > r:
                    continue
                n = count(i, q-aq, r-w)
                if rank < n:
                    start, q, r = i, q-aq, r-w
                    path.append(b)
                    break
                rank -= n
            else:
                raise AssertionError('bad unrank')
    assert all(unrank(i) == word for i, word in enumerate(words))
    return len(words)

def main():
    rng = random.Random(20261201)
    assert LEFT_MAX == 810
    n = {q: count_bases(q) for q in (8, 9, 10)}
    assert n == {8: 1615733203, 9: 701567521, 10: 186722182}
    checks = {'normalization_additivity': 0, 'guaranteed_matches': 0,
              'arbitrary_pair_equivalence': 0, 'carry_boundaries': 0, 'packing': 0}
    for _ in range(2000):
        a = tuple(rng.randrange(m) for m in MOD)
        b = tuple(rng.randrange(m) for m in MOD)
        assert norm(add(a, b)) == add(norm(a), norm(b))
        checks['normalization_additivity'] += 1
        delta = tuple(rng.randrange(-5, 6) for _ in range(3))
        lp = sum(w*max(x, 0) for w, x in zip(FW, delta))
        rp = sum(w*max(-x, 0) for w, x in zip(FW, delta))
        assert direct(norm(a), lp, norm(shifted(a, delta)), rp)
        assert packed(norm(a), lp, norm(shifted(a, delta)), rp)
        checks['guaranteed_matches'] += 1
        for rem_l, rem_r in ((810, 810), (0, 0), (rng.randrange(811), rng.randrange(811))):
            assert direct(norm(a), rem_l, norm(b), rem_r) == packed(norm(a), rem_l, norm(b), rem_r)
            checks['arbitrary_pair_equivalence'] += 1
    for j, w in enumerate(FW):
        for rem_r in (0, w-1, w, 809, 810):
            nr, nl = rem_r//w, 810//w
            for xrj, xlj in ((nl-1, L-1), (nl, L-1), (L-nr, 0), (L-nr-1, 0)):
                if not 0 <= xrj < L:
                    continue
                xr, xl = [100, 200, 300], [100, 200, 300]
                xr[j], xl[j] = xrj, xlj
                delta = [xr[k]-xl[k] for k in range(3)]
                delta = [x-L if x > L//2 else x+L if x < -L//2 else x for x in delta]
                ar = raw_from_coords((2, 50, 700), xr, (6, 45))
                al = shifted(ar, tuple(-x for x in delta))
                expected = (sum(ww*max(x,0) for ww,x in zip(FW,delta)) <= 810
                            and sum(ww*max(-x,0) for ww,x in zip(FW,delta)) <= rem_r)
                assert direct(norm(al), 810, norm(ar), rem_r) == expected
                assert packed(norm(al), 810, norm(ar), rem_r) == expected
                checks['carry_boundaries'] += 1
    # Round-trip old bit allocation at every relevant extremum.
    for rank, rem, eps in product((0, 465000000, n[9]-1, (1<<30)-1, 1<<30), (0, 810, 979), product((-1,0,1), repeat=3)):
        x = (0, L-1, L//2)
        payload = sum(x[j] << (15*j) for j in range(3)) | (rem<<45) | ((rank>>30)<<61)
        payload |= sum((eps[j]+1) << (55+2*j) for j in range(3))
        key = (K-1)*2197+12+13*168
        kr = (key<<30) | (rank & ((1<<30)-1))
        assert payload < (1<<64) and kr < (1<<64)
        assert tuple((payload>>(15*j)) & 32767 for j in range(3)) == x
        assert tuple(((payload>>(55+2*j)) & 3)-1 for j in range(3)) == eps
        assert (payload>>45) & 1023 == rem
        assert (kr & ((1<<30)-1)) | ((payload>>61)<<30) == rank
        assert kr>>30 == key
        checks['packing'] += 1
    source = Path(__file__).resolve().parent.parent/'t6_source'
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
              for p in (source/'PROOF.md', source/'high_q.cpp', source/'rank_core_1800.hpp',
                        source/'q18_10_8_packed_right_1800.cpp')}
    out = {'status':'PASS', 'science_pin':'d84bd940cfb093cdc60e569f15cad58772a51dca',
           'model':'independent exact integer side-signature auxiliary model; not native',
           'base_counts':n, 'small_rank_unrank_words':check_small_ranks(), 'checks':checks,
           'free_matrix_inverse_mod_28561':I, 'source_sha256':hashes,
           'production_intervals_executed':[], 'pair_order_for_continuation':'rank_L < rank_R',
           'q9_right_tail':[465000000,n[9]],
           'proof_scope':'fiber arithmetic and finite enumeration mechanics; no Q18 exclusion result'}
    print(json.dumps(out, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
