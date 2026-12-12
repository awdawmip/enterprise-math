// Six graded signatures of all exact-v5=2 smooth denominator profiles.
#ifdef NDEBUG
#error "Assertions required"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using Key=std::uint64_t;
using Dig=std::array<int,6>;
using Mult=std::array<std::uint8_t,28>;
constexpr int C=2331;
constexpr Dig powers{5,25,125,625,3125,15625};

bool permitted(int b) {
    if(b%5==0) return false;
    for(int p:{2,3,7}) while(b%p==0) b/=p;
    return b==1;
}
int invpow(int b,int j) {
    const int mod=powers[j];
    int r=1;
    while(b*r%mod!=1) ++r;
    int v=1;
    for(int i=0;i<=j;++i) v=v*r%mod;
    return v;
}
Key pack(const Dig& z) {
    Key k=0;
#ifdef ALTERNATE
    for(int j=0;j<6;++j) k=k*powers[j]+z[j];
#else
    for(int j=5;j>=0;--j) k=k*powers[j]+z[j];
#endif
    return k;
}
struct Atom { int b,w; Dig d; };
struct Search {
    std::vector<Atom> atoms;
    std::array<Key,C+1> counts{},dp{};
    Mult n{};
    std::vector<Key> all, repeated;
    std::vector<std::vector<Mult>> fibers;
    Key raw=0;
    Search() {
        dp[0]=1;
        for(int b=1;25*b<=C+1;++b) if(permitted(b)) {
            Atom a{b,25*b-1,{}};
            for(int j=0;j<6;++j) a.d[j]=invpow(b,j);
            atoms.push_back(a);
            for(int z=a.w;z<=C;++z) dp[z]+=dp[z-a.w];
        }
        assert(atoms.size()==28);
        auto total=std::accumulate(dp.begin(),dp.end(),Key(0));
        assert(total==52667596);
        all.reserve(total);
#ifdef ALTERNATE
        std::reverse(atoms.begin(),atoms.end());
#endif
    }
    template<bool get_fibers>
    void visit(int start,int spent,const Dig& z) {
        auto k=pack(z);
        if constexpr(get_fibers) {
            auto it=std::lower_bound(repeated.begin(),repeated.end(),k);
            if(it!=repeated.end() && *it==k) fibers[it-repeated.begin()].push_back(n);
        } else {
            ++counts[spent];
            all.push_back(k);
        }
        for(int i=start;i<int(atoms.size());++i) {
            const auto& a=atoms[i];
            if(spent+a.w>C) {
#ifdef ALTERNATE
                continue;
#else
                break;
#endif
            }
            Dig y{};
            for(int j=0;j<6;++j) {
                int t=z[j]+a.d[j];
                y[j]=t>=powers[j] ? t-powers[j] : t;
            }
            ++n[i];
            visit<get_fibers>(i,spent+a.w,y);
            --n[i];
        }
    }
    void run() {
        visit<false>(0,0,{});
        assert(dp==counts);
        std::sort(all.begin(),all.end());
        for(std::size_t i=0,j;i<all.size();i=j) {
            j=i+1;
            while(j<all.size() && all[i]==all[j]) ++j;
            if(j>i+1) {
                repeated.push_back(all[i]);
                raw+=Key(j-i)*(j-i-1)/2;
            }
        }
        auto size=all.size();
        std::vector<Key>().swap(all);
        Key check=0, disjoint=0;
        if(!repeated.empty()) {
            fibers.resize(repeated.size());
            visit<true>(0,0,{});
            for(const auto& group:fibers) {
                assert(group.size()>=2);
                for(std::size_t i=0;i<group.size();++i)
                    for(std::size_t j=0;j<i;++j) {
                        ++check;
                        bool overlap=false;
                        for(int t=0;t<28;++t)
                            if(group[i][t] && group[j][t]) overlap=true;
                        if(overlap) continue;
                        ++disjoint;
                        for(const auto& x:{group[i],group[j]}) {
                            std::cerr<<"cofactors";
                            for(int t=0;t<28;++t)
                                for(int k=0;k<x[t];++k) std::cerr<<" "<<atoms[t].b;
                            std::cerr<<"\n";
                        }
                    }
            }
        }
        assert(check==raw);
        std::cout<<"{\"atoms\":"<<atoms.size()<<",\"profiles\":"<<size
                 <<",\"repeated_keys\":"<<repeated.size()
                 <<",\"pairs\":"<<raw<<",\"disjoint\":"<<disjoint<<"}\n";
    }
};
int main() { Search scan; scan.run(); }
