// Equality implies equal composition, inversion count, and u^t U v modulo 2^64.
// Keep every match of those three filters. replay.py compares all surviving matrices.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <stdexcept>
#include <utility>
#include <vector>

using W = std::uint32_t;
using K = std::uint64_t;
using Pair = std::pair<int,int>;

static K next_key(K& state) {
    K x=(state+=0x9e3779b97f4a7c15ULL);
    x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;
    return x^(x>>31);
}

template<int D>
struct Scan {
    using Vec = std::array<K,D>;
    struct Half { Vec v; W code; };
    struct Part { std::vector<Half> l,r; };
    struct Product { const std::vector<Half> *l,*r; };
    struct Bin { std::vector<Product> pairs; K size=0; };
    int n;
    Vec mat[2][D]{};
    std::map<Pair,Part> halves;
    std::map<Pair,Bin> bins;
    std::vector<K> keys;
    std::vector<W> words;
    K count=0, comparisons=0, candidates=0;
    std::vector<std::pair<W,W>> matches;

    explicit Scan(int length): n(length) {
        for(int b : {0,1}) for(int j=0;j<D;j++) {
            mat[b][j][j]=1;
            K t=2-b;
            for(int i=j+1;i<D;i++) {
                mat[b][i][j]=t;
                t*=K(0)-K(i*(2-b));
            }
        }
    }
    template<bool left>
    void gen(int pos, W code, int ones, int inv, const Vec& v) {
        if(pos==n/2) {
            auto& bin=halves[{ones,inv}];
            (left?bin.l:bin.r).push_back({v,code});
            return;
        }
        for(int b : {0,1}) {
            Vec a=v;
            for(int i=1;i<D;i++) for(int j=0;j<i;j++) {
                if constexpr(left) a[j]+=mat[b][i][j]*v[i];
                else a[i]+=mat[b][i][j]*v[j];
            }
            if constexpr(left)
                gen<left>(pos+1,(code<<1)|W(b),ones+b,inv+(b?0:ones),a);
            else
                gen<left>(pos+1,code|(W(b)<<pos),ones+b,inv+(b?pos-ones:0),a);
        }
    }
    void build() {
        Vec u{},v{};
        K state=0x6b1cd3e5947210afULL;
        for(K& x:u) x=next_key(state);
        for(K& x:v) x=next_key(state);
        gen<true>(0,0,0,0,u);
        gen<false>(0,0,0,0,v);
        for(const auto& [x,L]: halves) {
            if(L.l.size()!=L.r.size()) throw std::runtime_error("half sizes");
            for(const auto& [y,R]: halves) {
                auto& bin=bins[{x.first+y.first,
                              x.second+y.second+x.first*(n/2-y.first)}];
                bin.pairs.push_back({&L.l,&R.r});
                bin.size+=K(L.l.size())*R.r.size();
            }
        }
    }
    void compute() {
        K maximum=0;
        for(const auto& [label,bin]: bins) {
            maximum=std::max(maximum,bin.size);
            unsigned shift=63;
            while((K(1)<<(64-shift))<2*bin.size) --shift;
            const K size=K(1)<<(64-shift);
            if(keys.size()<size) {
                keys.resize(size); words.resize(size);
            }
            std::fill_n(keys.data(),size,K(0));
            K generated=0;
            for(auto group:bin.pairs) for(const auto& x:*group.l) {
                for(const auto& y:*group.r) {
                    K h=0;
                    for(int i=0;i<D;i++) h+=x.v[i]*y.v[i];
                    h|=1;
                    const W code=(x.code<<(n/2))|y.code;
                    K j=((h^(h>>31))*0x9e3779b97f4a7c15ULL)>>shift;
                    while(keys[j]) {
                        if(keys[j]==h) {
                            matches.emplace_back(std::min(words[j],code),std::max(words[j],code));
                            if(matches.size()>100000) throw std::runtime_error("candidate overflow");
                        }
                        j=(j+1)&(size-1);
                    }
                    keys[j]=h;
                    words[j]=code;
                    ++generated;
                }
            }
            if(generated!=bin.size) throw std::runtime_error("word count");
            count+=generated;
            comparisons+=generated*(generated-1)/2;
        }
        if(count!=(K(1)<<n)) throw std::runtime_error("all words");
        std::sort(matches.begin(),matches.end());
        std::cout<<"{\"n\":"<<n<<",\"d\":"<<D<<",\"count\":"<<count<<",\"bins\":"<<bins.size()
                 <<",\"largest\":"<<maximum<<",\"within_bin_pairs\":"<<comparisons
                 <<",\"matches\":[";
        bool sep=false;
        for(auto [a,b]:matches) {
            if(a==b) throw std::runtime_error("repeated word");
            if(sep) std::cout<<',';
            sep=true;
            std::cout<<'['<<a<<','<<b<<']';
        }
        std::cout<<"]}\n";
    }
};

int main(int argc,char** argv) {
    if(argc!=3) return 2;
    const int d=std::atoi(argv[1]), n=std::atoi(argv[2]);
    if(n<2 || n>32 || n%2) return 2;
    if(d==11) { Scan<11> s(n);s.build();s.compute(); }
    else if(d==12) { Scan<12> s(n);s.build();s.compute(); }
    else return 2;
}
