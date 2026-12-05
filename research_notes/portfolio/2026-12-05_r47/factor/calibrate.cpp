#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Int = std::int64_t;
constexpr int modulus = 225;
using Cell = std::array<int, modulus>;

void check(bool condition) {
    if (!condition) throw std::logic_error("independent calibration mismatch");
}

Int ceil_sqrt(Int n) {
    Int s = static_cast<Int>(std::sqrt(static_cast<long double>(n)));
    while (s*s < n) ++s;
    while ((s-1)*(s-1) >= n) --s;
    return s;
}

struct PublicTable {
    std::vector<Cell> id = std::vector<Cell>(modulus);
    std::vector<bool> origin;

    PublicTable() {
        std::array<bool, modulus> qr{};
        for (int x=0; x<modulus; ++x) qr[x*x % modulus] = true;
        std::map<std::string,int> traces;
        for (int u=0; u<modulus; ++u) {
            for (int v=0; v<modulus; ++v) {
                std::string word(modulus, '0');
                for (int t=0; t<modulus; ++t) {
                    int residue = ((v+t)*(v+t)+modulus-u) % modulus;
                    if (qr[residue]) word[t] = '1';
                    bool r9=false, r25=false;
                    for (int z=0; z<9; ++z) r9 = r9 || (z*z % 9 == residue % 9);
                    for (int z=0; z<25; ++z) r25 = r25 || (z*z % 25 == residue % 25);
                    check(qr[residue] == (r9 && r25));
                }
                auto inserted = traces.emplace(word, int(traces.size()));
                if (inserted.second) origin.push_back(word[0] == '1');
                id[u][v] = inserted.first->second;
            }
        }
    }
    int operator()(Int n) const { return id[n % modulus][ceil_sqrt(n) % modulus]; }
};

std::vector<int> primes(int high) {
    std::vector<bool> composite(high+1);
    for (int p=2; p<=high/p; ++p) {
        if (!composite[p]) for (int n=p*p; n<=high; n+=p) composite[n] = true;
    }
    std::vector<int> out;
    for (int p=3; p<=high; p+=2) if (!composite[p]) out.push_back(p);
    return out;
}

using Histogram = std::vector<std::array<Int,2>>;

Histogram enumerate(int k, bool reverse, const PublicTable& table) {
    Int x = Int(1)<<k;
    Int lo = (3*x*x+1)/2;
    Int hi = 153*x*x/100;
    Int threshold = (x + 32LL*12800*12800-1)/(32LL*12800*12800);
    auto ps = primes(2*x);
    Histogram h(table.origin.size());
    for (Int a : ps) {
        Int lower = std::max((lo + a-1)/a, reverse ? (a+1)/2 : a+1);
        Int upper = std::min(hi/a, reverse ? a-1 : 2*a);
        if (lower > upper) continue;
        auto first = std::lower_bound(ps.begin(),ps.end(),lower);
        auto end = std::upper_bound(first,ps.end(),upper);
        for (auto it=first; it!=end; ++it) {
            Int b = *it, n = a*b, mid = (a+b)/2;
            int layer;
            if (reverse) {
                // Equivalent threshold tests by squaring integer endpoints.
                if ((mid-1)*(mid-1)<n) layer = 0;
                else if (mid>=threshold && (mid-threshold)*(mid-threshold)>=n) layer = 1;
                else continue;
            } else {
                Int offset = mid-ceil_sqrt(n);
                if (offset == 0) layer = 0;
                else if (offset >= threshold) layer = 1;
                else continue;
            }
            ++h[table(n)][layer];
        }
    }
    return h;
}

std::string frac(Int a, Int b) {
    Int divisor = std::gcd(a,b);
    a /= divisor;
    b /= divisor;
    return std::to_string(a) + (b==1 ? "" : "/" + std::to_string(b));
}

int main() {
    PublicTable table;
    std::cout << "k,calibration_M,formal_M,near,far,B,O,gap,far_only_gap,shared_gap,far_excess_traces\n";
    for (int k=9; k<=20; ++k) {
        auto h = enumerate(k,false,table);
        check(h == enumerate(k,true,table));
        Int z0=0,z1=0,pass=0,overlap=0,absent=0,shared=0,excess=0;
        for (const auto& bin : h) { z0+=bin[0]; z1+=bin[1]; }
        for (size_t i=0; i<h.size(); ++i) {
            Int near=h[i][0]*z1, far=h[i][1]*z0;
            check(table.origin[i] || near==0);
            overlap += std::min(near,far);
            if (!table.origin[i]) continue;
            pass += far;
            if (near<far) {
                ++excess;
                if (near == 0) absent += far;
                else shared += far-near;
            }
        }
        Int den = z0*z1;
        check(pass-overlap == absent+shared);
        std::cout << k << ",225,1," << z0 << ',' << z1 << ',' << frac(pass,den)
                  << ',' << frac(overlap,den) << ',' << frac(absent+shared,den)
                  << ',' << frac(absent,den) << ',' << frac(shared,den) << ',' << excess << '\n';
    }
}
