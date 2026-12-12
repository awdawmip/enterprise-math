// Optional replay of all 211^4 low-row counts without interval splitting.
#include <algorithm>
#include <array>
#include <bitset>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

constexpr int p = 211;
using Bits = std::bitset<p>;
using Pair = std::pair<int, int>;

int main() {
    std::array<std::vector<Pair>, 4> groups;
    Bits seen_s, seen_t;
    for (auto& group : groups) {
        int size;
        if (!(std::cin >> size) || size < 1 || size > p) throw std::runtime_error("group");
        for (int i = 0; i < size; ++i) {
            int s, t;
            if (!(std::cin >> s >> t) || s < 0 || t < 0 || s >= p || t >= p ||
                seen_s[s] || seen_t[t]) throw std::runtime_error("pair");
            group.emplace_back(s, t);
            seen_s[s] = true;
            seen_t[t] = true;
        }
    }
    if (!seen_s.all() || !seen_t.all()) throw std::runtime_error("incomplete");
    int minimum = p*p+1, worst_n = -1, worst_x = -1;
    long long sum = 0;
    for (int r = 0; r < p; ++r) {
        Bits masks[4][2*p];
        for (int i = 0; i < 4; ++i) {
            for (const auto& [s,t] : groups[i]) {
                int u = (s+r*(p+t-s)) % p;
                for (int shift = 0; shift < 2*p; ++shift)
                    masks[i][shift].set((u+shift) % p);
            }
        }
        for (int x0 = 0; x0 < p; ++x0) {
            int row[4][p];
            for (int i = 0; i < 4; ++i) {
                int x = (x0+i) % p;
                for (int y = 0; y < p; ++y) {
                    // Substitute the formal base pair (s,t) = (0,0) in (4).
                    int Y = y*y % p;
                    int X = (2*p-(x+y)/p-Y) % p;
                    int value = ((x+p*X)*r+y+p*Y) % (p*p);
                    row[i][value%p] = value/p;
                }
            }
            for (int j = 0; j < p; ++j) {
                int shift[4];
                for (int i = 0; i < 4; ++i) shift[i] = (x0+i)*j % p;
                int n = r+p*j, all = 0;
                for (int t = 0; t < p; ++t) {
                    auto united = masks[0][row[0][t]+shift[0]] |
                                  masks[1][row[1][t]+shift[1]] |
                                  masks[2][row[2][t]+shift[2]] |
                                  masks[3][row[3][t]+shift[3]];
                    all += static_cast<int>(united.count());
                }
                sum += all;
                if (n <= 1 && all != p*p) throw std::runtime_error("endpoint");
                if (all < minimum) {
                    minimum = all;
                    worst_n = n;
                    worst_x = x0;
                }
            }
        }
    }
    std::cout << "{\"minimum\": " << minimum << ", \"witness_n_x\": [" << worst_n << ", "
              << worst_x << "], \"sum_sizes\": " << sum << "}\n";
    return 0;
}
