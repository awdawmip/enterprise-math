// Check all one-sided profiles in each small signature table.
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

using U=std::uint64_t;
using Key=std::array<U,6>;

struct Table {
    int cap,n;
    std::vector<int> weight;
    std::vector<Key> delta,all;
    std::vector<U> hist;
    Key modulus{};
    void visit(int first,int spent,const Key& now) {
        ++hist[spent];
        all.push_back(now);
        for(int j=first;j<n && spent+weight[j]<=cap;++j) {
            Key next{};
            for(int k=0;k<6;++k) {
                U x=now[k]+delta[j][k];
                next[k]=x>=modulus[k]?x-modulus[k]:x;
            }
            visit(j,spent+weight[j],next);
        }
    }
    void run() {
        std::cin>>cap>>n;
        assert(1<=cap && cap<=2500 && n>=1 && n<=50);
        std::vector<U> dp(cap+1,0);
        dp[0]=1;
        for(U& m:modulus) {
            std::cin>>m;
            assert(m>1 && m<(U(1)<<50));
        }
        delta.resize(n);
        weight.resize(n);
        hist.resize(cap+1);
        for(int j=0;j<n;++j) {
            int w;
            std::cin>>w;
            assert(w>0 && w<=cap && (!j || w>weight[j-1]));
            weight[j]=w;
            for(int k=0;k<6;++k) {
                std::cin>>delta[j][k];
                assert(delta[j][k]<modulus[k]);
            }
            for(int a=w;a<=cap;++a) {
                dp[a]+=dp[a-w];
                assert(dp[a]<2000000);
            }
        }
        assert(std::cin);
        U count=std::accumulate(dp.begin(),dp.end(),U(0));
        assert(count<=2000000);
        all.reserve(count);
        visit(0,0,{});
        assert(hist==dp && all.size()==count);
        std::sort(all.begin(),all.end());
        assert(std::adjacent_find(all.begin(),all.end())==all.end());
        std::cout<<count<<"\n";
    }
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int cases;
    std::cin>>cases;
    assert(std::cin && cases>0 && cases<100);
    for(int i=0;i<cases;++i) Table{}.run();
}
