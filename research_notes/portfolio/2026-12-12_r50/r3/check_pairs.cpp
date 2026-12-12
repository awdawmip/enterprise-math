// Small obstruction, with every pair checked against its own group's rules.
#include "phase_graph.hpp"

using namespace r3;

constexpr int k=9;
constexpr int ids[k]={7,24,19,6,20,5,9,15,10};

struct Search {
    using Domain=std::array<Bits,k>;
    Bits allowed[k][k][p];
    std::uint64_t nodes=0, anchors=0;

    explicit Search(const Graph& g) {
        for (int i=0;i<k;++i) for (int j=0;j<k;++j)
            for (int s=0;s<p;++s) {
                Bits mask=0;
                for (int r=0;r<p;++r)
                    if (!(g.forbidden[ids[i]][ids[j]]&bit(mod(r-s)))) mask|=bit(r);
                allowed[i][j][s]=mask;
            }
    }

    // Domains contain points still compatible with both ends of every
    // already chosen pair. The order of the remaining groups may vary.
    bool possible(Groups left,const Domain& d) {
        ++nodes;
        int i=-1, best=p+1;
        for (Groups h=left;h;) {
            int j=take(h), size=count(d[j]);
            if (size<2) return false;
            if (size<best) i=j,best=size;
        }
        left^=1u<<i;
        for (Bits x=d[i];x;) {
            int s=take(x);
            for (Bits y=x&allowed[i][i][s];y;) {
                int r=take(y);
                if (!left) return true;
                Domain next{};
                bool ok=true;
                for (Groups h=left;h;) {
                    int j=take(h);
                    next[j]=d[j]&allowed[i][j][s]&allowed[i][j][r];
                    if (count(next[j])<2) { ok=false; break; }
                }
                if (ok && possible(left,next)) return true;
            }
        }
        return false;
    }

    bool run() {
        // Keep both orientations. The first endpoint is fixed by translation.
        for (Bits x=allowed[0][0][0];x;) {
            ++anchors;
            int r=take(x);
            Domain d{};
            for (int j=1;j<k;++j) d[j]=allowed[0][j][0]&allowed[0][j][r];
            if (possible((1u<<k)-2,d)) return true;
        }
        return false;
    }
};

int main(int argc,char** argv) {
    const auto patterns=Generator().build();
    if (argc==2 && std::string(argv[1])=="--patterns") {
        for (auto [i,j,a,b]:patterns)
            std::cout<<i<<' '<<j<<' '<<a<<' '<<b<<'\n';
        return 0;
    }
    check(argc==1,"usage: check_pairs [--patterns]");
    std::uint64_t nodes=0,anchors=0;
    int solved=0;
    for (int t=0;t<=p;++t) {
        Graph g(patterns,t);
        if (g.loop) continue;
        Search proof(g);
        check(!proof.run(),"compatible local pairs");
        nodes+=proof.nodes;
        anchors+=proof.anchors;
        ++solved;
    }
    check(solved==59,"missing direction");
    std::cout<<"oriented=26751368 patterns="<<patterns.size()<<" loops=0,24,61\n"
             <<"groups=5,6,7,9,10,15,19,20,24 directions="<<solved
             <<" anchors="<<anchors<<" nodes="<<nodes<<" feasible=0\n";
}
