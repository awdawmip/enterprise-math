// Static finite graph for the prescribed R904 section, no external input.
#pragma once
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>

namespace r3 {
using Bits = std::uint64_t;
using Groups = std::uint32_t;
using Vec = std::array<int, 3>;
using Pattern = std::array<int, 4>;
constexpr int p = 61, n = 26, N = p*p*p;
constexpr Bits full = (Bits(1)<<p)-1;
constexpr int W[3][6] = {
    {19,20,30,48,10,17}, {1,21,9,58,45,43}, {1,45,42,40,45,19}
};
inline int mod(int x) { return (x%p+p)%p; }
inline int row(Vec r) { return (r[0]*p+r[1])*p+r[2]; }
inline Vec vec(int x) { return {x/(p*p),x/p%p,x%p}; }
inline int lev(Vec x) { return mod(15*x[0]+34*x[1]+47*x[2]); }
inline int count(Bits b) { return __builtin_popcountll(b); }
inline int first(Bits b) { return __builtin_ctzll(b); }
template<class T> inline int take(T& b) { int i=first(b); b&=b-1; return i; }
inline Bits bit(int i) { return Bits(1)<<i; }
inline Bits shift(Bits b,int i) { return ((b<<i)|(b>>(p-i)))&full; }
inline void check(bool ok, const char* issue) {
    if (!ok) throw std::runtime_error(issue);
}

// R904, blob 29418a2c091563222ff2b40d169066eda7298346. Third coordinates
// and levels are checked below. group[l] is the 0-based published group.
constexpr Vec section[p] = {
    {23,52,42},{ 7,30,28},{41,47,49},{25,29,36},{ 8,14,51},{45,35,37},
    {56,16,20},{ 2,21,57},{ 6,40,42},{18,28,30},{13,34,13},{28,48, 2},
    {16,47,52},{ 9,42,41},{29,32,25},{ 5,53,11},{37,26,45},{15,24,47},
    {58, 8,28},{39,46, 4},{52,58,47},{49, 5,37},{27,29,15},{43,49,24},
    {50,50,60},{26, 7,30},{ 1, 2,52},{35,17,42},{18,26, 2},{60, 3,39},
    {36, 5, 5},{20,58,25},{22,53,28},{ 3, 6,59},{33,43,11},{54,30,28},
    {13, 6,39},{57,39, 5},{39,44,37},{23,32,56},{33,33,56},{ 9,28, 5},
    {43,10, 2},{24,24,33},{42,27,29},{43,35,32},{28, 6,50},{14,41,11},
    {26,41, 2},{58,38,42},{35,11, 4},{38,14,58},{ 3,28,37},{45,10,60},
    {41,19,47},{18,46,53},{24,17, 2},{35,59,46},{55,34,11},{17,43,40},
    {27,56,43},
};
constexpr int group[p] = {
     0, 1, 2, 3, 4, 5, 6, 7, 8, 9,10, 1,11,12, 4, 5,
    13,14,15, 9, 7, 1,16,17, 4,18,19,20,15, 9, 0,21,
    22,17,14,23,12,20,15,19, 7,24,22,17,21, 2,25, 6,
    16, 3,23,13,22,10,24,11, 5, 6, 8,25,18,
};

// A local cycle check for every permutation. z[2]=0 is the shared CD-axis
// origin. A nonzero coefficient of a free cycle generates all residues.
inline Bits cycles(Vec d, int u, int v) {
    int s=d[0]+d[1]+d[2];
    if (s%3) return 0;
    for (int& x:d) x-=s/3;
    const Vec wt{u,v,0};
    Vec perm{0,1,2};
    Bits result=0;
    do {
        Vec z{};
        bool seen[3]{};
        bool possible=true, free_level=false;
        for (int start:{2,0,1}) if (!seen[start]) {
            int x=start, c=0, w=0;
            do {
                seen[x]=true;
                z[x]=c;
                c+=d[x];
                w+=wt[x];
                x=perm[x];
            } while (x!=start);
            if (c) possible=false;
            if (start!=2 && mod(w)) free_level=true;
        }
        if (possible)
            result |= free_level ? full : bit(mod(u*z[0]+v*z[1]));
    } while (std::next_permutation(perm.begin(),perm.end()));
    Bits formula = (!d[0] || !d[1] || !d[2]) ? full :
        bit(mod(u*d[2]-v*d[1])) | bit(mod(-u*d[0]+v*d[2]));
    check(result==formula,"local permutation check");
    return result;
}

struct Generator {
    std::vector<std::array<Bits,3>> masks;
    std::vector<std::array<Bits,2>> local;
    int delta[6]{}, oriented=0;
    Vec eligible{};

    static int key(int a,int b,int c) {
        return ((a+28)*57+(b+28))*57+(c+28);
    }

