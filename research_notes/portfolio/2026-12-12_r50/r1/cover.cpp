// For every integer q in [lo,hi], certify nine primes in
// (q, q+floor(sqrt(q/12))]. Each batch covers a consecutive interval of q.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error "Assertions are part of this verifier"
#endif

using U = uint64_t;
using W = __uint128_t;
constexpr U lo = 20000000, hi = 853333333333ULL;
constexpr int B = 100000000;
vector<bool> prime(B+1, true);
vector<U> odd(B/128+1);
U sieve_batches, certified_batches, fallback_batches;

void init() {
    prime[0] = prime[1] = false;
    for (int i = 2; i*i <= B; ++i) if (prime[i])
        for (int j = i*i; j <= B; j += i) prime[j] = false;
    for (U i = 3; i <= B; i += 2) if (prime[i]) odd[i/128] |= U(1) << ((i/2)%64);
}

// Only a search hint. Every prime r used in a certificate is checked again.
U previous_prime(U r) {
    assert(1 <= r && r <= B);
    U i = (r-1)/2, j = i/64;
    U word = odd[j] & (~U(0) >> (63-i%64));
    while (!word) {
        if (!j) return 0;
        word = odd[--j];
    }
    return 2*(64*j+63-__builtin_clzll(word))+1;
}

U isqrt(U x) {
    U r = std::sqrt(double(x));
    while ((r+1)*(r+1) <= x) ++r;
    while (r*r > x) --r;
    assert(r*r <= x && (r+1)*(r+1) > x);
    return r;
}

// Residues are represented by x * 2^64 mod n. All moduli are odd and < 2^40.
struct Mod {
    U n, inverse, unit;
    explicit Mod(U p) : n(p), inverse(1), unit((W(1)<<64)%p) {
        assert((p & 1) && p < (U(1)<<40));
        for (int i = 0; i < 6; ++i) inverse *= 2-n*inverse;
        inverse = -inverse;
        assert(n*inverse == U(-1));
    }
    U mul(U a, U b) const {
        W t = W(a)*b;
        U m = U(t)*inverse;
        U u = (t + W(m)*n) >> 64;
        return u >= n ? u-n : u;
    }
    U power(U a, U b) const {
        assert(b > 0);
        U ans = a;
        for (U bit = (U(1) << (63-__builtin_clzll(b))) >> 1; bit; bit >>= 1) {
            ans = mul(ans, ans);
            if (b & bit) ans = mul(ans, a);
        }
        return ans;
    }
};

bool prove_prime(U p, U k, U r) {
    if (!(p%3 && p%5 && p%7 && p%11 && p%13 && p%17 && p%19 &&
          p%23 && p%29 && p%31 && p%37 && p%41 && p%43 && p%47 &&
          p%53 && p%59 && p%61 && p%67 && p%71 && p%73 && p%79 &&
          p%83 && p%89 && p%97)) return false;
    assert(r <= B && prime[r] && k < r && r*r > p && p == k*r+1);
    Mod mod(p);
    U two = 2*mod.unit;
    if (two >= p) two -= p;
    U y = mod.power(two, k);
    if (mod.power(y, r) != mod.unit) return false;
    // y has order r modulo every prime divisor of p.
    return gcd(y+p-mod.unit, p) == 1;
}

U batch(U start) {
    U h = isqrt(start/12), t = start+h;
    assert(t < (U(1)<<40));
    array<U,9> kept{};
    int hits = 0;
    if (t <= B) {
        ++sieve_batches;
        for (U p = t; p > start && hits < 9; --p) if (prime[p]) kept[hits++] = p;
    } else {
        ++certified_batches;
        U stop = isqrt(t), first = (t-1)/B+1;
        if (first%2) ++first;
        for (U step : {6,2}) {
            for (U k = step*((first+step-1)/step); k < stop && hits < 9; k += step) {
                if (step == 2 && k%6 == 0) continue;
                U r = previous_prime((t-1)/k);
                if (r <= k) break;
                U p = k*r+1;
                if (p > start+3*h/4 && prove_prime(p, k, r)) kept[hits++] = p;
            }
        }
        if (hits < 9) {
            ++fallback_batches;
            hits = 0;
            for (U offset = 0; offset <= h && hits < 9; offset += 2) {
                for (U k = first; k < stop && hits < 9; k += 2) {
                    U r = (t-1)/k;
                    if (!(r&1)) --r;
                    if (r <= k+offset || k*offset > h) break;
                    r -= offset;
                    if (!prime[r]) continue;
                    U p = k*r+1;
                    if (p > start+h/3 && prove_prime(p, k, r)) kept[hits++] = p;
                }
            }
        }
    }
    assert(hits == 9);
    sort(kept.begin(), kept.end());
    assert(kept[0] > start && kept.back() <= t);
    assert(adjacent_find(kept.begin(), kept.end()) == kept.end());
    return kept[0];
}

int main() {
    init();
    U q = lo;
    while (q <= hi) q = batch(q);
    cout << "{\"first_q\":" << lo << ",\"last_required_q\":" << hi
         << ",\"first_uncovered_q\":" << q << ",\"sieve_batches\":" << sieve_batches
         << ",\"order_batches\":" << certified_batches
         << ",\"fallback_batches\":" << fallback_batches
         << ",\"verified_primes_with_repetition\":" << 9*(sieve_batches+certified_batches)
         << "}\n";
}
