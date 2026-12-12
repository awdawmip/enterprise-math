// Recheck only the R916 mixed-clique upper bound needed by the distance result.
#include "phase_graph.hpp"

using namespace r3;
using Set=std::array<Bits,n>;

struct Mixed {
    Set adjacent[n][p];
    std::uint64_t anchors=0, calls=0;

    explicit Mixed(const Graph& g) {
        check(!g.loop,"loop direction");
        for (int i=0;i<n;++i) for (int s=0;s<p;++s) {
            for (int j=0;j<n;++j) adjacent[i][s][j]=shift(g.forbidden[i][j],s);
            adjacent[i][s][i]&=~bit(s);
        }
    }
    static Set meet(const Set& a,const Set& b) {
        Set c;
        for (int i=0;i<n;++i) c[i]=a[i]&b[i];
        return c;
    }
    bool extend(Set pool,int need) {
        ++calls;
        // Partition the candidates into independent sets. Vertices in
        // classes below 'need' are retained in pool but never roots.
        Set rest=pool;
        int nodes[p*n], used=0;
        for (int color=1;;++color) {
            bool took=false;
            Set available=rest;
            for (int i=0;i<n;++i) while (available[i]) {
                int s=take(available[i]);
                took=true;
                rest[i]&=~bit(s);
                if (color>=need) nodes[used++]=i*p+s;
                for (int j=i;j<n;++j) available[j]&=~adjacent[i][s][j];
            }
            if (!took) break;
        }
        while (used) {
            int point=nodes[--used], i=point/p, s=point%p;
            if (need==1) return true;
            pool[i]&=~bit(s);
            if (extend(meet(pool,adjacent[i][s]),need-1)) return true;
        }
        return false;
    }
    bool has_mixed_19() {
        for (int i=0;i<n;++i) for (int j=0;j<n;++j) {
            // Translation and swapping the two marked vertices suffice.
            for (Bits h=adjacent[i][0][j]&(bit(31)-2);h;) {
                int s=take(h);
                ++anchors;
                if (extend(meet(adjacent[i][0],adjacent[j][s]),17)) return true;
            }
        }
        return false;
    }
};

int main() {
    const auto patterns=Generator().build();
    std::uint64_t anchors=0, calls=0;
    int directions=0;
    for (int t=0;t<=p;++t) {
        Graph g(patterns,t);
        if (g.loop) continue;
        Mixed search(g);
        check(!search.has_mixed_19(),"mixed 19-clique");
        ++directions;
        anchors+=search.anchors;
        calls+=search.calls;
    }
    check(directions==59,"direction count");
    std::cout<<"directions="<<directions<<" anchors="<<anchors
             <<" calls="<<calls<<" mixed_19=0\n";
}
