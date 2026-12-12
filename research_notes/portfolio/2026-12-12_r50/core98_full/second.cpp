// Different enumeration, factorization, character test and nullity count.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;

constexpr int R = 3200, L = 2*R*R;
vector<int> largest(L+1);
vector<array<int,5>> kept;
int count_all = 0, rich = 0;

void append(vector<int>& out, int n, int mod) {
    while (n != 1) {
        int p = largest.at(n);
        if (p % mod == 1) out.push_back(p);
        while (n % p == 0) n /= p;
    }
}

unsigned jacobi(int a, int n) {
    unsigned sign = 0;
    while ((a %= n) != 0) {
        while (a % 2 == 0) {
            a /= 2;
            sign ^= n % 8 == 3 || n % 8 == 5;
        }
        sign ^= a % 4 == 3 && n % 4 == 3;
        swap(a,n);
    }
    if (n != 1) abort();
    return sign;
}

void consider(int r, int s) {
    if ((r == 9 || r == 11) && s == 8) return;
    if ((r+s)%2 == 0) return;
    ++count_all;
    vector<int> J, T;
    append(J, 2*r*r-(r-s)*(r-s), 8);
    append(J, abs(2*s*s-(r-s)*(r-s)), 8);
    int m = int(J.size());
    if (m < 2) return;
    ++rich;
    append(T, r, 2);
    append(T, s, 2);
    append(T, r-s, 2);
    append(T, r+s, 2);
    if (T.size() > 63 || m > 12) abort();
    unsigned long long words[12] = {};
    for (int j = 0; j < m; ++j)
        for (int t : T) words[j] = 2*words[j]+jacobi(J[j], t);
    int count_zero = 0;
    for (int mask = 0; mask < (1 << m); ++mask) {
        unsigned long long y = 0;
        for (int j = 0; j < m; ++j) if (mask >> j & 1) y ^= words[j];
        if (!y) ++count_zero;
    }
    if (count_zero < 4) return;
    int z = 0;
    while ((1 << z) < count_zero) ++z;
    if ((1 << z) != count_zero) abort();
    kept.push_back({r,s,z,m,int(T.size())});
}

int main() {
    for (int p = 2; p <= L; ++p) if (largest[p] == 0)
        for (int n = p; n <= L; n += p) largest[n] = p;
    vector<array<int,4>> stack{{0,1,1,1}};
    while (!stack.empty()) {
        auto [a,b,c,d] = stack.back();
        stack.pop_back();
        if (b+d > R) continue;
        consider(b+d, a+c);
        stack.push_back({a,b,a+c,b+d});
        stack.push_back({a+c,b+d,c,d});
    }
    sort(kept.begin(),kept.end());
    for (auto [r,s,z,m,t] : kept)
        cout << r << ' ' << s << ' ' << z << ' ' << m << ' ' << t << '\n';
    cout << "totals " << R << ' ' << count_all << ' ' << rich << ' ' << kept.size() << '\n';
}
