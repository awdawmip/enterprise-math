// Saturation on the whole falling-factorial basis. Build with g++ -O3 -std=c++17.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>

using namespace std;
using Int = int64_t;
using Row = vector<Int>;
using Wide = __int128_t;

struct Arithmetic {
    int p;
    Int modulus;

    Int mul(Int x, Int y) const { return Wide(x) * y % modulus; }

    Int power(Int x, Int exponent) const {
        Int result = 1;
        while (exponent) {
            if (exponent & 1) result = mul(result, x);
            x = mul(x, x);
            exponent >>= 1;
        }
        return result;
    }

    Int unit(int t, int k, int& valuation) const {
        assert(t > 0);
        while (t % p == 0) {
            t /= p;
            valuation += k;
        }
        return power(t, k);
    }

    // Start with weight 1, remove the minimum valuation only after the row
    // is complete. No division by a non-unit is performed here.
    Row weights(int m) const {
        Row w{1};
        vector<int> valuations{0};
        int exponent = 0;
        for (int q = 0; q < m; ++q) {
            Int num = unit(2*q+1, 5, exponent);
            num = mul(num, unit(m+q+1, 5, exponent));
            num = mul(num, unit(m-q, 1, exponent));
            for (int k = 0; k < 4; ++k)
                num = mul(num, unit(2*m+1+8*q+2*k, 1, exponent));
            int v = 0;
            Int den = mul(512, unit(q+1, 5, v));
            den = mul(den, unit(2*m+5+4*q, 5, v));
            den = mul(den, unit(2*m+7+4*q, 5, v));
            exponent -= v;
            Int inv = power(den, modulus-modulus/p-1);
            assert(mul(den, inv) == 1);
            w.push_back(mul(w.back(), modulus-mul(num, inv)));
            valuations.push_back(exponent);
        }
        int low = *min_element(valuations.begin(), valuations.end());
        for (int q = 0; q <= m; ++q)
            w[q] = mul(w[q], power(p, valuations[q]-low));
        return w;
    }

    int factorial_valuation(int n) const {
        int v = 0;
        while (n) {
            n /= p;
            v += n;
        }
        return v;
    }
};

void run(int p, int n, int h) {
    Arithmetic a{p, 1};
    for (int i = 0; i < h; ++i) {
        assert(Wide(a.modulus)*p*p < (Int(1)<<62));
        a.modulus *= p;
    }
    vector<pair<int,int>> cols;
    for (int d = 0; d <= 2*n-2; ++d) {
        for (int i = 0; i <= d; ++i) {
            int j = d-i;
            if (i >= n || j >= n) continue;
            if (a.factorial_valuation(i) + a.factorial_valuation(j) >= h) continue;
            cols.emplace_back(i, j);
        }
    }
    assert(cols.size() >= 120 && cols[119] == make_pair(14,0));
    int width = int(cols.size());
    vector<Row> falling(n, Row(n, 1));
    for (int i = 0; i < n; ++i)
        for (int j = 1; j < n; ++j)
            falling[i][j] = a.mul(falling[i][j-1], max(0, i-j+1));

    vector<Row> rows(n, Row(width));
    vector<int> todo;
    for (int m = 0; m < n; ++m) {
        Row w = a.weights(m), moments(n);
        for (int q = 0; q <= m; ++q)
            for (int j = 0; j <= q; ++j)
                moments[j] = (moments[j] + a.mul(w[q], falling[q][j])) % a.modulus;
        int k = 0;
        for (auto [i,j] : cols) rows[m][k++] = a.mul(falling[m][i], moments[j]);
        todo.push_back(m);
    }

    int rank = 0;
    vector<int> pivots, saved;
    Row inverses;
    cout << p << " " << n << " " << h << " " << width << "\n";
    for (int stage = 0; stage < h; ++stage) {
        vector<int> next;
        for (int i : todo) {
            Row& row = rows[i];
            for (int k = 0; k < int(saved.size()); ++k) {
                Int c = (row[pivots[k]] % p + p) % p * inverses[k] % p;
                if (c == 0) continue;
                const Row& u = rows[saved[k]];
                for (int j = 0; j < width; ++j)
                    row[j] = (row[j] - c*u[j]) % a.modulus;
            }
            int j = 0;
            while (j < width && row[j] % p == 0) ++j;
            if (j == width) {
                for (Int& v : row) v /= p;
                next.push_back(i);
                continue;
            }
            assert(find(pivots.begin(), pivots.end(), j) == pivots.end());
            Int inv = 1;
            while ((inv*(row[j] % p)-1) % p != 0) ++inv;
            assert(inv < p);
            saved.push_back(i);
            pivots.push_back(j);
            inverses.push_back(inv);
            cout << stage << " " << i << " " << j << "\n";
            if (j < 120 && ++rank == 120) return;
        }
        todo.swap(next);
        a.modulus /= p;
        for (int i : saved) for (Int& v : rows[i]) v %= a.modulus;
    }
    assert(false && "more rows or more precision required");
}

int main() {
    int p, n, h;
    while (cin >> p >> n >> h) run(p, n, h);
}
