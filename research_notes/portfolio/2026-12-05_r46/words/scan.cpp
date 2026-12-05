// One-column necessary filter modulo 2^64, followed by exact full-matrix tests of every bucket.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <utility>
#include <vector>
#include <gmpxx.h>

using Big = mpz_class;
using Word = std::uint32_t;
using Residue = std::uint64_t;
constexpr int max_dim = 25;
using Jet = std::array<Residue,max_dim>;
struct Entry { Residue key; Word word; };

template<class T> std::vector<std::vector<T>> letter(int d,int c) {
    std::vector<std::vector<T>> a(d,std::vector<T>(d));
    for (int q=0;q<d;q++) {
        a[q][q]=1;
        T increment=c;
        for (int r=q+1;r<d;r++) {
            a[r][q]=increment;
            increment *= -c*r;
        }
    }
    return a;
}
struct Scan {
    int d,n;
    std::array<std::vector<std::vector<Residue>>,2> m;
    std::array<std::vector<std::vector<Big>>,2> exact;
    std::vector<Entry> entries;
    unsigned long long pairs=0, duplicates=0;
    Word first=0, second=0;
    Scan(int dim, int length):d(dim),n(length),
        m{letter<Residue>(d,2),letter<Residue>(d,1)},
        exact{letter<Big>(d,2),letter<Big>(d,1)} {}
    void walk(int level, Word code, const Jet &v) {
        if (level==n) {
            Residue h=1469598103934665603ULL;
            for (int r=1;r<d;r++) h=(h^v[r])*1099511628211ULL;
            entries.push_back({h,code});
            return;
        }
        for (int b=0;b<2;b++) {
            Jet next{};
            for (int r=0;r<d;r++) {
                next[r]=v[r];
                for (int q=0;q<r;q++) next[r]+=m[b][r][q]*v[q];
            }
            walk(level+1,code|(Word(b)<<level),next);
        }
    }
    std::vector<std::vector<Big>> full(Word code) const {
        std::vector<std::vector<Big>> v(d,std::vector<Big>(d));
        for (int r=0;r<d;r++) v[r][r]=1;
        for (int i=0;i<n;i++) {
            int b=(code>>i)&1U;
            for (int r=d-1;r>=1;r--) for (int u=0;u<r;u++)
                for (int q=u;q<r;q++) v[r][u] += exact[b][r][q]*v[q][u];
        }
        return v;
    }
    std::string word(Word w) const {
        std::string s;
        for (int i=n-1;i>=0;i--) s+=char('0'+((w>>i)&1U));
        return s;
    }
    void run() {
        entries.reserve(std::size_t(1)<<n); Jet init{};init[0]=1;
        walk(0,0,init);
        std::sort(entries.begin(),entries.end(),[](const Entry& a,const Entry& b) {
            return a.key==b.key ? a.word<b.word : a.key<b.key;
        });
        for (std::size_t l=0;l<entries.size();) {
            std::size_t end=l+1;
            while(end<entries.size() && entries[end].key==entries[l].key) ++end;
            for(std::size_t i=l;i+1<end;i++) {
                const auto lhs=full(entries[i].word);
                for(std::size_t j=i+1;j<end;j++) {
                    ++pairs;
                    if(lhs==full(entries[j].word)) {
                        if(!duplicates || std::pair{entries[i].word,entries[j].word}<std::pair{first,second}) {
                            first=entries[i].word;second=entries[j].word;
                        }
                        ++duplicates;
                    }
                }
            }
            l=end;
        }
        std::cout<<"{\"dimension\":"<<d<<",\"length\":"<<n<<",\"words\":"<<entries.size()
            <<",\"candidate_pairs\":"<<pairs<<",\"equal_pairs\":"<<duplicates;
        if (duplicates) std::cout<<",\"witness\":[\""<<word(first)<<"\",\""<<word(second)<<"\"]";
        std::cout<<"}\n";
    }
};
int main(int argc,char**argv) {
    if (argc!=3) return 2;
    const int d=std::atoi(argv[1]),n=std::atoi(argv[2]);
    if(d<2 || d>max_dim || n<1 || n>28) return 2;
    Scan(d,n).run();
}