    Generator() : masks(N), local(57*57*57) {
        for (int a=-28;a<=28;++a)
            for (int b=-28;b<=28;++b)
                for (int c=-28;c<=28;++c)
                    if (std::abs(a)+std::abs(b)+std::abs(c)<=28) {
                        auto& cell=local[key(a,b,c)];
                        cell[0]=cycles({a,b,c},18,58);
                        cell[1]=cycles({a,b,c},46,13);
                    }
    }
    void add() {
        ++oriented;
        const int* d=delta;
        int labeled=(d[0]==d[1] && d[0]==d[2])+(d[0]==d[3] && d[0]==d[4]);
        auto c=local[key(d[1],d[3],d[5])][0];
        auto e=local[key(d[2],d[4],d[5])][1];
        int score=labeled+(c!=0)+(e!=0);
        if (score<2) return;
        Vec v{};
        for (int j=0;j<3;++j)
            v[j]=mod(std::inner_product(d,d+6,W[j],0));
        int code=row(v);
        check(code!=0,"conflict loop before projection");
        for (int k=2;k<=score;++k) {
            ++eligible[k-2];
            Bits allowed=full;
            if (labeled+1<k && c!=full && e!=full) {
                allowed=0;
                for (Bits h=c;h;) allowed|=shift(e,take(h));
            }
            masks[code][k-2]|=allowed;
        }
    }
    void visit(int axis,int budget) {
        if (axis==5) {
            delta[axis]=budget;
            add();
            if (budget) { delta[axis]=-budget; add(); }
            return;
        }
        for (int x=-budget;x<=budget;++x) {
            delta[axis]=x;
            visit(axis+1,budget-std::abs(x));
        }
    }
    std::vector<Pattern> build() {
        int sizes[n]{};
        for (int l=0;l<p;++l) {
            check(lev(section[l])==l && group[l]>=0 && group[l]<n,"section");
            ++sizes[group[l]];
        }
        check(std::count(sizes,sizes+n,2)==17 && std::count(sizes,sizes+n,3)==9,
              "section multiplicities");
        for (int r=2;r<=28;r+=2) visit(0,r);
        check(oriented==26751368 && eligible==Vec{3044612,17628,52},"difference counts");

        std::set<Pattern> result;
        Vec complete{},partial{},incidences{};
        for (int r=1;r<N;++r) {
            Vec v=vec(r);
            int dl=lev(v), opposite=row({mod(-v[0]),mod(-v[1]),mod(-v[2])});
            const auto& b=masks[r];
            check(!(b[2]&~b[1]) && !(b[1]&~b[0]),"nesting");
            for (int k=0;k<3;++k) {
                check(shift(b[k],dl)==masks[opposite][k],"reversal");
                complete[k]+=(b[k]==full);
                partial[k]+=(b[k] && b[k]!=full);
            }
            for (int k=1;k<=2;++k)
                for (Bits h=b[k];h;) {
                    int i=take(h), j=mod(i+dl);
                    int du=mod(v[0]+section[i][0]-section[j][0]);
                    int dv=mod(v[1]+section[i][1]-section[j][1]);
                    check(k==1 ? du||dv : du&&dv,"retained output conflict");
                    if (k==1 && du && dv) continue;
                    ++incidences[k];
                    result.insert({group[i],group[j],du,dv});
                }
        }
        check(complete==Vec{226712,6198,8} && partial==Vec{268,11146,44},
              "true conflict masks");
        for (int i=0;i<p;++i) for (int j=0;j<p;++j) if (i!=j) {
            Vec r{};
            for (int a=0;a<3;++a) r[a]=mod(section[j][a]-section[i][a]);
            if (!(masks[row(r)][0]&bit(i))) continue;
            check(group[i]!=group[j],"fold conflict");
            result.insert({group[i],group[j],0,0});
        }
        for (auto [i,j,a,b]:result) {
            check(result.count({j,i,mod(-a),mod(-b)}),"pattern reversal");
            incidences[0]+=(!a && !b);
        }
        check(incidences==Vec{650,13342,664} && result.size()==12670,"pattern counts");
        return {result.begin(),result.end()};
    }
};

struct Graph {
    Bits forbidden[n][n]{};
    bool loop=false;
    Graph(const std::vector<Pattern>& patterns, int t) {
        check(t>=0 && t<=p,"direction");
        for (auto [i,j,a,b]:patterns)
            forbidden[i][j]|=bit(t==p ? b : mod(a+t*b));
        for (int i=0;i<n;++i) {
            loop|=(forbidden[i][i]&1);
            forbidden[i][i]|=1; // exclude a vertex from its own extensions
            for (int j=0;j<n;++j) {
                check(forbidden[i][j]&1,"phase column");
                for (Bits h=forbidden[i][j];h;)
                    check(forbidden[j][i]&bit(mod(-take(h))),"projected reversal");
            }
        }
        check(loop==(t==0 || t==24 || t==p),"loop classification");
    }
};
} // namespace r3
