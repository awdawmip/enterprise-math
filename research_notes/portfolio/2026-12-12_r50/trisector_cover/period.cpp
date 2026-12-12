// Cyclic minimum-cost walks for four fixed odd step pairs, C++17.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Assertions are required.
#endif

constexpr int inf = 1000000;

struct Matrix {
    int s;
    std::vector<int> a;
    explicit Matrix(int s0) : s(s0), a(4*s*s, inf) {}
    int& at(int h, int i, int j) { return a[(h*s+i)*s+j]; }
};

int add(int x, int d) { return std::min(inf, x+d); }

void verify(int u, int v, int first) {
    const int w = u+v;
    assert(1 <= u && u < v && w <= 8);
    const int s = 1 << w;
    const int mask = 1 | (1 << u) | (1 << v) | s;
    const int K = (u+1)*(v+1)/4;
    const int M = 4*K-1;
    Matrix special(s), d(s), next(s), frozen(s);
    for (int i=0; i<s; ++i) {
        for (int h=0; h<=3; ++h) d.at(h, i, i) = 0;
        // Prepend w prescribed old bits to the new block of w+1 bits.
        for (int y=0; y<2*s; ++y) {
            int word = (i << (w+1)) | y;
            int inside=0, outside=0;
            for (int t=0; t<=w; ++t) {
                if ((word & (mask << (w-t))) == 0) {
                    if (mask & (1 << t)) ++inside;
                    else ++outside;
                }
            }
            if (inside > 2) continue;
            int price = __builtin_popcount(static_cast<unsigned>(y));
            for (int h=outside; h<=2; ++h) {
                auto &f = special.at(h, i, y % s);
                f = std::min(f, price);
            }
        }
    }
    int limit = first+w+2*M;
    std::vector<int> plain(limit+1, inf), split(limit+1, inf);
    for (int n=0; n<=limit; ++n) {
        if (n == first) frozen.a = d.a;
        if (n == first+M) {
            for (size_t i=0; i<d.a.size(); ++i)
                assert(d.a[i] == add(frozen.a[i], K));
        }
        for (int i=0; i<s; ++i)
            plain[n] = std::min(plain[n], d.at(3, i, i));
        if (n+w+1 <= limit) {
            auto &best = split[n+w+1];
            for (int h=0; h<3; ++h)
                for (int i=0; i<s; ++i)
                    for (int j=0; j<s; ++j)
                        best = std::min(best, special.at(h, i, j) + d.at(2-h, j, i));
        }
        if (n == limit) break;
        for (int h=0; h<=3; ++h)
            for (int i=0; i<s; ++i)
                for (int j=0; j<s; ++j) {
                    int k = j >> 1;
                    // The predecessor with high bit one covers the new position.
                    int x = d.at(h, i, k+s/2);
                    int miss = (j & mask) == 0;
                    if (h >= miss) x = std::min(x, d.at(h-miss, i, k));
                    next.at(h, i, j) = add(x, j & 1);
                }
        d.a.swap(next.a);
    }
    std::cout << u << " " << v << " " << first << " " << M << " " << K << " "
              << d.a.size() << " " << limit << "\n";
    for (int n=w+1; n<=limit; ++n) {
        assert(plain[n] < inf && split[n] < inf);
        std::cout << n << " " << plain[n] << " " << split[n] << "\n";
    }
}

int main() {
    verify(1, 3, 17);
    verify(1, 5, 68);
    verify(1, 7, 117);
    verify(3, 5, 82);
}
