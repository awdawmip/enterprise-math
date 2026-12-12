// Tighter independent-set search on the unchanged projection.
// Built in a subdirectory of the R3 proof. No solver or search cutoff.
#include "phase_graph.hpp"
#if defined(__AVX512F__) && !defined(R3_PORTABLE)
#include <immintrin.h>
#define R3_WIDE
#endif

using namespace r3;
constexpr int target=46;
constexpr Groups all=(1u<<n)-1;
struct alignas(64) State { Groups c[64]; };

// The last three columns are padding. A State is initialized completely,
// including the padding, before its first use.
inline Bits update(const State& a,const State& b,State& out) {
    Bits live=0;
#ifdef R3_WIDE
    for (int k=0;k<64;k+=16) {
        auto v=_mm512_and_si512(_mm512_load_si512(a.c+k),_mm512_load_si512(b.c+k));
        _mm512_store_si512(out.c+k,v);
        live|=Bits(_mm512_test_epi32_mask(v,v))<<k;
    }
#else
    for (int k=0;k<64;++k) {
        out.c[k]=a.c[k]&b.c[k];
        live|=Bits(out.c[k]!=0)<<k;
    }
#endif
    return live;
}

inline Bits multi(const State& a) {
    Bits mask=0;
#ifdef R3_WIDE
    for (int k=0;k<64;k+=16) {
        auto v=_mm512_load_si512(a.c+k);
        auto minus_one=_mm512_sub_epi32(v,_mm512_set1_epi32(1));
        mask|=Bits(_mm512_test_epi32_mask(v,minus_one))<<k;
    }
#else
    for (int k=0;k<p;++k)
        mask|=Bits((a.c[k]&(a.c[k]-1))!=0)<<k;
#endif
    return mask;
}

int ordering(const Graph& graph) {
    int freq[p]{},best=-1,step=0;
    for (const auto& row:graph.forbidden)
        for (Bits h:row) while (h) ++freq[take(h)];
    for (int d=1;d<=p/2;++d) {
        int score=0;
        for (int a=1;a<10;++a) score+=(10-a)*freq[mod(a*d)];
        if (score>best) { best=score; step=d; }
    }
    return step;
}

struct Proof {
    State allowed[p][n]{};
    int deadline[target]{}, jump[target+1]{};
    Bits prefix[target]{};
    std::uint64_t nodes=0, attempts=0, matching_prunes=0;
    int max_depth=0;

    Proof(const Graph& g,int d) {
        check(0<d && d<p,"invalid phase step");
        for (int s=0;s<p;++s) for (int i=0;i<n;++i) {
            State& a=allowed[s][i];
            for (int t=0;t<p;++t) {
                Bits shift_bit=bit(mod((t-s)*d));
                for (int j=0;j<n;++j)
                    if (!(g.forbidden[i][j]&shift_bit)) a.c[t]|=1u<<j;
            }
        }
        jump[target]=target;
        for (int k=target-1;k>=0;--k) {
            deadline[k]=(p*k)/target;
            prefix[k]=bit(deadline[k]+1)-1;
            jump[k]=(k==target-1 || deadline[k]+1<deadline[k+1]) ? k : jump[k+1];
        }
    }

    inline bool deadlines(Bits live,int used) const {
        for (int h=jump[used];h<target;h=jump[h+1])
            if (count(live&prefix[h])<=h-used) return false;
        return true;
    }

    // A column with a unique candidate cannot coexist with any column
    // where all candidates conflict with that one vertex. Build disjoint
    // conflicting pairs and discard the later endpoint in a count bound.
    inline bool enough(const State& pool,Bits live,int used) const {
        int spare=count(live)+used-target;
        Bits single=live&~multi(pool);
        if (count(single)<=spare) return true;
        Bits pending=live;
        int pairs=0;
        while (single) {
            int s=take(single);
            pending^=bit(s);
            int i=first(pool.c[s]);
            State scratch;
            Bits incompatible=pending&~update(pool,allowed[s][i],scratch);
            if (!incompatible) continue;
            if (++pairs>spare) return false;
            Bits other=incompatible&~single;
            int t=first(other ? other : incompatible);
            pending^=bit(t);
            single&=~bit(t);
            live&=~bit(std::max(s,t));
        }
        return !pairs || deadlines(live,used);
    }

    bool dfs(int used,int start,const State& pool) {
        ++nodes;
        max_depth=std::max(max_depth,used);
        for (int s=start;s<=deadline[used];++s) {
            for (Groups h=pool.c[s];h;) {
                int i=take(h);
                ++attempts;
                if (used+1==target) return true;
                State next;
                Bits live=update(pool,allowed[s][i],next)&(~Bits(0)<<(s+1));
                if (count(live)+used+1<target || !deadlines(live,used+1)) continue;
                if (used>=6 && !enough(next,live,used+1)) {
                    ++matching_prunes;
                    continue;
                }
                if (dfs(used+1,s+1,next)) return true;
            }
        }
        return false;
    }
    bool feasible() {
        State z{};
        std::fill(z.c,z.c+deadline[target-1]+1,all);
        return dfs(0,0,z);
    }
};

int main(int argc,char** argv) {
    check(argc==1 || argc==2 || argc==3,"usage: strong [direction [step]]");
    int only=argc>1 ? std::stoi(argv[1]) : -1;
    check(-1<=only && only<=p,"direction");
    auto patterns=Generator().build();
    std::cout<<"t,step,nodes,attempts,matching_prunes,max_depth,outcome\n";
    int solved=0;
    for (int t=0;t<=p;++t) if (only<0 || only==t) {
        Graph graph(patterns,t);
        if (graph.loop) {
            std::cout<<t<<",0,0,0,0,0,loop"<<std::endl;
            continue;
        }
        int d=argc==3 ? std::stoi(argv[2]) : ordering(graph);
        Proof proof(graph,d);
        bool feasible=proof.feasible();
        std::cout<<t<<','<<d<<','<<proof.nodes<<','<<proof.attempts<<','
                 <<proof.matching_prunes<<','<<proof.max_depth<<','
                 <<(feasible ? "found" : "excluded")<<std::endl;
        check(!feasible,"46-point independent set");
        ++solved;
    }
    if (only<0) check(solved==59,"incomplete coverage");
}
