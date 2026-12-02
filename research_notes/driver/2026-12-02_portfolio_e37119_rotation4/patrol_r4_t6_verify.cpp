#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <unordered_set>
#include <vector>

using Digits = std::array<int, 5>;
using Key = std::uint64_t;
constexpr int prime = 13;
constexpr int q_total = 9;
constexpr int side_budget = 810;
constexpr Digits radix{13, 169, 2197, 28561, 371293}; // 13^(j-1), j=2,...,6

struct Atom {
    int q;
    Digits delta;
};

int inverse_mod(int a, int modulus) {
    std::int64_t u = a, v = modulus, x = 1, y = 0;
    while (v != 0) {
        const auto quotient = u / v;
        const auto remainder = u % v;
        const auto coefficient = x - quotient * y;
        u = v;
        v = remainder;
        x = y;
        y = coefficient;
    }
    if (u != 1) throw std::logic_error("nonunit");
    return (x % modulus + modulus) % modulus;
}

int inverse_power(int a, int j, int modulus) {
    const int inv = inverse_mod(a, modulus);
    std::int64_t value = 1;
    for (int k = 0; k < j; ++k) value = value * inv % modulus;
    return static_cast<int>(value);
}

Digits add(Digits a, const Digits& b) {
    for (std::size_t k = 0; k < a.size(); ++k) {
        a[k] += b[k];
        if (a[k] >= radix[k]) a[k] -= radix[k];
    }
    return a;
}

Key encode(const Digits& s) {
    Key key = 0;
    for (std::size_t k = 0; k < s.size(); ++k) key = key * radix[k] + s[k];
    return key;
}

std::vector<Atom> build_atoms() {
    std::vector<Atom> atoms;
    for (int q = 1; q <= q_total; ++q) {
        for (int r = 1; r < prime; ++r) {
            Digits s{};
            for (int k = 0; k < 5; ++k) {
                const int m = prime * radix[k];
                const int d = (inverse_power(prime*q+r, k+2, m)
                             - inverse_power(r, k+2, m) + m) % m;
                if (d % prime != 0) throw std::logic_error("nondivisible delta");
                s[k] = d / prime;
            }
            atoms.push_back({q, s});
        }
    }
    return atoms;
}

void enumerate(const std::vector<Atom>& atoms, std::size_t first, int remaining,
               const Digits& s, std::vector<Digits>& profiles) {
    if (remaining == 0) {
        profiles.push_back(s);
        return;
    }
    for (std::size_t i = first; i < atoms.size() && atoms[i].q <= remaining; ++i) {
        enumerate(atoms, i, remaining - atoms[i].q, add(s, atoms[i].delta), profiles);
    }
}

int main() {
    const auto atoms = build_atoms();
    std::array<Key, q_total+1> dp{};
    dp[0] = 1;
    for (const auto& a : atoms) {
        for (int t = a.q; t <= q_total; ++t) dp[t] += dp[t-a.q];
    }

    std::vector<Digits> profiles;
    profiles.reserve(dp[q_total]);
    enumerate(atoms, 0, q_total, {}, profiles);
    if (profiles.size() != dp[q_total]) throw std::logic_error("DP coverage mismatch");
    std::unordered_set<Key> keys;
    keys.reserve(profiles.size());
    for (const auto& s : profiles) keys.insert(encode(s));
    const auto duplicates = profiles.size() - keys.size();

    const std::array<int, 4> weights{12,25,38,51};
    int shifts = 0;
    Key matches = 0;
    for (int a = -5; a <= 5; ++a) for (int b = -2; b <= 2; ++b)
    for (int c = -1; c <= 1; ++c) for (int d = -1; d <= 1; ++d) {
        const std::array<int, 4> offsets{a,b,c,d};
        const auto first = std::find_if(offsets.begin(), offsets.end(), [](int z){return z != 0;});
        if (first == offsets.end() || *first < 0) continue; // reversal exchanges the two sides
        int positive = 0, negative = 0;
        for (int i = 0; i < 4; ++i) {
            positive += weights[i] * std::max(offsets[i], 0);
            negative += weights[i] * std::max(-offsets[i], 0);
        }
        if (prime * positive > side_budget || prime * negative > side_budget) continue;
        Digits shift{};
        for (int k = 0; k < 5; ++k) {
            int v = 0;
            for (int r = 1; r <= 4; ++r) {
                v += offsets[r-1] * inverse_power(r, k+2, radix[k]);
            }
            shift[k] = (v % radix[k] + radix[k]) % radix[k];
        }
        ++shifts;
        for (const auto& s : profiles) matches += keys.count(encode(add(s, shift)));
    }
    std::cout << "profiles=" << profiles.size() << " dp=" << dp[q_total]
              << " duplicates=" << duplicates << " shifts=" << shifts
              << " probes=" << Key(shifts)*profiles.size() << " matches=" << matches << '\n';
    return !(profiles.size() == 1669720 && duplicates == 0 && shifts == 54 && matches == 0);
}
