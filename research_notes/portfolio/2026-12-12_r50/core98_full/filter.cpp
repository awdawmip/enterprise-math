// Finite sieve for the P11 first-pairing residual block. C++17, no input.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>

using namespace std;
constexpr int R = 3200, limit = 2*R*R;
vector<unsigned short> least(limit+1);

void split(int n, bool root, vector<int>& primes) {
    while (n > 1) {
        int p = least[n] ? least[n] : n;
        do { n /= p; } while (n % p == 0);
        if (root ? p % 8 == 1 : p != 2) primes.push_back(p);
    }
}

int nonsquare(int a, int p) {
    int u = 1;
    for (int k = (p-1)/2; k; k /= 2) {
        if (k % 2) u = 1LL * u * a % p;
        a = 1LL * a * a % p;
    }
    if (u != 1 && u != p-1) abort();
    return u != 1;
}

int main() {
    for (int i = 2; i*i <= limit; ++i) if (!least[i])
        for (int j = i*i; j <= limit; j += i) if (!least[j]) least[j] = i;
    vector<int> J, T;
    int cores = 0, rich = 0, survivors = 0;
    for (int r = 2; r <= R; ++r) for (int s = 1+r%2; s < r; s += 2) {
        if ((r == 9 || r == 11) && s == 8) continue;
        if (gcd(r,s) != 1) continue;
        ++cores;
        int a = r*r-s*s, b = 2*r*s;
        J.clear();
        split(a+b, true, J);
        split(abs(a-b), true, J);
        int m = int(J.size());
        if (m < 2) continue;
        if (m >= 31) abort();
        ++rich;
        T.clear();
        split(a, false, T);
        split(b, false, T);
        unsigned piv[31] = {};
        int rank = 0;
        for (int t : T) {
            unsigned z = 0;
            for (int j = 0; j < m; ++j) z |= unsigned(nonsquare(t, J[j])) << j;
            for (int j = 0; z; ++j) {
                if (!((z >> j) & 1u)) continue;
                if (piv[j]) z ^= piv[j];
                else { piv[j] = z; ++rank; break; }
            }
            if (rank > m-2) break;  // the upper bound is already below 2
        }
        if (rank <= m-2) {
            ++survivors;
            cout << r << ' ' << s << ' ' << m-rank << ' ' << m << ' ' << T.size() << '\n';
        }
    }
    cout << "totals " << R << ' ' << cores << ' ' << rich << ' ' << survivors << '\n';
}
